"""
Standalone test script to verify medicine card HTML rendering
Run this with: streamlit run test_medicine_cards.py
"""

import streamlit as st

st.set_page_config(page_title="Medicine Card Test", layout="wide")

st.title("🧪 Medicine Card Rendering Test")

# Sample medicine data
sample_medicine = {
    'Medicine_Name': 'Ibuprofen',
    'Generic_Name': 'Ibuprofen',
    'Dosage': '200-400mg every 4-6 hours',
    'Related_Disease': 'Fever/Pain',
    'Usage': 'Take with food to avoid stomach upset',
    'Warnings': 'Do not exceed 1200mg per day. Avoid if allergic to NSAIDs.'
}

# Add CSS for better rendering
st.markdown("""
<style>
.medicine-card {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif !important;
}
.medicine-card h3 {
    font-family: inherit !important;
}
.medicine-card p {
    font-family: inherit !important;
    line-height: 1.4 !important;
}
</style>
""", unsafe_allow_html=True)

# Define color
color = {"bg": "#E3F2FD", "accent": "#1976D2"}

# Create medicine card HTML
medicine_card_html = f'''
<div class="medicine-card" style="
    background: linear-gradient(135deg, {color['bg']} 0%, {color['bg']}90 100%);
    border: 2px solid {color['accent']}30;
    border-radius: 15px;
    padding: 25px;
    margin: 20px 0;
    box-shadow: 0 6px 12px rgba(0,0,0,0.15);
    border-left: 6px solid {color['accent']};
    transition: transform 0.3s ease, box-shadow 0.3s ease;
">
    <h3 style="
        color: {color['accent']};
        margin: 0 0 20px 0;
        font-weight: 700;
        font-size: 1.3em;
        display: flex;
        align-items: center;
        gap: 10px;
    ">💊 {sample_medicine.get('Medicine_Name', 'Unknown Medicine')}</h3>
    
    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-bottom: 15px;">
        <div>
            <p style="margin: 5px 0;"><strong>🔬 Generic Name:</strong> {sample_medicine.get('Generic_Name', 'N/A')}</p>
            <p style="margin: 5px 0;"><strong>💊 Dosage:</strong> {sample_medicine.get('Dosage', 'N/A')}</p>
            <p style="margin: 5px 0;"><strong>🎯 For Condition:</strong> {sample_medicine.get('Related_Disease', 'N/A')}</p>
        </div>
        <div>
            <p style="margin: 5px 0;"><strong>📋 Usage Instructions:</strong> {sample_medicine.get('Usage', 'N/A')}</p>
        </div>
    </div>
    
    <div style="
        background-color: #FFF3CD;
        border: 1px solid #FFEAA7;
        border-radius: 8px;
        padding: 15px;
        margin-top: 15px;
    ">
        <p style="margin: 0; color: #856404; font-weight: 600;">
            ⚠️ <strong>Important Warning:</strong><br>
            {sample_medicine.get('Warnings', 'Follow package directions. Consult healthcare provider if symptoms persist.')}
        </p>
    </div>
</div>
'''

st.markdown("### Expected Result:")
st.markdown("You should see a styled blue card with medicine information below.")

st.markdown("### Actual Rendering:")
st.markdown(medicine_card_html, unsafe_allow_html=True)

# Debug information
st.markdown("### Debug Info:")
st.write("- If you see a styled card above, HTML rendering is working correctly")
st.write("- If you see raw HTML code, there's an issue with `unsafe_allow_html=True`")
st.write("- Check your Streamlit version with: `streamlit --version`")

# Streamlit version check
import streamlit as st_version
st.write(f"- Current Streamlit version: {st_version.__version__}")
