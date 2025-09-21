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
    #test_firestore_insert()
    #test_firestore_select()
    test_populate_excel()
    #test_get_agents_list()
