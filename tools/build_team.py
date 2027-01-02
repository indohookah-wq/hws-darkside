"""Data of the staff page /team/ (Alex, 29.12.2026): the menu, the table numbers and the address of the order log. Run after build_kitchen.py."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
def menu(venue):
    h = (ROOT / f"menu/{venue}/index.html").read_text(encoding="utf-8")
    O = json.loads(re.search(r"const O=(\{.*?\}),U=", h, re.S).group(1))
    return [[q["n"][j] if j < len(q["n"]) else q["n"][0], p, "k" if q.get("k") else "h" if q.get("s") else "f" if q.get("f") else "b"] for q in O.values() for j, p in enumerate(q["p"])]
items = {v: menu(v) for v in ("kuta", "seminyak")}  # each lounge has its own list since 02.01.2027 (Kuta pizza); "f" = food sold through our own till
tables = {v: list(json.loads((ROOT / f"content/booking/{v}.json").read_text(encoding="utf-8"))["tables"]) for v in ("kuta", "seminyak")}
cfg = json.loads((ROOT / "content/orders.json").read_text(encoding="utf-8"))
(ROOT / "team/data.js").write_text("window.TEAM=" + json.dumps({"e": cfg["endpoint"], "items": items, "tables": tables}, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
print("OK: team,", {v: len(x) for v, x in items.items()}, "items")
