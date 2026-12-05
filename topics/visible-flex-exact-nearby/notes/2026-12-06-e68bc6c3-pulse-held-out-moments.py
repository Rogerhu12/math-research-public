"""Compare the first two fitted moments and the unfitted circular spectrum."""
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np

HERE = Path(__file__).resolve().parent
TS = (0.43867237036956624, 0.2620576191428482)
GAUSS_U = 0.699903186793796


def source(name, blob):
    raw = (HERE / name).read_bytes()
    digest = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    if digest != blob:
        raise ValueError(f"Different source {name}: {digest}")
    return raw.decode()


def node(code):
    raw = subprocess.check_output(["node", "--input-type=module", "-"], input=code.encode())
    return json.loads(raw)


def negative(nodes, layers):
    s = source("2026-12-05-a95a6ced-full-turn-coupled-phase-diagnostic.mjs",
               "2a602607194b10d8e1eab8cfd4c1599c9e2edad6")
    code = s[:s.index("let O=1+q")] + "return Array.from(Yc);}\n"
    code += s[s.index("const opt={}"):s.index("if(!vs[which])")]
    code += f"""
const v=vs.angle,H=.32,pot=2/3+v[0];
globalThis.profile=makeProfile(H,pot,[]);
console.log(JSON.stringify(runNeg({{H,pot,ep:v.slice(1),nodes:{nodes},nx:{layers},labels:false}})));
"""
    c = node(code)
    return (np.fft.rfft(c).real / len(c))[::2]


def positive(kind, params, modes, cells, iterations):
    design = "2026-12-06-e68bc6c3-matching-pulse-design.mjs"
    s = source(design, "4d1ea314afccf06f73c84ca6c1de35bfd4ad5adb")
    s = s[:s.index("const edgeSteps")]
    s = s.replace("new URL(name, import.meta.url)",
                  "new URL(name," + json.dumps((HERE / design).as_uri()) + ")")
    if kind == "gauss":
        gaussian = source("2026-12-05-a95a6ced-physical-mixed-potential.mjs",
                          "2ce8999a5b7a13f7b01a513970482c558ccf55f5")
        gaussian = gaussian[gaussian.index("function smoothStep"):gaussian.index("// mixedSine")]
        for old, new in [
            ("export function", "function"),
            ("const center = .325", "const center = .325-.041*par"),
            ("const width = .2225", "const width = .2225+.0055*par"),
            ("6.7 * y + 4 * y * y + 90 * y ** 3", "(6.7+8.3*par)*y+4*y*y+(90-130*par)*y**3"),
            ("3.3660", "3"), ("3.3672", "4"), ("1.05930", "1.06"),
        ]:
            if old not in gaussian:
                raise ValueError(f"Missing Gaussian substitution: {old}")
            gaussian = gaussian.replace(old, new)
        code = s[:s.index("function smoothStep")] + gaussian + f"\npar={params};"
    else:
        t, s_param = params
        code = s + f"\npar={{c:.0196+.0377*{t}+.005*{s_param},om:5.3+.8*{t},k:2}};"
    code += f"\nconsole.log(JSON.stringify(highCap(data,{modes},{cells},{iterations},0,5,.65,.035,0).V));"
    return np.array(node(code)[1:]) / 2


def summarize(moments):
    blocks = {}
    for first, last in ((3, 40), (41, 80), (81, 168)):
        last = min(last, len(moments))
        if last >= first:
            block = moments[first-1:last]
            blocks[f"{first}-{last}"] = {
                "l2": float(np.linalg.norm(block)), "max_abs": float(np.max(np.abs(block))),
                "max_index": int(first + np.argmax(np.abs(block))),
            }
    indices = np.arange(1, len(moments) + 1)
    energy = 0.5 * np.sum((moments / (1 + indices**2)**2)**2)
    return {"first_four": moments[:4].tolist(), "held_out": blocks, "finite_energy": float(energy)}


def main():
    neg0 = negative(2048, 2000)
    neg1 = negative(4096, 3500)
    checks = []
    for modes, cells, iterations in ((90, 290, 25), (128, 500, 30), (168, 780, 34)):
        v = positive("pulse", TS, modes, cells, iterations)
        checks.append(v)
        print("pulse", modes, cells, iterations,
              json.dumps(summarize(v - neg1[1:len(v)+1]), sort_keys=True))
    print("negative_difference_1_40", np.max(np.abs(neg1[1:41] - neg0[1:41])))
    print("positive_difference_1_40", np.max(np.abs(checks[-1][:40] - checks[-2][:40])))
    for u in (0, GAUSS_U):
        v = positive("gauss", u, 128, 500, 30)
        print("gauss", u, json.dumps(summarize(v - neg1[1:len(v)+1]), sort_keys=True))


if __name__ == "__main__":
    main()
