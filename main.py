import os
from pathlib import Path
from config import INPUT_DIR, OUTPUT_DIR, DEDUP_KEYS, TIME_COLS
from cleaner import Cleaner

def main():
    cleaner = Cleaner(DEDUP_KEYS, TIME_COLS)
    INPUT_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)

    for file in INPUT_DIR.iterdir():
        if file.suffix.lower() in [".csv", ".xlsx", ".xls"]:
            print(f"🔄 Processing {file.name}...")
            result = cleaner.run(file, OUTPUT_DIR / f"{file.stem}_clean.csv")
            print(f"✅ Done: {result}")

if __name__ == "__main__":
    main()
