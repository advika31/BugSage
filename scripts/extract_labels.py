# /scripts/extract_labels.py

import subprocess
import pandas as pd
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
REPO_PATH = BASE_DIR / "data" / "raw" / "requests"
FEATURES_CSV = BASE_DIR / "data" / "processed" / "features.csv"
OUTPUT_CSV = BASE_DIR / "data" / "processed" / "dataset.csv"

BUG_KEYWORDS = re.compile(r"\b(fix|bug|error|issue|crash|resolve|patch)\b", re.I)


def get_buggy_files():
    cmd_commits = [
        "git", "log",
        "--grep=fix",
        "--grep=bug",
        "--grep=error",
        "--grep=issue",
        "--grep=crash",
        "--grep=resolve",
        "--grep=patch",
        "--pretty=format:%H"
    ]

    commit_result = subprocess.run(
        cmd_commits,
        cwd=REPO_PATH,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    commit_hashes = commit_result.stdout.splitlines()

    buggy_files = set()

    for commit in commit_hashes:
        cmd_files = ["git", "show", "--name-only", "--pretty=format:", commit]

        file_result = subprocess.run(
            cmd_files,
            cwd=REPO_PATH,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        for line in file_result.stdout.splitlines():
            if line.endswith(".py"):
                buggy_files.add(line.strip())

    return buggy_files

if __name__ == "__main__":
    buggy_files = get_buggy_files()

    df = pd.read_csv(FEATURES_CSV)

    df["label"] = df["file_path"].apply(
        lambda x: 1 if str(Path(x).resolve().relative_to(REPO_PATH.resolve())).replace("\\", "/") in buggy_files else 0
    )

    df.to_csv(OUTPUT_CSV, index=False)

    print(df["label"].value_counts())
