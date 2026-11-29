#!/usr/bin/env python3
"""Teste les URL de couverture (exécuté sur le Mac, qui a accès au web) et garde celles qui répondent par une image."""
import json, sys, struct, hashlib, concurrent.futures as cf, urllib.request

def dims(b):
    try:
        if b[:8] == b"\x89PNG\r\n\x1a\n":
            return struct.unpack(">II", b[16:24])
        if b[:2] == b"\xff\xd8":
            i = 2
            while i < len(b) - 9:
                if b[i] != 0xFF: i += 1; continue
                m = b[i + 1]
                if m in (0xC0, 0xC1, 0xC2):
                    h, w = struct.unpack(">HH", b[i + 5:i + 9]); return w, h
                i += 2 + struct.unpack(">H", b[i + 2:i + 4])[0]
    except Exception:
        pass
    return None

def ok(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)",
                                                   "Referer": "https://seviiche.github.io/"})
        with urllib.request.urlopen(req, timeout=20) as r:
            ct = r.headers.get("Content-Type", "")
            b = r.read(400000)
        d = dims(b)
        good = ct.startswith("image/") and len(b) > 2500 and d and d[0] >= 80 and d[1] > d[0]
        return bool(good), len(b), hashlib.md5(b).hexdigest()
    except Exception as e:
        return False, 0, str(e)[:60]

data = json.load(open(sys.argv[1]))
res = {}
def work(item):
    aid, urls = item
    good = []
    for u in urls:
        g, n, h = ok(u)
        if g: good.append([u, h])
    return aid, good
with cf.ThreadPoolExecutor(8) as ex:
    for aid, good in ex.map(work, data.items()):
        res[aid] = good
from collections import Counter
cnt = Counter(h for v in res.values() for _, h in v)
dups = {h for h, c in cnt.items() if c > 1}
clean = {k: [u for u, h in v if h not in dups] for k, v in res.items()}
json.dump(clean, open(sys.argv[2], "w"))
print(len(dups), "images génériques écartées")
res = clean
print(sum(1 for v in res.values() if v), "/", len(res), "avec au moins une couverture")
