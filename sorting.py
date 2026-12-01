import csv
from pathlib import Path
DATA_FILE = Path(__file__).resolve().parent / "data" / "parcels.csv"
PRIORITY_RANK = {"high": 1, "medium": 2, "low": 3}

def load_parcels():
    with DATA_FILE.open("r", newline="", encoding="utf-8-sig") as f:
        rows = [{k.strip().lower(): v.strip() for k,v in row.items() if k} for row in csv.DictReader(f)]
    required={"parcel_id","destination","weight","value","deadline","priority"}
    if rows and not required.issubset(rows[0]): raise ValueError("parcels.csv has missing columns.")
    return rows

def _key(p):
    return int(p["deadline"]), PRIORITY_RANK.get(p["priority"].lower(),99)

def merge_sort(parcels):
    if len(parcels)<=1: return list(parcels)
    mid=len(parcels)//2; left=merge_sort(parcels[:mid]); right=merge_sort(parcels[mid:])
    out=[]; i=j=0
    while i<len(left) and j<len(right):
        if _key(left[i])<=_key(right[j]): out.append(left[i]); i+=1
        else: out.append(right[j]); j+=1
    return out+left[i:]+right[j:]
