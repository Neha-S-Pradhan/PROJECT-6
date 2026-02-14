"""
Configuration File
------------------
Stores paths and constants used across the project.
"""

import os

# Dataset paths
TRAIN_PATH = "data/train.csv"
STORE_PATH = "data/store.csv"
TEST_PATH  = "data/test.csv"

# Output directories
MODEL_DIR = "models"
LOG_DIR = "logs"
REPORT_DIR = "reports"

# Model parameters
RANDOM_STATE = 42
N_ESTIMATORS = 300

# Ensure required folders exist
os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)
