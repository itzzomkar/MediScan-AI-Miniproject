import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '.')))

# Reload the module to get the updated code
import importlib
import utils.helpers
importlib.reload(utils.helpers)

from utils.helpers import get_description, get_precautions

# Test with the exact disease name from the model (with trailing space)
test_disease = "Hypertension "  # Note the trailing space

print(f"Testing with disease name: '{test_disease}'")
print(f"Description: {get_description(test_disease)}")
print(f"Precautions: {get_precautions(test_disease)}")

print("\n" + "="*50)

# Test with the clean disease name (without trailing space)
test_disease_clean = "Hypertension"

print(f"Testing with clean disease name: '{test_disease_clean}'")
print(f"Description: {get_description(test_disease_clean)}")
print(f"Precautions: {get_precautions(test_disease_clean)}")

print("\n" + "="*50)

# Test with a few more diseases that might have similar issues
test_diseases = ["Diabetes ", "Malaria", "Common Cold", "GERD"]

for disease in test_diseases:
    print(f"\nTesting: '{disease}'")
    desc = get_description(disease)
    prec = get_precautions(disease)
    print(f"  Description found: {'Yes' if desc != 'Description not found.' else 'No'}")
    print(f"  Precautions found: {'Yes' if prec != ['No precautions found.'] else 'No'}")
    if len(prec) > 0 and prec[0] != "No precautions found.":
        print(f"  First precaution: {prec[0]}")
    
    # Also test if exact match works
    if desc != "Description not found.":
        print(f"  Description excerpt: {desc[:100]}...")
