import os
import json

CONFIG_PATH = os.environ.get("BIZBRICKS_CONFIG_PATH", os.path.join(os.path.dirname(__file__), "config.json"))

DEFAULT_CONFIG = {
    "GOOGLE_CLOUD_PROJECT": "bizbricksclient",
    "GOOGLE_APPLICATION_CREDENTIALS": r"C:\BizBricks.ai\CodeBase\bizbricksclient-623ea533bcff.json",
    "DEFAULT_CLOUDRUN_API_URL": "https://document-processing-service-38231329931.us-central1.run.app",
    "EXCEL_TEMPLATE_PATH": r"C:\BizBricks.ai\CodeBase\ServerCode\biz2BricksAgent\templates\template.xlsx",
    "EXCEL_OUTPUT_PATH": r"C:\BizBricks.ai\CodeBase\ServerCode\biz2BricksAgent\output\output.xlsx",
    "MAPPING_COLLECTION_NAME": "ExcelMapper",
    "RECEIPT_COLLECTION_NAME": "Receipts",
    "JSON_DATA_PATH": r"C:\BizBricks.ai\CodeBase\ServerCode\biz2BricksAgent\data\data.json"
}

def load_config():
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            config = json.load(f)
        for k, v in DEFAULT_CONFIG.items():
            config.setdefault(k, v)
        return config
    return DEFAULT_CONFIG.copy()

CONFIG = load_config()
