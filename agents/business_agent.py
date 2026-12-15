from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
import os

def create_project_client():

    connection_string = os.getenv(
        "PROJECT_CONNECTION_STRING"
    )

    project = AIProjectClient.from_connection_string(
        credential=DefaultAzureCredential(),
        conn_str=connection_string
    )

    return project