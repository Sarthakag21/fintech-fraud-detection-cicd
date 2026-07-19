from azure.storage.filedatalake import DataLakeServiceClient
from config import EVENT_HUB_CONN_STR, EVENT_HUB_NAME
import os

# ======================================================
# Azure Storage Configuration
# ======================================================

ACCOUNT_NAME = EVENT_HUB_NAME
ACCOUNT_KEY = EVENT_HUB_CONN_STR
FILE_SYSTEM = "dashboard"
DIRECTORY = "gold_latest"

LOCAL_FILE = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "gold_latest.csv"
)

# ======================================================
# Connect to ADLS
# ======================================================

service_client = DataLakeServiceClient(
    account_url=f"https://{ACCOUNT_NAME}.dfs.core.windows.net",
    credential=ACCOUNT_KEY
)

filesystem_client = service_client.get_file_system_client(FILE_SYSTEM)
directory_client = filesystem_client.get_directory_client(DIRECTORY)

# ======================================================
# Find Spark CSV file
# ======================================================

paths = directory_client.get_paths()
csv_file = None

for path in paths:
    filename = os.path.basename(path.name)
    if filename.startswith("part-") and filename.endswith(".csv"):
        csv_file = filename
        break

if csv_file is None:
    raise Exception("No CSV file found inside gold_latest folder.")

print(f"Found file : {csv_file}")

# ======================================================
# Download CSV
# ======================================================

file_client = filesystem_client.get_file_client(
    f"{DIRECTORY}/{csv_file}"
)

download = file_client.download_file()
os.makedirs(os.path.dirname(LOCAL_FILE), exist_ok=True)

with open(LOCAL_FILE, "wb") as f:
    f.write(download.readall())

print(f"Downloaded successfully -> {LOCAL_FILE}")