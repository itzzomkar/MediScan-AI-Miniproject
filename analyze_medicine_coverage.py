#!/usr/bin/env python3
"""Comprehensive analysis to identify medicine coverage gaps."""

import pandas as pd
import pickle
from utils.helpers import get_medicines, get_comprehensive_medicines

def analyze_coverage():
    """Analyze medicine coverage across all diseases and symptoms."""
    print("🔍 COMPREHENSIVE MEDICINE COVERAGE ANALYSIS")
    print("=" * 70)
    
    # Load model diseases
    try:
        with open("models/trained_model.pkl", "rb") as f:
            model, mlb, le = pickle.load(f)
        model_diseases = list(le.classes_)
        print(f"📊 Model supports {len(model_diseases)} diseases")
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return
    
    # Load medicine database
    try:
        med_df = pd.read_csv("data/otc_medicines.csv")
        medicine_diseases = list(med_df['Disease'].unique())
        print(f"💊 Medicine database covers {len(medicine_diseases)} diseases")
    except Exception as e:
        print(f"❌ Error loading medicine database: {e}")
        return
    
    # Load symptoms database
    try:
        symptoms_df = pd.read_csv("data/symptoms_by_disease.csv")
        symptom_diseases = list(symptoms_df['Disease'].unique())
        print(f"🩺 Symptom database covers {len(symptom_diseases)} diseases")
    except Exception as e:
        print(f"❌ Error loading symptom database: {e}")
        return
    
    print("\n" + "="*70)
    print("🔍 DETAILED COVERAGE ANALYSIS")
    print("="*70)
    
    # Check each model disease for medicine coverage
    diseases_with_medicines = []
    diseases_without_medicines = []
    
    for disease in model_diseases:
        medicines = get_medicines(disease)
        if medicines:
            diseases_with_medicines.append(disease)
            print(f"✅ {disease}: {len(medicines)} medicines")
        else:
            diseases_without_medicines.append(disease)
            print(f"❌ {disease}: No medicines")
    
    print(f"\n📈 SUMMARY:")
    print(f"✅ Diseases WITH medicines: {len(diseases_with_medicines)}/{len(model_diseases)}")
    print(f"❌ Diseases WITHOUT medicines: {len(diseases_without_medicines)}/{len(model_diseases)}")
    print(f"📊 Coverage: {(len(diseases_with_medicines)/len(model_diseases)*100):.1f}%")
    
    # Show diseases that need medicines
    if diseases_without_medicines:
        print(f"\n⚠️  DISEASES NEEDING MEDICINE COVERAGE:")
        for i, disease in enumerate(diseases_without_medicines, 1):
            print(f"   {i}. {disease}")
    
    # Test symptom-based medicine retrieval
    print(f"\n" + "="*70)
    print("🧪 TESTING SYMPTOM-BASED MEDICINE RETRIEVAL")
    print("="*70)
    
    # Test common symptoms
    test_symptoms = [
        ["headache"],
        ["fever"],
        ["cough"],
        ["stomach_pain"],
        ["skin_rash"],
        ["joint_pain"],
        ["fatigue"],
        ["vomiting"]
    ]
    
    for symptoms in test_symptoms:
        medicines = get_comprehensive_medicines(symptoms)
        print(f"🔍 {symptoms[0]}: {len(medicines) if medicines else 0} medicines found")
        if medicines:
            # Show first few medicines
            for i, med in enumerate(medicines[:3], 1):
                print(f"   {i}. {med.get('Medicine_Name')} (for {med.get('Related_Disease')})")
    
    return {
        'model_diseases': model_diseases,
        'diseases_with_medicines': diseases_with_medicines,
        'diseases_without_medicines': diseases_without_medicines,
        'medicine_diseases': medicine_diseases
    }

if __name__ == "__main__":
    analyze_coverage()
