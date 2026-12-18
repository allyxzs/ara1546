import argparse, json, sys
from .core import DISCLAIMER, analyze, chart_svg, demo_case
from .server import serve

TITLES = {"en": "ARA 1546 — Whistleblower Guide (demo, 2026-12-18)",
          "pt": "ARA 1546 — Guia do Denunciante (demo, 2026-12-18)",
          "es": "ARA 1546 — Guía del Denunciante (demo, 2026-12-18)"}

def show(result, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    print(f"fact={result['fact_type']} sector={result['sector']} anonymity={result['anonymity']}")
    for c in result["channels"]:
        print(f"- {c['channel']:<24} {c['score']:>3}  {', '.join(c['reasons'])}")
    r, k = result["risk"], result["checklist"]
    print(f"top={result['top_channel']} · retaliation risk {r['score']} ({r['level']}) · "
          f"evidence {k['done']}/{k['total']} ({k['percent']}%)")
    print("missing:", ", ".join(k["missing"]))
    print(DISCLAIMER.get(lang, DISCLAIMER["en"]))

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1546 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1546")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "guide", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_case()), a.lang); return 0
    if a.cmd == "guide":
        if not a.arg:
            print("usage: ara1546 guide exemplo/caso.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data.get("case", data)), a.lang); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_case()))
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
