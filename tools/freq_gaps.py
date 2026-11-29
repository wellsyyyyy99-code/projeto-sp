#!/usr/bin/env python3
"""The most common spoken words George has not met yet in any card or lesson.

  python3 tools/freq_gaps.py [N]     prints up to N (default 80) missing words from the top 2,000, most common first

Words that are film-subtitle noise (violence, swearing, English names) are skipped. Use the list to write new
sentences for packs/speaking-frequentes.json (one sentence can cover two or three words)."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SKIP = set("""matar arma armas morte morrer morreu matou sangue guerra polícia policial prisão preso assassino crime droga merda porra
puta diabos idiota capitão presidente rei john jack sam michael tom you i oh ei uh hey srta sexo jesus deus""".split())
freq = [w.strip() for w in (ROOT / "data" / "freq-pt-br-top5000.txt").read_text(encoding="utf-8").splitlines()][:2000]
text = []
for p in sorted((ROOT / "packs").glob("*.json")):
    text.append(p.read_text(encoding="utf-8").lower())
known = set(re.findall(r"[a-zà-ÿ]+", " ".join(text)))
miss = [w for w in freq if w not in known and w not in SKIP and len(w) > 1]
n = int(sys.argv[1]) if len(sys.argv) > 1 else 80
print(" ".join(miss[:n]))
