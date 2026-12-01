#!/usr/bin/env python3
"""Laurent public full-budget design, one actual F0 freeze, and refinement."""
from dataclasses import dataclass,asdict
from functools import lru_cache
from pathlib import Path
import hashlib,json,sys,os
import numpy as np
import torch
import laurent_geometry as G
SHARED=G.TOPIC/"scripts"/"run158_spindle_cores"
sys.path.insert(0,str(SHARED))
sys.modules.setdefault("laurent_solver",sys.modules[__name__])
import run158_spindle_solver as engine
from run158_spindle_solver import (canonical_json,sha_json,load_state,validate_state,save_state,
    atomic_json,environment_identity)
DT=G.DT; tt=G.tt
N0=80
@dataclass(frozen=True)
class Stage:
    name:str; nr:int; nm:int; nt:int; outer_steps:int; krylov_steps:int
STAGES=tuple(Stage(*x) for x in (
    ("D1",12,12,3,96,64),("D2",24,24,4,128,96),("D3",40,40,5,160,128),
    ("F1",56,56,6,160,160),("F2",72,72,7,192,192),("F3",88,88,8,224,224)))
DESIGN_SEEDS=tuple(range(12))
def manifest():
    return json.loads((G.TOPIC/"computations"/"laurent-spatial-sections-parameters.json").read_text())
@lru_cache(1)
def source_identity():
    here=Path(__file__).resolve()
    paths=[here,here.with_name("laurent_geometry.py"),here.with_name("laurent_audit.py"),
           here.with_name("laurent_reference.py"),here.with_name("laurent_section.py"),here.with_name("laurent_stream.py"),
           SHARED/"run158_spindle_geometry.py",SHARED/"run158_spindle_solver.py"]
    paths +=[G.TOPIC/"computations"/("laurent-spatial-sections-"+s) for s in
             ("parameters.json","request.json","joint-frozen-metric.md")]
    return {str(p.relative_to(G.TOPIC)):{"bytes":p.stat().st_size,
        "sha256":hashlib.sha256(p.read_bytes()).hexdigest()} for p in paths}
def metric_descriptor(m):
    actual_source=source_identity()
    keys=[k for k in actual_source if k.endswith(("laurent_reference.py","laurent_geometry.py","laurent_section.py"))]
    metric={"model":"ten-wave fixed analytical F0 from R1286, original q,v",
            "constants_binary64_hex":[v.hex() for v in G.physical_constants()],
            "baseline_geometry_and_section":{k:actual_source[k] for k in sorted(keys)},
            "phase_zero_all_shape_and_center_corrections":0}
    return {"actual_target_metric":metric,"initial_metric_sha256":sha_json(metric),
            "design_reservoir_shape":[N0,N0,3],"reservoir_time":"T(1-T) sin(7 pi T)",
            "coeff_hex":[float(x).hex() for x in np.reshape(m,-1)],
            "scope":"D3 freezes the moving design reservoir; every design and stage has used the same reference metric from its outset"}
class Layout:
    def __init__(self,stage):
        self.stage=stage;self.n=2*stage.nr;self.m=2*stage.nm
        self.tailshape=(stage.nt,self.n,self.m,3)
        self.size=N0*N0*3+int(np.prod(self.tailshape))
        self.slices={"metric":slice(0,N0*N0*3),"time":slice(N0*N0*3,self.size)}
    def split(self,x):
        return {"metric":x[self.slices["metric"]],"time":x[self.slices["time"]].reshape(self.tailshape)}
def save_state(path,x,meta):
    path=Path(path);tmp=path.with_name(path.name+".tmp")
    arr=np.asarray(x,dtype="<f8"); constants=G.physical_constants();meta=dict(meta)
    meta["x_sha256"]=hashlib.sha256(arr.tobytes()).hexdigest()
    meta["laurent_physical_constants_sha256"]=G.constants_sha(constants)
    with tmp.open("wb") as out:
        np.savez_compressed(out,x=arr,meta=np.array(canonical_json(meta)),
                            laurent_physical_constants=constants)
    os.replace(tmp,path)
def load_state(path):
    with np.load(path,allow_pickle=False) as block:
        arr=block["x"].copy(); meta=json.loads(str(block["meta"]))
        constants=block["laurent_physical_constants"].copy()
    if (hashlib.sha256(np.asarray(arr,dtype="<f8").tobytes()).hexdigest()!=meta.get("x_sha256") or
        G.constants_sha(constants)!=meta.get("laurent_physical_constants_sha256")):
        raise RuntimeError("Laurent state coefficients or baseline constants changed")
    G.validate_constants(constants)
    return arr,meta
def seed_state(geom,seed):
    gen=np.random.default_rng(1286000+seed)
    l=geom.layout; x=np.zeros(l.size); p=l.split(x); h=p["metric"].reshape(N0,N0,3)
    scale=(seed%4)*.00012
    h[:8,:8]=gen.standard_normal((8,8,3))*scale
    w=p["time"]; w[0,:8,:8]=gen.standard_normal((8,8,3))*(.00035*(seed//4+1))
    if seed==0: x[:]=0
    return x
def prolong(old,x,new):
    a=old.split(x); y=np.zeros(new.size); b=new.split(y)
    b["metric"][:]=a["metric"]
    b["time"][:old.stage.nt,:old.n,:old.m]=a["time"]
    return y
def preconditioner(l):
    def weight(n):
        i=np.arange(n); return np.maximum(8.,2.**(np.floor(np.log2(np.maximum(i,1)))+1))
    def mat(n,m):
        return .35/(1+(.08*weight(n)[:,None])**2+(.08*weight(m)[None,:])**2)
    s=np.ones(l.size); p=l.split(s)
    w=mat(N0,N0); w[l.n:,:]=0.;w[:,l.m:]=0.
    p["metric"][:]=np.broadcast_to(w[...,None],(N0,N0,3)).reshape(-1)
    t=mat(l.n,l.m)
    p["time"][:]=t[None,:,:,None]/(1+np.arange(l.stage.nt)[:,None,None,None]**2)
    return s
def nodes(n,offset=0.):
    return (np.arange(n)+offset)*G.TAU/n
def chebt(n):
    return (1-np.cos(np.arange(n)*G.PI/(n-1)))/2
def radial_nodes(n,hold):
    # Supplemental original-budget stations flank all four material quadrants.
    # Their spacing is a grid parameter, independent of the physical surface.
    frac=(np.arange(n)+(.314159 if hold else .5))/n
    samp=(1-np.cos(np.pi*frac))*np.pi/4
    widths=(1/512)*np.array([0,.125,.25,.5,1,2,4,8,16,32,64])
    if hold: widths=np.unique(np.r_[widths,(1/512)*np.array([.375,.75,1.5,3,6,12,24,48])])
    inquarter=np.unique(np.r_[samp,widths,np.pi/2-widths[1:]])
    return np.concatenate([j*np.pi/2+inquarter for j in range(4)])
def solve_grid(stage,hold):
    n=(2*stage.nr+5)*(2 if hold else 1)
    legacy=(4*stage.nm+8)*(2 if hold else 1)
    degree=G.degrees(2*stage.nm)
    ratio=int(np.ceil(((6 if hold else 4)*degree+1)/legacy));m=legacy*ratio
    return {"u":radial_nodes(n,hold),"q":nodes(m,.314159*ratio if hold else 0),
            "t":chebt(2*stage.nt+(9 if hold else 5))}
def make_data(q,v,t,l):
    return G.Data(q,v,t,l.n,l.m)
def strata(q,v,t,l):
    return make_data(q,v,t,l)
def differential(j,j0):
    h,_,n,area,k,H,K=G.gram_and_shape(j)
    g,schur,_,area0,_,_,_=G.gram_and_shape(j0)
    x,y,z,val=G.relative(h,g,schur)
    return x,y,z,val,n,area,area0,k,H,K
class Geometry:
    def __init__(self,stage,frozen_metric=None):
        self.stage=stage; self.layout=Layout(stage)
        self.fixed_metric=frozen_metric
        self.training=solve_grid(stage,False)
        # Cached constants are true derivative tables, kept separate from every
        # differentiable coefficient evaluation. Audit uses explicit raw batches.
        self._cache={}
    def words(self,x):
        p=self.layout.split(x)
        return p["time"],p["metric"].reshape(N0,N0,3)
    def data(self,u,v,t,cache=True):
        if not cache:return strata(u,v,t,self.layout)
        key=(u.tobytes(),v.tobytes(),float(t))
        if key not in self._cache:self._cache[key]=strata(u,v,t,self.layout)
        return self._cache[key]
    def contact_sample(self,t):
        n=12+2*STAGES.index(self.stage)
        key=("pairs",float(t))
        if key not in self._cache:
            self._cache[key]=make_data(nodes(n),nodes(n+4),t,self.layout)
        return self._cache[key]
    def residual_block(self,x,grid,total,first):
        movie,fixed=self.words(x)
        D=G.upper_design(fixed); witness=.626
        vals=[]; m=total**-.5; nt=len(self.training["t"])
        for t in grid["t"]:
            a=self.data(grid["u"],grid["q"],t,False)
            j,b=a.eval(movie,fixed)
            i1,i2,i3,g,n,ar,ar0,k,_,_=differential(j,b)
            dg=[(j[1]*j[1]-b[1]*b[1]).sum(-1), (j[1]*j[2]-b[1]*b[2]).sum(-1),
                (j[2]*j[2]-b[2]*b[2]).sum(-1)]
            rows=(i1,2**.5*i2,i3,dg[0],2**.5*dg[1]/G.RHO,dg[2]/G.RHO**2,torch.relu(.30-ar/G.RHO),
                  torch.relu(.30-ar0/G.RHO),.3*torch.relu(.1*D*k-1))
            vals.extend((r.reshape(-1)*m for r in rows))
            if first:
                d=self.contact_sample(t); cj,_=d.eval(movie,fixed)
                _,_,normal,_,_,_,_=G.gram_and_shape(cj)
                P=cj[0].reshape(-1,3); N=normal.reshape(-1,3)
                delta=P[:,None,:]-P[None,:,:]
                d2=(delta**2).sum(-1)
                proj=torch.einsum("ijk,ik->ij",delta,N)
                gaps=torch.relu(.2*D*proj.abs()-d2)
                vals.append((gaps/(G.RHO**2*len(P)*nt**.5)).reshape(-1))
        if first: vals.append(torch.relu(.201*D-witness).reshape(1)*10)
        return torch.cat(vals)
    def physical_summary(self,x,grid):
        movie,fixed=self.words(tt(x))
        upp=float(G.upper_design(fixed)); w=.626
        lo=float("inf"); q={"max_gram":0.,"gram_components":[0.,0.,0.],
            "worst":None,"max_operator_curvature":0.,"minimum_actual_area_squared":lo,
            "min_normalized_area":lo,"max_ordered_chord_violation":0.,
            "F0_D_control_upper":upp,"fixed_four_mark_lower":w,"point_count":0}
        uq=grid["u"];v=grid["q"]
        for t in grid["t"]:
            dat=self.data(uq,v,t,False); j,initial=dat.eval(movie,fixed)
            h1,h2,h3,val,n,ar,ar0,k,H,K=differential(j,initial)
            if any(not bool(torch.isfinite(z).all()) for z in [*j,*initial,h1,h2,h3,val,n,ar,ar0,k,H,K]):
                raise FloatingPointError("Nonfinite original holdout tile at time "+str(float(t))+
                                         " and material q "+str(uq.tolist()))
            p=int(torch.argmax(val));ii,jj=divmod(p,len(v))
            hi=float(val[ii,jj]); q["point_count"]+=val.numel()
            if q["worst"] is None or hi>q["max_gram"]:
                q.update(max_gram=hi,worst={"time":float(t),"material_q":float(uq[ii]),
                    "v":float(v[jj]),"relative_matrix":[float(z[ii,jj]) for z in (h1,h2,h3)]})
            q["gram_components"]=[max(s,float(z.abs().max())) for s,z in zip(q["gram_components"],(h1,h2,h3))]
            q["max_operator_curvature"]=max(q["max_operator_curvature"],float(k.max()))
            q["minimum_actual_area_squared"]=min(q["minimum_actual_area_squared"],float((ar**2).min()))
            q["min_normalized_area"]=min(q["min_normalized_area"],float(ar.min()/G.RHO),float(ar0.min()/G.RHO))
            key=("holdpair",float(t))
            if key not in self._cache:
                d=self.contact_sample(t); cj,_=d.eval(movie,fixed)
                P=cj[0].reshape(-1,3); N=G.gram_and_shape(cj)[2].reshape(-1,3)
                delta=P[:,None,:]-P[None,:,:]
                g=.2*upp*torch.einsum("ijk,ik->ij",delta,N).abs()-(delta**2).sum(-1)
                if not bool(torch.isfinite(g).all()):
                    raise FloatingPointError("Nonfinite ordered normal-chord holdout at time "+str(float(t)))
                self._cache[key]=float(torch.relu(g).max())
            q["max_ordered_chord_violation"]=max(q["max_ordered_chord_violation"],self._cache[key])
        return q
def merge_quality(old,v):
    if old is None:return v
    if v["max_gram"]>old["max_gram"]:old["worst"]=v["worst"]
    for k in ("max_gram","max_operator_curvature","max_ordered_chord_violation"):
        old[k]=max(old[k],v[k])
    for k in ("minimum_actual_area_squared","min_normalized_area"):old[k]=min(old[k],v[k])
    old["gram_components"]=[max(a,b) for a,b in zip(old["gram_components"],v["gram_components"])]
    old["point_count"]+=v["point_count"]
    return old
def sampled_constraint_report(q):
    d=q["F0_D_control_upper"]
    vals={"area":max(0.,.30-q["min_normalized_area"]),
          "focal":max(0.,.1*d*q["max_operator_curvature"]-1),
          "ordered_chords":q["max_ordered_chord_violation"]/G.RHO**2,
          "material":max(0.,.201*d-q["fixed_four_mark_lower"])}
    return {"finite":bool(np.all(np.isfinite(list(vals.values())+[
        q["max_gram"],q["minimum_actual_area_squared"]]))),
        "violations":vals,"all_pass":max(vals.values())==0.}
def guards_inactive(q):
    return q["minimum_actual_area_squared"]>1e-24 and q["min_normalized_area"]>0
def freeze(args):
    root=Path(args.design_root); out=Path(args.out)
    rows=[]
    for seed in range(len(DESIGN_SEEDS)):
        dd=root/f"seed-{seed:02d}"
        record=json.loads((dd/"design_complete.json").read_text())
        if (record["stages_complete"]!=["D1","D2","D3"] or
            record.get("seed")!=seed or record.get("state_path")!="D3/complete.npz" or
            record["manifest_hash"]!=sha_json(manifest())):
            raise RuntimeError("All twelve complete original designs are required")
        for original_stage in STAGES[:3]:
            validate_state(dd/original_stage.name/"complete.npz",original_stage,seed,complete=True)
        xx,mm=validate_state(dd/"D3"/"complete.npz",STAGES[2],seed,complete=True)
        if (mm["completed_steps"]!=STAGES[2].outer_steps or
            mm.get("source_identity")!=source_identity()):
            raise RuntimeError("A design stopped before its whole declared budget")
        q=mm["quality"]
        if record.get("quality")!=q:
            raise RuntimeError("Design completion receipt is not the actual completed D3 report")
        gate=sampled_constraint_report(q)
        if not gate["finite"]:
            raise RuntimeError("Completed D3 physical report contains undefined quantities")
        penalty=max([0.]+list(gate["violations"].values()))
        score=q["max_gram"]+100*penalty
        rows.append((score,seed,xx,mm))
    rows.sort(key=lambda z:(z[0],z[1]))
    score,seed,xx,mm=rows[0]
    # Reopen the selected original state after ranking all twelve candidates.
    xx,mm=validate_state(root/f"seed-{seed:02d}"/"D3"/"complete.npz",STAGES[2],seed,complete=True)
    m=np.asarray(Layout(STAGES[2]).split(xx)["metric"])
    descriptor=metric_descriptor(m); digest=sha_json(descriptor)
    out.mkdir(parents=True,exist_ok=True)
    design_gates=[{"seed":s,"sampled_inequalities":sampled_constraint_report(mt["quality"]),
                   "holdout_three_gram_below_1e_minus_6":mt["quality"]["max_gram"]<=1e-6,
                   "guards_inactive":guards_inactive(mt["quality"])}
                  for _,s,_,mt in rows]
    for gate in design_gates:
        gate["passes_declared_d3_numerical_gates"]=(gate["sampled_inequalities"]["all_pass"] and
            gate["holdout_three_gram_below_1e_minus_6"] and gate["guards_inactive"])
    chosen_gate=next(g for g in design_gates if g["seed"]==seed)
    record={
        "descriptor":descriptor,"sha256":digest,"chosen_seed":seed,
        "selection_score":score,"manifest_hash":sha_json(manifest()),
        "all_design_sampled_gate_reports":design_gates,
        "number_designs_passing_declared_d3_numerical_gates":sum(g["passes_declared_d3_numerical_gates"] for g in design_gates),
        "chosen_design_passes_declared_d3_numerical_gates":chosen_gate["passes_declared_d3_numerical_gates"],
        "selected_input_status":("SAMPLED_D3_CANDIDATE_NOT_CERTIFIED" if chosen_gate["passes_declared_d3_numerical_gates"]
                                 else "BEST_ATTEMPT_HAS_FAILED_GATES_CONTINUING_FULL_REFINEMENT"),
        "all_design_scores":[{"seed":s,"score":sc,"quality":mt["quality"]}
                             for sc,s,_,mt in rows],
        "freeze_rule":"lowest independent full holdout relative whole Gram maximum plus 100 times maximum full F0 diameter, sampled focal/ordered normal and immersion or fixed four-mark displacement violation per parameters; ties by seed",
        "initial_metric_sha256":descriptor["initial_metric_sha256"],
        "scope":"the common target metric was fixed before design; one selected D3 moving reservoir is frozen here for all subsequent level transfers"}
    if (out/"frozen_metric.json").exists():
        existing=json.loads((out/"frozen_metric.json").read_text())
        if existing!=record:
            raise RuntimeError("Existing frozen selection cannot be changed")
        saved,sm=validate_state(out/"frozen_input.npz",STAGES[2],seed,digest,m,complete=True)
        if not np.array_equal(saved,xx):
            raise RuntimeError("Existing frozen input differs from the original selected D3 state")
        return
    # Actual selected state is atomically committed before the once-only JSON.
    if (out/"frozen_input.npz").exists():
        saved,sm=validate_state(out/"frozen_input.npz",STAGES[2],seed,digest,m,complete=True)
        if not np.array_equal(saved,xx):
            raise RuntimeError("Interrupted freeze contains a different selected input")
    else:
        save_state(out/"frozen_input.npz",xx,{**mm,"frozen_metric_hash":digest})
    # The JSON is the LAST atomic commit marker. A restart before it completes
    # the same selected freeze; a restart after it validates and reuses it.
    atomic_json(out/"frozen_metric.json",record)
    print(canonical_json({"event":"metric_frozen","sha256":digest,
                          "seed":seed,"score":score}),flush=True)

from laurent_stream import solve_stage
for name in ("solve_stage","load_state","save_state","freeze","STAGES","DESIGN_SEEDS","Geometry","Layout","manifest","metric_descriptor",
             "source_identity","seed_state","prolong","preconditioner","solve_grid",
             "sampled_constraint_report","merge_quality","guards_inactive","tt","DT"):
    setattr(engine,name,globals()[name])
if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="refine" and "--frozen" in sys.argv:
        load_state(Path(sys.argv[sys.argv.index("--frozen")+1])/"frozen_input.npz")
    engine.main()
