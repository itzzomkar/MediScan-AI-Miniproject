#!/usr/bin/env python3
"""Check what diseases are supported by the model vs medicine database."""

import pickle
from utils.helpers import get_medicines, get_precautions, get_description

def check_model_diseases():
    """Check what diseases the model can predict."""
    print("🔍 Checking MediScan AI Disease Support")
    print("=" * 50)
    
    try:
        # Load the trained model
        with open("models/trained_model.pkl", "rb") as f:
            model, mlb, le = pickle.load(f)
        
        print(f"📊 Total diseases supported by model: {len(le.classes_)}")
        print("\n🏥 First 20 diseases from model:")
        for i, disease in enumerate(le.classes_[:20], 1):
            print(f"   {i:2d}. {disease}")
        
        print("\n" + "=" * 50)
        print("🧪 Testing medicine recommendations for model diseases:")
        
        # Test first 10 diseases for medicines
        for disease in le.classes_[:10]:
            medicines = get_medicines(disease)
            precautions = get_precautions(disease)
            description = get_description(disease)
            
            status = "✅" if medicines else "❌"
            prec_status = "✅" if precautions and precautions[0] != "No precautions found." else "❌"
            desc_status = "✅" if description != "Description not found." else "❌"
            
            print(f"{status} {disease}")
            print(f"   💊 Medicines: {len(medicines)} found")
            print(f"   🩺 Precautions: {prec_status}")
            print(f"   📄 Description: {desc_status}")
            print()
        
    except Exception as e:
        print(f"❌ Error loading model: {e}")

def check_medicine_diseases():
    """Check what diseases have medicine recommendations."""
    print("\n" + "=" * 50)
    print("💊 Diseases with medicine recommendations:")
    
    # Test known diseases from our medicine database
    test_diseases = [
        "Common Cold", "Fever", "Headache", "Gastritis", "Allergy",
        "Constipation", "Diarrhea", "Back Pain", "Sunburn", "Motion Sickness"
    ]
    
    for disease in test_diseases:
        medicines = get_medicines(disease)
        if medicines:
            print(f"✅ {disease}: {len(medicines)} medicines")
        else:
            print(f"❌ {disease}: No medicines")

if __name__ == "__main__":
    check_model_diseases()
    check_medicine_diseases()
