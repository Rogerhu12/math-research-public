"""Receive completed directed Cayley residual jobs, verify every column packet and recompute the joint mathematical budgets."""
import argparse
import base64
from fractions import Fraction as F
import gzip
import hashlib
import json
from math import isqrt
import os
from pathlib import Path
import re
from urllib.request import Request,urlopen

REPO="Rogerhu12/math-research-public"
NAMES=("whole","low1_64","mean","high65","leak129")
SCALE=1<<128
def need(ok,err):
    if not ok:raise ValueError(err)
def can(v):return (json.dumps(v,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
def sha(v):return hashlib.sha256(v).hexdigest()
def up(v):
    n=(v.numerator*SCALE*SCALE+v.denominator-1)//v.denominator
    a=isqrt(n)
    return F(a+int(a*a<n),SCALE)
def down(v):return F(isqrt(v.numerator*SCALE*SCALE//v.denominator),SCALE)
def req(path):
    r=Request("https://api.github.com/repos/"+REPO+path,headers={"User-Agent":"R150-full-physical-volume-receiver","Accept":"application/vnd.github+json"})
    r.add_unredirected_header("Authorization","Bearer "+os.environ["GITHUB_TOKEN"])
    return urlopen(r,timeout=180)
def meta(path):
    with req(path) as v:return json.load(v)
def pkt(record):
    z=base64.b64decode(record["base64"],validate=True)
    need(sha(z)==record["gzip_sha256"],"compressed column packet")
    raw=gzip.decompress(z);need(len(raw)==record["bytes"] and sha(raw)==record["sha256"],"whole original packet")
    data=json.loads(raw);need(can(data)==raw,"canonical original integers")
    return data,raw
def distal_weights():
    """Complete last original MATRIX carrier, only its log-rate interval enters the new tail budget."""
    run=46264391898;job=141350979390;digest="0c93b88da51da58c1e8b03e9f015c46758758d44a4d806726c95ac045223d084"
    j=meta("/actions/jobs/"+str(job))
    need(j["run_id"]==run and j["head_sha"]=="471f254a6b5a992ff8697eabceb632ee7b3d2588" and j["conclusion"]=="success","original final MATRIX carrier")
    with req("/actions/jobs/"+str(job)+"/logs") as f:log=f.read()
    need(len(log)==422398 and sha(log)==digest,"entire immutable donor rate log")
    lines=log.decode("utf-8-sig").splitlines()
    def tagged(k):
        tag=" "+k+" "
        return [l.split(tag,1)[1] for l in lines if tag in l]
    def unique(k):
        s=set(tagged(k));need(len(s)==1,"one full "+k);return s.pop()
    rawterm=unique("R150_PHYSICAL_FULL_SCHUR");need(sha(rawterm.encode())==unique("R150_PHYSICAL_FULL_SCHUR_SHA256"),"whole MATRIX terminal")
    term=json.loads(rawterm);rec=json.loads(unique("R150_MATRIX_SAVED_ROWS"));i0=4650*11//12
    need(rec==term["continuous_mean_grams"] and rec["complete"] and rec["reason"] is None and
         (term["shard"],term["first"],term["end"],term["rows"])==(11,i0,4650,4650-i0),"complete original last shard")
    groups={}
    for item in tagged("R150_MATRIX_GRAM_CHUNK"):
        sh,lo,hi,sr,sg,k,n,seg=item.split();need(int(sh)==11,"one original shard")
        g=groups.setdefault((int(lo),int(hi),sr,sg,int(n)),{});k=int(k)
        need(k not in g or g[k]==seg,"identical mirrored packet");g[k]=seg
    parts=[];pos=i0
    for (lo,hi,sr,sg,n),g in sorted(groups.items()):
        need(lo==pos and 0<hi-lo<=8 and sorted(g)==list(range(n)),"full ordered MATRIX groups")
        z=base64.b64decode("".join(g[k] for k in range(n)),validate=True);x=gzip.decompress(z)
        need(sha(z)==sg and sha(x)==sr and x.count(b"\n")==hi-lo,"complete MATRIX rate group")
        parts.append(x);pos=hi
    pack=b"".join(parts);need(pos==4650 and len(pack)==rec["bytes"] and sha(pack)==rec["sha256"],"whole last MATRIX rows")
    rows=[json.loads(z) for z in pack.splitlines()]
    need(all(r[0]==i and len(r)==7 for i,r in enumerate(rows,i0)),"all original radial indices")
    upper=-F(29317150619912547368976373,2**80);right=F(25,8);weights={}
    for r in reversed(rows):
        a,b=F(r[1]),F(r[2]);need(a<b==right and F(r[3][0])<=F(r[3][1]),"original physical union and signed log rate")
        upper+=(b-a)*max(F(0),-F(r[3][0]));right=a
        # ln(2)<.693148, e.g. sum 2*sum_{n=0}^8 [(1/3)^(2n+1)/(2n+1)] plus geometric remainder.
        w=min(F("1.041"),F(1,2**int((-upper)//F(".693148")))) if upper<=0 else F("1.041")
        weights[a,b]=w
    return weights,{"run":run,"job":job,"provider_sha256":digest,"whole_row_shard_sha256":sha(pack),"R156_uniform_bulk_lower":".00488912"}
def receive(cfg,side):
    root=cfg["stage"]=="root"
    run,job=cfg["run"],cfg["jobs"][side]
    r=meta("/actions/runs/"+str(run));j=meta("/actions/jobs/"+str(job))
    need(r["head_sha"]==cfg["event"] and r["conclusion"]=="success" and r["run_attempt"]==1 and j["run_id"]==run and j["conclusion"]=="success","original completed computation")
    prefix=b"TRUE_ROOT_VOLUME" if root else b"ANCHOR_VOLUME"
    pattern=re.compile(rb"^(?:\xef\xbb\xbf)?[0-9T:.\-]+Z R150_"+prefix+rb"_(INPUT|CELL|TERMINAL) (.+?)\r?\n?$")
    ids=(list(range(-1,32)) if side=="positive" else list(range(32))) if root else (list(range(4640,4655)) if side=="positive" else list(range(3040,3073)))
    whole=hashlib.sha256();chain=hashlib.sha256();seen=0;size=0;start=end=terminal=doc=None
    counts={k:[F(0)]*128 for k in NAMES};low={k:[F(0)]*128 for k in NAMES};coll=[F(0)]*128
    weights,donor=distal_weights() if not root and side=="positive" else ({},None)
    j2=[F(0)]*128;used=[]
    ns=[F(0)]*128;rootj=[F(0)]*128;tent=[F(0)]*128;negweak=[F(0)]*128
    with req("/actions/jobs/"+str(job)+"/logs") as stream:
        for line in stream:
            whole.update(line);size+=len(line);m=pattern.match(line)
            if not m:continue
            kind,data=m.groups();d=json.loads(data)
            if kind==b"INPUT":
                need(doc is None and d["side"]==side and d["source_sha256"]==cfg["source_sha256"],"original producer input")
                doc=d
            elif kind==b"CELL":
                need(seen<len(ids) and d["index"]==ids[seen],"consecutive fully archived cell")
                c=d.copy();record=c.pop("whole");expected=c.pop("chain")
                chain.update(can(c));need(chain.hexdigest()==expected,"ordered descriptor chain")
                v,raw=pkt(record)
                key="complete128_by_five_upper_and_lower_scaled_2m128_sha256" if root else "all128_RMS_upper_and_radial_average_lower_at_scale_2m128_sha256"
                need(sha(raw)==c[key] and set(v)==set(NAMES),"full exact five-band operand")
                l,h=map(F,c["cell"][2:]);length=h-l;need(length>0,"genuine cell length")
                if seen:
                    if side=="positive":need(l==end,"increasing continuous positive cells")
                    else:need(h==start,"decreasing continuous negative cells")
                start,end=l,h
                if donor:
                    overlap=[(max(l,qa),min(h,qb),w) for (qa,qb),w in weights.items() if qa<h and qb>l]
                    need(sum((b-a for a,b,w in overlap),F(0))==length,"all actual source radii covered by rate carrier")
                    need(l>F(1192029371497,5000000000000)+F(3,32),"every positive pilot source is outside every R162 tent")
                    wt=max(w for a,b,w in overlap);used.append(wt)
                    j2=[q+length*F(81,64)*wt/F(".00488912")*F(y,SCALE)**2 for q,y in zip(j2,v["whole"][0])]
                if root:
                    ul,uh,uo=(v[k][0] for k in ("low1_64","high65","mean"));le=v["leak129"][1]
                    for j in range(128):
                        a,b,z,t=(F(q[j],SCALE) for q in (ul,uh,uo,le))
                        need(b>=t,"true high bound dominates contained genuine leak lower")
                        if side=="positive":
                            if h<=F(1192029371497,5000000000000):
                                dual=F(81,64)/F(".83")*(a*a+b*b)+F(".500576")**2*z*z/27
                            else:
                                need(l>=F(1192029371497,5000000000000),"exact positive collar seam")
                                dual=F("2.88918")**2*b*b+(F("4.62436")*a+F(".84164")*z)**2
                            rootj[j]+=length*dual
                            # All low test tents are bounded by one. Subtract only the proven 129+ lower square.
                            tent[j]+=length*up(F(".39")**2*a*a+F(".025")**2*(b*b-t*t))
                        else:
                            # Each archived negative upper is already in H^(1/3) on both physical components.
                            weak=z*z+a*a/17+b*b/67601-(F(1,67601)-F(1,266257))*t*t
                            negweak[j]+=length*up(weak)
                if cfg["stage"]=="end" and side=="negative":
                    ul,uh,uo=(v[k][0] for k in ("low1_64","high65","mean"))
                    lh=v["leak129"][1]
                    for j in range(128):
                        # Subtract only an independently proved LOWER leak square after angular orthogonality.
                        yl=F(ul[j],SCALE)**2/16+F(uh[j],SCALE)**2/260**2
                        yl-=(F(1,260**2)-F(1,516**2))*F(lh[j],SCALE)**2
                        need(yl>=0,"orthogonal true high sub-band square")
                        ns[j]+=F("3.24")*F("1.03")*length*(F("1.461990")*up(yl)+F(".275255")*F(uo[j],SCALE))
                prefix_values={}
                for k,(U,L) in v.items():
                    need(len(U)==len(L)==128 and all(type(x) is int and type(y) is int and 0<=y<=x for x,y in zip(U,L)),"all 128 valid dyadic column bounds")
                    if root and c["partial_true_bracket"]:need(not any(L),"unknown true sublength lower")
                    us=[F(x,SCALE) for x in U];ls=[F(x,SCALE) for x in L]
                    for z,(x,y) in enumerate(zip(us,ls)):
                        if side=="positive":
                            counts[k][z]+=length*x*x;low[k][z]+=length*y*y
                            if root and k=="whole" and h<=F(1192029371497,5000000000000):
                                coll[z]+=length*x*x
                        else:
                            counts[k][z]+=length*x;low[k][z]+=length*y
                    if not root:
                        prefix_values[k]=[str(up(sum(x*x for x in us[:96]))),str(up(sum(x*x for x in us[96:]))),str(max(ls))]
                if not root:need(prefix_values==c["row_RMS_96_32_and_one_lower"],"true original per-cell summary")
                seen+=1
            elif kind==b"TERMINAL":
                need(terminal is None,"unique full terminal")
                terminal=d["actual"];actual_sha=sha(can(terminal))
                need(d["actual_sha256"]==actual_sha,"whole scientific terminal")
    need(doc and terminal and seen==len(ids) and terminal["chain"]==chain.hexdigest() and terminal["side"]==side,"all original rows")
    costs={}
    for k in NAMES:
        x=counts[k] if side=="positive" else [v*v for v in counts[k]]
        l=[down(v) for v in low[k]] if side=="positive" else low[k]
        a,b,m,idx=up(sum(x[:96])),up(sum(x[96:])),max(l),1+l.index(max(l))
        if root:
            q={"HS_96_upper":str(a),"HS_32_upper":str(b),"single_column_lower":str(m),"column_1based":idx}
        else:
            q={"HS_upper_columns_1_96":str(a),"HS_upper_columns_97_128":str(b),"single_column_lower":str(m),"lower_column_1based":idx}
        costs[k]=q
    if root:
        need(terminal["complete"] and terminal["cells"]==seen and terminal["source_bands"]==costs
             and terminal["actual_common_root"] and terminal["independent_jumps"]==0 and not terminal["true_full_high_gate"],"all source bands and true root obligations")
        cc=[str(up(sum(coll[:96]))),str(up(sum(coll[96:])))] if side=="positive" else None
        need(terminal["positive_collar_HS_96_32"]==cc,"full independent collar charge")
    else:
        need(terminal["completed_cells"]==seen and terminal["charges"]==costs and terminal["all_source_frequencies_included"] and not terminal["true_full_response_proved"],"all archived costs and scope")
    distal=None
    if donor:
        J=[up(sum(j2[:96])),up(sum(j2[96:]))]
        distal=dict(donor,max_weight=str(max(used)),J_96_32=list(map(str,J)),raw_primitive_at_fixed_height_96_32=[str(F('30.360794')*z) for z in J],joint_at_fixed_height_96_32=[str(F('61.458312')*z) for z in J])
    root_charge=None
    if root:
        if side=="positive":
            f=[F("7.83")*(F("3.877496")*up(z)+d) for z,d in zip(rootj,tent)]
        else:f=[F("7.83")*z for z in negweak]
        root_charge=[str(up(sum(z*z for z in f[:96]))),str(up(sum(z*z for z in f[96:])))]
    return {"side":side,"source_sha256":cfg["source_sha256"],"run":run,"job":job,"event":cfg["event"],"distal_dual":distal,"true_root_raw_primitive_charge_96_32":root_charge,
            "negative_strict_primitive_groups":[str(up(sum(y*y for y in ns[:96]))),str(up(sum(y*y for y in ns[96:])))] if not root and side=="negative" else None,
            "whole_provider_log_bytes":size,"whole_provider_log_sha256":whole.hexdigest(),"scientific_actual_sha256":actual_sha,
            "verified_rows":seen,"actual":terminal}
def main():
    p=argparse.ArgumentParser();p.add_argument("manifest",type=Path)
    cfg=json.loads(p.parse_args().manifest.read_bytes())
    need(os.environ.get("GITHUB_REPOSITORY")==REPO and os.environ.get("GITHUB_RUN_ATTEMPT")=="1","new authorized short receipt")
    out={"stage":cfg["stage"],"source_sha256":sha(Path(__file__).read_bytes()),"producer_calls":0,
         "original_complete":[receive(cfg,s) for s in ("positive","negative")]}
    if cfg["stage"]=="root":
        pos,neg=out["original_complete"];v=pos["actual"]["interior_lagrange_cut"]
        need(v==neg["actual"]["interior_lagrange_cut"],"identical separate physical cut reconstruction")
        radii=list(map(F,v["true_radii"]));idx=v["node_indices"];pt=F(v["cut"]);card=[]
        need(pt==F(9,10) and len(idx)==len(radii)==8 and all(a<b for a,b in zip(radii,radii[1:])),"eight actual distinct cut nodes")
        for i,r in enumerate(radii):
            a=F(1)
            for j,s in enumerate(radii):
                if i!=j:a*=(pt-s)/(r-s)
            card.append(a)
        need(list(map(str,card))==v["cardinal_values"] and sum(card)==1 and F(v["lebesgue"])==sum(map(abs,card))
             and F(v["full_even_cut_trial_bound"])==F("9.960383")*sum(map(abs,card)),"true fixed Lagrange physical cut")
        fees=[(F(a)+F(b))/F(".73524916") for a,b in zip(pos["true_root_raw_primitive_charge_96_32"],neg["true_root_raw_primitive_charge_96_32"])]
        out["root_panel_partial_unscaled_96_32"]=list(map(str,fees))
        out["all_radial_cells_and_infinite_feedback_paid"]=False
    if cfg["stage"]=="end":
        pos,neg=out["original_complete"]; pp=pos["actual"]["charges"]["whole"];nn=neg["actual"]["charges"]["whole"]
        ppbounds=pos["distal_dual"]["raw_primitive_at_fixed_height_96_32"]
        fees=[]
        for k,key in enumerate(("HS_upper_columns_1_96","HS_upper_columns_97_128")):
            p=min(F(ppbounds[k]),F("152.406970")*F(pp[key]))
            # R155 uses unscaled -Iu. Positive y is divided by b; the negative bound is already unscaled.
            n=min(F("2.055")*F(nn[key]),F(neg["negative_strict_primitive_groups"][k]));bb=F(".73524916");cap=F("8.34e-17")/bb
            n_hi=min(n,F("8.22")*F(nn[key])/388)
            charge=p/bb+n+cap
            fees.append(dict(whole_output_for_input_group=key,unscaled_positive_upper=str(p/bb),
                           unscaled_negative_upper=str(n),unscaled_boundary_upper=str(cap),total_upper=str(charge),
                           below_3em6=charge<F("3e-6"),below_8em6=charge<F("8e-6"),
                           high_output_upper=str(p/bb+n_hi+cap),high_output_below_3em6=p/bb+n_hi+cap<F("3e-6"),
                           high_output_below_8em6=p/bb+n_hi+cap<F("8e-6")))
        out["endpoint_pilot_partial_unscaled_error"]=fees
        whole=up(sum(F(row["total_upper"])**2 for row in fees))
        out["joint_partial_unscaled_operator_upper"]=str(whole)
        out["partial_charge_below_R155_full_singular_lower"]=whole<F(".0000168085")
        out["all_radial_cells_and_infinite_feedback_paid"]=False
    print("R150_VOLUME_SMALL_RECEIPT",can({"receipt":out,"receipt_sha256":sha(can(out))}).decode().rstrip())
if __name__=="__main__":main()
