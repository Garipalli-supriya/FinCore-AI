
from streamlit_autorefresh import st_autorefresh
import streamlit as st
import requests
import pandas as pd
import plotly.express as px

# ==========================================
# FINCORE AI - DARK FINTECH DASHBOARD
# ==========================================

st.set_page_config(
    page_title="FinCore AI | Fraud Intelligence",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Auto refresh every 60 seconds
st_autorefresh(
    interval=60 * 1000,
    key="fincore_refresh"
)

API_BASE_URL = "http://127.0.0.1:8000"

# ==========================================
# CUSTOM DARK THEME
# ==========================================

st.markdown("""

<style>

.stApp {
    background-color: #090D12;
    color: #F5F7FA;
}

[data-testid="stHeader"] {
    background-color: #090D12;
}

[data-testid="stSidebar"] {
    background-color: #101720;
    border-right: 1px solid #26313D;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #F5F7FA !important;
    font-weight: 700 !important;
}

p, label, span {
    color: #C5CDD8;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #18212B, #111820);
    border: 1px solid #263746;
    padding: 22px 20px;
    border-radius: 14px;
    box-shadow: 0 5px 18px rgba(0,0,0,0.25);
}

div[data-testid="stMetricLabel"] {
    color: #AAB7C4 !important;
    font-size: 14px;
}

div[data-testid="stMetricValue"] {
    color: #00D68F !important;
    font-weight: 700;
}

.stChatMessage {
    background-color: #151D27;
    border: 1px solid #263746;
    border-radius: 12px;
}

/* Chat input and placeholder text */
.stChatInput textarea {
    background-color: #151D27 !important;
    color: #FFFFFF !important;
    caret-color: #00D68F !important;
}

.stChatInput textarea::placeholder {
    color: #FFFFFF !important;
    opacity: 1 !important;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #263746;
    border-radius: 12px;
}

hr {
    border-color: #263746;
}

.fincore-subtitle {
    color: #93A4B5;
    font-size: 16px;
    margin-top: -12px;
}

.status-pill {
    display: inline-block;
    background-color: #103A2D;
    color: #00D68F;
    padding: 6px 13px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
}

.section-caption {
    color: #8393A4;
    font-size: 13px;
}

</style>

""", unsafe_allow_html=True)


# ==========================================
# PLOTLY DARK CHART THEME
# ==========================================

def style_chart(fig, height=400):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#090D12",
        plot_bgcolor="#111820",
        font=dict(
            family="Arial",
            color="#E8EDF3",
            size=12
        ),
        title_font=dict(
            size=18,
            color="#F5F7FA"
        ),
        height=height,
        margin=dict(l=20, r=20, t=65, b=35),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#C5CDD8")
        ),
        xaxis=dict(
            gridcolor="#26313D",
            zerolinecolor="#26313D"
        ),
        yaxis=dict(
            gridcolor="#26313D",
            zerolinecolor="#26313D"
        )
    )

    return fig


# ==========================================
# API DATA FUNCTION
# ==========================================

def fetch_api_data(endpoint):

    try:
        response = requests.get(
            f"{API_BASE_URL}{endpoint}",
            timeout=30
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        st.error(f"API connection failed: {error}")
        return None


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("## 🏦 FinCore AI")

    st.markdown(
        '<span class="status-pill">● LIVE ANALYTICS</span>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown("### Platform")

    st.markdown("📊 Fraud Analytics")
    st.markdown("🤖 Machine Learning")
    st.markdown("💬 AI Assistant")

    st.markdown("---")

    st.markdown("### Technology Stack")

    st.markdown("""
    - Databricks
    - PySpark
    - Delta Lake
    - Auto Loader
    - Spark ML
    - FastAPI
    - Streamlit
    - Gemini AI
    """)

    st.markdown("---")

    st.caption("FinCore AI | Financial Intelligence Platform")
    st.caption("Dashboard refreshes every 60 seconds")


# ==========================================
# MAIN HEADER
# ==========================================

st.markdown(
    "# 🏦 FinCore AI",
)

st.markdown(
    '<p class="fincore-subtitle">'
    'Financial Intelligence & Fraud Detection Platform'
    '</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<span class="status-pill">● CONNECTED TO ANALYTICS API</span>',
    unsafe_allow_html=True
)

st.markdown("---")


# ==========================================
# FRAUD OVERVIEW
# ==========================================

st.markdown("## 📊 Fraud Overview")

st.caption("Real-time transaction monitoring and fraud indicators")

kpi_data = fetch_api_data("/api/v1/fraud/kpis")

if kpi_data:

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Transactions",
        f"{kpi_data['total_transactions']:,}"
    )

    col2.metric(
        "Fraud Transactions",
        f"{kpi_data['total_fraud_transactions']:,}"
    )

    col3.metric(
        "Normal Transactions",
        f"{kpi_data['total_normal_transactions']:,}"
    )

    col4.metric(
        "Fraud Percentage",
        f"{kpi_data['fraud_percentage']}%"
    )


# ==========================================
# FRAUD ANALYSIS BY TYPE
# ==========================================

st.markdown("---")
st.markdown("## 📈 Fraud Analysis by Transaction Type")

fraud_type_data = fetch_api_data("/api/v1/fraud/by-type")

if fraud_type_data:

    fraud_type_df = pd.DataFrame(fraud_type_data)

    fig = px.bar(
        fraud_type_df,
        x="type",
        y=["fraud_transactions", "normal_transactions"],
        barmode="group",
        title="Fraud vs Normal Transactions",
        labels={
            "type": "Transaction Type",
            "value": "Number of Transactions",
            "variable": "Transaction Category"
        },
        color_discrete_map={
            "fraud_transactions": "#FF4D5E",
            "normal_transactions": "#00D68F"
        }
    )

    fig = style_chart(fig)

    st.plotly_chart(fig, width="stretch")


# ==========================================
# TRANSACTION TRENDS
# ==========================================

st.markdown("---")
st.markdown("## 📊 Transaction Trends Over Time")

transaction_trend_data = fetch_api_data(
    "/api/v1/transactions/trends"
)

if transaction_trend_data:

    transaction_trend_df = pd.DataFrame(
        transaction_trend_data
    )

    fig = px.line(
        transaction_trend_df,
        x="step",
        y="total_transactions",
        title="Transaction Volume Over Time",
        labels={
            "step": "Simulation Step",
            "total_transactions": "Total Transactions"
        },
        markers=True
    )

    fig.update_traces(
        line_color="#00C2FF",
        line_width=3,
        marker=dict(size=6)
    )

    fig = style_chart(fig)

    st.plotly_chart(fig, width="stretch")


# ==========================================
# FRAUD TRENDS
# ==========================================

st.markdown("---")
st.markdown("## 🚨 Fraud Trends Over Time")

fraud_trend_data = fetch_api_data(
    "/api/v1/fraud/trends"
)

if fraud_trend_data:

    fraud_trend_df = pd.DataFrame(fraud_trend_data)

    fig = px.line(
        fraud_trend_df,
        x="step",
        y="fraud_percentage",
        title="Fraud Percentage Across Simulation Steps",
        labels={
            "step": "Simulation Step",
            "fraud_percentage": "Fraud Percentage (%)"
        },
        markers=True
    )

    fig.update_traces(
        line_color="#FF4D5E",
        line_width=3,
        marker=dict(size=6)
    )

    fig = style_chart(fig)

    st.plotly_chart(fig, width="stretch")


# ==========================================
# FRAUD AMOUNT BY TYPE
# ==========================================

st.markdown("---")
st.markdown("## 💸 Fraud Amount by Transaction Type")

fraud_amount_type_data = fetch_api_data(
    "/api/v1/fraud/amount-by-type"
)

if fraud_amount_type_data:

    fraud_amount_type_df = pd.DataFrame(
        fraud_amount_type_data
    )

    fig = px.bar(
        fraud_amount_type_df,
        x="type",
        y="total_fraud_amount",
        color="type",
        title="Total Fraud Amount by Transaction Type",
        labels={
            "type": "Transaction Type",
            "total_fraud_amount": "Total Fraud Amount"
        },
        text_auto=".3s",
        color_discrete_sequence=[
            "#00D68F",
            "#00C2FF",
            "#7C83FD",
            "#F5B942",
            "#FF4D5E"
        ]
    )

    fig = style_chart(fig)

    st.plotly_chart(fig, width="stretch")


# ==========================================
# MACHINE LEARNING PREDICTIONS
# ==========================================

st.markdown("---")
st.markdown("## 🤖 Machine Learning Fraud Predictions")

try:

    ml_response = requests.get(
        f"{API_BASE_URL}/api/v1/fraud/ml-predictions",
        timeout=30
    )

    ml_response.raise_for_status()

    ml_data = ml_response.json()

    fraud_count = sum(
        item["total_transactions"]
        for item in ml_data
        if item["predicted_label"] == 1
    )

    normal_count = sum(
        item["total_transactions"]
        for item in ml_data
        if item["predicted_label"] == 0
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "ML Predicted Fraud",
        f"{fraud_count:,}"
    )

    col2.metric(
        "ML Predicted Normal",
        f"{normal_count:,}"
    )

    st.markdown("### Prediction Distribution")

    ml_chart_data = pd.DataFrame(ml_data)

    ml_chart_data["Prediction"] = (
        ml_chart_data["predicted_label"].map({
            1: "Fraud",
            0: "Normal"
        })
    )

    fig = px.bar(
        ml_chart_data,
        x="total_transactions",
        y="Prediction",
        orientation="h",
        color="Prediction",
        text="total_transactions",
        title="ML Model Prediction Results",
        color_discrete_map={
            "Fraud": "#FF4D5E",
            "Normal": "#00D68F"
        }
    )

    fig = style_chart(fig, height=260)

    st.plotly_chart(fig, width="stretch")

    with st.expander("View ML prediction data"):

        st.dataframe(
            ml_chart_data,
            width="stretch"
        )

except Exception as e:

    st.error(f"Unable to load ML predictions: {e}")


# ==========================================
# FINCORE AI CHATBOT
# ==========================================

st.markdown("---")
st.markdown("## 💬 FinCore AI Assistant")

st.caption(
    "Ask questions about transactions, fraud detection, "
    "the machine learning model and project architecture."
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# Display previous messages
for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
user_question = st.chat_input(
    "Ask FinCore AI anything..."
)

if user_question:

    st.session_state.chat_history.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.markdown(user_question)

    with st.chat_message("assistant"):

        with st.spinner("FinCore AI is thinking..."):

            try:

                response = requests.post(
                    f"{API_BASE_URL}/api/v1/chat",
                    json={"question": user_question},
                    timeout=60
                )

                response.raise_for_status()

                answer = response.json()["answer"]

            except requests.exceptions.RequestException as e:

                answer = (
                    f"Unable to connect to FinCore AI API: {e}"
                )

            st.markdown(answer)

    st.session_state.chat_history.append({
        "role": "assistant",
        "content": answer
    })


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#718096; padding:15px;">
        <b>FinCore AI</b> | Financial Intelligence & Fraud Detection
        <br>
        Built with Databricks • PySpark • FastAPI • Streamlit • Gemini AI
    </div>
    """,
    unsafe_allow_html=True
)
