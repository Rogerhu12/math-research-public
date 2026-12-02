"""Find a binary runtime reproducing the hosted scalar-boundary words with cheap stage tests."""
import argparse
import json
import os
import re
import shutil
import subprocess
from pathlib import Path


def run(cmd, timeout=120):
    p = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout, check=False)
    if p.returncode:
        raise RuntimeError(f"process exit {p.returncode}: {p.stderr[-180:]}")
    return p.stdout


def last_json(text):
    return json.loads(next(s for s in reversed(text.splitlines()) if s.strip().startswith("{")))


def main(script, out):
    cases = [("runner-node", ["node"])]
    cases += [(f"node-{m}", ["npx", "--yes", f"--package=node@{m}", "--", "node"]) for m in (18, 20, 22, 24, 26)]
    cases += [("deno", ["npx", "--yes", "--package=deno", "--", "deno", "run", "--allow-read"])]
    seen = set()
    reports = []
    result = {"runs":reports,"matched":None}
    def save():
        out.write_text(json.dumps(result, indent=2) + "\n")
    def accept(tag, probe, full):
        key = (tuple(probe["math"]), tuple(probe["physics"]))
        reports.append(dict(name=tag, probe=probe))
        save()
        if key in seen or not all(probe["math_match"] + probe["physics_match"]):
            return False
        seen.add(key)
        edge = full()
        reports[-1]["complete"] = edge
        if edge.get("full_edge_match"):
            result["matched"] = dict(case=tag,runtime=edge["runtime"],edge=edge["original_edge"])
        save()
        return bool(result["matched"])
    for name, command in cases:
        try:
            flags = [[]]
            if name != "deno":
                opts = run(command + ["--v8-options"])
                if "--use-libm-trig-functions" in opts:
                    flags += [["--use-libm-trig-functions"], ["--no-use-libm-trig-functions"]]
            for fl in flags:
                prefix = command + fl + [str(script)]
                probe = last_json(run(prefix + ["probe"]))
                if accept(name + " " + " ".join(fl),probe,lambda: last_json(run(prefix + ["full"],timeout=540))):
                    print(json.dumps(result["matched"]),flush=True)
                    return
        except (RuntimeError, StopIteration, ValueError, OSError, subprocess.TimeoutExpired) as e:
            reports.append(dict(name=name,error=str(e)))
            save()
    chrome=shutil.which("google-chrome") or shutil.which("chromium")
    if chrome:
        temp=out.parent/"math-runtime-probe.html"
        def chrome_probe(full=False):
            run(["node",str(script),"html",str(temp),"full" if full else "probe"])
            html=run([chrome,"--headless","--no-sandbox","--disable-gpu","--dump-dom",temp.as_uri()],timeout=540)
            import html as htmllib
            m=re.search(r'<pre id="out">(.*?)</pre>',html,re.S)
            if not m:
                raise ValueError("No browser probe result")
            return json.loads(htmllib.unescape(m.group(1)))
        try:
            probe=chrome_probe()
            accept("chrome",probe,lambda:chrome_probe(True))
        except (RuntimeError, KeyError, ValueError, OSError, subprocess.TimeoutExpired) as e:
            reports.append(dict(name="chrome",error=str(e)))
    save()
    print(json.dumps({"matched":result["matched"],"tested":len(reports)}),flush=True)


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--probe", required=True, type=Path)
    a.add_argument("--out", required=True, type=Path)
    z = a.parse_args()
    main(z.probe.resolve(), z.out.resolve())
