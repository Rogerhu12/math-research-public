#!/usr/bin/env python3
"""Bind each genuine native, local, and global position tensor of a selected chart/stress torus."""
from pathlib import Path
from fractions import Fraction as Q
from bisect import bisect_right
from types import SimpleNamespace
import argparse, hashlib, importlib.util, json, math
import numpy as np
HERE=Path(__file__).resolve().parent
def module(name):
    sp=importlib.util.spec_from_file_location(name,HERE/(name+".py"));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
E=module("3f95_short_toroidal_fitted_packet");X=module("3f95_short_toroidal_chart_strain");C=module("3f95_short_toroidal_chart_successor")
def sha(p):return X.A.sha(Path(p))
def read(p):return json.loads(Path(p).read_bytes())
def ar(x):return X.D.arrsha(np.ascontiguousarray(x,dtype="<f8"))
def channels(m):return [(k,a) for k in range(m+1) for a in range(3) if k or a!=1]
class Piece:
    def __init__(self,arr,frequencies,extent,maxmode):
        if not arr or any(x.shape!=arr[0].shape for x in arr):raise ValueError("Incompatible physical correction bases")
        n=arr[0].shape[0]+1;self.mesh=[Q(float(y))*Q(extent) for y in np.linspace(0,1,n+1)]
        self.knots=[self.mesh[0]]*5+self.mesh+[self.mesh[-1]]*5
        want=[(k,a) for k in frequencies for a in range(3) if k or a!=1]
        if len(want)!=arr[0].shape[1]:raise ValueError("Inconsistent true angular modes")
        ids={key:j for j,key in enumerate(channels(maxmode))}
        self.indices=[ids[key] for key in want]
        zeros=[Q(0)]*len(want)
        self.b=[zeros]*3+[[sum((Q(float(x[i,j])) for x in arr),Q(0)) for j in range(len(want))] for i in range(n-1)]+[zeros]*3
    def add(self,lo,hi,inv,rows):
        if lo>=self.mesh[-1]:return
        i=bisect_right(self.mesh,lo)-1
        if i<0 or hi>self.mesh[i+1]:raise ArithmeticError("The common partition skipped a true knot")
        at=[E.basis(lo+(hi-lo)*Q(j,5),self.knots,i+5) for j in range(6)]
        for target,weights in zip(rows,inv):
            w=[sum((c*q[k] for c,q in zip(weights,at)),Q(0)) for k in range(6)]
            if min(w)<0 or sum(w)!=1:raise ArithmeticError("Bad exact extraction")
            for col,j in enumerate(self.indices):
                target[j]+=sum((a*self.b[i+k][col] for k,a in enumerate(w) if a),Q(0))
def correction(local,frequencies,extra):
    if not extra:raise ValueError("A selected chart correction is required")
    maxmode=max(max(frequencies),max((x.shape[1]-2)//3 for x in extra))
    pieces=[Piece([local],frequencies,.25,maxmode)]
    groups={}
    for x in extra:groups.setdefault(x.shape,[]).append(x)
    for shape,items in groups.items():pieces.append(Piece(items,range((shape[1]-2)//3+1),1.,maxmode))
    mesh=sorted({q for piece in pieces for q in piece.mesh})
    if mesh[0]!=0 or mesh[-1]!=1 or any(Q(float(z))!=z for z in mesh):raise ValueError("Nonrepresentable common knots")
    grid=[Q(j,5) for j in range(6)]
    inv=E.invert([[math.comb(5,j)*u**j*(1-u)**(5-j) for j in range(6)] for u in grid])
    out=[]
    for lo,hi in zip(mesh,mesh[1:]):
        rows=[[Q(0)]*(3*maxmode+2) for _ in range(6)]
        for piece in pieces:piece.add(lo,hi,inv,rows)
        out.append([[E.float_box(z) for z in row] for row in rows])
    return dict(space=[len(mesh)-1,maxmode],mesh=list(map(float,mesh)),bernstein=out)
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("chart-work","manifest","data","fitted96","out"):ap.add_argument("--"+k,type=Path,required=True)
    ap.add_argument("--stress-work",type=Path)
    o=ap.parse_args();o.out.mkdir(parents=True,exist_ok=False);base=o.chart_work/"archive"
    old=read(o.chart_work/"complete-chart-continuation.json");run=read(o.stress_work/"complete-stress-continuation.json") if o.stress_work else old
    if old["target"]!=run["target"] or run["fields"][:4]!=old["fields"] or old["reference"]!=run["reference"]:raise ValueError("Different physical chains")
    packet=read(o.fitted96);spectral=read(base/"spectral-pairs/actual-torus-spectral-96.json");atom=read(base/"native-pairs/native-atom-result.json")
    loc=read(base/"local72/localized-torus-result.json");qbytes=base/"base-pairs/complete-frozen-metric.npz"
    if (run["reference"]!=sha(qbytes) or packet["reference_archive"]!=run["reference"] or packet["target"]!=run["target"] or
        packet["fitted_archive"]!=spectral["child"] or packet["fitted_coefficient"]!=spectral["child_coefficient"] or
        atom["parent"]!=[run["target"],spectral["child"],spectral["child_coefficient"]] or atom["target_packet"]!=sha(qbytes) or
        loc["target"]!=run["target"] or loc["physical_parent"]!=atom["extended_field"] or loc["selected_field"]!=run["fields"][0]):
        raise ValueError("The native, local or spectral physical inputs differ")
    nf=base/"native-pairs/native-atom-field.npz";lf=base/"local72/local-spectral-selected.npz"
    if sha(nf)!=atom["extended_field"] or sha(lf)!=loc["selected_field"]:raise ValueError("Wrong actual binary input")
    with np.load(nf) as z:
        aa=z["atoms"].copy();oldx=z["x"].copy()
        if (z["shape"].tolist()!=packet["actual"]["shape"] or list(map(int,z["space"]))!=packet["actual"]["space"] or
            str(z["target_sha"])!=run["target"] or str(z["parent_sha"])!=spectral["child"] or
            z["windows"].tolist()!=[[.015,.103],[.085,.205],[.185,.315],[.245,.315]] or z["angles"].tolist()!=[0,3,6] or
            str(z["formula"])!="parent96+projected_harmonic_windows*(native_at_cut_plus_s-parent96)"):
            raise ValueError("The archived physical inlet or native window convention differs")
    if ar(aa)!=atom["atom_sha"] or ar(oldx)!=spectral["child_coefficient"]:raise ValueError("Wrong native atom or spectral coordinates")
    with np.load(lf) as z:
        y=z["x"].copy();fr=tuple(map(int,z["frequencies"]));n,high=map(int,z["space"]);local=y.reshape(n-1,-1)
        if (str(z["parent_sha"])!=sha(nf) or str(z["original96"])!=spectral["child"] or str(z["target_sha"])!=run["target"] or
            float(z["local_end"])!=.25 or str(z["coefficient_sha"])!=ar(y)):
            raise ValueError("The effective local support, physical parent, or selected field differs")
    if ar(y)!=loc["selected_coefficients"] or fr!=tuple(range(13))+tuple(range(32,high+1)):raise ValueError("Wrong selected local modes")
    provenance=[];extra=[];chain=[]
    for j,(rp,apath) in enumerate(run["ancestors"]):
        home=(o.chart_work/("stage-%d-audit"%(j+1))) if j<3 else (o.stress_work/("level-%d"%(j-2))/"audit")
        if (home/"selected.npz").is_file():rp,apath=home/"result.json",home/"selected.npz"
        z=read(rp)
        if z["target"]!=run["target"] or z["field"]!=run["fields"][j+1] or sha(apath)!=z["field"] or z["parent"]!=run["fields"][j] or not z["unchanged_six_grids_decrease"]:raise ValueError("Different true chart position")
        with np.load(apath) as f:
            c=f["c"].copy()
            if str(f["parent"])!=z["parent"] or str(f["target"])!=z["target"] or ar(c)!=z["coefficient"]:raise ValueError("Wrong chart tensor")
        provenance.append(dict(field=z["field"],coefficient=z["coefficient"],receipt=sha(rp)));extra.append(c)
        chain.append([str(Path(rp).resolve()),str(Path(apath).resolve())])
    if len(provenance)+1!=len(run["fields"]):raise ValueError("Incomplete physical chain")
    native_manifest=read(o.manifest)
    if sha(o.manifest)!="7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e" or sha(o.manifest.parent/native_manifest["payload_file"])!=packet["donor"] or packet["donor"]!="5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90" or sha(o.data)!="359d491cd592962d467fdd538013977ee9a92070346de41c227d9ca3e1ef3bd0":raise ValueError("Different authoritative donor")
    cf=o.out/"chain.json";cf.write_text(json.dumps(chain));C.install(X,cf,"chain")
    opts=SimpleNamespace(archive=base,manifest=o.manifest,data=o.data,kind="pairs",out=o.out/"oracle")
    opts.out.mkdir();p=X.init(opts)
    sites=[]
    for i,j in [(0,0),(9,201),(21,1007),(47,83),(82,809),(121,367),(159,927),(177,97),(224,719),(268,233),(315,671),(322,911),(597,411),(1111,399),(1269,987)]:
        t=(i+.5)/1280;u=(j+.5)*np.pi/(3*1024)
        jets=[z[0,0].tolist() for z in X.field(p,np.array([t]),np.array([u]))]
        sites.append(dict(i=i,j=j,nt=1280,nu=1024,jets=jets,target=p.frozen(np.array([t]))[0].tolist()))
    out=dict(schema="complete-physical-native-local-and-chart-position-v1",base_packet=sha(o.fitted96),donor=packet["donor"],target=run["target"],
        reference=run["reference"],spectral=packet["fitted_archive"],spectral_coefficient=packet["fitted_coefficient"],
        native=sha(nf),atom_coefficient=ar(aa),atoms=aa.reshape(-1).tolist(),
        local=sha(lf),local_coefficient=ar(y),chart=provenance,actual=provenance[-1]["field"],
        final_coefficient=provenance[-1]["coefficient"],correction=correction(local,fr,extra),sites=sites,source=sha(Path(__file__)))
    output=o.out/"position.json"
    with output.open("x") as f:json.dump(out,f,separators=(",",":"),allow_nan=False)
    print(json.dumps(dict(stage="actual_composite_torus_interval_packet",actual=out["actual"],target=run["target"],
        native=out["native"],local=out["local"],global_fields=len(extra),common_space=out["correction"]["space"],sites=len(sites),sha=sha(output))),flush=True)
if __name__=="__main__":main()
