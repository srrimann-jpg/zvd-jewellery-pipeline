import csv, json, os
d = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(d, "india_diamond_jewellers_batch1.csv"), encoding="utf-8-sig") as f:
    rows = list(csv.reader(f))
hdr = rows[0]
pi, wi = hdr.index("phone"), hdr.index("whatsapp")
data = [[r[pi], r[wi]] for r in rows[1:]]
out = [{"op": "write", "range": "'Master Database'!K2:L151", "data": data}]
with open(os.path.join(d, "fix_phones.json"), "w", encoding="utf-8") as f:
    json.dump(out, f)
print("Wrote", len(data), "rows to fix_phones.json")
