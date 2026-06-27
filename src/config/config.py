from pathlib import Path

# Project Root Directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

# Data Directory
DATA_DIR = PROJECT_ROOT / "data"

# Raw Data
RAW_DATA_DIR = DATA_DIR / "raw"

# Processed Data
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Models
MODEL_DIR = PROJECT_ROOT / "models"

# Outputs
OUTPUT_DIR = PROJECT_ROOT / "outputs"

# Documentation
DOCS_DIR = PROJECT_ROOT / "docs"

# Notebook Directory
NOTEBOOK_DIR = PROJECT_ROOT / "notebooks"