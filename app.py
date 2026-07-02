import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import numpy as np
import pygwalker as pyg
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, IsolationForest
import plotly.express as px
from fpdf import FPDF
import base64

# --- ADVANCED PAGE CONFIGURATION ---
st.set_page_config(
    page_title="PANKAJ Analytics | Premium Data Suite",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CACHED DATA LOADING ---
@st.cache_data
def load_data(uploaded_file):
    try:
        return pd.read_csv(uploaded_file)
    except Exception as e:
        st.error(f"Error loading file: {e}")
        return None

# --- SYNTHETIC DEMO DATA GENERATOR ---
@st.cache_data
def generate_demo_data():
    np.random.seed(42)
    return pd.DataFrame({
        'Age': np.random.randint(22, 60, 500),
        'Salary': np.random.randint(45000, 150000, 500),
        'Years_Experience': np.random.randint(0, 35, 500),
        'Performance_Score': np.random.uniform(1.0, 5.0, 500).round(1),
        'Department': np.random.choice(['Engineering', 'Sales', 'Marketing', 'HR', 'Finance'], 500)
    })

# --- PDF GENERATOR UTILITY ---
def create_pdf_report(df, total_rows, total_cols, missing_cells):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt="PANKAJ Analytics - Automated Executive Report", ln=True, align='C')
    pdf.set_font("Arial", size=12)
    pdf.ln(10)
    pdf.cell(200, 10, txt=f"Dataset Overview:", ln=True)
    pdf.cell(200, 10, txt=f"- Total Observations: {total_rows}", ln=True)
    pdf.cell(200, 10, txt=f"- Total Features: {total_cols}", ln=True)
    pdf.cell(200, 10, txt=f"- Missing Data Points: {missing_cells}", ln=True)
    pdf.ln(10)
    pdf.cell(200, 10, txt="Numerical Column Summaries (Averages):", ln=True)
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
    for col in numeric_cols:
        avg_val = df[col].mean()
        pdf.cell(200, 10, txt=f"- {col}: {avg_val:.2f}", ln=True)
    return pdf.output(dest='S').encode('latin-1')

# --- 🚀 ULTRA-PREMIUM UI OVERHAUL ---
st.markdown("""
    <style>
    .stApp { background-color: #f4f7fe; }
    h1, h2, h3, h4, p, label { font-family: 'Inter', sans-serif !important; color: #111c2d !important; }
    
    /* Pitch Black Sidebar */
    section[data-testid="stSidebar"] { background-color: #050505 !important; border-right: none !important; }
    section[data-testid="stSidebar"] * { color: #a0aec0 !important; }
    section[data-testid="stSidebar"] h1, section[data-testid="stSidebar"] h2, section[data-testid="stSidebar"] h3 { color: #ffffff !important; font-weight: 700 !important; }
    
    /* Electric Blue Buttons */
    div.stButton > button {
        background-color: #173cea !important; color: white !important; border-radius: 30px !important; 
        padding: 12px 24px !important; font-weight: bold !important; border: none !important; 
        transition: all 0.3s ease !important; box-shadow: 0 4px 15px rgba(23, 60, 234, 0.4) !important;
    }
    div.stButton > button:hover { transform: translateY(-2px); background-color: #0f2ab8 !important; }
    
    /* Sidebar Download Button */
    .download-btn {
        display: block; text-align: center; background-color: #173cea; color: white !important; 
        padding: 12px 20px; border-radius: 30px; text-decoration: none; font-weight: 600; 
        margin-top: 10px; box-shadow: 0 4px 15px rgba(23, 60, 234, 0.4); transition: all 0.3s ease;
    }
    .download-btn:hover { background-color: #0f2ab8; }
    
    /* Sidebar File Uploader */
    section[data-testid="stSidebar"] [data-testid="stFileUploader"] > section {
        background-color: #111111 !important; border: 2px dashed #173cea !important; border-radius: 15px !important;
    }
    
    /* Custom KPI Cards */
    .kpi-wrapper { display: flex; gap: 20px; margin-bottom: 30px; flex-wrap: wrap; }
    .kpi-card { background: #ffffff; padding: 25px; border-radius: 20px; box-shadow: 0 10px 25px rgba(0, 0, 0, 0.03); flex: 1; min-width: 200px; border: 1px solid #e2e8f0; }
    .kpi-card-blue { background: #173cea; padding: 25px; border-radius: 20px; box-shadow: 0 10px 25px rgba(23, 60, 234, 0.3); flex: 1; min-width: 200px; border: none; }
    .kpi-title { font-size: 14px; font-weight: 600; color: #718096; margin-bottom: 8px;}
    .kpi-value { font-size: 28px; font-weight: 800; color: #111c2d; }
    .kpi-title-white { font-size: 14px; font-weight: 600; color: #cbd5e1; margin-bottom: 8px;}
    .kpi-value-white { font-size: 28px; font-weight: 800; color: #ffffff; }
    
    /* Active Tabs */
    .stTabs [data-baseweb="tab-list"] { gap: 10px; }
    .stTabs [data-baseweb="tab"] { border-radius: 10px; padding: 10px 20px; background-color: #ffffff; box-shadow: 0 2px 5px rgba(0,0,0,0.02); }
    .stTabs [aria-selected="true"] { background-color: #173cea !important; color: white !important; }
    </style>
""", unsafe_allow_html=True)

# --- MAIN APP LOGIC ---
def main():
    st.markdown("""
        <div style='margin-bottom: 2rem;'>
            <h1 style='margin-bottom: 0px;'>⚡ PANKAJ Analytics</h1>
            <p style='color: #718096; font-size: 1.1rem; margin-top: 4px;'>Enterprise Data Profiler & Intelligence Studio.</p>
        </div>
    """, unsafe_allow_html=True)

    # --- THE SUPER-CHARGED SIDEBAR ---
    with st.sidebar:
        st.markdown("<h1 style='font-size: 24px; margin-bottom: 30px;'>LOGO</h1>", unsafe_allow_html=True)
        
        # 1. Data Ingestion
        st.markdown("<h3 style='margin-top:0;'>📥 Data Ingestion</h3>", unsafe_allow_html=True)
        uploaded_file = st.file_uploader("Upload CSV Dataset", type=["csv"])
        
        st.markdown("---")
        
        # 2. Quick Start Demo
        st.markdown("### 🧪 Quick Start")
        use_demo = st.button("Load Demo Dataset")
        st.caption("Instantly loads a synthetic corporate dataset for testing.")
        
        st.markdown("---")
        
        # 3. Data Engineering & Throttling
        st.markdown("### ⚙️ Data Engineering")
        auto_clean = st.toggle("Auto-Clean Data")
        st.caption("Automatically removes duplicate rows and missing values.")
        
        sample_pct = st.slider("Performance Sampler (%)", min_value=10, max_value=100, value=100, step=10)
        st.caption("Reduce size for massive datasets to prevent lag.")
        
        st.markdown("---")
        
        # 4. ML Hyperparameter Tuning
        st.markdown("### 🎛️ ML Tuning")
        anomaly_rate = st.slider("Anomaly Sensitivity", min_value=0.01, max_value=0.20, value=0.05, step=0.01)
        st.caption("Controls the Isolation Forest contamination rate.")

    # --- STATE MANAGEMENT LOGIC ---
    df = None
    if uploaded_file is not None:
        df = load_data(uploaded_file)
    elif use_demo:
        df = generate_demo_data()

    if df is not None:
        
        # Apply Sidebar Preprocessing Features dynamically
        if sample_pct < 100:
            df = df.sample(frac=sample_pct/100.0, random_state=42)
            
        if auto_clean:
            df = df.dropna().drop_duplicates()
        
        # Calculate KPIs after preprocessing
        total_rows = df.shape[0]
        total_cols = df.shape[1]
        missing_cells = df.isnull().sum().sum()
        duplicate_rows = df.duplicated().sum()

        with st.sidebar:
            st.markdown("---")
            st.markdown("### 📄 Export")
            pdf_bytes = create_pdf_report(df, total_rows, total_cols, missing_cells)
            b64_pdf = base64.b64encode(pdf_bytes).decode('utf-8')
            href = f'<a href="data:application/pdf;base64,{b64_pdf}" download="PANKAJ_Analytics_Report.pdf" class="download-btn">⬇️ DOWNLOAD REPORT</a>'
            st.markdown(href, unsafe_allow_html=True)

        # Render KPIs
        st.markdown(f"""
            <div class="kpi-wrapper">
                <div class="kpi-card">
                    <div class="kpi-title">Total Observations</div>
                    <div class="kpi-value">{total_rows:,}</div>
                </div>
                <div class="kpi-card">
                    <div class="kpi-title">Features / Columns</div>
                    <div class="kpi-value">{total_cols}</div>
                </div>
                <div class="kpi-card-blue">
                    <div class="kpi-title-white">Missing Values</div>
                    <div class="kpi-value-white">{missing_cells:,}</div>
                </div>
                <div class="kpi-card">
                    <div class="kpi-title">Duplicate Rows</div>
                    <div class="kpi-value">{duplicate_rows:,}</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

        # Tabs
        tab_dash, tab_ml, tab_outlier, tab_insights, tab_health = st.tabs([
            "📊 Explorer", "🧠 Predictor", "🚨 Outliers", "📈 Stats", "📋 Health"
        ])

        with tab_dash:
            st.markdown("### 📊 Interactive Visual Explorer")
            try:
                components.html(pyg.to_html(df), height=850, scrolling=True)
            except Exception as e:
                st.error(f"Render Error: {e}")

        with tab_ml:
            st.markdown("### 🧠 No-Code Predictive Engine")
            numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
            
            if len(numeric_cols) >= 2:
                target_col = st.selectbox("Select Target Variable to Predict:", numeric_cols)
                feature_cols = [col for col in numeric_cols if col != target_col]
                
                if st.button("🚀 Train Model"):
                    with st.spinner("Training algorithms..."):
                        X = df[feature_cols].fillna(df[feature_cols].mean())
                        y = df[target_col].fillna(df[target_col].mean())
                        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
                        model = RandomForestRegressor(n_estimators=100, random_state=42)
                        model.fit(X_train, y_train)
                        
                        st.success(f"Model trained! Accuracy (R² Score): {model.score(X_test, y_test):.2%}")
                        
                        imp_df = pd.DataFrame({'Feature': feature_cols, 'Importance': model.feature_importances_}).sort_values(by='Importance', ascending=True)
                        fig = px.bar(imp_df, x='Importance', y='Feature', orientation='h', title="Key Drivers Analysis", color='Importance', color_continuous_scale='Blues')
                        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
                        st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("Not enough numeric columns found.")

        with tab_outlier:
            st.markdown("### 🚨 Automated Anomaly Scanner")
            if len(numeric_cols) > 0:
                if st.button("🔍 Scan for Anomalies"):
                    with st.spinner("Scanning data..."):
                        # Dynamic parameter tied directly to the sidebar slider
                        iso = IsolationForest(contamination=anomaly_rate, random_state=42)
                        clean_data = df[numeric_cols].fillna(df[numeric_cols].mean())
                        predictions = iso.fit_predict(clean_data)
                        anomalies = df[predictions == -1]
                        st.warning(f"Found {len(anomalies)} potential anomalies based on {anomaly_rate*100}% sensitivity.")
                        st.dataframe(anomalies, use_container_width=True)

        with tab_insights:
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("#### Numeric Profile")
                st.dataframe(df.describe().T, use_container_width=True)
            with col2:
                st.markdown("#### Text Profile")
                cat_cols = df.select_dtypes(include=['object', 'category']).columns
                if len(cat_cols) > 0:
                    st.dataframe(df[cat_cols].describe().T, use_container_width=True)

        with tab_health:
            col_left, col_right = st.columns([1, 2])
            with col_left:
                missing_df = pd.DataFrame({
                    'Column': df.columns, 'Missing': df.isnull().sum().values,
                    'Ratio': (df.isnull().sum().values / len(df)).round(4)
                })
                st.dataframe(missing_df, column_config={"Ratio": st.column_config.ProgressColumn("Null Ratio", format="%.2f", min_value=0, max_value=1)}, hide_index=True, use_container_width=True)
            with col_right:
                st.dataframe(df.head(15), use_container_width=True)
    else:
        st.info("👈 Upload a dataset or click 'Load Demo Dataset' to begin.")

if __name__ == "__main__":
    main()