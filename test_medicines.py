#!/usr/bin/env python3
"""Test script to validate the medicine recommendation feature."""

from utils.helpers import get_medicines

def test_medicines():
    """Test the medicine recommendation functionality."""
    print("=" * 50)
    print("Testing Medicine Recommendation Feature")
    print("=" * 50)
    
    # Test different diseases
    test_diseases = ["Common Cold", "Fever", "Headache", "Gastritis", "Allergy"]
    
    for disease in test_diseases:
        print(f"\n🏥 Testing: {disease}")
        medicines = get_medicines(disease)
        
        if medicines:
            print(f"   Found {len(medicines)} medicine(s):")
            for i, medicine in enumerate(medicines, 1):
                name = medicine.get('Medicine_Name', 'Unknown')
                generic = medicine.get('Generic_Name', 'N/A')
                dosage = medicine.get('Dosage', 'N/A')
                print(f"   {i}. {name} ({generic}) - {dosage}")
        else:
            print("   ❌ No medicines found")
    
    print("\n" + "=" * 50)
    print("✅ Medicine recommendation test completed!")

if __name__ == "__main__":
    test_medicines()
