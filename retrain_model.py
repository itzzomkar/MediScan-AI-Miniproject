import pandas as pd
import numpy as np
from sklearn.naive_bayes import MultinomialNB
from sklearn.preprocessing import MultiLabelBinarizer, LabelEncoder
from sklearn.metrics import accuracy_score, classification_report
import pickle
import os

# Load the comprehensive dataset
df = pd.read_csv('data/comprehensive_symptoms_by_disease_fixed.csv')

print(f"Dataset shape: {df.shape}")
print(f"Number of unique diseases: {df['Disease'].nunique()}")

# Get all unique symptoms from the dataset
all_symptoms = set()
symptom_columns = [col for col in df.columns if col.startswith('Symptom_')]

for col in symptom_columns:
    symptoms = df[col].dropna().unique()
    all_symptoms.update(symptoms)

# Remove empty strings if any
all_symptoms = [s for s in all_symptoms if s and s.strip()]
print(f"Total unique symptoms: {len(all_symptoms)}")

# Prepare the data
X = []
y = []

for _, row in df.iterrows():
    disease = row['Disease']
    symptoms = []
    
    for col in symptom_columns:
        if pd.notna(row[col]) and row[col].strip():
            symptoms.append(row[col].strip())
    
    if symptoms:  # Only add if there are symptoms
        X.append(symptoms)
        y.append(disease)

print(f"Number of training samples: {len(X)}")
print(f"Number of unique diseases in training data: {len(set(y))}")

# Create MultiLabelBinarizer for symptoms
mlb = MultiLabelBinarizer()
X_encoded = mlb.fit_transform(X)

# Create LabelEncoder for diseases
le = LabelEncoder()
y_encoded = le.fit_transform(y)

print(f"Feature matrix shape: {X_encoded.shape}")
print(f"Symptoms in model: {len(mlb.classes_)}")
print(f"Diseases in model: {len(le.classes_)}")

# Since we have only one sample per disease, we'll train on all data
# and evaluate on the training set (this is expected for this type of lookup system)
print("\nTraining on all available data...")
model = MultinomialNB(alpha=1.0)
model.fit(X_encoded, y_encoded)

# Test the model on training data
y_pred = model.predict(X_encoded)
accuracy = accuracy_score(y_encoded, y_pred)
print(f"Training accuracy: {accuracy:.4f}")

# Save the trained model
model_tuple = (model, mlb, le)
os.makedirs('models', exist_ok=True)
with open('models/trained_model.pkl', 'wb') as f:
    pickle.dump(model_tuple, f)

print("Model retrained and saved successfully!")
print(f"Model now supports {len(le.classes_)} diseases and {len(mlb.classes_)} symptoms")

# Print some statistics
print("\nModel Statistics:")
print(f"Total training samples: {len(X)}")
print(f"Training accuracy: {accuracy:.4f}")

# Show some sample predictions
print("\nSample predictions:")
for i in range(min(5, len(X))):
    predicted_disease = le.inverse_transform([y_pred[i]])[0]
    actual_disease = le.inverse_transform([y_encoded[i]])[0]
    print(f"Predicted: {predicted_disease}, Actual: {actual_disease}")
