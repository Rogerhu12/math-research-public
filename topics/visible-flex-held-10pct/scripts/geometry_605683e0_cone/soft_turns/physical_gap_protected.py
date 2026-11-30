"""Solve the actual twofold protected core at a prescribed physical support gap via its true material jets."""
import argparse
import inspect
import json
import subprocess
import sys
from pathlib import Path
from types import CellType,FunctionType,MethodType,ModuleType,SimpleNamespace

import numpy as np

import turn_profile
from exact_protected_inlet import adapter, parameter_jets
from positive_joint import KIND
from protected_profile import ProtectedTurns
from regular_joint import solve_step
from solve import HERE,digest


def replace_cell(fn,key,new):
    names=fn.__code__.co_freevars
    cells=list(fn.__closure__)
    cells[names.index(key)]=CellType(new)
    out=FunctionType(fn.__code__,fn.__globals__,fn.__name__,fn.__defaults__,tuple(cells))
    out.__kwdefaults__=fn.__kwdefaults__
    return out

def get_cell(fn,key):return fn.__closure__[fn.__code__.co_freevars.index(key)].cell_contents

def signed_reference(reference):
    path=Path(inspect.getfile(reference))
    if digest(path)!="a529904e265ddc95635c6c6601ea173eb0e1383a75e458d3eaee024fe7078ead":raise ValueError("Different registered planar support basis")
    code=path.read_text()
    before="if not np.isfinite(q) or q<0:"
    if code.count(before)!=1:raise ValueError("Unexpected signed-coordinate anchor")
    mod=ModuleType("twofold_signed_normal_support")
    mod.__file__=str(path)
    exec(compile(code.replace(before,"if not np.isfinite(q):"),str(path),"exec"),mod.__dict__)
    return mod.PlanarSupportCore


def physical_gap_coordinate(obj):
    native=obj.initial.__func__
    factory=get_cell(native,"PlanarSupportCore")
    signed=replace_cell(factory,"reference",signed_reference(get_cell(factory,"reference")))
    lam=float(factory.flattening_settings["homotopy"])
    cache={"a1":None}
    endpoints=np.array([0.,np.pi/2])
    class PhysicalGap:
        def __init__(self,q,corrections=(),base_mode=2):
            if base_mode!=2:raise ValueError("Expected the twofold material model")
            others=np.asarray(corrections,float);target=2*float(q)
            a1=cache["a1"]
            if a1 is None:a1=float(q-np.sum(others[1::2])-.19*lam)
            def evalat(a):
                c=signed(a,others,2)
                points=c.evaluate(endpoints)["F"]
                jac=c.parameter_derivatives(endpoints)
                return c,float(points[0,0]-points[1,1]-target),jac[:,0,0]-jac[:,1,1]
            try:core,err,G=evalat(a1)
            except FloatingPointError:
                a1=float(q-np.sum(others[1::2]));core,err,G=evalat(a1)
            for it in range(22):
                if abs(err)<3e-13:break
                if G[0]<=1e-5:raise FloatingPointError("Support gap is not locally a positive physical coordinate")
                move=float(np.clip(-err/G[0],-.055,.055))
                for back in range(16):
                    candidate=a1+2.**(-back)*move
                    try:other,dr,jets=evalat(candidate)
                    except FloatingPointError:continue
                    if abs(dr)<abs(err):
                        core,err,G,a1=other,dr,jets,candidate
                        break
                else:raise FloatingPointError("No convex material-support branch at requested true gap")
            else:raise FloatingPointError("Material true-gap Newton did not converge")
            if G[0]<=1e-5:raise FloatingPointError("Singular physical center-gap coordinate")
            self.physical=core;self.G=G;self.target=target;self.error=err;self.a1=a1
            cache["a1"]=a1

        def __getattr__(self,key):return getattr(self.physical,key)
        def columns(self,physical):
            d=np.array(physical,copy=True)
            d[1:]-=(self.G[1:]/self.G[0])[:,None,None]*physical[0]
            d[0]=2*physical[0]/self.G[0]
            return d
        def parameter_derivatives(self,theta):return self.columns(self.physical.parameter_derivatives(theta))
        def jet_parameter_derivatives(self,theta):
            return tuple(self.columns(z) for z in parameter_jets(self.physical,theta))
        def summary(self):
            data=self.physical.summary()
            data.update(imposed_physical_axis_gap=self.target,physical_axis_gap_residual=self.error,
                        gap_derivative_wrt_true_a1=float(self.G[0]),physical_support_a1=self.a1,
                        mathematical_coordinate="(G/2,original higher support coefficients); original convexity radius guard retained")
            return data

    obj.initial=MethodType(replace_cell(native,"PlanarSupportCore",PhysicalGap),obj)


def solve(a):
    raw=json.loads((a.restart/"summary.json").read_text())
    if raw.get("physical_shoulder_kind")!=KIND or not raw["solver_success"] or raw["physical_shoulder_sha256"]!=digest(HERE/"protected_profile.py"):
        raise ValueError("Different real protected shoulder")
    turn_profile.Turns=ProtectedTurns
    controls=list(raw["turn_caps"]);m=a.modes;mu=min(1.,2*a.lam)
    o=SimpleNamespace(source=a.source,out=a.out,freeze=a.freeze,restart=a.restart,modes=m,q=raw["requested_q"],
                      cap_modes=max(24,2*m),radial=max(12,m),tol=a.tol,max_nodes=3600,turn_caps=controls,linear_peak=raw["peak"])
    base=adapter(a.lam,mu,controls,physical_gap_coordinate)
    def attach(obj):
        base(obj)
        old=obj.physical_core_statistics
        def stats():
            d=old();g=obj._core
            if abs(d["axis_support_gap"]-g.target)>2e-12:raise ValueError("Changed true projected-axis support control")
            d.update(true_gap_gauge=True,physical_raw_a1=g.a1,physical_gap_control=g.target,
                     physical_gap_residual=g.error,physical_gap_a1_derivative=float(g.G[0]),signed_core_source_sha256="a529904e265ddc95635c6c6601ea173eb0e1383a75e458d3eaee024fe7078ead",
                     gap_gauge_source_sha256=digest(__file__),actual_primary_role="half the measured support gap, original raw first coefficient stored separately")
            return d
        obj.physical_core_statistics=stats
    solve_step(o,attach,design=a.freeze is None)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ["source","out"]:p.add_argument("--"+key,type=Path,required=True)
    for key in ["initial","restart","freeze"]:p.add_argument("--"+key,type=Path)
    p.add_argument("--lam",type=float);p.add_argument("--modes",type=int);p.add_argument("--tol",type=float,default=4e-6)
    a=p.parse_args()
    if a.restart:solve(a);return
    a.out.mkdir(parents=True,exist_ok=False);prior=a.initial;serial=0
    row=json.loads((prior/"summary.json").read_text());m=row["modes"]
    def trial(lam,m,freeze=None,tol=4e-6):
        nonlocal serial
        serial+=1;dest=a.out/f"step-{serial:03d}"
        cmd=[sys.executable,"-u",__file__,"--source",a.source,"--out",dest,"--restart",prior,"--lam",str(lam),"--modes",str(m),"--tol",str(tol)]
        if freeze:cmd+=["--freeze",freeze]
        rc=subprocess.run(cmd).returncode
        if rc==22:raise RuntimeError("Material coordinate implementation exception")
        if rc or not (dest/"accepted-ready").exists():return None
        rr=json.loads((dest/"summary.json").read_text())
        print(json.dumps(dict(event="actual_gap_gauge",step=serial,homotopy=lam,lift=rr["true_inlet_lift"],
                    actual_gap=rr["axis_support_gap"],raw_first=rr["physical_raw_a1"],gap_derivative=rr["physical_gap_a1_derivative"],
                    metric=rr["audit"]["metric_l1"],peak=rr["peak"],curvature_error=rr["core_arc_curvature_residual"])),flush=True)
        return dest
    lam=0.;queue=[0.,.025,.07,.14,.25,.4,.55,.7,.85,1.]
    while queue and serial<42:
        target=queue.pop(0);got=trial(target,m)
        if got is None:
            if target-lam<=.001:raise RuntimeError("Actual gap-controlled branch stopped at "+str(lam))
            queue[:0]=[(lam+target)/2,target]
        else:prior=got;lam=target
    if lam!=1:raise RuntimeError("True-gap branch did not reach the full window")
    freeze=prior
    for mm in (m,m+2,m+4,m+8,m+12,24):
        got=trial(1.,mm,freeze,2e-7)
        if got is None:raise RuntimeError("Complete physical-gap core stopped at fixed-metric refinement")
        prior=got

if __name__=="__main__":
    try:main()
    except (AttributeError,KeyError,TypeError,ImportError,IndexError):
        import traceback
        traceback.print_exc();sys.exit(22)
