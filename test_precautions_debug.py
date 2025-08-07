import pandas as pd
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '.')))

# Let's reload the module to get the updated code
import importlib
import utils.helpers
importlib.reload(utils.helpers)

from utils.helpers import get_precautions, prec_df

print("Debugging precautions issue:")
print("=" * 50)

# Check what diseases are in the precautions dataframe
print("Diseases in precautions CSV:")
if not prec_df.empty:
    print(prec_df['Disease'].unique()[:10])  # Show first 10 diseases
    print(f"\nTotal diseases in precautions CSV: {len(prec_df)}")
    print(f"Columns: {list(prec_df.columns)}")
    
    # Check a specific disease
    test_disease = "Malaria"
    print(f"\nLooking for '{test_disease}':")
    matches = prec_df[prec_df['Disease'].str.lower() == test_disease.lower()]
    print(f"Found {len(matches)} matches")
    if not matches.empty:
        print("Match found:")
        print(matches.iloc[0])
    else:
        print("No matches found")
        print("Available diseases (first 10):")
        for disease in prec_df['Disease'].head(10):
            print(f"  - {disease}")
            
    # Test get_precautions function
    print(f"\nTesting get_precautions('{test_disease}'):")
    result = get_precautions(test_disease)
    print(f"Result: {result}")
    
else:
    print("Precautions dataframe is empty!")
