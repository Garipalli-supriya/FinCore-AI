
import os
from dotenv import load_dotenv

# Load values from the .env file
load_dotenv()

# Read Databricks configuration
hostname = os.getenv("DATABRICKS_SERVER_HOSTNAME")
http_path = os.getenv("DATABRICKS_HTTP_PATH")
access_token = os.getenv("DATABRICKS_ACCESS_TOKEN")

# Check whether values are available
print("Hostname loaded:", bool(hostname))
print("HTTP path loaded:", bool(http_path))
print("Access token loaded:", bool(access_token))
