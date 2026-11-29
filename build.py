#!/usr/bin/env python3
"""Construit index.html à partir de albums.json (données vérifiées + statuts)."""
import json, sys, datetime, pathlib

here = pathlib.Path(__file__).parent
albums = json.loads((here / "albums.json").read_text(encoding="utf-8"))
groups = json.loads((here / "groups.json").read_text(encoding="utf-8"))
tpl = (here / "template.html").read_text(encoding="utf-8")

mois = ["janvier","février","mars","avril","mai","juin","juillet","août","septembre","octobre","novembre","décembre"]
d = datetime.date.today()
maj = f"{d.day} {mois[d.month-1]} {d.year}"

data = json.dumps(albums, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
out = (tpl.replace("__DATA__", data)
          .replace("__GROUPS__", json.dumps(groups, ensure_ascii=False))
          .replace("__DATE__", maj))
dest = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here / "index.html"
dest.write_text(out, encoding="utf-8")
print(f"{dest} : {len(albums)} albums, {dest.stat().st_size//1024} Ko")
