# app/forms.py
def safe_int(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None

def safe_decimal(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0

def safe_str(v):
    if v is None:
        return ''
    return str(v).strip()
