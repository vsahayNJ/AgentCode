def generate_signed_url(gcs_path):
    """
    Generates a signed (authenticated) URL for a GCS path (gs://bucket/blob).
    Args:
        gcs_path (str): The GCS path, e.g., 'gs://my-bucket/myfile.xlsx'
        expiration (int): Expiration time in seconds (default: 1 hour)
    Returns:
        str: Signed URL for accessing the file
    """
    from datetime import timedelta
    if not gcs_path.startswith('gs://'):
        raise ValueError("gcs_path must start with 'gs://'")
    from google.cloud import storage
    path = gcs_path[5:]
    bucket_name, blob_name = path.split('/', 1)
    client = storage.Client()
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(blob_name)
    url = blob.generate_signed_url(expiration=timedelta(minutes=5))
    return url

def save_wb_to_gcs(wb, output_path):
    """
    Saves an openpyxl workbook to a Google Cloud Storage bucket at the given gs:// path.
    Args:
        wb: openpyxl Workbook object.
        output_path: str, GCS path like 'gs://bucket_name/path/to/file.xlsx'.
    Returns:
        str: The GCS path where the file was saved.
    """
    from google.cloud import storage
    import io
    if not output_path.startswith('gs://'):
        raise ValueError("output_path must be a GCS path starting with 'gs://'")
    # Parse bucket and blob name
    path = output_path[5:]
    bucket_name, blob_name = path.split('/', 1)
    # Save workbook to bytes buffer
    buffer = io.BytesIO()
    wb.save(buffer)
    buffer.seek(0)
    # Upload to GCS
    client = storage.Client()
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(blob_name)
    blob.upload_from_file(buffer, content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    return output_path

def map_json_keys_to_targetfields(json_data, mapping_collection):
    """
    Returns a new dict with keys replaced by mapping Targetfield for each Sourcefield found in json_data.
    mapping_collection: list of dicts with 'Sourcefield' and 'Targetfield' keys.
    """
    if not isinstance(json_data, dict):
        raise ValueError("json_data must be a dict")
    mapped = {}
    from config import CONFIG
    for m in mapping_collection:
        if isinstance(m, dict):
            source_field = m.get('Sourcefield')
            target_field = m.get('Targetfield')
        elif isinstance(m, (list, tuple)) and len(m) == 2:
            source_field, target_field = m
        else:
            continue
        if not source_field or not target_field:
            continue
        if source_field in json_data:
            mapped[target_field] = json_data[source_field]
    return mapped
import openpyxl
from config import CONFIG

def populate_excel_from_json_with_mapping(Org_Id,Agent_Id, file_name):
    """
    Populates an Excel file from Firestore data using hybrid search and mapping.
    Steps:
        template_path = CONFIG["EXCEL_TEMPLATE_PATH"]
        output_path = CONFIG["EXCEL_OUTPUT_PATH"]
        3. Creates a hybrid search prompt from the source collection.
        4. Calls hybrid search to get the JSON result using file_name as the source document.
        5. Populates the Excel file with the JSON data.
    Args:
        filter_string (str): Firestore filter string.
        file_name (str): The file name to use as the source document for hybrid search.
        template_path (str): Path to the Excel template file.
        output_path (str): Path to save the populated Excel file.
    Returns:
        str: Path to the populated Excel file.
    """
    
    template_path = CONFIG["EXCEL_TEMPLATE_PATH"]
    output_path = CONFIG["EXCEL_OUTPUT_PATH"]
    import os
    from DBExtractorUtil import firestore_select
    from DBExtractorUtil import getAgentFileInfo
  
    results = firestore_select(Org_Id,Agent_Id)
    
    if not results:
        raise ValueError("No Firestore results found for the given filter and collection.")
    # Step 2: Extract source/target fields
    source_collection = extract_source_target_field_from_collection(results)
    if not source_collection:
        raise ValueError("No source/target fields extracted from Firestore results.")
    # Step 3: Create hybrid search prompt
    prompt = create_hybrid_search_prompt_from_sources(source_collection)
    # Step 4: Call hybrid search to get JSON result
    json_result = call_hybrid_search_and_get_json(prompt, file_name)
    if not json_result:
        raise ValueError("Hybrid search did not return any JSON result.")
    # Step 5: Populate Excel with JSON result
    import openpyxl
    
    agent_fileinfo = getAgentFileInfo(Org_Id, Agent_Id)
    if not agent_fileinfo or not isinstance(agent_fileinfo, dict):
        raise ValueError("Could not retrieve agent file info.")
    bucket_name = agent_fileinfo.get("bucketname")
    template_file_path = agent_fileinfo.get("templatefilepath")
    outputFilePath = agent_fileinfo.get("outputFilePath")
 
    if bucket_name and outputFilePath:
        output_path = f"gs://{bucket_name}/{outputFilePath.lstrip('/')}"
        template_path = output_path
    # Set template_path as gs://<bucket_name>/<template_file_path> if both present
    elif bucket_name and template_file_path:
        template_path = f"gs://{bucket_name}/{template_file_path.lstrip('/')}"
    elif template_file_path:
        template_path = template_file_path

    # Load workbook from GCS if needed
    if template_path.startswith('gs://'):
        from google.cloud import storage
        import io
        path = template_path[5:]
        bucket_name, blob_name = path.split('/', 1)
        client = storage.Client()
        bucket = client.bucket(bucket_name)
        blob = bucket.blob(blob_name)
        buffer = io.BytesIO()
        blob.download_to_file(buffer)
        buffer.seek(0)
        wb = openpyxl.load_workbook(buffer)
    else:
        wb = openpyxl.load_workbook(template_path)
    # open template file with the one retrieved from fire store call above
    ws = wb.active
    headers = [cell.value for cell in ws[1]]
    # Do not clear existing rows; always append new records
    def extract_rows_from_json(data, headers):
        rows = []
        for key, value in data.items():
            if isinstance(value, list):
                for item in value:
                    if isinstance(item, dict):
                        row = [item.get(header, "") if header in item else data.get(header, "") for header in headers]
                        rows.append(row)
            elif isinstance(value, dict):
                rows.extend(extract_rows_from_json(value, headers))
        if not rows:
            row = [data.get(header, "") for header in headers]
            rows.append(row)
        return rows
    if isinstance(json_result, dict):
        data_rows = [json_result]
    elif isinstance(json_result, list):
        data_rows = json_result
    else:
        raise ValueError("Hybrid search JSON result must be a dict or list of dicts")
    for data in data_rows:
        rows = extract_rows_from_json(data, headers)
        for row in rows:
            ws.append(row)
    # Save the populated workbook to GCS if output_path is a GCS path
    if output_path.startswith('gs://'):
        save_wb_to_gcs(wb, output_path)
        # Return signed URL for GCS file
        return generate_signed_url(output_path)
    else:
        wb.save(output_path)
        return output_path
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from DBExtractorUtil import getSearchResults



def call_hybrid_search_and_get_json(prompt, source_document, api_key=None):
    """
    Calls getSearchResults from util with the given prompt and source document, returns the JSON result.
    """
    result = getSearchResults(prompt, source_document)
    import json
    # If result is a string, try to parse as JSON
    if isinstance(result, str):
        try:
            result = json.loads(result)
        except Exception:
            return result
    # Extract only the first answer section
    answer_json = None
    if isinstance(result, dict):
        # Prefer 'best_result'['answer'] if present
        best = result.get('best_result', {})
        answer_str = best.get('answer', '')
        if answer_str:
            # Remove code block markers
            if answer_str.startswith('```json'):
                answer_str = answer_str[len('```json'):]
            if answer_str.endswith('```'):
                answer_str = answer_str[:-3]
            answer_str = answer_str.strip()
            try:
                answer_json = json.loads(answer_str)
            except Exception:
                answer_json = answer_str
    return answer_json if answer_json is not None else result
def create_hybrid_search_prompt_from_sources(source_fields):
    """
    Takes a list of source field values and (optionally) a query string, and creates a prompt for hybrid search.
    Returns the prompt string.
    """
    # If source_fields is a mapping collection, concatenate 'Sourcefield As Targetfield'
    if source_fields and isinstance(source_fields[0], dict) and 'Sourcefield' in source_fields[0] and 'Targetfield' in source_fields[0]:
        sources_str = ', '.join(f"{m['Sourcefield']} As {m['Targetfield']}" for m in source_fields)
    else:
        sources_str = ', '.join(str(s) for s in source_fields)
    prompt = (
            f"You are an expert in extracting key fields from document.\n"
            f"Can you extract {sources_str} from the document.\n"
            f"Return ONLY a JSON structure."      
            )
    return prompt

def extract_source_target_field_from_collection(collection):
    """
    Takes a collection (list of dicts or Firestore documents) and extracts the 'source' and 'target' fields from each item.
    Returns a list of dictionaries with 'source' and 'target' keys.
    """
    mapping_collection = []
    for doc in collection:
        # If doc is a Firestore DocumentSnapshot, use .to_dict()
        if hasattr(doc, 'to_dict'):
            doc = doc.to_dict()
        if isinstance(doc, dict):
            source = doc.get('SourceField')
            target = doc.get('TargetField')
            if source is not None and target is not None:
                mapping_collection.append({'Sourcefield': source, 'Targetfield': target})
    return mapping_collection
