import json, os, re, sys

M = {"happy": "yay", "sad": "sorry", "tired": "rest", "anxious": "breathe",
     "angry": "vent", "excited": "woohoo", "lonely": "beside", "bored": "game"}
W = re.compile(r"[^\W_]+")


def w(t):
    return W.findall(t)


def nm(t):
    return [x for x in w(t) if x != "I" and x[0].isupper()]


def solve(c):
    d = c["name"]
    g = c["message"]
    h = c.get("history") or []
    s = {x.lower() for x in w(g) if len(x) > 2}
    r = []
    for l in h:
        if l[:6] == "user: ":
            t = l[6:]
            if any(len(x) > 2 and x.lower() in s for x in w(t)):
                for x in nm(t):
                    if x not in r:
                        r.append(x)
    p = d + ", " + M[c["mood"]] + ". " + ("I remember " + ", ".join(r) + "." if r else "I am here for you.")
    z = [l[11:] for l in h if l[:11] == "companion: "]
    if z and [x.lower() for x in w(p)] == [x.lower() for x in w(z[-1])]:
        p = p[:-1] + " once more."
    v = []
    for x in nm(g):
        if x not in v:
            v.append(x)
    k = []
    b = []
    for x in v:
        t = "mentioned " + ", ".join(b + [x])
        if len(t) > 100 and b:
            k.append("mentioned " + ", ".join(b))
            b = [x]
        else:
            b = b + [x]
    if b:
        k.append("mentioned " + ", ".join(b))
    return {"reply": p, "remember": k}


def one(a, b):
    with open(a, encoding="utf-8") as f:
        c = json.load(f)
    with open(b, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(solve(c), ensure_ascii=False) + "\n")


def main():
    a = sys.argv[1:]
    o = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if len(a) > 1:
        one(a[0], a[1])
        return
    if a:
        os.makedirs(o, exist_ok=True)
        one(a[0], os.path.join(o, os.path.splitext(os.path.basename(a[0]))[0] + ".out"))
        return
    d = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    try:
        n = sorted(os.listdir(d))
    except OSError:
        n = []
    f = [x for x in n if x.endswith(".in")]
    if f:
        os.makedirs(o, exist_ok=True)
        for x in f:
            one(os.path.join(d, x), os.path.join(o, x[:-3] + ".out"))
        return
    s = sys.stdin.read()
    if s.strip():
        sys.stdout.write(json.dumps(solve(json.loads(s)), ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
