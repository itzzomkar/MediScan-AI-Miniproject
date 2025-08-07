import sys
sys.path.append('.')
from utils.helpers import generate_pdf_report
import datetime

# Test data
test_report_data = {
    'patient_id': 'P123456',
    'date': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
    'symptoms': ['fever', 'cough', 'headache'],
    'predicted_disease': 'Common Cold',
    'confidence': 85.5,
    'description': 'A common viral infection that affects the nose, throat, and sinuses.',
    'precautions': ['Rest well', 'Drink plenty of fluids', 'Take over-the-counter medications', 'Stay home']
}

try:
    print("Testing PDF generation...")
    pdf_bytes = generate_pdf_report(test_report_data)
    
    print(f"PDF generated successfully! Size: {len(pdf_bytes)} bytes")
    print(f"PDF type: {type(pdf_bytes)}")
    
    # Save to file to test
    with open('test_report.pdf', 'wb') as f:
        f.write(pdf_bytes)
    
    print("PDF saved as test_report.pdf")
    print("Test completed successfully!")
    
except Exception as e:
    print(f"Error generating PDF: {e}")
    import traceback
    traceback.print_exc()
