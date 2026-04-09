import streamlit as st
import base64
from src.orchestrator import MedicalReportAgent
from src.oversight import OversightModule

st.set_page_config(page_title="MedVision AI", layout="wide", initial_sidebar_state="collapsed")

# Read a local/external background or use a beautiful CSS pattern
# We use a subtle medical-blue dot grid for a "light weight" clean theme
st.markdown("""
<style>
/* Base theme adjustments & Background Image */
.stApp {
    background-color: #F4F7FB;
    background-image: radial-gradient(#cbd5e1 1.5px, transparent 1.5px);
    background-size: 30px 30px;
}

.block-container {
    padding-top: 1rem;
    padding-bottom: 0rem;
    max-width: 1400px;
}
/* Title bar */
.stApp header {
    background-color: transparent !important;
}

/* Card styling overrides */
div.css-1r6slb0, div.css-12oz5g7 {
    background-color: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 15px;
    margin-bottom: 15px;
    box-shadow: 0 4px 6px rgba(0,0,0,0.02);
}

/* Headers */
h1, h2, h3 {
    color: #0A74DA !important;
    text-transform: uppercase;
    font-size: 0.9rem !important;
    letter-spacing: 1px;
    margin-bottom: 10px;
}

/* Specific elements */
.report-text {
    font-size: 0.9rem;
    color: #334155;
    line-height: 1.5;
}

/* Button overrides */
.stButton button {
    width: 100%;
    border: 1px solid #0A74DA;
    color: #0A74DA;
    background-color: #ffffff;
    font-weight: 600;
    transition: 0.3s;
    box-shadow: 0 2px 4px rgba(10, 116, 218, 0.1);
}
.stButton button:hover {
    background-color: #0A74DA;
    color: #ffffff;
}
</style>
""", unsafe_allow_html=True)

# Top Header
st.markdown("""
<div style="border-bottom: 2px solid #e2e8f0; padding-bottom: 10px; margin-bottom: 20px; background-color: rgba(255,255,255,0.8); padding: 15px; border-radius: 8px;">
    <h2 style="margin:0; padding:0; display:inline-block; font-size: 1.4rem !important; color:#1E2A38 !important;">
        <span style="color:#0A74DA;">⚕️ AIIMS MEDVISION</span> <span style="color:#64748b; font-weight: normal;">| DIAGNOSTIC ANALYSIS PLATFORM</span>
    </h2>
    <div style="float: right; color:#475569; font-size: 0.9rem; font-weight: 600; margin-top: 4px;">
        Dr. Sarah Chen <span style="background-color:#e0f2fe; color:#0369a1; padding: 3px 8px; border-radius: 4px; margin-left: 10px; font-size: 0.75rem;">RADIOLOGIST</span>
    </div>
</div>
""", unsafe_allow_html=True)


# Initialize Modules
def get_agent():
    return MedicalReportAgent()

def get_oversight():
    return OversightModule()

agent = get_agent()
oversight = get_oversight()

# Create 3 Columns layout
col1, col2, col3 = st.columns([1, 1.8, 1.2], gap="medium")

with col1:
    st.markdown("### 👤 PATIENT DETAILS")
    with st.container():
        # Using native Streamlit inputs for dynamic entry
        patient_name = st.text_input("Patient Name", placeholder="e.g. James Morrison")
        patient_id = st.text_input("MRN (Medical Record Number)", placeholder="e.g. 4829-7156")
        
        col_p1, col_p2 = st.columns(2)
        with col_p1:
            patient_dob = st.date_input("Date of Birth", value=None)
        with col_p2:
            patient_age = st.number_input("Age", min_value=0, max_value=130, value=45)
            
        ref_dr = st.text_input("Referring Doctor", placeholder="e.g. Dr. Park")
        study_date = st.date_input("Study Date", value="today")
    
    st.markdown("### 🧪 LAB RESULTS")
    labs_data = st.text_area("Update Labs", value="WBC: 14.2 K/µL (High)\nCRP: 48 mg/L (High)\nHgb: 13.8 g/dL\nPLT: 245 K/µL", height=130, label_visibility="collapsed")
    
    st.markdown("### ⏱️ ACTIVITY LOG")
    st.markdown("""
    <div style="font-size:0.85rem; color:#475569; background-color:#ffffff; padding:15px; border-radius:8px; border: 1px solid #e2e8f0;">
        <div style="margin-bottom:12px;"><span style="color:#0A74DA; font-weight:bold;">09:42</span> - Scan uploaded</div>
        <div style="margin-bottom:12px;"><span style="color:#0A74DA; font-weight:bold;">09:43</span> - AI analysis initiated</div>
        <div style="color:#0f172a;"><b>NOW</b> - Awaiting radiologist review</div>
    </div>
    """, unsafe_allow_html=True)


with col2:
    st.markdown("### 🩻 RADIOLOGY VIEWER")
    modality = st.radio("Modality", ["X-RAY", "MRI", "CT SCAN"], horizontal=True, label_visibility="collapsed")
    
    uploaded_image = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"], label_visibility="collapsed")
    
    if uploaded_image:
        st.image(uploaded_image, use_column_width=True)
    else:
        st.info("Upload optimal viewing image (Mockup)")
        
    generate_col1, generate_col2 = st.columns([1,1])
    with generate_col1:
        generate_clicked = st.button("▶ DETECT ABNORMALITIES")


with col3:
    if generate_clicked and uploaded_image:
        with st.spinner("Analyzing parameters..."):
            img_path = f"temp_{uploaded_image.name}"
            with open(img_path, "wb") as f:
                f.write(uploaded_image.getbuffer())
                
            report = agent.analyze_full_case(
                image_path=img_path,
                modality=modality,
                patient_id=patient_id if patient_id else "Not specified",
                lab_data=labs_data
            )
            st.session_state.report = report

    if "report" in st.session_state:
        report = st.session_state.report
        
        st.markdown(f"### 🎯 AI FINDINGS &nbsp;&nbsp;<span style='background-color:#e0f2fe;color:#0369a1;padding:3px 10px;border-radius:12px;font-size:0.75rem;font-weight:bold; border:1px solid #bae6fd;'>{len(report.findings)} DETECTED</span>", unsafe_allow_html=True)
        # Findings Box
        for f in report.findings:
            color = "#ef4444" if f.severity in ["High", "Critical"] else "#f59e0b" if f.severity == "Medium" else "#10b981"
            st.markdown(f"""
            <div style="background-color:#ffffff; padding:15px; border: 1px solid #e2e8f0; border-left: 4px solid {color}; border-radius:6px; margin-bottom: 12px; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
                <div style="color:{color}; font-size:0.95rem; font-weight:bold; margin-bottom:5px;">{f.location}</div>
                <div style="color:#475569; font-size:0.85rem; margin-bottom:12px;">{f.description}</div>
                <div style="display:flex; align-items:center;">
                    <div style="color:#64748b; font-size:0.75rem; width:85px; font-weight:600;">CONFIDENCE</div>
                    <div style="flex-grow:1; background-color:#f1f5f9; height:6px; border-radius:3px; margin:0 12px; overflow:hidden;">
                        <div style="background-color:{color}; width:{int(f.confidence*100)}%; height:100%; border-radius:3px;"></div>
                    </div>
                    <div style="color:{color}; font-size:0.8rem; font-weight:bold; font-family:monospace;">{int(f.confidence*100)}%</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
        st.markdown("---")
        st.markdown("### 📄 STRUCTURED REPORT")
        st.markdown(f"""
        <div class="report-text" style="background-color:#ffffff; padding:18px; border-radius:6px; border: 1px solid #e2e8f0; box-shadow: 0 1px 3px rgba(0,0,0,0.02);">
            <div style="color:#0A74DA; font-size:0.85rem; font-weight:bold; margin-bottom:8px;">IMPRESSION</div>
            <p style="margin-bottom:18px; color:#334155;">{report.impression}</p>
            <div style="color:#0A74DA; font-size:0.85rem; font-weight:bold; margin-bottom:8px;">RECOMMENDATIONS</div>
            <p style="margin-bottom:5px; color:#334155;">{report.recommendations}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown("### ✍️ RADIOLOGIST REVIEW")
        with st.form("approval_form"):
            decision = st.selectbox("Decision", ["Needs Revision", "Approve as is", "Reject"])
            notes = st.text_area("Addendum Notes", height=60, label_visibility="collapsed")
            if st.form_submit_button("SIGN & SUBMIT REPORT"):
                st.success("Report verified and saved to EMR.")
                
    else:
        st.markdown("### 🎯 AI FINDINGS")
        st.info("Awaiting scan upload and analysis...")
