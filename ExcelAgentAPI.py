from DBExtractorUtil import get_unique_agent_ids_for_org
from flask import Flask, request, jsonify
from flask_cors import CORS
from DBExtractorUtil import firestore_insert, firestore_select, getSearchResults
from ExcelUtil import populate_excel_from_json_with_mapping

app = Flask(__name__)
CORS(app)

@app.route('/firestore/insert', methods=['POST'])
def api_firestore_insert():
    print(f"Initializing firestore_insert API ")
    data = request.json
    print(f"api_firestore_insert called with data: {data}")
    document = data.get('document')
    doc_ref = firestore_insert(document)
    return jsonify({'doc_ref': str(doc_ref)})

@app.route('/firestore/getAgentsList', methods=['POST'])
def getAgentsList():
    data = request.get_json()
    Org_Id = data.get('Org_Id')
    if not Org_Id:
        return jsonify({'error': 'Org_Id is required'}), 400
    agent_ids = get_unique_agent_ids_for_org(Org_Id)
    print(f"Unique agent_ids for Org_Id {Org_Id}: {agent_ids}")
    return jsonify({'agent_ids': agent_ids})

@app.route('/firestore/select', methods=['POST'])
def api_firestore_select():
    data = request.json
    Org_Id = data.get('Org_Id')
    Agent_Id = data.get('Agent_Id')
    if not Org_Id or not Agent_Id:
        return jsonify({'error': 'Org_Id and Agent_Id are required'}), 400
    results = firestore_select(Org_Id, Agent_Id)
    print(f"firestore_select results: {results}")
    return jsonify({'results': results})

@app.route('/populate_excel', methods=['POST'])
def api_populate_excel():
    """
    Expects JSON body with:
    {
        "Org_Id": "<org_id>",
        "Agent_Id": "<agent_id>",
        "file_name": "<source_file_name>"
    }
    Returns: JSON with output Excel file path or error message.
    """
    data = request.get_json()
    print(f"api_populate_excel called with data: {data}")
    org_id = data.get("Org_Id")
    agent_id = data.get("Agent_Id")
    file_name = data.get("file_name")
    if not org_id or not agent_id or not file_name:
        return jsonify({"error": "Org_Id, Agent_Id, and file_name are required"}), 400
    try:
        output_path = populate_excel_from_json_with_mapping(org_id, agent_id, file_name)
        return jsonify({"output_path": output_path})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
