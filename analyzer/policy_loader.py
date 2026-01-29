import json
import os

def load_policy(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Policy file not found: {file_path}")
    
    with open(file_path, "r") as f:
        return json.load(f)