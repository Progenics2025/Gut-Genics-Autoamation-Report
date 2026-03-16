#!/usr/bin/env python3
"""
Gut Microbiome Database Downloader
===================================
Downloads and categorizes gut microbiome data from multiple databases:
- GMrepo (REST API - Primary)
- curatedMetagenomicData (via metadata files)
- Other databases (download instructions)

Categorizes samples by:
- Health status (Healthy vs Diseased)
- Geography (Country/Region)
- Disease type (MeSH ontology)

Author: Progenics Bioinfo
Date: 2026-02-08
"""

import os
import sys
import json
import time
import logging
import argparse
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, asdict
from concurrent.futures import ThreadPoolExecutor, as_completed

try:
    import requests
    import pandas as pd
    from tqdm import tqdm
except ImportError as e:
    print(f"Missing required module: {e}")
    print("Please install: pip install requests pandas tqdm pyyaml")
    sys.exit(1)

try:
    import yaml
    YAML_AVAILABLE = True
except ImportError:
    YAML_AVAILABLE = False

# =============================================================================
# CONFIGURATION
# =============================================================================

# Base directories
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "microbiome_databases"

# GMrepo API Configuration
GMREPO_BASE_URL = "https://gmrepo.humangut.info/api/"
GMREPO_ENDPOINTS = {
    "all_phenotypes": "get_all_phenotypes/",
    "stats_by_mesh": "getStatisticsByProjectsByMeshID/",
    "species_by_mesh": "getAssociatedSpeciesByMeshID/",
    "genera_by_mesh": "getAssociatedGeneraByMeshID/",
    "projects_by_mesh": "getAssociatedProjectsByMeshID/",
    "count_runs": "countAssociatedRunsByPhenotypeMeshID/",
    "runs_paginated": "getAssociatedRunsByPhenotypeMeshIDLimit/",
    "curated_projects": "getCuratedProjectsList/",
    "abundance_by_taxon": "getMicrobeAbundancesByPhenotypeMeshIDAndNCBITaxonID/",
}

# Important Disease MeSH IDs
DISEASE_MESH_IDS = {
    # Healthy
    "Health": "D006262",
    
    # Gastrointestinal Diseases
    "Inflammatory Bowel Disease": "D015212",
    "Crohn's Disease": "D003424",
    "Ulcerative Colitis": "D003093",
    "Irritable Bowel Syndrome": "D043183",
    "Colorectal Cancer": "D015179",
    "Celiac Disease": "D002446",
    "Gastritis": "D005756",
    
    # Metabolic Diseases
    "Type 2 Diabetes": "D003924",
    "Type 1 Diabetes": "D003922",
    "Obesity": "D009765",
    "Metabolic Syndrome": "D024821",
    "Non-Alcoholic Fatty Liver Disease": "D065626",
    
    # Liver Diseases
    "Liver Cirrhosis": "D008103",
    "Hepatitis": "D006525",
    
    # Neurological/Mental
    "Parkinson's Disease": "D010300",
    "Alzheimer's Disease": "D000544",
    "Depression": "D003866",
    "Autism Spectrum Disorder": "D000067877",
    
    # Autoimmune
    "Rheumatoid Arthritis": "D001172",
    "Multiple Sclerosis": "D009103",
    
    # Infectious
    "Clostridium difficile Infection": "D003015",
    
    # Cardiovascular
    "Atherosclerosis": "D050197",
    "Hypertension": "D006973",
}

# Country to Region Mapping
COUNTRY_TO_REGION = {
    # North America
    "USA": "North America", "United States": "North America",
    "Canada": "North America", "Mexico": "North America",
    
    # Europe
    "Germany": "Europe", "France": "Europe", "UK": "Europe",
    "United Kingdom": "Europe", "Spain": "Europe", "Italy": "Europe",
    "Netherlands": "Europe", "Sweden": "Europe", "Denmark": "Europe",
    "Finland": "Europe", "Norway": "Europe", "Belgium": "Europe",
    "Austria": "Europe", "Switzerland": "Europe", "Poland": "Europe",
    "Ireland": "Europe", "Portugal": "Europe", "Greece": "Europe",
    "Czech Republic": "Europe", "Hungary": "Europe", "Russia": "Europe",
    
    # Asia
    "China": "Asia", "Japan": "Asia", "South Korea": "Asia",
    "Korea": "Asia", "India": "Asia", "Taiwan": "Asia",
    "Singapore": "Asia", "Malaysia": "Asia", "Thailand": "Asia",
    "Vietnam": "Asia", "Indonesia": "Asia", "Philippines": "Asia",
    "Pakistan": "Asia", "Bangladesh": "Asia", "Iran": "Asia",
    "Israel": "Middle East", "Saudi Arabia": "Middle East",
    "United Arab Emirates": "Middle East", "Turkey": "Middle East",
    
    # Oceania
    "Australia": "Oceania", "New Zealand": "Oceania",
    
    # South America
    "Brazil": "South America", "Argentina": "South America",
    "Chile": "South America", "Colombia": "South America",
    "Peru": "South America", "Venezuela": "South America",
    
    # Africa
    "South Africa": "Africa", "Egypt": "Africa", "Nigeria": "Africa",
    "Kenya": "Africa", "Tanzania": "Africa", "Ghana": "Africa",
    "Ethiopia": "Africa", "Morocco": "Africa",
}

# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(BASE_DIR / 'microbiome_download.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


# =============================================================================
# DATA CLASSES
# =============================================================================

@dataclass
class SampleMetadata:
    """Represents metadata for a microbiome sample."""
    run_id: str
    project_id: str
    phenotype: str
    mesh_id: str
    health_status: str  # "Healthy" or "Diseased"
    disease_category: Optional[str] = None
    country: Optional[str] = None
    region: Optional[str] = None
    age: Optional[float] = None
    sex: Optional[str] = None
    bmi: Optional[float] = None
    antibiotics: Optional[str] = None
    nr_species: Optional[int] = None
    nr_genera: Optional[int] = None


@dataclass
class DownloadProgress:
    """Tracks download progress for resumable downloads."""
    database: str
    phenotype: str
    mesh_id: str
    total_runs: int
    downloaded_runs: int
    last_offset: int
    completed: bool
    timestamp: str


# =============================================================================
# API CLIENT
# =============================================================================

class GMrepoClient:
    """Client for interacting with GMrepo REST API."""
    
    def __init__(self, rate_limit: float = 0.5, max_retries: int = 3):
        """
        Initialize GMrepo API client.
        
        Args:
            rate_limit: Seconds to wait between requests
            max_retries: Maximum number of retry attempts
        """
        self.base_url = GMREPO_BASE_URL
        self.rate_limit = rate_limit
        self.max_retries = max_retries
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'User-Agent': 'MicrobiomeDownloader/1.0 (Research)'
        })
        self._last_request_time = 0
    
    def _rate_limit_wait(self):
        """Enforce rate limiting between requests."""
        elapsed = time.time() - self._last_request_time
        if elapsed < self.rate_limit:
            time.sleep(self.rate_limit - elapsed)
        self._last_request_time = time.time()
    
    def _make_request(self, endpoint: str, data: dict = None) -> Optional[dict]:
        """
        Make a POST request to the GMrepo API.
        
        Args:
            endpoint: API endpoint name
            data: Request payload
            
        Returns:
            JSON response or None if failed
        """
        url = f"{self.base_url}{endpoint}"
        data = data or {}
        
        for attempt in range(self.max_retries):
            try:
                self._rate_limit_wait()
                response = self.session.post(url, json=data, timeout=30)
                response.raise_for_status()
                try:
                    return response.json()
                except ValueError as e: # includes JSONDecodeError
                    logger.warning(f"Invalid JSON response from {endpoint}: {e}")
                    return None
            except requests.exceptions.RequestException as e:
                wait_time = (2 ** attempt) * self.rate_limit
                logger.warning(f"Request failed (attempt {attempt + 1}): {e}. Retrying in {wait_time}s...")
                time.sleep(wait_time)
        
        logger.error(f"Failed to fetch {endpoint} after {self.max_retries} attempts")
        return None
    
    def get_all_phenotypes(self) -> pd.DataFrame:
        """Fetch all available phenotypes and their statistics."""
        logger.info("Fetching all phenotypes...")
        response = self._make_request(GMREPO_ENDPOINTS["all_phenotypes"])
        
        if response and 'phenotypes' in response:
            df = pd.DataFrame(response['phenotypes'])
            logger.info(f"Found {len(df)} phenotypes")
            return df
        return pd.DataFrame()
    
    def get_phenotype_stats(self, mesh_id: str) -> dict:
        """Get statistics for a specific phenotype."""
        response = self._make_request(
            GMREPO_ENDPOINTS["stats_by_mesh"],
            {"mesh_id": mesh_id}
        )
        return response or {}
    
    def get_associated_species(self, mesh_id: str) -> pd.DataFrame:
        """Get species associated with a phenotype."""
        response = self._make_request(
            GMREPO_ENDPOINTS["species_by_mesh"],
            {"mesh_id": mesh_id}
        )
        if response:
            return pd.DataFrame(response)
        return pd.DataFrame()
    
    def get_associated_genera(self, mesh_id: str) -> pd.DataFrame:
        """Get genera associated with a phenotype."""
        response = self._make_request(
            GMREPO_ENDPOINTS["genera_by_mesh"],
            {"mesh_id": mesh_id}
        )
        if response:
            return pd.DataFrame(response)
        return pd.DataFrame()
    
    def count_runs(self, mesh_id: str) -> int:
        """Count total runs associated with a phenotype."""
        response = self._make_request(
            GMREPO_ENDPOINTS["count_runs"],
            {"mesh_id": mesh_id}
        )
        if response:
            return response.get('nr_assoc_runs', 0)
        return 0
    
    def get_runs_paginated(self, mesh_id: str, skip: int = 0, limit: int = 100) -> pd.DataFrame:
        """
        Fetch runs associated with a phenotype with pagination.
        
        Args:
            mesh_id: MeSH ID of the phenotype
            skip: Number of records to skip
            limit: Number of records to retrieve (max 100)
            
        Returns:
            DataFrame with run metadata
        """
        response = self._make_request(
            GMREPO_ENDPOINTS["runs_paginated"],
            {"mesh_id": mesh_id, "skip": skip, "limit": limit}
        )
        if response:
            return pd.DataFrame(response)
        return pd.DataFrame()
    
    def get_all_runs_for_phenotype(self, mesh_id: str, phenotype_name: str,
                                    progress_callback=None) -> pd.DataFrame:
        """
        Fetch all runs for a phenotype with progress tracking.
        
        Args:
            mesh_id: MeSH ID of the phenotype
            phenotype_name: Human-readable name
            progress_callback: Optional callback for progress updates
            
        Returns:
            Complete DataFrame with all runs
        """
        total_runs = self.count_runs(mesh_id)
        if total_runs == 0:
            logger.warning(f"No runs found for {phenotype_name} ({mesh_id})")
            return pd.DataFrame()
        
        logger.info(f"Downloading {total_runs} runs for {phenotype_name}...")
        
        all_runs = []
        batch_size = 100
        
        with tqdm(total=total_runs, desc=f"Downloading {phenotype_name}") as pbar:
            for offset in range(0, total_runs, batch_size):
                batch = self.get_runs_paginated(mesh_id, skip=offset, limit=batch_size)
                if not batch.empty:
                    all_runs.append(batch)
                    pbar.update(len(batch))
                    
                    if progress_callback:
                        progress_callback(offset + len(batch), total_runs)
        
        if all_runs:
            return pd.concat(all_runs, ignore_index=True)
        return pd.DataFrame()
    
    def get_curated_projects(self) -> pd.DataFrame:
        """Get list of curated projects."""
        response = self._make_request(GMREPO_ENDPOINTS["curated_projects"])
        if response:
            return pd.DataFrame(response)
        return pd.DataFrame()


# =============================================================================
# DATA PROCESSOR
# =============================================================================

class DataProcessor:
    """Processes and categorizes downloaded microbiome data."""
    
    def __init__(self):
        self.country_mapping = COUNTRY_TO_REGION
        self.disease_mesh_ids = DISEASE_MESH_IDS
        self.mesh_to_disease = {v: k for k, v in DISEASE_MESH_IDS.items()}
    
    def extract_country(self, metadata: dict) -> Tuple[Optional[str], Optional[str]]:
        """
        Extract country and region from sample metadata.
        
        Returns:
            Tuple of (country, region)
        """
        country = None
        
        # Try different metadata fields
        for field in ['country', 'geo_loc_name', 'host_body_habitat', 'sample_name']:
            if field in metadata and metadata[field]:
                value = str(metadata[field])
                # Check against known countries
                for known_country in self.country_mapping.keys():
                    if known_country.lower() in value.lower():
                        country = known_country
                        break
                if country:
                    break
        
        region = self.country_mapping.get(country) if country else None
        return country, region
    
    def classify_health_status(self, mesh_id: str) -> str:
        """Determine if a sample is healthy or diseased based on MeSH ID."""
        if mesh_id == DISEASE_MESH_IDS["Health"]:
            return "Healthy"
        return "Diseased"
    
    def get_disease_category(self, mesh_id: str) -> Optional[str]:
        """Get disease category name from MeSH ID."""
        return self.mesh_to_disease.get(mesh_id)
    
    def process_run_metadata(self, run_data: dict, mesh_id: str, 
                             phenotype_name: str) -> SampleMetadata:
        """Convert raw run data to structured SampleMetadata."""
        country, region = self.extract_country(run_data)
        health_status = self.classify_health_status(mesh_id)
        disease_category = self.get_disease_category(mesh_id) if health_status == "Diseased" else None
        
        return SampleMetadata(
            run_id=run_data.get('run_id', ''),
            project_id=run_data.get('project_id', ''),
            phenotype=phenotype_name,
            mesh_id=mesh_id,
            health_status=health_status,
            disease_category=disease_category,
            country=country,
            region=region,
            age=run_data.get('host_age'),
            sex=run_data.get('host_sex'),
            bmi=run_data.get('BMI'),
            antibiotics=run_data.get('antibiotics'),
            nr_species=run_data.get('nr_species'),
            nr_genera=run_data.get('nr_genera'),
        )
    
    def categorize_samples(self, samples: List[SampleMetadata]) -> Dict[str, Dict]:
        """
        Categorize samples by health status, geography, and disease.
        
        Returns:
            Nested dictionary with categorized samples
        """
        categories = {
            "by_health_status": {"Healthy": [], "Diseased": []},
            "by_region": {},
            "by_disease": {},
            "by_country": {},
        }
        
        for sample in samples:
            # By health status
            categories["by_health_status"][sample.health_status].append(sample)
            
            # By region
            if sample.region:
                if sample.region not in categories["by_region"]:
                    categories["by_region"][sample.region] = []
                categories["by_region"][sample.region].append(sample)
            
            # By disease
            if sample.disease_category:
                if sample.disease_category not in categories["by_disease"]:
                    categories["by_disease"][sample.disease_category] = []
                categories["by_disease"][sample.disease_category].append(sample)
            
            # By country
            if sample.country:
                if sample.country not in categories["by_country"]:
                    categories["by_country"][sample.country] = []
                categories["by_country"][sample.country].append(sample)
        
        return categories


# =============================================================================
# FILE MANAGER
# =============================================================================

class FileManager:
    """Manages file organization and output."""
    
    def __init__(self, base_dir: Path):
        self.base_dir = base_dir
        self._create_directories()
    
    def _create_directories(self):
        """Create the directory structure."""
        directories = [
            self.base_dir / "gmrepo" / "healthy",
            self.base_dir / "gmrepo" / "diseased",
            self.base_dir / "gmrepo" / "metadata",
            self.base_dir / "gmrepo" / "species",
            self.base_dir / "gmrepo" / "genera",
            self.base_dir / "gutmetanet",
            self.base_dir / "hgma",
            self.base_dir / "curatedmetagenomic",
            self.base_dir / "summary" / "by_geography",
            self.base_dir / "summary" / "by_disease",
            self.base_dir / "checkpoints",
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"Created directory structure at {self.base_dir}")
    
    def save_dataframe(self, df: pd.DataFrame, path: Path, format: str = "csv"):
        """Save DataFrame to file."""
        path.parent.mkdir(parents=True, exist_ok=True)
        
        if format == "csv":
            df.to_csv(path, index=False)
        elif format == "json":
            df.to_json(path, orient="records", indent=2)
        elif format == "parquet":
            df.to_parquet(path, index=False)
        
        logger.debug(f"Saved {len(df)} records to {path}")
    
    def save_samples(self, samples: List[SampleMetadata], filename: str, 
                     subdir: str = "metadata"):
        """Save sample metadata to file."""
        df = pd.DataFrame([asdict(s) for s in samples])
        path = self.base_dir / "gmrepo" / subdir / f"{filename}.csv"
        self.save_dataframe(df, path)
        return path
    
    def save_checkpoint(self, progress: DownloadProgress):
        """Save download checkpoint for resumable downloads."""
        checkpoint_file = self.base_dir / "checkpoints" / f"{progress.database}_{progress.mesh_id}.json"
        with open(checkpoint_file, 'w') as f:
            json.dump(asdict(progress), f, indent=2)
    
    def load_checkpoint(self, database: str, mesh_id: str) -> Optional[DownloadProgress]:
        """Load existing checkpoint if available."""
        checkpoint_file = self.base_dir / "checkpoints" / f"{database}_{mesh_id}.json"
        if checkpoint_file.exists():
            with open(checkpoint_file, 'r') as f:
                data = json.load(f)
                return DownloadProgress(**data)
        return None
    
    def generate_summary_report(self, categories: Dict[str, Dict]) -> Path:
        """Generate summary statistics report."""
        summary = {
            "generated_at": datetime.now().isoformat(),
            "totals": {
                "healthy_samples": len(categories["by_health_status"]["Healthy"]),
                "diseased_samples": len(categories["by_health_status"]["Diseased"]),
            },
            "by_region": {k: len(v) for k, v in categories["by_region"].items()},
            "by_disease": {k: len(v) for k, v in categories["by_disease"].items()},
            "by_country": {k: len(v) for k, v in categories["by_country"].items()},
        }
        
        summary_path = self.base_dir / "summary" / "download_summary.json"
        with open(summary_path, 'w') as f:
            json.dump(summary, f, indent=2)
        
        logger.info(f"Summary report saved to {summary_path}")
        return summary_path


# =============================================================================
# MAIN DOWNLOADER
# =============================================================================

class MicrobiomeDownloader:
    """Main orchestrator for microbiome database downloads."""
    
    def __init__(self, output_dir: Path = None, rate_limit: float = 0.5):
        self.output_dir = output_dir or DATA_DIR
        self.client = GMrepoClient(rate_limit=rate_limit)
        self.processor = DataProcessor()
        self.file_manager = FileManager(self.output_dir)
        self.all_samples: List[SampleMetadata] = []
    
    def download_phenotype_data(self, mesh_id: str, phenotype_name: str,
                                 include_species: bool = True,
                                 include_genera: bool = True) -> List[SampleMetadata]:
        """
        Download all data for a specific phenotype.
        
        Args:
            mesh_id: MeSH ID of the phenotype
            phenotype_name: Human-readable name
            include_species: Whether to download species data
            include_genera: Whether to download genera data
            
        Returns:
            List of processed sample metadata
        """
        # Get statistics first
        stats_data = self.client.get_phenotype_stats(mesh_id)
        nr_runs = 0
        nr_species = 0
        nr_genera = 0
        
        if stats_data and 'stats' in stats_data:
            s = stats_data['stats']
            nr_runs = s.get('nr_total_samples', 0)
            nr_species = s.get('nr_species', 0)
            nr_genera = s.get('nr_genus', 0)
            logger.info(f"Stats for {phenotype_name}: {nr_runs} runs, {nr_species} species, {nr_genera} genera")

        # Check for existing checkpoint
        checkpoint = self.file_manager.load_checkpoint("gmrepo", mesh_id)
        if checkpoint and checkpoint.completed:
            # Check if species data is missing but available and requested
            safe_name = phenotype_name.replace("'", "").replace(" ", "_").lower()
            species_path = self.output_dir / "gmrepo" / "species" / f"{safe_name}_species.csv"
            
            if include_species and nr_species > 0 and not species_path.exists():
                logger.info(f"Metadata exists for {phenotype_name}, fetching missing species data...")
            else:
                logger.info(f"Skipping {phenotype_name} - already completed")
                # Try to load existing samples from file to return them
                try:
                    health_status = "healthy" if mesh_id == DISEASE_MESH_IDS["Health"] else "diseased"
                    existing_file = self.output_dir / "gmrepo" / health_status / f"{safe_name}.csv"
                    if existing_file.exists():
                        df = pd.read_csv(existing_file)
                        # Reconstruct samples objects (simplified)
                        # use to_dict('records')
                        return [SampleMetadata(**row) for row in df.to_dict('records') if 'run_id' in row] # simplified
                except Exception:
                    pass
                return []
        
        # Download runs/samples if not skipping
        # ... (rest of logic)
        
        safe_name = phenotype_name.replace("'", "").replace(" ", "_").lower()
        
        # If we are here, we might need to download runs OR just species
        # But to keep it simple, let's re-download runs if we are running.
        runs_df = self.client.get_all_runs_for_phenotype(mesh_id, phenotype_name)
        
        if runs_df.empty and nr_runs > 0:
             logger.warning(f"Failed to download runs for {phenotype_name}")
        elif runs_df.empty:
             logger.warning(f"No runs data found for {phenotype_name}")
             return []
        
        # Process each run
        samples = []
        if not runs_df.empty:
            for _, row in runs_df.iterrows():
                sample = self.processor.process_run_metadata(
                    row.to_dict(), mesh_id, phenotype_name
                )
                samples.append(sample)
            
            # Save runs metadata
            health_status = "healthy" if mesh_id == DISEASE_MESH_IDS["Health"] else "diseased"
            self.file_manager.save_samples(samples, safe_name, subdir=health_status)
        
        # Download species data
        if include_species and nr_species > 0:
            species_df = self.client.get_associated_species(mesh_id)
            if species_df is not None and not species_df.empty:
                species_path = self.output_dir / "gmrepo" / "species" / f"{safe_name}_species.csv"
                self.file_manager.save_dataframe(species_df, species_path)
                logger.info(f"Saved species abundance to {species_path}")
            else:
                logger.warning(f"Failed to download species for {phenotype_name}")
        elif include_species:
             logger.info(f"No species data available for {phenotype_name}")
        
        # Download genera data
        if include_genera and nr_genera > 0:
            genera_df = self.client.get_associated_genera(mesh_id)
            if genera_df is not None and not genera_df.empty:
                genera_path = self.output_dir / "gmrepo" / "genera" / f"{safe_name}_genera.csv"
                self.file_manager.save_dataframe(genera_df, genera_path)
                logger.info(f"Saved genera abundance to {genera_path}")
        
        # Save checkpoint
        progress = DownloadProgress(
            database="gmrepo",
            phenotype=phenotype_name,
            mesh_id=mesh_id,
            total_runs=len(runs_df),
            downloaded_runs=len(runs_df),
            last_offset=len(runs_df),
            completed=True,
            timestamp=datetime.now().isoformat()
        )
        self.file_manager.save_checkpoint(progress)
        
        return samples
    
    def download_all_diseases(self, diseases: List[str] = None,
                              include_healthy: bool = True) -> Dict[str, List[SampleMetadata]]:
        """
        Download data for multiple diseases.
        
        Args:
            diseases: List of disease names (from DISEASE_MESH_IDS keys)
                     If None, downloads all known diseases
            include_healthy: Whether to include healthy control samples
            
        Returns:
            Dictionary mapping disease names to sample lists
        """
        if diseases is None:
            diseases = list(DISEASE_MESH_IDS.keys())
        
        if not include_healthy and "Health" in diseases:
            diseases.remove("Health")
        
        results = {}
        
        for disease_name in diseases:
            mesh_id = DISEASE_MESH_IDS.get(disease_name)
            if not mesh_id:
                logger.warning(f"Unknown disease: {disease_name}")
                continue
            
            samples = self.download_phenotype_data(mesh_id, disease_name)
            results[disease_name] = samples
            self.all_samples.extend(samples)
        
        return results
    
    def download_by_geography(self, regions: List[str] = None,
                              countries: List[str] = None) -> Dict[str, List[SampleMetadata]]:
        """
        Filter and organize downloads by geography.
        
        Note: GMrepo doesn't support filtering by geography at the API level,
        so this downloads all data and then filters.
        
        Args:
            regions: List of regions to include
            countries: List of countries to include
            
        Returns:
            Filtered samples by geography
        """
        # First, ensure we have all samples
        if not self.all_samples:
            logger.info("No samples loaded. Downloading healthy and common diseases first...")
            self.download_all_diseases(
                diseases=["Health", "Type 2 Diabetes", "Obesity", "Inflammatory Bowel Disease"],
                include_healthy=True
            )
        
        # Filter by geography
        filtered = {}
        
        for sample in self.all_samples:
            if regions and sample.region in regions:
                if sample.region not in filtered:
                    filtered[sample.region] = []
                filtered[sample.region].append(sample)
            
            if countries and sample.country in countries:
                if sample.country not in filtered:
                    filtered[sample.country] = []
                filtered[sample.country].append(sample)
        
        return filtered
    
    def generate_reports(self):
        """Generate summary reports and statistics."""
        if not self.all_samples:
            logger.warning("No samples to generate reports from")
            return
        
        # Categorize all samples
        categories = self.processor.categorize_samples(self.all_samples)
        
        # Generate summary report
        self.file_manager.generate_summary_report(categories)
        
        # Save by-geography CSV
        geography_stats = []
        for region, samples in categories["by_region"].items():
            for sample in samples:
                geography_stats.append({
                    "region": region,
                    "country": sample.country,
                    "run_id": sample.run_id,
                    "phenotype": sample.phenotype,
                    "health_status": sample.health_status,
                })
        
        if geography_stats:
            geo_df = pd.DataFrame(geography_stats)
            geo_path = self.output_dir / "summary" / "by_geography" / "all_samples_by_geography.csv"
            self.file_manager.save_dataframe(geo_df, geo_path)
        
        # Save by-disease CSV
        disease_stats = []
        for disease, samples in categories["by_disease"].items():
            for sample in samples:
                disease_stats.append({
                    "disease": disease,
                    "mesh_id": sample.mesh_id,
                    "run_id": sample.run_id,
                    "country": sample.country,
                    "region": sample.region,
                })
        
        if disease_stats:
            disease_df = pd.DataFrame(disease_stats)
            disease_path = self.output_dir / "summary" / "by_disease" / "all_samples_by_disease.csv"
            self.file_manager.save_dataframe(disease_df, disease_path)
        
        logger.info("Reports generated successfully")
    
    def print_statistics(self):
        """Print download statistics to console."""
        if not self.all_samples:
            print("No samples downloaded yet.")
            return
        
        categories = self.processor.categorize_samples(self.all_samples)
        
        print("\n" + "="*60)
        print("DOWNLOAD STATISTICS")
        print("="*60)
        print(f"\nTotal Samples: {len(self.all_samples)}")
        print(f"  Healthy: {len(categories['by_health_status']['Healthy'])}")
        print(f"  Diseased: {len(categories['by_health_status']['Diseased'])}")
        
        print("\nBy Region:")
        for region, samples in sorted(categories["by_region"].items(), 
                                       key=lambda x: len(x[1]), reverse=True):
            print(f"  {region}: {len(samples)}")
        
        print("\nBy Disease:")
        for disease, samples in sorted(categories["by_disease"].items(),
                                        key=lambda x: len(x[1]), reverse=True):
            print(f"  {disease}: {len(samples)}")
        
        print("\n" + "="*60)


# =============================================================================
# CLI INTERFACE
# =============================================================================

def main():
    """Main entry point for CLI."""
    parser = argparse.ArgumentParser(
        description="Download and categorize gut microbiome data from public databases",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Download all available diseases
  python microbiome_database_downloader.py --all

  # Download specific diseases
  python microbiome_database_downloader.py --diseases "Health" "Type 2 Diabetes" "Obesity"

  # Download healthy samples only
  python microbiome_database_downloader.py --healthy-only

  # List available diseases
  python microbiome_database_downloader.py --list-diseases

  # Custom output directory
  python microbiome_database_downloader.py --output /path/to/data --diseases "Health"
        """
    )
    
    parser.add_argument('--all', action='store_true',
                        help='Download all available phenotypes')
    parser.add_argument('--diseases', nargs='+', default=[],
                        help='Specific diseases to download')
    parser.add_argument('--healthy-only', action='store_true',
                        help='Download only healthy control samples')
    parser.add_argument('--list-diseases', action='store_true',
                        help='List all available disease categories')
    parser.add_argument('--list-phenotypes', action='store_true',
                        help='Fetch and list all phenotypes from GMrepo')
    parser.add_argument('--output', type=Path, default=DATA_DIR,
                        help='Output directory for downloaded data')
    parser.add_argument('--rate-limit', type=float, default=0.5,
                        help='Seconds between API requests (default: 0.5)')
    parser.add_argument('--no-species', action='store_true',
                        help='Skip downloading species abundance data')
    parser.add_argument('--no-genera', action='store_true',
                        help='Skip downloading genera abundance data')
    
    args = parser.parse_args()
    
    # List diseases
    if args.list_diseases:
        print("\nAvailable Disease Categories:")
        print("="*50)
        for name, mesh_id in DISEASE_MESH_IDS.items():
            print(f"  {name}: {mesh_id}")
        return
    
    # Initialize downloader
    downloader = MicrobiomeDownloader(
        output_dir=args.output,
        rate_limit=args.rate_limit
    )
    
    # List all phenotypes from API
    if args.list_phenotypes:
        phenotypes = downloader.client.get_all_phenotypes()
        if not phenotypes.empty:
            print("\nAll phenotypes from GMrepo:")
            print("="*60)
            print(phenotypes.to_string())
        return
    
    # Determine what to download
    valid_diseases = []
    
    if args.all:
        logger.info("Fetching all available phenotypes from API for bulk download...")
        all_phenotypes = downloader.client.get_all_phenotypes()
        if not all_phenotypes.empty:
            for _, row in all_phenotypes.iterrows():
                term = row.get('term')
                mesh_id = row.get('disease')
                if term and mesh_id:
                    # Update mapping dynamically
                    DISEASE_MESH_IDS[term] = mesh_id
                    valid_diseases.append(term)
            logger.info(f"Found {len(valid_diseases)} phenotypes to download.")
        else:
            logger.error("Failed to fetch phenotypes from API.")
            return
    elif args.healthy_only:
        valid_diseases = ["Health"]
    elif args.diseases:
        for disease in args.diseases:
            if disease in DISEASE_MESH_IDS:
                valid_diseases.append(disease)
            else:
                logger.warning(f"Unknown disease: {disease}. Skipping.")
    else:
        # Default: download common diseases
        default_diseases = [
            "Health",
            "Type 2 Diabetes",
            "Obesity",
            "Inflammatory Bowel Disease",
            "Colorectal Cancer",
        ]
        for d in default_diseases:
            if d in DISEASE_MESH_IDS:
                valid_diseases.append(d)
    
    if not valid_diseases:
        logger.error("No valid diseases to download. Use --list-diseases to see options.")
        return
    
    # Run downloads
    logger.info(f"Starting execution for {len(valid_diseases)} phenotypes...")
    logger.info(f"Output directory: {args.output}")
    
    try:
        downloader.download_all_diseases(
            diseases=valid_diseases,
            include_healthy="Health" in valid_diseases
        )
        
        # Generate reports
        downloader.generate_reports()
        downloader.print_statistics()
        
        logger.info("Download completed successfully!")
        
    except KeyboardInterrupt:
        logger.info("Download interrupted by user. Progress has been saved.")
    except Exception as e:
        logger.error(f"Download failed: {e}")
        raise


if __name__ == "__main__":
    main()
