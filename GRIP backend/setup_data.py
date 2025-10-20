#!/usr/bin/env python3
"""
Data Setup Script - Downloads resistance databases
"""
import urllib.request
import json
from pathlib import Path

print("="*70)
print("DOWNLOADING RESISTANCE GENE DATABASE")
print("="*70)

# Download BacMet2
print("\nDownloading BacMet2 database...")
try:
    url = "http://bacmet.biomedicine.gu.se/download/BacMet2_EXP_database.fasta"
    output = "data/resistance_databases/bacmet_resistance_genes.fasta"
    
    urllib.request.urlretrieve(url, output)
    size = Path(output).stat().st_size / (1024 * 1024)
    print(f"✓ Downloaded BacMet2 ({size:.1f} MB)")
except Exception as e:
    print(f"✗ Failed: {e}")

# Create gene mapping
print("\nCreating gene mapping file...")
gene_map = {
    "metadata": {
        "version": "1.0",
        "last_updated": "2024-10-11"
    },
    "genes": [
        {
            "name": "blaTEM",
            "antibiotics": ["Ampicillin", "Amoxicillin"],
            "mechanism": "Beta-lactamase"
        },
        {
            "name": "mecA",
            "antibiotics": ["Methicillin", "Oxacillin"],
            "mechanism": "PBP2a"
        },
        {
            "name": "vanA",
            "antibiotics": ["Vancomycin", "Teicoplanin"],
            "mechanism": "Target alteration"
        }
    ]
}

with open("data/gene_mappings/genes.json", "w") as f:
    json.dump(gene_map, f, indent=2)
print("✓ Created genes.json")

# Create sample FASTA
print("\nCreating sample FASTA...")
sample = """>sample_sequence_with_resistance_gene
ATGAGTATTCAACATTTCCGTGTCGCCCTTATTCCCTTTTTTGCGGCATTTTGCCTTCCT
GTTTTTGCTCACCCAGAAACGCTGGTGAAAGTAAAAGATGCTGAAGATCAGTTGGGTGCA
"""

with open("data/samples/sample.fasta", "w") as f:
    f.write(sample)
print("✓ Created sample.fasta")

print("\n✅ Setup complete!")
print("\nNext steps:")
print("1. Install BLAST+: https://blast.ncbi.nlm.nih.gov/doc/blast-help/downloadblastdata.html")
print("2. Run: python src/core/engine.py")