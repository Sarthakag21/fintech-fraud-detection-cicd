import json
from datetime import datetime
from azure.storage.filedatalake import DataLakeServiceClient
from config import EVENT_HUB_CONN_STR, EVENT_HUB_NAME, FILE_SYSTEM_NAME, DIRECTORY_NAME

def save_transaction(transaction):
    account_url = f"https://{EVENT_HUB_NAME}.dfs.core.windows.net"

    service_client = DataLakeServiceClient(
        account_url=account_url,
        credential=EVENT_HUB_CONN_STR
    )

    file_system_client = service_client.get_file_system_client(FILE_SYSTEM_NAME)
    directory_client = file_system_client.get_directory_client(DIRECTORY_NAME)
    file_name = f"txn_{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}.json"
    file_client = directory_client.create_file(file_name)
    data = json.dumps(transaction)
    file_client.append_data(data=data, offset=0, length=len(data))
    file_client.flush_data(len(data))
    print(f"Uploaded: {file_name}")