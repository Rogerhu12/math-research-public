"""One-sided growth, torque and energy at the two edges of the zero-amplitude arc."""
import csv
import json
from math import radians
from hashlib import sha256
from pathlib import Path

if not __debug__:
    raise RuntimeError("Use ordinary Python with checks")
runs = Path("results/runs")
coarse = ("47543295868/*/output/H010_original_measured_phase_history.csv",
          "47561527976/*/output/H020/originals/phase_history.csv",
          "47561527976/*/output/H040/originals/phase_history.csv",
          "47458606490/*step5-*/output/phase_history.csv",
          "47540123776/*/output/H080_original_measured_phase_history.csv",
          "47565662588/*/output/D060/originals/phase_history.csv")
signs = {}
def read(p, lock=None):
    data = Path(p).read_bytes()
    signs[str(p)] = sha256(data).hexdigest()
    assert lock is None or signs[str(p)] == lock
    return data

def pct(x,y):
    return [100*abs(a-b)/abs(b) for a,b in zip(x,y)]

def limits(level):
    fixed = event["source"][level]["fixed"]
    g = fixed["S_constraint_reaction_N"]
    rad = event["tangents"][level]["released_C"]
    k = rad["relaxed_stiffness_N_per_mm"]
    assert k>0 and g>0 and abs(rad["relaxed_force_N"]) < rad["fixed_face_residual_force_allowance_N"]
    return [2*g/k,4*g*g/(1000*k)]

def secants(data,step):
    rows = list(csv.DictReader(data.decode().splitlines()))
    assert len(rows) == int(360/step)+1
    x = radians(step)
    for seq in (45,135,225,315):
        s = 1 if seq in (45,315) else -1
        edge = min(seq,360-seq)
        i = int(seq/step)
        j = i-1 if seq in (45,225) else i+1
        b,u = rows[i],rows[j]
        for p,a in ((b,edge),(u,edge-s*step)):
            assert float(p["degree"])==a and p["leg"]==("out" if seq<180 else "return")
            assert p["source_stationarity_both"].lower()=="true"
        gaps.append(abs(float(b["total_J"])/event["source"]["G5"]["fixed"]["total_J"]-1))
        def change(k):
            return float(u[k])-float(b[k])
        w = [change("C_mm")/x,s*change("torque_Nm")/x,-2*change("total_J")/x**2]
        assert min(w)>0
        yield w

def maxcols(rows):
    return [max(t) for t in zip(*rows)]

table, gaps, diff = {}, [], []
events = json.loads(read("parameters/free_section_stiffness_and_local_barrier_rates_4f20805d.json"))["fixed45"]
index, = runs.glob("48357331095/*/output/six_complete_C_alpha_sources.json")
cases = json.loads(read(index))["cases"]
assert len(cases)==len(events)==len(coarse)
for it,pat,(name,lock) in zip(cases,coarse,events):
    event = json.loads(read(name, lock))
    assert event["degree"]==45 and event["both_source_sections_positive"]
    assert event["body_size"]==it["body"] and event["h_mm"]==it["h_mm"]
    v,a = limits("G5")
    diff.append(pct(limits("G3"), [v,a]))
    src = it["original_csv"]
    p, = runs.glob(pat)
    u = list(secants(read(p),5))
    w = list(secants(read(src["path"],src["sha256"]),2.5))
    r = [v,a,a]
    worst = [maxcols(pct(r,t) for t in q) for q in (u,w)]
    table[it["key"]] = [[v,a], *worst, maxcols(pct(x,y) for x,y in zip(u,w))]
lock = sha256(json.dumps(signs,sort_keys=True,separators=(",",":")).encode()).hexdigest()
assert lock == "88131a41e1e9f4335d8e89828cb78f986652985fc5fed4e60766a8f332a742d7"
print(json.dumps(dict(map_sha256=lock, columns=["C","torque","energy"],
    by_case_rows=["G5_v_a","model_vs_5_pct","model_vs_2p5_pct","5_vs_2p5_pct"],
    G3_vs_G5_max_pct=maxcols(diff), max_edge_vs_G5_energy_pct=max(gaps)*100, cases=table),
    separators=(",",":"),allow_nan=False))
