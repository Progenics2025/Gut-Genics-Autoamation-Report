#!/usr/bin/env python3
"""
MGnify Gut Microbiome Data Downloader
======================================
Downloads human gut microbiome data from the MGnify/EBI database.
This provides a reliable alternative when other database APIs are unavailable.

MGnify API Base: https://www.ebi.ac.uk/metagenomics/api/latest/

Features:
- Download gut microbiome studies
- Filter by biome (human gut)
- Get sample metadata with geography
- Categorize by health status and disease

Author: Progenics Bioinfo
Date: 2026-02-08
"""

import os
import sys
import json
import time
import logging
from pathlib import Path
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict

try:
    import requests
    import pandas as pd
    from tqdm import tqdm
except ImportError as e:
    print(f"Missing required module: {e}")
    print("Please install: pip install requests pandas tqdm")
    sys.exit(1)

# =============================================================================
# CONFIGURATION
# =============================================================================

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "microbiome_databases" / "mgnify"

# MGnify API Configuration
MGNIFY_BASE_URL = "https://www.ebi.ac.uk/metagenomics/api/v1"

# Human gut biome identifiers
HUMAN_GUT_BIOMES = [
    "root:Host-associated:Human:Digestive system:Large intestine",
    "root:Host-associated:Human:Digestive system:Large intestine:Caecum",
    "root:Host-associated:Human:Digestive system:Large intestine:Colon",
    "root:Host-associated:Human:Digestive system:Large intestine:Rectum",
    "root:Host-associated:Human:Digestive system:Small intestine",
]

# Disease-related keywords to look for in study descriptions
DISEASE_KEYWORDS = {
    "IBD": ["ibd", "inflammatory bowel disease", "crohn", "ulcerative colitis"],
    "Diabetes": ["diabetes", "diabetic", "t2d", "type 2 diabetes", "type 1 diabetes"],
    "Obesity": ["obesity", "obese", "overweight", "bmi"],
    "Colorectal Cancer": ["colorectal cancer", "crc", "colon cancer", "rectal cancer"],
    "IBS": ["ibs", "irritable bowel syndrome"],
    "Liver Disease": ["liver", "cirrhosis", "nafld", "hepatic"],
    "Parkinson": ["parkinson"],
    "Autism": ["autism", "asd", "autistic"],
    "Depression": ["depression", "depressive", "mental health"],
    "Healthy": ["healthy", "control", "normal", "baseline"],
}

# Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# =============================================================================
# DATA CLASSES
# =============================================================================

@dataclass
class MGnifyStudy:
    """Represents a study from MGnify."""
    study_id: str
    accession: str
    study_name: str
    description: str
    samples_count: int
    biome: str
    centre_name: str
    disease_category: Optional[str] = None
    health_status: Optional[str] = None


@dataclass 
class MGnifySample:
    """Represents a sample from MGnify."""
    sample_id: str
    sample_accession: str
    study_id: str
    study_accession: str
    biome: str
    geo_loc_name: Optional[str] = None
    country: Optional[str] = None
    region: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    environment_material: Optional[str] = None
    host_tax_id: Optional[str] = None
    collection_date: Optional[str] = None
    disease_category: Optional[str] = None
    health_status: Optional[str] = None


# =============================================================================
# API CLIENT
# =============================================================================

class MGnifyClient:
    """Client for interacting with MGnify REST API."""
    
    def __init__(self, rate_limit: float = 0.3):
        self.base_url = MGNIFY_BASE_URL
        self.rate_limit = rate_limit
        self.session = requests.Session()
        self.session.headers.update({
            'Accept': 'application/json'
        })
        self._last_request_time = 0
    
    def _rate_limit_wait(self):
        elapsed = time.time() - self._last_request_time
        if elapsed < self.rate_limit:
            time.sleep(self.rate_limit - elapsed)
        self._last_request_time = time.time()
    
    def _get(self, endpoint: str, params: dict = None) -> Optional[dict]:
        """Make GET request to MGnify API."""
        url = f"{self.base_url}/{endpoint}"
        
        for attempt in range(3):
            try:
                self._rate_limit_wait()
                response = self.session.get(url, params=params, timeout=30)
                response.raise_for_status()
                return response.json()
            except requests.exceptions.RequestException as e:
                logger.warning(f"Request failed (attempt {attempt + 1}): {e}")
                time.sleep(2 ** attempt)
        
        return None
    
    def _paginate(self, endpoint: str, params: dict = None, 
                  max_pages: int = None) -> List[dict]:
        """Paginate through all results."""
        all_data = []
        page = 1
        params = params or {}
        
        while True:
            params['page'] = page
            response = self._get(endpoint, params)
            
            if not response or 'data' not in response:
                break
            
            all_data.extend(response['data'])
            
            # Check for next page
            links = response.get('links', {})
            if not links.get('next'):
                break
            
            page += 1
            if max_pages and page > max_pages:
                break
        
        return all_data
    
    def get_human_gut_studies(self, max_pages: int = 20) -> List[dict]:
        """Get studies related to human gut microbiome."""
        logger.info("Fetching human gut microbiome studies from MGnify...")
        
        params = {
            'lineage': 'root:Host-associated:Human:Digestive system',
            'page_size': 25,
            'ordering': '-samples_count'
        }
        
        studies = self._paginate('studies', params=params, max_pages=max_pages)
        logger.info(f"Found {len(studies)} human gut studies")
        return studies
    
    def get_study_samples(self, study_accession: str) -> List[dict]:
        """Get all samples for a specific study."""
        endpoint = f"studies/{study_accession}/samples"
        params = {'page_size': 100}
        return self._paginate(endpoint, params=params)
    
    def get_sample_metadata(self, sample_accession: str) -> Optional[dict]:
        """Get detailed metadata for a sample."""
        response = self._get(f"samples/{sample_accession}")
        return response.get('data') if response else None


# =============================================================================
# DATA PROCESSOR
# =============================================================================

class MGnifyDataProcessor:
    """Process and categorize MGnify data."""
    
    def __init__(self):
        self.disease_keywords = DISEASE_KEYWORDS
    
    def classify_study(self, study_data: dict) -> MGnifyStudy:
        """Extract and classify study information."""
        attributes = study_data.get('attributes', {})
        
        study_name = attributes.get('study-name', '')
        description = attributes.get('study-abstract', '')
        
        # Classify by disease
        combined_text = f"{study_name} {description}".lower()
        disease_category = None
        health_status = "Unknown"
        
        for disease, keywords in self.disease_keywords.items():
            if any(kw in combined_text for kw in keywords):
                if disease == "Healthy":
                    health_status = "Healthy"
                else:
                    disease_category = disease
                    health_status = "Diseased"
                break
        
        return MGnifyStudy(
            study_id=study_data.get('id', ''),
            accession=attributes.get('accession', study_data.get('id', '')),
            study_name=study_name,
            description=description[:500] if description else '',
            samples_count=attributes.get('samples-count', 0),
            biome=attributes.get('biomes', [''])[0] if attributes.get('biomes') else '',
            centre_name=attributes.get('centre-name', ''),
            disease_category=disease_category,
            health_status=health_status
        )
    
    def extract_sample_metadata(self, sample_data: dict, study: MGnifyStudy) -> MGnifySample:
        """Extract metadata from sample."""
        attributes = sample_data.get('attributes', {})
        
        geo_loc = attributes.get('geo-loc-name', '') or ''
        country = self._extract_country(geo_loc)
        region = self._get_region(country) if country else None
        
        return MGnifySample(
            sample_id=sample_data.get('id', ''),
            sample_accession=attributes.get('accession', sample_data.get('id', '')),
            study_id=study.study_id,
            study_accession=study.accession,
            biome=attributes.get('biome', ''),
            geo_loc_name=geo_loc,
            country=country,
            region=region,
            latitude=attributes.get('latitude'),
            longitude=attributes.get('longitude'),
            environment_material=attributes.get('environment-material'),
            host_tax_id=attributes.get('host-tax-id'),
            collection_date=attributes.get('collection-date'),
            disease_category=study.disease_category,
            health_status=study.health_status
        )
    
    def _extract_country(self, geo_loc: str) -> Optional[str]:
        """Extract country from geo_loc_name."""
        if not geo_loc:
            return None
        
        # Common patterns: "Country: State" or "Country"
        parts = geo_loc.split(':')
        return parts[0].strip() if parts else None
    
    def _get_region(self, country: str) -> Optional[str]:
        """Map country to region."""
        country_region = {
            'USA': 'North America', 'United States': 'North America',
            'Canada': 'North America', 'Mexico': 'North America',
            'UK': 'Europe', 'United Kingdom': 'Europe',
            'Germany': 'Europe', 'France': 'Europe',
            'Spain': 'Europe', 'Italy': 'Europe',
            'Netherlands': 'Europe', 'Sweden': 'Europe',
            'Denmark': 'Europe', 'Finland': 'Europe',
            'China': 'Asia', 'Japan': 'Asia',
            'South Korea': 'Asia', 'India': 'Asia',
            'Australia': 'Oceania', 'New Zealand': 'Oceania',
            'Brazil': 'South America', 'Argentina': 'South America',
        }
        return country_region.get(country)


# =============================================================================
# MAIN DOWNLOADER
# =============================================================================

class MGnifyDownloader:
    """Main MGnify data downloader."""
    
    def __init__(self, output_dir: Path = None):
        self.output_dir = output_dir or DATA_DIR
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.client = MGnifyClient()
        self.processor = MGnifyDataProcessor()
        self.studies: List[MGnifyStudy] = []
        self.samples: List[MGnifySample] = []
    
    def download_gut_studies(self, max_pages: int = 20, 
                             include_samples: bool = True) -> pd.DataFrame:
        """
        Download human gut microbiome studies.
        
        Args:
            max_pages: Maximum number of pages to fetch
            include_samples: Whether to also download sample metadata
            
        Returns:
            DataFrame with study information
        """
        # Get studies
        raw_studies = self.client.get_human_gut_studies(max_pages=max_pages)
        
        for study_data in tqdm(raw_studies, desc="Processing studies"):
            study = self.processor.classify_study(study_data)
            self.studies.append(study)
            
            if include_samples and study.samples_count > 0:
                # Get samples for this study
                raw_samples = self.client.get_study_samples(study.accession)
                for sample_data in raw_samples:
                    sample = self.processor.extract_sample_metadata(sample_data, study)
                    self.samples.append(sample)
        
        # Convert to DataFrames
        studies_df = pd.DataFrame([asdict(s) for s in self.studies])
        samples_df = pd.DataFrame([asdict(s) for s in self.samples])
        
        # Save to files
        studies_path = self.output_dir / "mgnify_gut_studies.csv"
        samples_path = self.output_dir / "mgnify_gut_samples.csv"
        
        studies_df.to_csv(studies_path, index=False)
        if not samples_df.empty:
            samples_df.to_csv(samples_path, index=False)
        
        logger.info(f"Saved {len(studies_df)} studies to {studies_path}")
        logger.info(f"Saved {len(samples_df)} samples to {samples_path}")
        
        return studies_df
    
    def generate_summary(self) -> dict:
        """Generate summary statistics."""
        if not self.samples:
            return {}
        
        samples_df = pd.DataFrame([asdict(s) for s in self.samples])
        
        summary = {
            "total_studies": len(self.studies),
            "total_samples": len(self.samples),
            "by_health_status": samples_df['health_status'].value_counts().to_dict(),
            "by_disease": samples_df['disease_category'].dropna().value_counts().to_dict(),
            "by_country": samples_df['country'].dropna().value_counts().to_dict(),
            "by_region": samples_df['region'].dropna().value_counts().to_dict(),
        }
        
        # Save summary
        summary_path = self.output_dir / "download_summary.json"
        with open(summary_path, 'w') as f:
            json.dump(summary, f, indent=2)
        
        return summary
    
    def print_summary(self):
        """Print download summary to console."""
        summary = self.generate_summary()
        
        print("\n" + "="*60)
        print("MGNIFY GUT MICROBIOME DOWNLOAD SUMMARY")
        print("="*60)
        print(f"\nTotal Studies: {summary.get('total_studies', 0)}")
        print(f"Total Samples: {summary.get('total_samples', 0)}")
        
        print("\nBy Health Status:")
        for status, count in summary.get('by_health_status', {}).items():
            print(f"  {status}: {count}")
        
        print("\nBy Disease Category:")
        for disease, count in list(summary.get('by_disease', {}).items())[:10]:
            print(f"  {disease}: {count}")
        
        print("\nBy Country (Top 10):")
        for country, count in list(summary.get('by_country', {}).items())[:10]:
            print(f"  {country}: {count}")
        
        print("\n" + "="*60)


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Download human gut microbiome data from MGnify/EBI"
    )
    parser.add_argument('--output', type=Path, default=DATA_DIR,
                        help='Output directory')
    parser.add_argument('--max-pages', type=int, default=10,
                        help='Maximum pages to fetch (each page = 25 studies)')
    parser.add_argument('--no-samples', action='store_true',
                        help='Skip downloading sample metadata')
    
    args = parser.parse_args()
    
    downloader = MGnifyDownloader(output_dir=args.output)
    
    try:
        downloader.download_gut_studies(
            max_pages=args.max_pages,
            include_samples=not args.no_samples
        )
        downloader.print_summary()
        print(f"\nData saved to: {args.output}")
    except KeyboardInterrupt:
        print("\nDownload interrupted.")
    except Exception as e:
        logger.error(f"Download failed: {e}")
        raise


if __name__ == "__main__":
    main()
