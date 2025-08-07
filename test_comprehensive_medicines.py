#!/usr/bin/env python3
"""Test script to validate the comprehensive medicine recommendation functionality."""

from utils.helpers import get_comprehensive_medicines

def test_comprehensive_recommendations():
    """Test comprehensive medicine recommendations based on symptoms."""
    print("🧪 Testing Comprehensive Medicine Recommendations")
    print("=" * 60)
    
    # Test different symptom combinations
    test_cases = [
        {
            "symptoms": ["itching", "skin_rash"],
            "description": "Skin-related symptoms"
        },
        {
            "symptoms": ["headache", "high_fever"],
            "description": "Fever and headache symptoms"
        },
        {
            "symptoms": ["stomach_pain", "vomiting", "nausea"],
            "description": "Digestive symptoms"
        },
        {
            "symptoms": ["continuous_sneezing", "watering_from_eyes"],
            "description": "Allergy-like symptoms"
        },
        {
            "symptoms": ["fatigue", "weight_loss", "high_fever"],
            "description": "General illness symptoms"
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n🔍 Test Case {i}: {test_case['description']}")
        print(f"   Symptoms: {', '.join(test_case['symptoms'])}")
        print("-" * 40)
        
        # Get comprehensive medicine recommendations
        medicines = get_comprehensive_medicines(test_case['symptoms'])
        
        if medicines:
            print(f"   ✅ Found {len(medicines)} medicine recommendation(s):")
            for j, medicine in enumerate(medicines, 1):
                name = medicine.get('Medicine_Name', 'Unknown')
                generic = medicine.get('Generic_Name', 'N/A')
                related_disease = medicine.get('Related_Disease', 'N/A')
                dosage = medicine.get('Dosage', 'N/A')
                
                print(f"   {j}. {name} ({generic})")
                print(f"      Related Disease: {related_disease}")
                print(f"      Dosage: {dosage}")
        else:
            print("   ❌ No medicine recommendations found")
        
        print("\n" + "="*60)
    
    print("\n🎉 Comprehensive medicine recommendation testing completed!")
    print("\n📋 Note: The system now provides medicines for ALL possible")
    print("   conditions that match the selected symptoms, giving users")
    print("   a more complete picture of treatment options.")

if __name__ == "__main__":
    test_comprehensive_recommendations()
