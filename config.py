from pathlib import Path

# مسارات أساسية
BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"

# مفاتيح الدوبلكيت
DEDUP_KEYS = ["Date", "Skill", "Time"]

# الأعمدة اللي ممكن تحتاج Normalize للوقت
TIME_COLS = ["Time"]

