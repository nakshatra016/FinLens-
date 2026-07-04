import streamlit as st
from utils.pdf_parser import extract_text_from_pdf
from utils.gemini_helper import analyze_report
from utils.financial_extractor import extract_financials

st.set_page_config(
    page_title="FinLens",
    page_icon="assets/logo.png",
    layout="wide"
)

# ------------------------
# Load CSS
# ------------------------

with open("assets/styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ------------------------
# Hero
# ------------------------

col1, col2 = st.columns([0.08, 0.92])

with col1:
    st.image("assets/logo.png", width=90)

with col2:
    st.markdown("""
    <div style="display:flex; flex-direction:column; justify-content:center;">
        <div style="
            display:flex;
            align-items:center;
            gap:10px;
            font-size:34px;
            font-weight:800;
            color:#E6F4EA;
        ">
            FinLens - AI Financial Intelligence
        </div>

    </div>
    """, unsafe_allow_html=True)
# ------------------------
# Features
# ------------------------

col1,col2,col3=st.columns(3)

with col1:

    st.markdown("""
    <div class="feature-card">

    <div class="feature-icon">📄</div>

    <div class="feature-title">
    Executive Insights
    </div>

    <div class="feature-desc">
    Instantly summarize lengthy annual reports into concise executive insights.
    </div>

    </div>
    """,unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div class="feature-card">

    <div class="feature-icon">📈</div>

    <div class="feature-title">
    Financial KPIs
    </div>

    <div class="feature-desc">
    Extract revenue, profit, EPS, assets and key financial metrics automatically.
    </div>

    </div>
    """,unsafe_allow_html=True)

with col3:

    st.markdown("""
    <div class="feature-card">

    <div class="feature-icon">🧠</div>

    <div class="feature-title">
    AI Copilot
    </div>

    <div class="feature-desc">
    Ask natural language questions about any annual report.
    </div>

    </div>
    """,unsafe_allow_html=True)

st.markdown("<br>",unsafe_allow_html=True)

st.markdown(
'<div class="section-title">Upload Annual Report</div>',
unsafe_allow_html=True
)

uploaded_file=st.file_uploader(
"",
type=["pdf"]
) 

if uploaded_file:

    st.success("✅ Report uploaded successfully!")

    st.markdown(
    """
    <div class="stats-card">

    <h3>Document Ready</h3>

    <p>
    Your report is ready for AI analysis.
    </p>

    </div>
    """,
    unsafe_allow_html=True
    )

    if st.button("🚀 Analyze Report"):

        progress = st.progress(0)
        status = st.empty()

        try:
        # Step 1: Extract PDF text
            status.info("📄 Reading the report...")
            text = extract_text_from_pdf(uploaded_file)
            progress.progress(30)

        # Step 2: AI Processing
            
            financials = extract_financials(text)
            summary = analyze_report(text)

        # Step 3: Done
            status.info("✨ Generating insights...")
            progress.progress(100)

            st.success("Analysis completed!")

            st.markdown("---")
            st.markdown("## 📊 AI Financial Analysis")
            st.markdown(summary)
            

        except Exception as e:
            st.error(f"Error: {str(e)}")

        