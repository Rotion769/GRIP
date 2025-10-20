"""
Configuration file for Resistance Detection Engine
"""
from pathlib import Path

# Base directories
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
SRC_DIR = BASE_DIR / "src"
LOGS_DIR = BASE_DIR / "logs"
TEMP_DIR = BASE_DIR / "temp"

# Data paths
RESISTANCE_DB_DIR = DATA_DIR / "resistance_databases"
BACTERIA_GENOMES_DIR = DATA_DIR / "bacteria_genomes"
GENE_MAPPINGS_DIR = DATA_DIR / "gene_mappings"
SAMPLES_DIR = DATA_DIR / "samples"
RESULTS_DIR = DATA_DIR / "results"

# Database files
BACMET_DB = RESISTANCE_DB_DIR / "bacmet_resistance_genes.fasta"
GENE_MAP_JSON = GENE_MAPPINGS_DIR / "genes.json"

# BLAST settings
BLAST_DB_NAME = "resistance_blast_db"
BLAST_EVALUE = 1e-10
BLAST_IDENTITY_THRESHOLD = 80
BLAST_COVERAGE_THRESHOLD = 70

# API settings
API_HOST = "0.0.0.0"
API_PORT = 5000
API_DEBUG = True

# Logging
LOG_LEVEL = "INFO"
LOG_FILE = LOGS_DIR / "app.log"