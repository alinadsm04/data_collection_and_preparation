import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from scraper import scrape
from cleaner import run_cleaning
from loader import load_data

print("STARTING PIPELINE TEST...")

print("\n--- STEP 1: SCRAPING ---")
scrape()

print("\n--- STEP 2: CLEANING ---")
run_cleaning()

print("\n--- STEP 3: LOADING ---")
load_data()

print("\nPIPELINE FINISHED SUCCESSFULLY!")