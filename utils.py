from datetime import datetime
from typing import Optional

def parse_time_any(val: object) -> Optional[int]:
    """يحاول يحول أي شكل للوقت → ثواني من اليوم"""
    if val is None:
        return None
    s = str(val).strip()
    if s == "" or s.lower() in {"nan", "none", "null"}:
        return None
    try:
        x = float(s.replace(",", "."))
        if 0 <= x < 1:
            return int(round(x * 24 * 3600))
        elif 1 <= x < 24:
            h = int(x)
            m = int((x * 60) - (h * 60))
            sec = int((x * 3600) - (h * 3600) - (m * 60))
            return h*3600 + m*60 + sec
        elif 24 <= x < 1440:
            return int(x) * 60
        else:
            return int(x)
    except:
        pass
    for fmt in ("%H:%M:%S", "%H:%M", "%I:%M %p"):
        try:
            dt = datetime.strptime(s, fmt)
            return dt.hour*3600 + dt.minute*60 + dt.second
        except:
            continue
    return None

def seconds_to_hhmmss(seconds: Optional[int]) -> Optional[str]:
    if seconds is None:
        return None
    seconds = int(seconds) % (24*3600)
    h = seconds // 3600
    m = (seconds % 3600) // 60
    s = seconds % 60
    return f"{h:02d}:{m:02d}:{s:02d}"
