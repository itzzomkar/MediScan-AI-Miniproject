import pandas as pd

# Read the CSV file directly
print("Reading precautions CSV directly...")
prec_df = pd.read_csv("data/disease_precautions.csv", quoting=1, skipinitialspace=True)
print(f"Shape: {prec_df.shape}")
print(f"Columns: {list(prec_df.columns)}")
print("\nFirst 5 rows:")
print(prec_df.head())

print("\n" + "="*50)

# Test the parsing function manually
def parse_precautions(row):
    if pd.isna(row["Precautions"]):
        return ["No precautions found."] * 4
    
    precautions_text = str(row["Precautions"]).strip()
    # Remove outer quotes if present
    if precautions_text.startswith('"') and precautions_text.endswith('"'):
        precautions_text = precautions_text[1:-1]
    
    # Split by comma and clean up each precaution
    precautions = [p.strip() for p in precautions_text.split(",") if p.strip()]
    
    # Pad with empty strings if less than 4 precautions
    while len(precautions) < 4:
        precautions.append("")
    return precautions[:4]

# Test with a few rows
print("Testing parsing function:")
for i in range(min(5, len(prec_df))):
    row = prec_df.iloc[i]
    print(f"Row {i}: {row['Disease']}")
    print(f"  Raw precautions: {row['Precautions']}")
    parsed = parse_precautions(row)
    print(f"  Parsed: {parsed}")
    print()
