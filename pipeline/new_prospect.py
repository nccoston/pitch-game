#!/usr/bin/env python3
"""Start or inspect a prospect's run.

    python3 pipeline/new_prospect.py start "<who>" "<context>" [--fictional]
    python3 pipeline/new_prospect.py status <slug>
    python3 pipeline/new_prospect.py set <slug> <key> <json value>

state.json keeps where the run is. Stages, in order:
    research, gate1, write, gate2, art, voice, gate3, build, qa, gate4, done
"""
import os, re, sys, json, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STAGES = ["research", "gate1", "write", "gate2", "art", "voice", "gate3",
          "build", "qa", "gate4", "done"]

def slugify(who):
    first = who.split("/")[0].strip().lower()
    return re.sub(r"[^a-z0-9]+", "-", first).strip("-")[:40]

def path(slug, *p):
    return os.path.join(ROOT, "prospects", slug, *p)

def load(slug):
    return json.load(open(path(slug, "state.json")))

def save(slug, st):
    json.dump(st, open(path(slug, "state.json"), "w"), indent=2)

def main(a):
    if a[0] == "start":
        who, ctx = a[1], a[2]
        slug = slugify(who)
        if os.path.exists(path(slug)):
            raise SystemExit("prospects/%s exists already" % slug)
        for d in ("art", "audio", "build"):
            os.makedirs(path(slug, d))
        now = time.strftime("%Y-%m-%d %H:%M")
        # the link and branch use a random name, so the prospect's name is
        # never in an address bar, a branch list or a server log
        import secrets
        web = "v-" + secrets.token_hex(4)
        st = {"slug": slug, "who": who, "context": ctx, "fictional": "--fictional" in a,
              "stage": "research", "started": now, "times": {"research": now},
              "web": web, "local_url": "http://localhost:8780/pitch/%s/" % web,
              "branch": "pitch-" + web, "rounds": {}}
        save(slug, st)
        open(path(slug, "cost.log"), "w").write("stage\twhat\tcredits\n")
        print(slug)
    elif a[0] == "status":
        print(json.dumps(load(a[1]), indent=2))
    elif a[0] == "set":
        st = load(a[1])
        st[a[2]] = json.loads(a[3])
        if a[2] == "stage":
            st["times"][st["stage"]] = time.strftime("%Y-%m-%d %H:%M")
        save(a[1], st)

if __name__ == "__main__":
    main(sys.argv[1:])
