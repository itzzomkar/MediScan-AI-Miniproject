#!/usr/bin/env python3
"""Demo script to showcase the complete medicine recommendation flow."""

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '.')))

from utils.helpers import get_description, get_precautions, get_medicines

def demo_disease_analysis():
    """Demonstrate complete disease analysis with medicine recommendations."""
    print("🧠 MediScan AI - Complete Disease Analysis Demo")
    print("=" * 60)
    
    # Demo diseases
    demo_diseases = ["Common Cold", "Fever", "Gastritis", "Back Pain", "Allergy"]
    
    for disease in demo_diseases:
        print(f"\n🏥 Disease: {disease}")
        print("-" * 40)
        
        # Get description
        description = get_description(disease)
        print(f"📄 Description:")
        print(f"   {description[:100]}{'...' if len(description) > 100 else ''}")
        
        # Get precautions
        precautions = get_precautions(disease)
        print(f"\n🩺 Precautions:")
        for i, precaution in enumerate(precautions[:2], 1):  # Show first 2 precautions
            if precaution.strip():
                print(f"   {i}. {precaution}")
        
        # Get medicine recommendations
        medicines = get_medicines(disease)
        if medicines:
            print(f"\n💊 Medicine Recommendations:")
            for i, medicine in enumerate(medicines, 1):
                name = medicine.get('Medicine_Name', 'Unknown')
                dosage = medicine.get('Dosage', 'N/A')
                warning = medicine.get('Warnings', 'Follow directions')
                print(f"   {i}. {name}")
                print(f"      Dosage: {dosage}")
                print(f"      ⚠️ Warning: {warning}")
        else:
            print("\n💊 Medicine Recommendations: No OTC medicines available")
        
        print("\n" + "="*60)
    
    print("\n🎉 Demo completed!")
    print("\n📋 Note: This is a demonstration of the MediScan AI medicine")
    print("   recommendation feature. Always consult healthcare professionals")
    print("   before taking any medication.")

if __name__ == "__main__":
    demo_disease_analysis()
