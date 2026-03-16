#### calculate the alpha diversity in R #####

# Install and load required packages
if (!requireNamespace("phyloseq")) install.packages("phyloseq")
if (!requireNamespace("microbiome")) install.packages("microbiome")
if (!requireNamespace("vegan")) install.packages("vegan")

library(phyloseq)
library(microbiome)
library(vegan)

# Read your abundance table
# Replace 'abundance_table.csv' with your file path
# Assume first column is taxonomy, rest are samples
abund <- read.csv("abundance_table.csv", row.names = 1, check.names = FALSE)

# If needed, transpose so samples are rows and taxa are columns
abund_t <- t(abund)

# Create an OTU table (phyloseq object)
otu <- otu_table(as.matrix(abund_t), taxa_are_rows = FALSE)

# Calculate alpha diversity indices
shannon <- diversity(otu, index = "shannon")
simpson <- diversity(otu, index = "simpson")
invsimpson <- diversity(otu, index = "invsimpson")
observed <- specnumber(otu) # Observed OTUs (richness)

# Combine results into a data frame
alpha_df <- data.frame(
  Sample = rownames(otu),
  Shannon = shannon,
  Simpson = simpson,
  InvSimpson = invsimpson,
  Observed_OTUs = observed,)
  
# Save results
write.csv(alpha_df, "alpha_diversity_results.csv", row.names = FALSE)
 
# View first few rows
head(alpha_df)



#### calculate the alpha diversity in python script ####

import pandas as pd
from skbio.diversity import alpha_diversity
from skbio.diversity.alpha import chao1
 
# Load your data (taxa as rows, samples as columns)
data = pd.read_csv('abundance_table.csv', index_col=0)
 
# Transpose so samples are rows, taxa are columns
data_t = data.transpose()
 
# Presence/absence for observed OTUs
presence_absence = (data_t > 0).astype(int)
 
# Shannon Index
shannon = alpha_diversity('shannon', data_t.values, ids=data_t.index)
 
# Simpson Index
simpson = alpha_diversity('simpson', data_t.values, ids=data_t.index)
 
# Observed OTUs (Richness)
observed_otus = alpha_diversity('observed_otus', presence_absence.values, ids=data_t.index)
 
# Chao1 Index (must use integer counts, so multiply by a large number or use original counts if available)
# If you only have relative abundances, Chao1 may not be meaningful, but here's how to compute:
chao1_vals = [chao1(row) for row in data_t.values]
 
# Combine results
alpha_df = pd.DataFrame({
    'Shannon': shannon,
    'Simpson': simpson,
    'Observed_OTUs': observed_otus,
    'Chao1': chao1_vals
}, index=data_t.index)
 
alpha_df.to_csv('alpha_diversity_results.csv')
print(alpha_df.head())