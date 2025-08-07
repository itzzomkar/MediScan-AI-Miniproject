from fpdf import FPDF
import datetime

def generate_project_overview_pdf():
    pdf = FPDF()
    pdf.add_page()
    
    # Title
    pdf.set_font("Arial", "B", size=16)
    pdf.cell(200, 15, txt="MediScan AI - Disease Prediction System", ln=True, align="C")
    pdf.ln(10)
    
    # Subtitle
    pdf.set_font("Arial", "B", size=14)
    pdf.cell(200, 10, txt="Project Overview", ln=True)
    pdf.ln(5)
    
    # Introduction
    pdf.set_font("Arial", size=11)
    pdf.multi_cell(0, 8, txt="MediScan AI is a machine learning-powered disease prediction system designed to predict diseases based on user-inputted symptoms. The system combines modern web technologies with machine learning algorithms to provide accurate and user-friendly disease predictions.")
    pdf.ln(5)
    
    # Objective
    pdf.set_font("Arial", "B", size=12)
    pdf.cell(200, 10, txt="Objective:", ln=True)
    pdf.set_font("Arial", size=11)
    pdf.multi_cell(0, 8, txt="- To predict diseases based on selected symptoms using a trained machine learning model\n- Provide users with disease descriptions and precautionary measures\n- Offer an intuitive web interface for symptom selection and result visualization")
    pdf.ln(3)
    
    # Technical Architecture
    pdf.set_font("Arial", "B", size=12)
    pdf.cell(200, 10, txt="Technical Architecture:", ln=True)
    pdf.set_font("Arial", size=11)
    pdf.multi_cell(0, 8, txt="- Frontend: Streamlit web framework for interactive user interface\n- Backend: Python-based machine learning pipeline with pandas for data processing\n- Data Storage: CSV files for disease descriptions, symptoms, and precautions\n- Model: Trained machine learning model (stored as pickle file)\n- Caching: Custom caching system for improved performance")
    pdf.ln(3)
    
    # Key Features
    pdf.set_font("Arial", "B", size=12)
    pdf.cell(200, 10, txt="Key Features:", ln=True)
    pdf.set_font("Arial", size=11)
    pdf.multi_cell(0, 8, txt="- Symptom Selection: Multi-select interface with comprehensive symptom database\n- Disease Prediction: ML-based prediction with confidence scoring\n- Information Display: Disease descriptions and precautionary measures\n- PDF Reports: Generate downloadable medical reports\n- Analytics Dashboard: Track prediction history and model performance\n- Caching System: Faster response times for repeated queries")
    pdf.ln(3)
    
    # Data Components
    pdf.set_font("Arial", "B", size=12)
    pdf.cell(200, 10, txt="Data Components:", ln=True)
    pdf.set_font("Arial", size=11)
    pdf.multi_cell(0, 8, txt="- symptoms_by_disease.csv: Maps symptoms to diseases for training\n- disease_description.csv: Contains detailed disease descriptions\n- disease_precautions.csv: Precautionary measures for each disease\n- trained_model.pkl: Serialized machine learning model")
    pdf.ln(3)
    
    # Workflow
    pdf.set_font("Arial", "B", size=12)
    pdf.cell(200, 10, txt="System Workflow:", ln=True)
    pdf.set_font("Arial", size=11)
    pdf.multi_cell(0, 8, txt="1. User selects symptoms from the provided list\n2. System checks cache for previous predictions\n3. If not cached, symptoms are processed by ML model\n4. Model returns predicted disease with confidence score\n5. System displays results with description and precautions\n6. Optional PDF report generation\n7. Results are cached for future use")
    pdf.ln(3)
    
    # Technologies Used
    pdf.set_font("Arial", "B", size=12)
    pdf.cell(200, 10, txt="Technologies Used:", ln=True)
    pdf.set_font("Arial", size=11)
    pdf.multi_cell(0, 8, txt="- Python: Core programming language\n- Streamlit: Web framework for user interface\n- Pandas: Data manipulation and analysis\n- Scikit-learn: Machine learning algorithms\n- FPDF: PDF generation\n- Plotly: Interactive visualizations")
    pdf.ln(3)
    
    # Implementation Details
    pdf.set_font("Arial", "B", size=12)
    pdf.cell(200, 10, txt="Implementation Details:", ln=True)
    pdf.set_font("Arial", size=11)
    pdf.multi_cell(0, 8, txt="- Model Training: Uses symptom-disease mapping data for supervised learning\n- Caching: Custom implementation to store prediction results\n- Error Handling: Robust error handling for missing data or model failures\n- Performance Optimization: Efficient data loading and caching strategies")
    pdf.ln(3)
    
    # Benefits
    pdf.set_font("Arial", "B", size=12)
    pdf.cell(200, 10, txt="Project Benefits:", ln=True)
    pdf.set_font("Arial", size=11)
    pdf.multi_cell(0, 8, txt="- Quick preliminary disease assessment\n- Educational tool for understanding symptom-disease relationships\n- Scalable architecture for adding more diseases and symptoms\n- User-friendly interface requiring no medical expertise\n- Comprehensive reporting capabilities")
    
    # Footer
    pdf.ln(10)
    pdf.set_font("Arial", "I", size=10)
    pdf.cell(200, 10, txt=f"Generated on: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True, align="C")
    
    # Save PDF
    pdf.output("MediScan_AI_Project_Overview.pdf")
    print("PDF generated successfully: MediScan_AI_Project_Overview.pdf")

if __name__ == "__main__":
    generate_project_overview_pdf()
