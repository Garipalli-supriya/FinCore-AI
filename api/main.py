
from pydantic import BaseModel
from api.gemini_client import ask_gemini
from fastapi import FastAPI, HTTPException
from api.databricks_connection import get_connection

app = FastAPI(
    title="FinCore AI API",
    description="Financial Intelligence and Fraud Detection Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to FinCore AI",
        "status": "API is running"
    }


@app.get("/api/v1/fraud/kpis")
def get_fraud_kpis():
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                total_transactions,
                total_transaction_amount,
                total_fraud_transactions,
                total_normal_transactions,
                fraud_percentage
            FROM fincore.gold.autoloader_fraud_kpis
        """)

        result = cursor.fetchone()

        if result is None:
            raise HTTPException(status_code=404, detail="No KPI data found")

        return {
            "total_transactions": result[0],
            "total_transaction_amount": result[1],
            "total_fraud_transactions": result[2],
            "total_normal_transactions": result[3],
            "fraud_percentage": result[4]
        }

    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=500, detail=f"Unable to retrieve fraud KPIs: {str(error)}")
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()


@app.get("/api/v1/fraud/by-type")
def get_fraud_by_type():
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                type,
                total_transactions,
                fraud_transactions,
                normal_transactions,
                fraud_percentage
            FROM fincore.gold.autoloader_fraud_by_type
            ORDER BY fraud_transactions DESC
        """)

        results = cursor.fetchall()

        return [
            {
                "type": row[0],
                "total_transactions": row[1],
                "fraud_transactions": row[2],
                "normal_transactions": row[3],
                "fraud_percentage": row[4]
            }
            for row in results
        ]

    except Exception as error:
        raise HTTPException(status_code=500, detail=f"Unable to retrieve fraud by type: {str(error)}")
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()


@app.get("/api/v1/transactions/trends")
def get_transaction_trends():
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                step,
                total_transactions,
                total_amount,
                fraud_transactions
            FROM fincore.gold.autoloader_transaction_trends
            ORDER BY step
        """)

        results = cursor.fetchall()

        return [
            {
                "step": row[0],
                "total_transactions": row[1],
                "total_amount": row[2],
                "fraud_transactions": row[3]
            }
            for row in results
        ]

    except Exception as error:
        raise HTTPException(status_code=500, detail=f"Unable to retrieve transaction trends: {str(error)}")
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()


@app.get("/api/v1/fraud/trends")
def get_fraud_trends():
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                step,
                total_transactions,
                fraud_transactions,
                fraud_percentage
            FROM fincore.gold.autoloader_fraud_trends
            ORDER BY fraud_percentage DESC
        """)

        results = cursor.fetchall()

        return [
            {
                "step": row[0],
                "total_transactions": row[1],
                "fraud_transactions": row[2],
                "fraud_percentage": row[3]
            }
            for row in results
        ]

    except Exception as error:
        raise HTTPException(status_code=500, detail=f"Unable to retrieve fraud trends: {str(error)}")
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()


@app.get("/api/v1/fraud/amount-analysis")
def get_fraud_amount_analysis():
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                CASE
                    WHEN transaction_status = 'Fraud' THEN 1
                    ELSE 0
                END AS is_fraud,
                total_transactions,
                total_amount,
                average_amount,
                average_amount AS mean_transaction_value
            FROM fincore.gold.autoloader_fraud_amount_analysis
            ORDER BY is_fraud
        """)

        results = cursor.fetchall()

        return [
            {
                "is_fraud": row[0],
                "total_transactions": row[1],
                "total_amount": row[2],
                "average_amount": row[3],
                "mean_transaction_value": row[4]
            }
            for row in results
        ]

    except Exception as error:
        raise HTTPException(status_code=500, detail=f"Unable to retrieve fraud amount analysis: {str(error)}")
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()


@app.get("/api/v1/fraud/amount-by-type")
def get_fraud_amount_by_type():
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                type,
                fraud_transactions AS fraud_count,
                total_fraud_amount,
                average_fraud_amount,
                maximum_fraud_amount,
                minimum_fraud_amount
            FROM fincore.gold.autoloader_fraud_amount_by_type
            ORDER BY total_fraud_amount DESC
        """)

        results = cursor.fetchall()

        return [
            {
                "type": row[0],
                "fraud_count": row[1],
                "total_fraud_amount": row[2],
                "average_fraud_amount": row[3],
                "maximum_fraud_amount": row[4],
                "minimum_fraud_amount": row[5]
            }
            for row in results
        ]

    except Exception as error:
        raise HTTPException(status_code=500, detail=f"Unable to retrieve fraud amount by type: {str(error)}")
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()
@app.get("/api/v1/fraud/ml-predictions")
def get_ml_predictions():
    query = """
        SELECT
            predicted_label,
            COUNT(*) AS total_transactions,
            ROUND(AVG(fraud_probability), 4) AS avg_fraud_probability
        FROM fincore.gold.fraud_model_predictions
        GROUP BY predicted_label
        ORDER BY predicted_label DESC
    """

    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(query)
                columns = [column[0] for column in cursor.description]
                return [
                    dict(zip(columns, row))
                    for row in cursor.fetchall()
                ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

class ChatRequest(BaseModel):
    question: str


@app.post("/api/v1/chat")
def fincore_chat(request: ChatRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    prompt = f"""
    You are FinCore AI, an intelligent financial fraud detection assistant.

    Explain financial fraud detection, transaction analytics,
    machine learning predictions, and project concepts
    in simple beginner-friendly language.

    Do not invent actual transaction statistics.

    User question: {request.question}
    """

    try:
        answer = ask_gemini(prompt)

        return {
            "question": request.question,
            "answer": answer
        }

    except Exception as e:
        raise HTTPException(
            status_code=502,
            detail=f"AI service error: {str(e)}"
        )

