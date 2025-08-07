import pandas as pd
import pickle
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '.')))

# Load the model to get the disease names from the label encoder
try:
    with open("models/trained_model.pkl", "rb") as f:
        model, mlb, le = pickle.load(f)
    
    print("Disease names from model (label encoder):")
    model_diseases = list(le.classes_)
    print(f"Total diseases in model: {len(model_diseases)}")
    for i, disease in enumerate(model_diseases[:10]):  # Show first 10
        print(f"  {i+1}. {disease}")
    print("...")
    
except Exception as e:
    print(f"Error loading model: {e}")
    model_diseases = []

print("\n" + "="*50)

# Load disease descriptions
try:
    desc_df = pd.read_csv("data/disease_description.csv", skiprows=21)
    if "Disease" not in desc_df.columns:
        desc_df = pd.read_csv("data/disease_description.csv", header=None, names=["Disease", "Description"])
    
    desc_diseases = desc_df["Disease"].dropna().tolist()
    print("Disease names from description CSV:")
    print(f"Total diseases in description CSV: {len(desc_diseases)}")
    for i, disease in enumerate(desc_diseases[:10]):  # Show first 10
        print(f"  {i+1}. {disease}")
    print("...")
    
except Exception as e:
    print(f"Error loading descriptions: {e}")
    desc_diseases = []

print("\n" + "="*50)

# Load disease precautions
try:
    import csv
    prec_diseases = []
    with open("data/disease_precautions.csv", 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            disease = row.get('Disease', '').strip()
            if disease:
                prec_diseases.append(disease)
    
    print("Disease names from precautions CSV:")
    print(f"Total diseases in precautions CSV: {len(prec_diseases)}")
    for i, disease in enumerate(prec_diseases[:10]):  # Show first 10
        print(f"  {i+1}. {disease}")
    print("...")
    
except Exception as e:
    print(f"Error loading precautions: {e}")
    prec_diseases = []

print("\n" + "="*50)

# Check for common diseases and mismatches
print("Checking for common diseases:")
if model_diseases and desc_diseases:
    common_desc = set(d.lower() for d in model_diseases) & set(d.lower() for d in desc_diseases)
    print(f"Common diseases between model and descriptions: {len(common_desc)}")
    
if model_diseases and prec_diseases:
    common_prec = set(d.lower() for d in model_diseases) & set(d.lower() for d in prec_diseases)
    print(f"Common diseases between model and precautions: {len(common_prec)}")

# Check specific case - Hypertension (from the screenshot)
print("\nChecking specific case: Hypertension")
test_disease = "Hypertension"
print(f"Looking for '{test_disease}' in:")

if model_diseases:
    model_matches = [d for d in model_diseases if d.lower() == test_disease.lower()]
    print(f"  Model diseases: {model_matches}")

if desc_diseases:
    desc_matches = [d for d in desc_diseases if d.lower() == test_disease.lower()]
    print(f"  Description diseases: {desc_matches}")

if prec_diseases:
    prec_matches = [d for d in prec_diseases if d.lower() == test_disease.lower()]
    print(f"  Precaution diseases: {prec_matches}")

# Check for variations
print(f"\nChecking for variations of '{test_disease}':")
for diseases_list, name in [(model_diseases, "Model"), (desc_diseases, "Descriptions"), (prec_diseases, "Precautions")]:
    if diseases_list:
        variations = [d for d in diseases_list if "hypertension" in d.lower()]
        print(f"  {name}: {variations}")
