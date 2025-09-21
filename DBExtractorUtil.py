def get_unique_agent_ids_for_org(OrgId):
    """
    Returns a list of unique AgentIds for the given OrgId from the Firestore collection.
    Args:
        OrgId (str): Organization ID to filter.
    Returns:
        list: List of unique AgentIds (strings).
    """
    client = init_firestore()
    collection_name = CONFIG["MAPPING_COLLECTION_NAME"]
    collection_ref = client.collection(collection_name)
    query = collection_ref.where("Org_Id", "==", OrgId)
    docs = query.stream()
    agent_ids = set()
    for doc in docs:
        data = doc.to_dict()
        agent_id = data.get("Agent_Id")
        if agent_id:
            agent_ids.add(agent_id)
    return list(agent_ids)
from google.cloud import firestore
from config import CONFIG
import os

# Firestore utility functions
def init_firestore():
    """
    Initializes and returns a Firestore client using environment variables for project id and credentials path.
    Returns:
        firestore.Client: Firestore client instance.
    """
    project_id = os.environ.get("GOOGLE_CLOUD_PROJECT") or CONFIG["GOOGLE_CLOUD_PROJECT"]
    credentials_path = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS") or CONFIG["GOOGLE_APPLICATION_CREDENTIALS"]
    if credentials_path:
        if project_id:
            return firestore.Client.from_service_account_json(credentials_path, project=project_id)
        else:
            return firestore.Client.from_service_account_json(credentials_path)
    raise RuntimeError("No Firestore credentials found: set GOOGLE_APPLICATION_CREDENTIALS and optionally GOOGLE_CLOUD_PROJECT environment variables, or check config values.")

from config import CONFIG

def firestore_insert(data):
    print(f"firestore_insert called with data: {data}")
    """
    Inserts data into the configured Firestore collection.
    Args:
        data (dict or list): Document or list of documents to insert.
    Returns:
        list: List of inserted document references or a single reference.
    """
    client = init_firestore()
    collection_name = CONFIG["MAPPING_COLLECTION_NAME"]
    collection_ref = client.collection(collection_name)
    doc_refs = []
    if isinstance(data, list):
        for item in data:
            doc_ref = collection_ref.add(item)
            doc_refs.append(doc_ref)
        return doc_refs
    else:
        doc_ref = collection_ref.add(data)
        return doc_ref

from config import CONFIG

def firestore_select(OrgId, AgentId):
    """
    Selects documents from the configured Firestore collection filtered by OrgId and AgentId.
    Args:
        OrgId (str): Organization ID to filter.
        AgentId (str): Agent ID to filter.
    Returns:
        list: List of document dicts.
    """
    client = init_firestore()
    collection_name = CONFIG["MAPPING_COLLECTION_NAME"]
    collection_ref = client.collection(collection_name)
    if AgentId == "ALL":
        query = collection_ref.where("Org_Id", "==", OrgId)
    else:
        query = collection_ref.where("Org_Id", "==", OrgId).where("Agent_Id", "==", AgentId)
    docs = query.stream()
    return [doc.to_dict() for doc in docs]
#
# Function to call /hybirdSearch/ endpoint
def getSearchResults(query, filename):
    """
    Calls the /hybirdSearch/ endpoint on the Cloud Run API with the given query and filename.
    Returns the JSON/text response from the API.
    """
    url = os.environ.get("CLOUDRUN_API_URL", CONFIG["DEFAULT_CLOUDRUN_API_URL"]) + "/hybridsearch/"
    payload = {
        'query': query,
        'source_document': filename
    }
    response = requests.post(url, json=payload)
    response.raise_for_status()
    return response.json() if 'application/json' in response.headers.get('Content-Type', '') else response.text
import requests



