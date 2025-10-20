#!/usr/bin/env python3
"""
Project File Organizer - Creates proper structure
"""
import os
import shutil
from pathlib import Path

folders = [
    "data/resistance_databases",
    "data/bacteria_genomes", 
    "data/gene_mappings",
    "data/samples",
    "data/results",
    "src/core",
    "src/api",
    "src/utils",
    "tests",
    "logs",
    "temp"
]

print("Creating project structure...")
for folder in folders:
    Path(folder).mkdir(parents=True, exist_ok=True)
    # Create .gitkeep to preserve empty folders
    (Path(folder) / ".gitkeep").touch()
    print(f"✓ Created: {folder}/")

# Create __init__.py files
init_files = ["src/__init__.py", "src/core/__init__.py", "src/api/__init__.py", "src/utils/__init__.py", "tests/__init__.py"]
for init_file in init_files:
    Path(init_file).touch()
    print(f"✓ Created: {init_file}")

print("\n✅ Project structure created successfully!")