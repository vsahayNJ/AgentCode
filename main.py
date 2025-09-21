from ExcelUtil import extract_source_target_field_from_collection, create_hybrid_search_prompt_from_sources, call_hybrid_search_and_get_json, populate_excel_from_json_with_mapping
import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from DBExtractorUtil import firestore_select,firestore_insert
def main():
    
    """
    # Example: Insert a collection of documents into Firestore
    from cloudrun_api_util import firestore_insert
    insert_collection = 'ExcelMapper'
    insert_data_collection = [
        {'AgentId': 'A001', 'OrgId': 'Org001', 'SourceField': 'Order Date', 'TargetField': 'InvoiceDate'},
        {'AgentId': 'A001', 'OrgId': 'Org001', 'SourceField': 'Quantity', 'TargetField': 'ItemQuantity'},
        {'AgentId': 'A001', 'OrgId': 'Org001', 'SourceField': 'Price', 'TargetField': 'ItemRate'}
    ]
    doc_refs = firestore_insert(insert_collection, insert_data_collection)
    print(f"Inserted documents into Firestore: {doc_refs}")

 
    # Extract 'source' field values from the collection
    source_collection = extract_source_target_field_from_collection(results)
    print("Extracted 'source' field values:")
    print(source_collection)


    # Create hybrid search prompt
    prompt = create_hybrid_search_prompt_from_sources(source_collection)
    print("Hybrid search prompt:")
    print(prompt)

    # Call hybrid search and get JSON
    source_document = "IMG_4695.JPEG"


    json_result = call_hybrid_search_and_get_json(prompt, source_document)
    print("Hybrid search JSON result:")
    print(json_result)

   



   
  
    # Define the path to the Excel template and the output file
    template_path = "C:\\BizBricks.ai\\Sample File Kwality\\Invoice Template.xlsx"  # Replace with your actual template path
    output_path = "C:\\BizBricks.ai\\Sample File Kwality\\Invoice TemplateVal.xlsx"  # Output file path
    filters = 'AgentId == A001 , OrgId == Org001'
    source_document = "IMG_4695.JPEG"
    OrgId='Org001'
    AgentId='A001'
    # Populate the Excel file with the JSON data using the provided mapping
    excel_result = populate_excel_from_json_with_mapping(OrgId, AgentId, source_document)
    print(f"Excel file populated and saved to: {excel_result}")

    # Print the location of the populated Excel file
    print(f"Excel file populated and saved to: {excel_result}")

     # Example mapping collection (replace with your actual mapping)
       
    #Example: select all documents for OrgId and AgentId
    OrgId = 'Org001'
    AgentId = 'A001'
    results = firestore_select(OrgId, AgentId)
    print("Firestore select results:")
    for doc in results:
        print(doc)

    
  
    insert_data_collection = [
        {'AgentId': 'A003', 'OrgId': 'Org001', 'SourceField': 'Order Date', 'TargetField': 'InvoiceDate'},
        {'AgentId': 'A003', 'OrgId': 'Org001', 'SourceField': 'Quantity', 'TargetField': 'ItemQuantity'},
        {'AgentId': 'A003', 'OrgId': 'Org001', 'SourceField': 'Price', 'TargetField': 'ItemRate'}
    ]
    doc_refs = firestore_insert(insert_data_collection)
    print(f"Inserted documents into Firestore: {doc_refs}")
    """
    source_document = "IMG_4695.JPEG"
    OrgId='Org001'
    AgentId='A001'
    # Populate the Excel file with the JSON data using the provided mapping
    excel_result = populate_excel_from_json_with_mapping(OrgId, AgentId, source_document)
if __name__ == "__main__":
    main()