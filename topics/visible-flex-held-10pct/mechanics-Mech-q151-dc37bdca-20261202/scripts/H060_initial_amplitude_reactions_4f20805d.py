"""First amplitude decrement and two distinct variations. Read q151 H150/.6 original tables."""
import csv, json
from hashlib import sha256
from pathlib import Path

if not __debug__:
    raise RuntimeError("Use ordinary Python with assertions")

def read(name, lock):
    b = (Path("results") / name).read_bytes()
    if sha256(b).hexdigest() != lock:
        raise ValueError(name)
    return list(csv.DictReader(b.decode().splitlines())) if Path(name).suffix==".csv" else json.loads(b)

curve = read("H060_L2_fixed_125_4f20805d.csv",
    "71145a5fe2f4c970f1969811c3fd37a90df58f8d53adef4250d1eb7ab801e98c")
prefix = read("free_shell_H060_original48_L2_high_amplitude_intervals_received_4f20805d.csv",
    "0b99d802dc1517c4d012b8fc60ff5279b0b64216ac953ba5a8cfcb9fd7d220c4")
end = read("runs/47084885064/extension-1-source-H060-three-real-L1-parents-to-local-meridian-L2/"
    "output/full90_local_result.json",
    "4935539e5e725d394f93026e9d9f4c55a1310c5543a3e1db07a93ee840e1adc5")
bank = read("runs/47106720222/extension-1-H060-L2-high-amplitude-source-bank-restored/"
    "output/path_segment_summary.json",
    "dff7badefb8ab55d6c8f2d9eeb982e68da77b0dd441187e4e39ae80eb5ccf2d6")
scale = read("isometric_scaling_direction_4f20805d.json",
    "337ae8366899d0f91f3dcdb3dc15202d453f37e75efa468a9ee3594cf7728dbe")
assert len(curve)==125 and scale["h_mm"]==.6 and scale["angles_deg"]==[30,45,60,90]
assert end["embedding"]["new_dimension"]==2985 and end["field"]["member"].startswith("states/full90/")
for key in ("G2","G4"):
    src = scale[key]
    fields = read(Path(src["path"]).relative_to("results"), src["sha256"])
    for a, row in zip(scale["angles_deg"], src["rows"], strict=True):
        v, = [f for f in fields if f["alpha_deg"]==a]
        assert row[0]==v["Ub_Nmm"]/1000 and row[1]==v["Um_Nmm"]/1000

C0 = float(curve[0]["target_C_mm"])
def point(a, i, tag):
    t, = [p for p in curve if int(p["angle_deg"])==a and int(p["i_from_full"])==i]
    assert t["dual_rule_stationary"]=="1" and (not i or t["parent_is_previous_i"]=="1")
    if a==90 and i==0:
        s = end[tag]
        assert end["field"]["x_sha256"]==t["x_sha256"] and s["stationarity_pass"]
    else:
        s, = [p for p in prefix if p["label"]==f"fixed_a{a}_down_i{i}" and p["rule"]==tag]
        rec = bank["points"][s["label"]]
        assert rec["source_stationarity"] and int(s["degree"])==a
        assert rec["state"]["x_sha256"]==s["node_x_sha256"]==t["x_sha256"]
        assert rec["state"]["npz_sha256"]==s["checkpoint_sha256"]
    assert float(s["projected_inf"])==float(t[tag+"_full_inf"])<=2e-5
    assert abs(float(s["C_mm"])-C0*(1-i/24))<1e-8 and abs(float(s["S_mm"]))<1e-8
    if tag=="G5":
        assert all(float(s[k])==float(t[k]) for k in ("total_J","C_reaction_N"))
    return float(s["C_reaction_N"]), float(s["total_J"]), t["x_sha256"]

def pct(x,y):
    return 100*abs(x-y)/abs(y)

rows = []
for j,a in enumerate(scale["angles_deg"]):
    first = int(a==90)
    route = bank["routes"][f"fixed-a{a}-{first}-to-1"]
    assert route["complete"] and route["original_history"]=="from-full"
    assert route["points"]==[f"fixed_a{a}_down_i{i}" for i in range(first,2)]
    assert a!=90 or route["initial"]=="full90"
    values = []
    for tag in ("G3","G5"):
        r,u,x = point(a,0,tag)
        r1,v,y = point(a,1,tag)
        assert u>v and r>0 and r1>0
        values.append((r,1000*(u-v)))
    (lo,dlo),(hi,dhi) = values
    b2,b4 = (1000*scale[k]["rows"][j][0] for k in ("G2","G4"))
    assert max(pct(lo,hi),pct(dlo,dhi),pct(b2,b4))<2
    lower,upper = [1000*v for v in scale["G4"]["rows"][j][2:]]
    rows.append([a,lo,hi,pct(lo,hi),C0*hi,dlo,dhi,pct(dlo,dhi),b2,b4,pct(b2,b4),lower,upper,x,y])
print(json.dumps(dict(C0_mm=C0,columns=["angle_deg","dU_dC_G3_N","dU_dC_G5_N","force_diff_pct",
    "dU_df_G5_mJ","first_drop_G3_mJ","first_drop_G5_mJ","drop_diff_pct","F_bend_G2_mJ","F_bend_G4_mJ",
    "bend_diff_pct","G4_scale_lower_expr_mJ","G4_scale_upper_expr_mJ","full_x_sha256","next_x_sha256"],
    rows=rows),allow_nan=False,separators=(",",":")))
