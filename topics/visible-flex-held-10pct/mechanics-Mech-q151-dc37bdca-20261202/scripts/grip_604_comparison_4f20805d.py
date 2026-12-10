"""Compare H150 first-cycle loads without solving equilibrium or filling missing points.

Run from the engineering directory with python3 scripts/grip_604_comparison_4f20805d.py .
The last argument is the source directory. Use --out for a separate output folder.
"""
import argparse
import csv
import json
from pathlib import Path
from math import isfinite

FINE = "results/held_loads_604_4f20805d/sixteen_grip_paths_opening_and_upper_torque_604_controls.csv"
HIGH80 = {"free": "results/runs/47639361083/extension-1-plot-H080-both-measured-soft-finger-cycles/output/H080_soft_free_145_actual_held_controls.csv",
          "sync": "results/runs/47634156030/extension-1-plot-H080-soft-sync-first-measured-complete-held-cycle/output/H080_soft_sync_145_actual_held_controls.csv"}
# h in tenths of a millimetre. Each pattern must name exactly one existing table.
OLD = {
    "2FF":"47078461543/*/output/held_h020ff/*",
    "2FS":"47098040898/*/output",
    "2CF":"47067350701/*/output/held_archives/*",
    "2CS":"47050351115/*/output",
    "4FF":"47078461543/*-h040-fixed-free-*/output",
    "4FS":"47094511658/*/output",
    "4CF":"47077499725/*/output/originals/held_h040_compliant_free/*",
    "4CS":"47096280639/*/output/held_h040cs/*",
    "8FF":"47116264978/*/output/held_h080ff/*",
    "8FS":"47149935428/*/output",
    "8CF":"47122671430/*/output/held_h080cf/*",
    "8CS":"47136847566/*/output/held_h080cs/*",
}
# plus/minus refer to the two lab-frame finger handles. Torque signs retained.
Q = ["plus_open_N","minus_open_N","upper_torque_Nm","lower_torque_Nm","total_torque_Nm"]
SHORT = ["plus_force_N","minus_force_N","upper_drive_torque_Nm","lower_drive_torque_Nm","drive_torque_Nm"]
LONG = ["plus_outward_center_force_N","minus_outward_center_force_N", *SHORT[2:]]
HIGH = ["opening_0_N","opening_1_N","upper_Nm","lower_Nm","total_Nm"]
ANGLES = [5*min(i,144-i) for i in range(145)]
def need(x, detail):
    if not x:
        raise ValueError(detail)
def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))
def check(a, table, key):
    need(len(a)==145 and all(int(r[key])==i and abs(float(r["theta_deg"])-ANGLES[i])<1e-8 for i,r in enumerate(a)),table)
def loadold(root, case):
    end="free" if case[2]=="F" else "sync"
    if case in OLD:
        path, = root.glob("results/runs/"+OLD[case]+"/contact_held_complete_curve_small.csv")
        rows=[v for v in read(path) if v["group"]=="loaded"]
        cat,keys,idx="direction", SHORT,"index"
    elif case[1]=="C":
        path=root/"results/contact_L2_end_control_4f20805d.csv"
        rows=read(path)
        cat,keys,idx="sweep", [s+"_"+end for s in LONG],"index"
    else:
        path=root/("results/contact_fixed_free_sync_completed_4f20805d_"+end+"_loaded.csv")
        rows=read(path)
        source=read(root/("results/contact_held_h060_fixed_"+end+"_physical_loaded_4f20805d.csv"))
        need(len(source)==len(rows) and all(a["independent_x_sha256"]==b["x_sha256"]
             for a,b in zip(rows,source)),path)
        cat,keys,idx="control",LONG,"source_or_control_index"
    check(rows,path,idx)
    for i,r in enumerate(rows):
        need(r[cat]==("increasing" if i<=72 else "decreasing"),(path,i,r[cat]))
    y=[[float(r[q]) for q in keys] for r in rows]
    need(all(all(map(isfinite,r)) and abs(r[2]+r[3]-r[4])<1e-9 for r in y),path)
    return y,str(path.relative_to(root))

def pdiv(u,v):
    return 100*u/v if v else None

EXTRA = {"free":"results/source_receipts/contact_H060_soft_free_actual_115_and_120_and_competing_negative_torque_4f20805d.json",
         "sync":"results/source_receipts/contact_three_266_actual_held_path_extensions_from_published_numerical_members_4f20805d.json"}
def loads120(root,row,end):
    # The two accepted 0.6 mm soft-finger paths also retain all five loads at 120 deg.
    doc=json.loads((root/EXTRA[end]).read_text(encoding="utf-8"))
    c, = [x for x in doc['cases'] if x['thickness_mm']==.6 and x['waist']=='compliant'
          and x['lower_pole']==row['lower_pole']]
    need(c['current_endpoint']==row['last_endpoint'] and c['accepted_count']==int(row['accepted_controls'])
         and c['current_index']==c['accepted_count']-1,EXTRA[end])
    for i in (0,1):
        peak=c['sampled_extrema']['finger%d_N'%(i+1)]
        need(peak['endpoint']==row[Q[i]+'_first_endpoint'] and
             peak['signed']==float(row[Q[i]+'_signed_first_value']),Q[i])
    if end=="free":
        need(c['current_index']==24 and abs(c['current_theta_deg']-120)<1e-8,EXTRA[end])
        y=c['last_observed']
        return y['finger_N']+[y[k] for k in SHORT[2:]]
    nodes=c['added_controls']
    need([r[0] for r in nodes]==list(range(23,31)) and
         'path_objects/'+nodes[-1][2]+'.npz'==c['current_endpoint'] and
         abs(nodes[1][1]-120)<1e-8,EXTRA[end])
    return nodes[1][3:8]

def compare(base, row, key, n, old, new, extra):
    j=int(row[key+"_first_index"])
    m=float(row[key+"_absolute_load"])
    signed=float(row[key+"_signed_first_value"])
    need(j<n and abs(float(row[key+"_first_angle_deg"])-ANGLES[j])<1e-8 and abs(signed)==m,(base,key))
    need(row[key+"_first_leg"]==("outgoing" if j<=72 else "return"),(base,key,j))
    full=new is not None
    floor=1e-3 if key.endswith("_N") else 1e-5
    if full:
        need(abs(max(map(abs,new))-m)<5e-10 and abs(new[j]-signed)<5e-10,(base,key,j,new[j],m))
    l=max(map(abs,old))
    # Every saved prefix value is in [-m,m]. Its first absolute peak has a known sign.
    # Project the old values into their feasible intervals for a LOWER BOUND only.
    # No projected number is saved or taken as a shell solution.
    known=dict(enumerate(new)) if full else {j:signed,**extra}
    need(all(i!=j or abs(x-signed)<5e-10 for i,x in extra.items()),key)
    need(all(0<=i<n and abs(x)<=m+5e-10 for i,x in known.items()),key)
    error=[abs(old[i]-known[i]) if i in known else max(0.,abs(old[i])-m) for i in range(n)]
    k=max(range(n),key=error.__getitem__)
    d=error[k]
    # D >= d, max(||old||inf,||new||inf) <= max(l,m,old_tail+D).
    # D/max(l,m,old_tail+D) is nondecreasing. For a complete path the next
    # expression reduces to its actual relative infinity norm.
    tail=max(map(abs,old[n:]),default=0.)
    scale=max(l,m,tail+d) if not full else max(l,m)
    curve=pdiv(d,scale)
    peak=pdiv(abs(l-m) if full else max(0.,m-l),max(l,m))
    if max(l,m)<=floor:
        need(max(l,m)==0,(base,key))
        peak_status="structural_zero"
        curve_status="structural_zero"
    else:
        peak_status="over_2pct" if peak>2 else "within_2pct" if full else "undetermined"
        curve_status="over_2pct" if curve>2 else "within_2pct" if full else "undetermined"
    # At sampled maximum j we also have a literal common-angle comparison,
    # including sign. Use the published contact_compare quiet floors.
    pairscale=max(abs(old[j]),m)
    local_gap=abs(signed-old[j])
    return dict(**base,metric=key,coarse_peak=l,high_observed_peak=m,
                peak_gap_pct_or_lower_bound=peak,peak_screen=peak_status,
                high_peak_index=j,high_peak_deg=ANGLES[j],high_peak_signed=signed,
                coarse_at_high_peak=old[j],same_index_abs_gap=local_gap,
                same_index_gap_pct=pdiv(local_gap,pairscale) if pairscale>floor else None,
                same_index_over_gate=int(local_gap>(.02*pairscale if pairscale>floor else floor)),
                witness_index=k,witness_deg=ANGLES[k],
                witness_type="observed_pair" if k in known else "prefix_peak_cap",
                witness_coarse=old[k],witness_high_if_known=known.get(k),
                max_abs_gap_or_lower_bound=d,curve_pct_or_lower_bound=curve,curve_screen=curve_status)

def halfturn(base,table,cols,level):
    # Two 37-point closed half-turns on the loading side and two on the
    # unloading side, each including both its endpoint and its start.
    for start in (0,72):
        leg="out" if start==0 else "back"
        for j,key in enumerate(cols):
            values=[float(r[key]) for r in table] if isinstance(table[0],dict) else [r[j] for r in table]
            other=1-j if j<2 else j
            target=([float(r[cols[other]]) for r in table] if isinstance(table[0],dict)
                    else [r[other] for r in table])
            idx=list(range(start,start+37))
            k=max(idx,key=lambda i:abs(values[i]-target[i+36]))
            err=abs(values[k]-target[k+36])
            norm=max(max(abs(values[i]),abs(target[i+36])) for i in idx)
            yield dict(**base,level=level,leg=leg,metric=Q[j] if j<5 else key,
                       index=k,degree=ANGLES[k],opposite_degree=ANGLES[k+36],
                       max_abs_gap=err,relative_to_pair_peak_pct=pdiv(err,norm))

def write(out,name,rows):
    with (out/name).open("w",encoding="utf-8",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
def main(root,out):
    out.mkdir(parents=True,exist_ok=True)
    cases=read(root/FINE)
    panels,coverage,halves,ast= [],[],[],[]
    for row in cases:
        h=row["thickness_mm"]
        waist=row["waist"]
        end="free" if row["lower_pole"]=="free_yaw" else "sync"
        key=str(round(float(h)*10))+("F" if waist=="fixed" else "C")+end[0].upper()
        co,path=loadold(root,key)
        n=int(row["accepted_controls"])
        full=row["complete_first_return"]=="True"
        need((key in ["8CF","8CS"])==full,(key,full))
        need(n==(145 if full else 1+round(float(row["through_outgoing_deg"]))//5) and
             round(float(row["last_control_deg"]))==ANGLES[n-1] and
             row["last_leg"]==("return" if full else "outgoing"), key)
        base=dict(h_mm=h,waist=waist,lower=end)
        hi=None
        if full:
            hi=read(root/HIGH80[end])
            check(hi,HIGH80[end],"index")
            need(all(abs(float(r["upper_Nm"])+float(r["lower_Nm"])-float(r["total_Nm"]))<1e-9 for r in hi),key)
            cols=HIGH+["amplitude_ratio","total_potential_J","membrane_J","bending_J",
                        "middle_abs","exterior_abs","interior_abs"]
            halves.extend(halfturn(base,hi,cols,"high"))
            for i in (0,36,72,108,144):
                r=hi[i]
                ast.append(dict(**base,index=i,theta_deg=ANGLES[i],
                                same_endpoint_as_initial=int(r["endpoint_sha256"]==hi[0]["endpoint_sha256"]),
                                **{k:float(r[k]) for k in cols}))
        halves.extend(halfturn(base,co,SHORT,"coarse"))
        extra=loads120(root,row,end) if key in ('6CF','6CS') else None
        for j,name in enumerate(Q):
            new=[float(r[HIGH[j]]) for r in hi] if full else None
            panels.append(compare(dict(**base,controls=n),row,name,n,[r[j] for r in co],new,
                                  {24:extra[j]} if extra is not None else {}))
        rays={(i<=72,ANGLES[i]%180) for i in range(n) if ANGLES[i]%180}
        folded={phase for _,phase in rays}
        def common_states(start):
            if hi is None:
                return None
            return sum(hi[i]['endpoint_sha256']==hi[i+36]['endpoint_sha256']
                       for i in range(start,start+37))
        coverage.append(dict(**base,controls=n,through_outgoing_deg=round(float(row["through_outgoing_deg"])),
                           missing_outgoing=max(0,73-n),missing_return=145-max(73,n),
                           missing_nonzero_mod180_directed=70-len(rays),
                           missing_nonzero_mod180_either=35-len(folded),
                           missing_nonzero_mod180_grid_points=4*(35-len(folded)),
                           same_halfturn_endpoint_pairs_out_of_37_out=common_states(0),
                           same_halfturn_endpoint_pairs_out_of_37_back=common_states(72),
                           coarse_source=path))
    need(len(coverage)==len(set((r['h_mm'],r['waist'],r['lower']) for r in coverage))==16
         and sum(r['controls'] for r in coverage)==604,"inventory")
    write(out,"grip_604_coverage_4f20805d.csv",coverage)
    write(out,"grip_604_load_comparison_4f20805d.csv",panels)
    write(out,"grip_604_half_turn_4f20805d.csv",halves)
    write(out,"grip_604_even_half_turns_4f20805d.csv",ast)
    print({k:sum(r[k] for r in coverage) for k in coverage[0] if k.startswith("missing")})
    for complete in (False,True):
        selected=[r for r in panels if (r["controls"]==145)==complete and r["curve_screen"]!="structural_zero"]
        values=[r["curve_pct_or_lower_bound"] for r in selected]
        print("full paths" if complete else "prefixes", "nonzero load columns",len(values),
              "curve discrepancies >2%",sum(x>2 for x in values),"range %",min(values),max(values),
              "peak discrepancies >2% established",sum(r["peak_screen"]=="over_2pct" for r in selected))

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base",type=Path)
    parser.add_argument("--out",type=Path)
    opts=parser.parse_args()
    main(opts.base,opts.out or opts.base/"results")

