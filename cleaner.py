# cleaner.py
import pandas as pd
from pathlib import Path
from utils import parse_time_any, seconds_to_hhmmss

class Cleaner:
    def __init__(self, dedup_keys, time_cols):
        self.dedup_keys = dedup_keys
        self.time_cols = time_cols

    def _load_any(self, path: Path) -> pd.DataFrame:
        suf = path.suffix.lower()
        if suf in {".xlsx", ".xlsm"}:
            return pd.read_excel(path, engine="openpyxl")
        if suf == ".xls":
            # 1) جرّب xls الحقيقي
            try:
                return pd.read_excel(path, engine="xlrd")
            except Exception:
                # 2) fallback: بعض الأنظمة بتحط TSV جوّه ملف .xls
                try:
                    return pd.read_csv(path, sep="\t", encoding="utf-8-sig", engine="python", on_bad_lines="skip")
                except Exception:
                    # 3) محاولة أخيرة: CSV عادي
                    return pd.read_csv(path, encoding="latin-1")
        # ملفات نصية
        try:
            return pd.read_csv(path, encoding="utf-8-sig")
        except UnicodeDecodeError:
            return pd.read_csv(path, encoding="latin-1")

    def normalize_strings(self, df):
        for col in df.columns:
            if pd.api.types.is_string_dtype(df[col]):
                df[col] = df[col].astype(str).str.strip()
        return df

    def run(self, input_path: Path, output_path: Path):
        df = self._load_any(input_path)
        rows_loaded = len(df)
        if rows_loaded == 0:
            raise SystemExit(f"No rows loaded from {input_path}")

        df = self.normalize_strings(df)

        # Normalize time columns (لو موجودة)
        for col in self.time_cols:
            if col in df.columns:
                df[col+"_seconds"] = df[col].apply(parse_time_any)
                df[col+"_hhmmss"] = df[col+"_seconds"].apply(seconds_to_hhmmss)

        # De-dup حسب المفاتيح الموجودة فقط
        keys_present = [c for c in self.dedup_keys if c in df.columns]
        before = len(df)
        if keys_present:
            df = df.drop_duplicates(subset=keys_present, keep="first")
        after = len(df)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(output_path, index=False, encoding="utf-8-sig")

        return {
            "rows_loaded": rows_loaded,
            "rows_after": after,
            "dups_removed": before - after,
            "output": str(output_path)
        }
