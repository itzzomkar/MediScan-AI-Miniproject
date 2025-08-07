#!/usr/bin/env python3
"""
Test script to verify that disease-specific medicine recommendations are working correctly.
"""

import sys
import os
sys.path.append(os.path.abspath('.'))

from utils.helpers import get_medicines

def test_medicine_recommendations():
    """Test medicine recommendations for different diseases"""
    
    # Test cases with different diseases
    test_diseases = [
        'Common Cold',
        'Fever', 
        'Headache',
        'Gastritis',
        'Allergy',
        'Back Pain',
        'Migraine',
        'Diabetes ',
        'Hypertension '
    ]
    
    print("🧪 Testing Disease-Specific Medicine Recommendations")
    print("=" * 60)
    
    for disease in test_diseases:
        medicines = get_medicines(disease)
        print(f"\n🔍 Disease: {disease}")
        print(f"   Medicines found: {len(medicines)}")
        
        if medicines:
            for i, medicine in enumerate(medicines, 1):
                medicine_name = medicine.get('Medicine_Name', 'Unknown')
                generic_name = medicine.get('Generic_Name', 'N/A')
                dosage = medicine.get('Dosage', 'N/A') 
                usage = medicine.get('Usage', 'N/A')
                print(f"   {i}. {medicine_name} ({generic_name})")
                print(f"      - Dosage: {dosage}")
                print(f"      - Usage: {usage}")
        else:
            print("   ❌ No medicines found in database")
    
    print("\n" + "=" * 60)
    print("✅ Test completed! Each disease should show different medicines.")

if __name__ == "__main__":
    test_medicine_recommendations()
