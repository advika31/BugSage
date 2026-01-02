# /scripts/build_dataset.py

import pandas as pd
import ast
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

FILES_CSV = BASE_DIR / "data" / "processed" / "files.csv"
OUTPUT_CSV = BASE_DIR / "data" / "processed" / "features.csv"


def count_loc(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return len(f.readlines())
    except Exception as e:
        return 0


def count_functions(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            tree = ast.parse(f.read())
        return sum(isinstance(node, ast.FunctionDef) for node in ast.walk(tree))
    except Exception as e:
        return 0


if __name__ == "__main__":
    print("Reading from:", FILES_CSV)

    df = pd.read_csv(FILES_CSV)

    df["loc"] = df["file_path"].apply(count_loc)
    df["num_functions"] = df["file_path"].apply(count_functions)

    df.to_csv(OUTPUT_CSV, index=False)

    print("Saved features to:", OUTPUT_CSV)
    print(df.head())
