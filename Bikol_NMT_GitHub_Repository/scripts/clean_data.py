import argparse
import re
import pandas as pd

COLUMNS = ["English", "Bato", "Caramoran"]

def clean(value):
    if pd.isna(value):
        return ""
    return re.sub(r"\s+", " ", str(value).replace("\u00a0", " ").strip())

def clean_corpus(input_path, output_path):
    frame = pd.read_excel(input_path) if input_path.lower().endswith((".xlsx", ".xls")) else pd.read_csv(input_path)
    missing = [column for column in COLUMNS if column not in frame.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    frame = frame[COLUMNS].copy()
    for column in COLUMNS:
        frame[column] = frame[column].map(clean)
    before = len(frame)
    frame = frame[(frame[COLUMNS] != "").all(axis=1)].drop_duplicates().reset_index(drop=True)
    frame.to_csv(output_path, index=False, encoding="utf-8")
    print(f"Rows before cleaning: {before}")
    print(f"Rows after cleaning:  {len(frame)}")
    print(f"Rows removed:         {before - len(frame)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Clean the English-Bato-Caramoran parallel corpus.")
    parser.add_argument("--input", required=True, help="Input .csv, .xlsx, or .xls file")
    parser.add_argument("--output", default="data/cleaned_parallel_corpus.csv")
    args = parser.parse_args()
    clean_corpus(args.input, args.output)
