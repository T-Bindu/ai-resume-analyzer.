import streamlit as st
import plotly.graph_objects as go
from PyPDF2 import PdfReader
import pandas as pd

# --- PAGE CONFIG ---
st.set_page_config(page_title="AI Resume Analyzer Pro", page_icon="🚀", layout="wide")

# --- CUSTOM THEME & GLASSMORPHISM CSS ---
st.markdown("""
    <style>
    /* Main Background */
    .stApp {
        background: radial-gradient(circle at top right, #1e1b4b, #0f172a);
        color: #ffffff;
    }
    
    /* Glassmorphism Card */
    .css-1r6slb0, .stMetric, .stContentBlock {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 20px;
    }

    /* Gradient Button */
    .stButton>button {
        background: linear-gradient(90deg, #7C3AED 0%, #06B6D4 100%);
        color: white;
        border: none;
        padding: 10px 25px;
        border-radius: 8px;
        font-weight: bold;
        transition: 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(124, 58, 237, 0.4);
    }

    /* Headers */
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        background: -webkit-linear-gradient(#fff, #94a3b8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    </style>
    """, unsafe_allow_html=True)

# --- FUNCTIONS ---
def get_pdf_text(pdf_file):
    reader = PdfReader(pdf_file)
    return " ".join([page.extract_text() for page in reader.pages])

def create_score_chart(score):
    fig = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = score,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "ATS Match Score", 'font': {'color': "#FFFFFF"}},
        gauge = {
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "white"},
            'bar': {'color': "#06B6D4"},
            'bgcolor': "rgba(0,0,0,0)",
            'borderwidth': 2,
            'bordercolor': "#7C3AED",
            'steps': [
                {'range': [0, 50], 'color': 'rgba(255, 0, 0, 0.1)'},
                {'range': [50, 80], 'color': 'rgba(255, 255, 0, 0.1)'},
                {'range': [80, 100], 'color': 'rgba(0, 255, 0, 0.1)'}
            ],
        }
    ))
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', height=300)
    return fig

# --- 1. HERO SECTION ---
st.title("✨ AI Resume Analyzer Pro")
st.markdown("##### Unlock your career potential with our modern ATS & Skill Analysis engine.")
st.write("---")

# --- 2. UPLOAD PANEL ---
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("📁 Upload Assets")
    uploaded_file = st.file_uploader("Drop your Resume (PDF)", type=["pdf"])
    jd_text = st.text_area("Paste Job Description", placeholder="Enter the JD to compare against...", height=150)
    analyze_btn = st.button("🚀 Analyze Now")

with col2:
    st.info("💡 **Pro Tip:** Make sure your resume includes specific metrics (e.g., 'Improved efficiency by 20%') for a higher ATS score.")
    if not uploaded_file:
        st.image("https://cdn-icons-png.flaticon.com/512/8633/8633276.png", width=200)

# --- 3. ANALYSIS DASHBOARD ---
if analyze_btn and uploaded_file:
    # (Simulated data for UI demo - In production, replace with LLM response)
    score = 82
    matched_skills = ["Python", "React", "AWS", "SQL"]
    missing_skills = ["Docker", "Kubernetes", "GraphQL"]
    
    st.write("---")
    st.subheader("📊 Analysis Dashboard")
    
    m_col1, m_col2, m_col3, m_col4 = st.columns(4)
    m_col1.metric("Predicted Role", "Senior Dev", "92%")
    m_col2.metric("Strength", "Strong", "8/10")
    m_col3.metric("Experience", "4.5 Years", "+1.2")
    m_col4.metric("Readability", "High", "Clean")

    d_col1, d_col2 = st.columns([1, 1])
    
    with d_col1:
        st.plotly_chart(create_score_chart(score), use_container_width=True)
    
    with d_col2:
        st.write("### 🛠 Skill Distribution")
        df_skills = pd.DataFrame({
            "Category": ["Programming", "Cloud", "Database", "Soft Skills"],
            "Match": [90, 70, 85, 95]
        })
        fig_bar = go.Figure(go.Bar(
            x=df_skills['Match'], y=df_skills['Category'], orientation='h',
            marker=dict(color=['#7C3AED', '#06B6D4', '#7C3AED', '#06B6D4'])
        ))
        fig_bar.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font=dict(color='white'), height=300)
        st.plotly_chart(fig_bar, use_container_width=True)

    # --- 4. SKILLS & SUGGESTIONS ---
    s_col1, s_col2 = st.columns(2)
    
    with s_col1:
        st.success("✅ **Matched Skills**")
        st.write(f"`, `.join(matched_skills)")
        
        st.error("❌ **Missing Keywords**")
        for skill in missing_skills:
            st.markdown(f"- {skill}")

    with s_col2:
        st.subheader("💡 Improvement Roadmap")
        with st.expander("Resume Tips"):
            st.write("Add a GitHub link to your header to showcase coding activity.")
        with st.expander("Recommended Certifications"):
            st.write("- AWS Certified Solutions Architect")
            st.write("- Docker Certified Associate")

# --- FOOTER ---
st.write("---")
f_col1, f_col2, f_col3 = st.columns([3, 1, 1])
with f_col1:
    st.markdown("© 2026 AI Resume Analyzer | Built with Python & 💜")
with f_col2:
    st.markdown("[GitHub](https://github.com) | [LinkedIn](https://linkedin.com)")