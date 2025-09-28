def test_populate_excel_from_json_with_mapping_direct():
    """
    Directly tests populate_excel_from_json_with_mapping with sample Org_Id, Agent_Id, and file_name.
    Prints the output path or error.
    """
    from ExcelUtil import populate_excel_from_json_with_mapping
    Org_Id = '001'  # Adjust as needed for your test data
    Agent_Id = 'RasoiAgent'  # Adjust as needed for your test data
    file_name = 'IMG_4699.JPEG'  # Adjust as needed for your test data
    try:
        output_path = populate_excel_from_json_with_mapping(Org_Id, Agent_Id, file_name)
        print('Excel populated and saved to:', output_path)
    except Exception as e:
        print('Error in populate_excel_from_json_with_mapping:', e)
from urllib import response


def test_insertAgentinfoAndfile_direct():
    from DBExtractorUtil import insertAgentinfoAndfile
    metadata = {
        'AgentId': 'A100',
        'OrgId': 'Org001',
        'TemplatePath': 'exceltemplate3/Pick Report Template.xlsx',
        'bucketname': 'kwalityfoods'
    }
    file_path = 'C:\\BizBricks.ai\\Sample File Kwality\\Pick Report Template Val.xlsx'  # Make sure this file exists in your project directory
    with open(file_path, 'rb') as f:
        file_blob = f.read()
    result = insertAgentinfoAndfile(metadata, file_blob=file_blob)
    print('Direct Insert Agent Info and File:', result)

def test_insert_agentinfo_and_file():
    import json
    url = f'{BASE_URL}/firestore/insertagentinfoandfile'
    metadata = {
        'AgentId': 'AG200',
        'OrgId': 'Org001',
        'TemplatePath': 'exceltemplate3/Pick Report Template.xlsx',
        'OutputPath' : 'populatedFiles/Pick Report Output.xlsx',
        'bucketname': 'kwalityfoods'
    }
    # Use a small local file for testing
    file_path = 'C:\\BizBricks.ai\\Sample File Kwality\\Pick Report Template Val.xlsx'  # Make sure this file exists in your project directory
    with open(file_path, 'rb') as f:
        files = {
            'metadata': (None, json.dumps(metadata), 'application/json'),
            'file': (file_path, f, 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        }
        response = requests.post(url, files=files)
        print('Status code:', response.status_code)
        print('Raw response:', response.text)
        
def test_insert_agent_info():
    url = f'{BASE_URL}/firestore/insertagentinfo'
    payload = {
        'AgentId': 'A100',
        'OrgId': 'Org001',
        'TemplatePath': 'exceltemplate/Pick Report Template.xlsx',
        'bucketname': 'kwalityfoods'
    }
    response = requests.post(url, json=payload)
    print('Insert Agent Metadata:', response.json())
def test_get_agents_list():
    url = f'{BASE_URL}/firestore/getAgentsList'
    payload = {
        'Org_Id': 'Org001'
    }
    response = requests.post(url, json=payload)
    print('Unique Agent Ids:', response.json())
import requests

BASE_URL = 'http://127.0.0.1:5000'

def test_firestore_insert():
    url = f'{BASE_URL}/firestore/insert'
    payload ={'document': 
[
{'Agent_Id': 'RasoiAgent', 'Org_Id': '001', 'SourceField': 'Company Name', 'TargetField': '*Customer'}, 
{'Agent_Id': 'RasoiAgent', 'Org_Id': '001', 'SourceField': 'Address', 'TargetField': 'Shipping address'}, 
{'Agent_Id': 'RasoiAgent', 'Org_Id': '001', 'SourceField': 'Quantity (QTY.)', 'TargetField': 'ItemQuantity'}
]
}
    response = requests.post(url, json=payload)
    print('Insert:', response.json())

def test_firestore_select():
    url = f'{BASE_URL}/firestore/select'
    payload = {
        'Org_Id': 'Org001',
        'Agent_Id': 'ALL'
    }
    response = requests.post(url, json=payload)
    print('Select:', response.json())


def test_populate_excel():
    url = f'{BASE_URL}/populate_excel'
    payload = {
        'Org_Id': '001',
        'Agent_Id': 'PickRptAgent',
        'file_name': 'Pick Report Apr 23.pdf'
    }
    response = requests.post(url, json=payload)
    print('Populate Excel:', response.json())

if __name__ == '__main__':
    #test_insertAgentinfoAndfile_direct()
    #test_firestore_insert()
    #test_firestore_select()
    #test_populate_excel()
    #test_get_agents_list()
    #test_insert_agent_info()
    #test_insert_agentinfo_and_file()
    test_populate_excel_from_json_with_mapping_direct()
