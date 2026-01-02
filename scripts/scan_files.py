# /scripts/scan_files.py

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

REPO_PATH = os.path.join(BASE_DIR, "..", "data", "raw", "requests")
OUTPUT_PATH = os.path.join(BASE_DIR, "..", "data", "processed", "files.csv")

def scan_python_files(repo_path):
    py_files = []

    for root, _, files in os.walk(repo_path):
        for file in files:
            if file.endswith(".py") and "tests" not in root:
                py_files.append(os.path.join(root, file))

    return py_files


if __name__ == "__main__":
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    print("Scanning repo at:", os.path.abspath(REPO_PATH)) 

    files = scan_python_files(REPO_PATH)

    df = pd.DataFrame({"file_path": files})
    df.to_csv(OUTPUT_PATH, index=False)

    print(f"Found {len(files)} Python files")
