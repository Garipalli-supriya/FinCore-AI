import os
from pathlib import Path

from dotenv import load_dotenv
from databricks import sql
project_root = Path(__file__).resolve().parent.parent
load_dotenv(project_root / ".env")
def get_connection():

    hostname = os.getenv("DATABRICKS_SERVER_HOSTNAME")
    http_path = os.getenv("DATABRICKS_HTTP_PATH")
    access_token = os.getenv("DATABRICKS_ACCESS_TOKEN")

    if not all([hostname, http_path, access_token]):
        raise ValueError("Missing Databricks configuration in .env")

    connection = sql.connect(
        server_hostname=hostname,
        http_path=http_path,
        access_token=access_token
    )

    return connection
if __name__ == "__main__":

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM fincore.gold.fraud_kpis
        """)

        result = cursor.fetchone()

        print("FinCore AI - Gold KPI Results")
        print("Total Transactions:", result[0])
        print("Total Transaction Amount:", result[1])
        print("Fraud Transactions:", result[2])
        print("Normal Transactions:", result[3])
        print("Fraud Percentage:", result[4])

        cursor.close()

    except Exception as error:
        print("Query failed:", error)

    finally:
        if connection:
            connection.close()