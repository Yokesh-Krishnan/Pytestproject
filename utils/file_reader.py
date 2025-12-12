import json
from pathlib import Path

def get_project_root() -> Path:
    return Path(__file__).parent.parent

def read_json_file(relative_path):
    full_path = get_project_root() / relative_path
    try:
        with open(full_path, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        raise FileNotFoundError(f"CRITICAL: Test data file not found at: {full_path}")
    except json.JSONDecodeError as e:
        raise Exception(f"CRITICAL: Invalid JSON in {full_path}. Error: {e}")