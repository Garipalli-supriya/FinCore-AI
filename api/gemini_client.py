
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Initialize Gemini client
client = genai.Client(api_key=api_key)


# Local fallback chatbot
def local_fallback(prompt: str):

    question = prompt.lower()

    # Extract the user's actual question
    if "user question:" in question:
        question = question.split("user question:", 1)[1].strip()

    # Complete project architecture and data flow
    if any(word in question for word in [
        "architecture", "data flow", "data pipeline",
        "end-to-end", "end to end", "how does data flow",
        "complete pipeline", "overall workflow"
    ]):

        return (
            "FinCore AI follows an end-to-end financial data "
            "engineering and fraud detection architecture.\n\n"

            "1. Data Ingestion - Financial transaction data is "
            "ingested into Databricks using Auto Loader.\n\n"

            "2. Bronze Layer - Raw transaction data is stored "
            "in Delta tables.\n\n"

            "3. Silver Layer - Data is cleaned, validated and "
            "separated into clean and quarantine records.\n\n"

            "4. Gold Layer - Business-ready analytics tables "
            "are created, including fraud KPIs, fraud by type, "
            "transaction trends and fraud amount analysis.\n\n"

            "5. Orchestration - Databricks Jobs automate the "
            "Silver and Gold transformation pipeline.\n\n"

            "6. Machine Learning - A class-weighted Logistic "
            "Regression model trained using PySpark ML predicts "
            "potentially fraudulent transactions. The selected "
            "threshold is 0.90, with test precision of 63.08% "
            "and recall of 35.08%.\n\n"

            "7. Backend API - FastAPI exposes endpoints for "
            "fraud KPIs, analytics, ML predictions and chatbot queries.\n\n"

            "8. Dashboard - Streamlit displays KPIs, charts, "
            "transaction trends and ML prediction results.\n\n"

            "9. AI Assistant - Gemini API provides conversational "
            "question answering, with a local fallback when "
            "Gemini is unavailable.\n\n"

            "Technology stack: Databricks, PySpark, Delta Lake, "
            "Auto Loader, Databricks Jobs, Spark ML, FastAPI, "
            "Streamlit and Gemini API."
        )

    # Bronze, Silver and Gold layer explanation
    elif any(word in question for word in [
        "bronze", "silver", "gold", "medallion"
    ]):

        return (
            "FinCore AI uses the Medallion Architecture with three layers:\n\n"

            "1. Bronze Layer - Stores raw financial transaction data "
            "ingested through Databricks Auto Loader. The original "
            "data is preserved in Delta tables.\n\n"

            "2. Silver Layer - Cleans and validates the Bronze data. "
            "Valid transactions are stored in the clean table, while "
            "invalid records are separated into the quarantine table.\n\n"

            "3. Gold Layer - Stores business-ready, aggregated data "
            "for analytics and reporting. It includes fraud KPIs, "
            "fraud by transaction type, transaction trends and "
            "fraud amount analysis.\n\n"

            "In simple terms:\n"
            "Bronze = Raw Data\n"
            "Silver = Cleaned Data\n"
            "Gold = Analytics-Ready Data"
        )

    # Combined question: FinCore + ML models

    # Class weights explanation
    elif any(word in question for word in [
        "class weight", "class weights", "class imbalance",
        "imbalanced data", "why weights"
    ]):
        return (
            "FinCore AI uses class weights in Logistic Regression "
            "because fraudulent transactions are extremely rare "
            "compared with normal transactions.\n\n"

            "In our dataset, only a small fraction of transactions "
            "are fraudulent. Without class weights, the model could "
            "focus too much on the majority normal class.\n\n"

            "Class weighting gives greater importance to fraudulent "
            "examples during training, helping the model learn to "
            "identify the minority fraud class.\n\n"

            "This helps improve fraud detection, although it does "
            "not guarantee that every fraudulent transaction is found."
        )


    # Model threshold explanation
    elif any(word in question for word in [
        "threshold", "0.90", "0.5", "0.50"
    ]):
        return (
            "FinCore AI uses a classification threshold of 0.90 "
            "for its Logistic Regression fraud detection model.\n\n"

            "The model calculates a fraud probability for each "
            "transaction. If the probability is 0.90 or higher, "
            "the transaction is classified as potentially fraudulent. "
            "Otherwise, it is classified as normal.\n\n"

            "We selected 0.90 to reduce false fraud alerts while "
            "maintaining useful fraud detection performance.\n\n"

            "At this threshold:\n"
            "- Precision: 63.08%\n"
            "- Recall: 35.08%\n\n"

            "A threshold of 0.50 would flag more transactions, "
            "but could also generate more false positives."
        )

    elif (
        ("what is fincore" in question or "about fincore" in question)
        and ("model" in question or "machine learning" in question)
    ):

        return (
            "FinCore AI is a Financial Intelligence and Fraud "
            "Detection Platform built to analyze financial "
            "transactions and identify potentially fraudulent activity.\n\n"

            "Models and AI used:\n"
            "1. Fraud Detection: Class-weighted Logistic Regression "
            "trained using PySpark ML.\n"
            "2. AI Assistant: Gemini API for conversational question "
            "answering.\n\n"

            "Fraud model evaluation at the selected threshold of 0.90:\n"
            "- Precision: 63.08%\n"
            "- Recall: 35.08%\n\n"

            "The platform also uses Databricks, PySpark, Delta Lake, "
            "Auto Loader, FastAPI and Streamlit."
        )

    # Technology stack
    elif "technology" in question or "tech stack" in question:

        return (
            "FinCore AI uses Databricks, PySpark, Delta Lake, "
            "Auto Loader, Databricks Jobs, Spark ML, FastAPI, "
            "Streamlit and Gemini API."
        )

    # Machine learning model
    elif "model" in question or "machine learning" in question:

        return (
            "FinCore AI uses a class-weighted Logistic Regression "
            "model trained with PySpark ML. Selected threshold: "
            "0.90. Test precision: 63.08%. Test recall: 35.08%."
        )

    # Dataset and transaction types
    elif any(word in question for word in [
        "dataset", "transaction types", "what transactions",
        "types of transactions", "how many transactions"
    ]):

        return (
            "FinCore AI processes 6,362,623 transaction records "
            "covering PAYMENT, DEBIT, CASH_IN, TRANSFER and CASH_OUT."
        )

    # Fraud detection
    elif "fraud" in question:

        return (
            "FinCore AI uses a Bronze, Silver and Gold medallion "
            "architecture. Its Logistic Regression model analyzes "
            "transaction features to estimate fraud probability."
        )

    # General project information
    elif "what is fincore" in question or "about fincore" in question:

        return (
            "FinCore AI is a Financial Intelligence and Fraud "
            "Detection Platform built using Databricks, PySpark, "
            "FastAPI, Streamlit and machine learning."
        )

    # Default response
    else:

        return (
            "Gemini AI is temporarily unavailable. I am running "
            "in local fallback mode. Ask me about FinCore AI, "
            "technology, transactions, fraud detection, architecture "
            "or the ML model."
        )


# Main Gemini function
def ask_gemini(prompt: str):

    try:
        response = client.models.generate_content(
            model="gemini-3.7-flash",
            contents=prompt
        )

        if response.text:
            return response.text

        return local_fallback(prompt)

    except Exception as e:
        print(f"Gemini unavailable: {e}")
        return local_fallback(prompt)
