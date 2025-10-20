"""
Helper utilities
"""
from pathlib import Path

def parse_fasta(filepath):
    """Parse FASTA file"""
    sequences = {}
    current_id = None
    
    with open(filepath) as f:
        for line in f:
            line = line.strip()
            if line.startswith('>'):
                current_id = line[1:]
                sequences[current_id] = ""
            elif current_id:
                sequences[current_id] += line
    
    return sequences

def get_file_size(filepath):
    """Get file size in MB"""
    return Path(filepath).stat().st_size / (1024 * 1024)