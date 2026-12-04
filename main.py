import json, os, re, sys
K = "happy sad tired anxious angry excited lonely bored".split()
W = "yay wonderful delighted celebrate glad sunshine sorry hug comfort gentle tissues heart rest nap cozy recharge cheer pillow breathe steady safe calm slowly grounded vent unfair fuming rant frustrating steam thrilling buzzing woohoo eager ecstatic hype company together friend beside alone visit game puzzle adventure explore riddle quest".split()
F = re.findall


def w(t):
    return F(r"[^\W_]+", t)


def n(t):
    return [x for x in w(t) if x[0].isupper() and x != "I"]


def s(d):
    a = d["name"]
    h = d.get("history", [])
    m = d["message"]
    q = set(x.lower() for x in w(m))
    u = []
    for x in h:
        if x[:6] == "user: ":
            t = x[6:]
            if any(len(y) > 2 and y.lower() in q for y in w(t)):
                u.append(t)
    r = []
    for t in u:
        for x in n(t):
            if x not in r:
                r.append(x)
    l = None
    for x in h[::-1]:
        if x[:11] == "companion: ":
            l = [y.lower() for y in w(x[11:])]
            break
    p = "Oh %s, %s!" % (a, W[K.index(d["mood"]) * 6 + sum(map(ord, m)) % 6])
    p += " I remember %s." % ", ".join(r) if r else " I'm here with you."
    e = [" Always here.", " For you.", " Truly.", " Right now."]
    i = 0
    while l is not None and [y.lower() for y in w(p)] == l:
        p += e[i % 4]
        i += 1
    v = []
    for x in n(m):
        if x not in v:
            v.append(x)
    return {"reply": p, "remember": v}


I = os.environ.get("MAKEFUN_INPUT_DIR") or os.environ.get("MF_IN", "/input")
O = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MF_OUT", "/output")
try:
    f = sorted(x for x in os.listdir(I) if x.endswith(".in"))
except OSError:
    f = []
if f:
    os.makedirs(O, exist_ok=True)
    for x in f:
        try:
            c = json.load(open(os.path.join(I, x), encoding="utf-8"))
        except Exception:
            continue
        open(os.path.join(O, x[:-3] + ".out"), "w", encoding="utf-8").write(
            json.dumps(s(c), ensure_ascii=False) + "\n")
else:
    try:
        l = sys.stdin.readline()
        if l.strip():
            sys.stdout.write(json.dumps(s(json.loads(l)), ensure_ascii=False) + "\n")
    except Exception:
        pass
