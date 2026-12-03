import csv

def summarize_esmini_csv(csv_path: str) -> None:
    with open(csv_path, newline="") as f:
        lines = [ln for ln in f if not ln.startswith("#") and ln.strip()]
    reader = csv.DictReader(lines, skipinitialspace=True)
    print("Columns:", reader.fieldnames)
    rows = list(reader)
    print("Total logged rows:", len(rows))
    if rows:
        print("First row:", rows[0])
        print("Last row:", rows[-1])

if __name__ == "__main__":
    summarize_esmini_csv("artifacts/cut_in_50hz.csv")
