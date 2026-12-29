"""Data of the staff page /team/ (Alex, 29.12.2026): the menu, the table numbers and the address of the order log. Run after build_kitchen.py."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
h = (ROOT / "menu/seminyak/index.html").read_text(encoding="utf-8")
O = json.loads(re.search(r"const O=(\{.*?\}),U=", h, re.S).group(1))
items = []
for q in O.values():
    for j, p in enumerate(q["p"]):
        items.append([q["n"][j] if j < len(q["n"]) else q["n"][0], p, "k" if q.get("k") else "h" if q.get("s") else "b"])
tables = {v: list(json.loads((ROOT / f"content/booking/{v}.json").read_text(encoding="utf-8"))["tables"]) for v in ("kuta", "seminyak")}
cfg = json.loads((ROOT / "content/orders.json").read_text(encoding="utf-8"))
(ROOT / "team/data.js").write_text("window.TEAM=" + json.dumps({"e": cfg["endpoint"], "items": items, "tables": tables}, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
print("OK: team,", len(items), "items")
