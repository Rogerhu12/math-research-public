"""Count actual angular-step comparisons from the engineering directory."""
from pathlib import Path
from hashlib import sha256
import csv, json

if not __debug__:
    raise RuntimeError("Checks require ordinary Python")
runs = Path("results/runs")
order = ("H010","H020","H040","H060","H080","D150")
coarse = ("47543295868/*/output/H010_original_measured_phase_history.csv",
          "47561527976/*/output/H020/originals/phase_history.csv",
          "47561527976/*/output/H040/originals/phase_history.csv",
          "47458606490/*step5-*/output/phase_history.csv",
          "47540123776/*/output/H080_original_measured_phase_history.csv",
          "47565662588/*/output/D060/originals/phase_history.csv")
columns = ("C_mm","torque_Nm","total_J","membrane_J","bending_J",
           "membrane_peak_abs","exterior_peak_abs","interior_peak_abs","maximum_surface_abs")
index, = runs.glob("48357331095/*/output/six_complete_C_alpha_sources.json")
signatures = {}
def read(p):
    b = p.read_bytes()
    signatures[p.as_posix()] = sha256(b).hexdigest()
    return b

source = json.loads(read(index))
assert [r["key"] for r in source["cases"]] == list(order)
band = {z:[0,0,0] for z in ("0_or_180","45_to_135","remaining")}
over = {}
other = [0.]*9
near = [0.]*9
for name,pat,item in zip(order,coarse,source["cases"]):
    p, = runs.glob(pat)
    s = item["original_csv"]
    a = list(csv.DictReader(read(p).decode().splitlines()))
    raw = read(Path(s["path"]))
    assert len(raw)==s["bytes"] and sha256(raw).hexdigest()==s["sha256"]
    b = list(csv.DictReader(raw.decode().splitlines()))
    assert len(a)==73 and len(b)==145
    fail,zero = [0]*9,[0]*9
    for i,(u,v) in enumerate(zip(a,b[::2])):
        deg = min(i,72-i)*5
        assert int(u["index"])==i and int(v["index"])==2*i
        assert float(u["degree"])==float(v["degree"])==deg and u["leg"]==v["leg"]
        assert all(x["source_stationarity_both"].lower()=="true" for x in (u,v))
        zone = "0_or_180" if deg in (0,180) else "45_to_135" if 45<=deg<=135 else "remaining"
        for j,k in enumerate(columns):
            x,y = float(u[k]),float(v[k])
            d = abs(x-y)
            group = 2 if not y else int(d>.02*abs(y))
            band[zone][group] += 1
            fail[j] += group==1
            zero[j] += group==2
            if group:
                near[j] = max(near[j],d)
            if zone == "remaining":
                assert group==0
                other[j] = max(other[j],100*d/abs(y))
    over[name] = [fail,zero]
digest = sha256(json.dumps(signatures,sort_keys=True,separators=(",",":")).encode()).hexdigest()
assert digest == "01b4ba5819adbbea4f9c0cefbcec94594d0e1ad6d52672cb464e4d37bb6d55e3"
print(json.dumps(dict(path_sha256_map_sha256=digest,columns=columns,
    by_angle_pass_over2_zero=band, over2_and_zero_by_case=over,
    max_abs_diff_over2_or_zero=near, max_pct_remaining=other),separators=(",",":")))
