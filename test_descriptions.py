import pandas as pd
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '.')))

from utils.helpers import get_description, get_precautions

# Test some diseases
test_diseases = ["Malaria", "Diabetes", "Common Cold", "Hypertension", "GERD", "Fungal infection"]

print("Testing disease descriptions and precautions:")
print("=" * 50)

for disease in test_diseases:
    print(f"\nTesting: {disease}")
    print(f"Description: {get_description(disease)}")
    print(f"Precautions: {get_precautions(disease)}")
    print("-" * 30)

# Let's also check what's in the CSV files
print("\nChecking CSV files structure:")
print("=" * 50)

# Check description CSV
try:
    desc_df = pd.read_csv("data/disease_description.csv")
    print(f"Description CSV columns: {list(desc_df.columns)}")
    print(f"Description CSV shape: {desc_df.shape}")
    print(f"First few rows of description CSV:")
    print(desc_df.head())
except Exception as e:
    print(f"Error reading description CSV: {e}")

print("\n" + "=" * 50)

# Check precautions CSV
try:
    prec_df = pd.read_csv("data/disease_precautions.csv")
    print(f"Precautions CSV columns: {list(prec_df.columns)}")
    print(f"Precautions CSV shape: {prec_df.shape}")
    print(f"First few rows of precautions CSV:")
    print(prec_df.head())
except Exception as e:
    print(f"Error reading precautions CSV: {e}")
