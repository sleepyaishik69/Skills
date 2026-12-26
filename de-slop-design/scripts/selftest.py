#!/usr/bin/env python3
"""Self-test for scan.py: the sloppy fixture must trigger all 20 core signs; the clean one none."""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCAN = os.path.join(HERE, "scan.py")
FIX = os.path.join(HERE, "..", "assets", "fixtures")


def run(path, fmt="json"):
    p = subprocess.run([sys.executable, "-I", SCAN, path, "--format", fmt, "--min-severity", "info"],
                       capture_output=True, text=True)
    if p.returncode not in (0, 1):
        print(p.stderr)
        sys.exit(2)
    return json.loads(p.stdout)


def main():
    ok = True
    dirty = run(os.path.join(FIX, "sloppy.html"))
    got = {s["id"] for s in dirty["signs"]}
    want = {str(i) for i in range(1, 21)} | {"B1", "B3", "B6", "B7", "B8"}
    missing = sorted(want - got, key=lambda x: (x.startswith("B"), int(x.lstrip("B"))))
    if missing:
        ok = False
        print(f"FAIL sloppy.html: signs not detected: {missing}")
    else:
        print(f"PASS sloppy.html: all 20 core signs detected (+{dirty['summary']['bonus_triggered']} bonus)")

    sarif = run(os.path.join(FIX, "sloppy.html"), fmt="sarif")
    if sarif.get("version") != "2.1.0" or not sarif.get("runs") or not sarif["runs"][0].get("results"):
        ok = False
        print("FAIL sarif output invalid or empty")
    else:
        print(f"PASS sarif output: {len(sarif['runs'][0]['results'])} results")

    clean = run(os.path.join(FIX, "clean.html"))
    if clean["summary"]["findings"]:
        ok = False
        print("FAIL clean.html: false positives:", [(s["id"], s["findings"][0]["snippet"]) for s in clean["signs"]])
    else:
        print("PASS clean.html: zero findings")

    # suppression comments
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "t.html")
        with open(f, "w") as fh:
            fh.write('<p>Instrument Serif</p> <!-- deslop-ignore 12 -->\n'
                     '<!-- deslop-ignore-next-line 12 -->\n<p>Instrument Serif</p>\n')
        r = run(f)
        if r["summary"]["findings"]:
            ok = False
            print("FAIL suppression comments not honoured")
        else:
            print("PASS suppression comments honoured")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
