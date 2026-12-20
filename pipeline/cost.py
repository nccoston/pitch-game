#!/usr/bin/env python3
"""Write prospects/<slug>/cost.md from its cost.log and state.json.

    python3 pipeline/cost.py <slug>

cost.log lines: stage<TAB>what<TAB>credits (Magnific) or "<n> chars" (ElevenLabs).
"""
import os, sys, json, re
from datetime import datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def main(slug):
    d = os.path.join(ROOT, "prospects", slug)
    st = json.load(open(os.path.join(d, "state.json")))
    magnific, chars, rows = {}, 0, []
    for line in open(os.path.join(d, "cost.log")).read().splitlines()[1:]:
        if not line.strip():
            continue
        stage, what, amount = (line.split("\t") + ["", ""])[:3]
        m = re.match(r"\s*(\d+)\s*chars", amount)
        if m:
            chars += int(m.group(1))
        else:
            try:
                magnific[stage] = magnific.get(stage, 0) + float(amount)
            except ValueError:
                pass
        rows.append((stage, what, amount))
    out = ["# Cost: %s" % slug, "", "| Stage | Magnific credits |", "| --- | --- |"]
    for k, v in magnific.items():
        out.append("| %s | %s |" % (k, format(int(v), ",")))
    out += ["| **Total** | **%s** |" % format(int(sum(magnific.values())), ","), "",
            "ElevenLabs characters for this version: %d" % chars, "", "## Time by stage", "",
            "| Stage | Started |", "| --- | --- |"]
    for k, v in st.get("times", {}).items():
        out.append("| %s | %s |" % (k, v))
    if st.get("asked_outside_gates"):
        out += ["", "## Asked Nick outside the gates", ""] + ["- " + a for a in st["asked_outside_gates"]]
    out += ["", "## Every line of cost.log", ""] + ["- %s: %s, %s" % r for r in rows]
    open(os.path.join(d, "cost.md"), "w").write("\n".join(out) + "\n")
    print(os.path.join(d, "cost.md"))

if __name__ == "__main__":
    main(sys.argv[1])
