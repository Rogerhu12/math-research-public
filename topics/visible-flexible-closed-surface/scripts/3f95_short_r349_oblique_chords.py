"""Check cross-angle intrinsic length requirements on an actual frozen bridge.

A closed C2 surface of reach r has all normal curvatures at most 1/r.
Every shortest geodesic between two fixed ports must turn away from their
tangent planes before aligning with its spatial chord. Compare this lower
bound with explicit trial paths in the literal stored rotational metric.
The floating quadrature/phase diagnostics locate witnesses for interval proof.
"""
import argparse
import importlib.util
import json
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
HERE=Path(__file__).resolve().parent


def module(path):
    spec=importlib.util.spec_from_file_location(path.stem,path)
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj)
    return obj


def cartesian(v,u):
    c,s=np.cos(u),np.sin(u)
    return np.stack((c*v[:,0]-s*v[:,1],s*v[:,0]+c*v[:,1],v[:,2]),axis=1)


def unit(v):
    speed=np.linalg.norm(v,axis=-1)
    if np.min(speed)<1e-12:raise ValueError("Degenerate physical port vector")
    return v/speed[:,None]


def trace(table,u):
    x,v,t=[cartesian(table[a,b],u) for a,b in ((0,0),(1,0),(0,1))]
    return x,unit(v),unit(np.cross(v,t))


def dot(x,y):
    return np.einsum("ij,ij->i",x,y)


def endpoint_cost(angles,d,r):
    """Disjoint-end integral with each interval no longer than d/2."""
    b=np.minimum(angles,d/(2*r))
    return r*(b-np.sin(angles)+np.sin(angles-b))


def lower_bounds(left,right,r,meridian):
    x0,t0,n0=left;x1,t1,n1=right
    chord=x1-x0;d=np.linalg.norm(chord,axis=1);e=unit(chord)
    th=np.stack([np.arcsin(np.clip(abs(dot(n,e)),0,1)) for n in (n0,n1)])
    lower=d+endpoint_cost(th,d,r).sum(axis=0)
    oriented=None
    if meridian:
        direction=np.stack([np.arccos(np.clip(dot(t,e),-1,1)) for t in (t0,t1)])
        oriented=d+endpoint_cost(direction,d,r).sum(axis=0)
    return d,lower,oriented


def target(metric,design,ports,d,t,space,x):
    data=[]
    for first in range(0,len(t),24):
        g=metric.target(design,ports,d,np.asarray(t[first:first+24]),space,x)
        if np.min(g)<=0 or not np.all(np.isfinite(g)):raise ValueError("Invalid actual target")
        data.append(g)
        ports.left_fields.clear();ports._full_lift.clear()
    return np.concatenate(data)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    replay=module(Path(__file__).resolve().parent/"3f95_short_arc_frozen_ports.py")
    replay.arguments(p)
    for a in ("baseline-scripts","from-work","data","manifest","out"):
        p.add_argument("--"+a,type=Path,required=True)
    p.add_argument("--name",default="fixed-target.npz")
    p.add_argument("--radius",type=float,default=.113)
    p.add_argument("--spans",type=int,default=192)
    p.add_argument("--angles",type=int,default=151)
    p.add_argument("--multi-anchor",type=int,default=0)
    p.add_argument("--harmonic-energy",type=int,default=0,metavar="FULL_CIRCLE_ANGLES")
    args=p.parse_args()
    if not 0<args.radius<1 or args.spans<32 or args.angles<17:raise ValueError("Invalid sampling parameters")
    base=module(args.baseline_scripts/"3f95_short_arc_gentle_r349.py")
    arc,design,reg,metric=base.arc,base.design,base.reg,base.metric
    choices=list(args.from_work.rglob(args.name))
    if len(choices)!=1:raise ValueError("Need one actual frozen metric packet")
    packet=choices[0]
    with np.load(packet,allow_pickle=False) as f:
        d=tuple(map(float,f["physical"]));space=tuple(map(int,f["space"]));x=f["x"].copy()
        rot=int(f["rotation"]);tid=str(f["target_sha"]);donor=str(f["donor"])
        recorded=f["g"].copy();check_t=f["t"].copy()
    ports=replay.actual(base,args.manifest,args.data,packet,rot,donor,args)
    if not np.array_equal(recorded,metric.target(design,ports,d,check_t,space,x)):
        raise ArithmeticError("The frozen target values were not reproduced")
    L=d[3];eps=metric.WIDTH/L
    mesh=np.unique(np.clip(np.r_[np.linspace(0,1,args.spans+1),np.arange(space[0]+1)/space[0],
               eps*np.array([metric.INNER,1]),1-eps*np.array([metric.INNER,1])],0,1))
    m=(mesh[:-1]+mesh[1:])/2;h=np.diff(mesh)
    gm=target(metric,design,ports,d,m,space,x)
    rule=[]
    for order in (4,8):
        gx,gw=np.polynomial.legendre.leggauss(order)
        points=m[:,None]+h[:,None]*gx/2
        g=target(metric,design,ports,d,points.ravel(),space,x).reshape(len(h),order,2)
        rule.append((g,gw/2))
    u=np.arange(args.angles)*2*np.pi/(3*args.angles)
    left=trace(ports.left(u),u)
    rows=[]
    def add(slope,family,parameter):
        delta=L*float(h@slope)
        if delta>np.pi+1e-10:return
        q=u+delta
        right=trace(ports.right(*d[:3],q),q)
        lengths=[L*float(h@(np.sqrt(g[:,:,0]+g[:,:,1]*slope[:,None]**2)@w)) for g,w in rule]
        upper=lengths[-1]
        if not upper>0:raise ArithmeticError("Invalid trial path length")
        ch,turn,mer=lower_bounds(left,right,args.radius,abs(delta)<1e-16)
        row=dict(family=family,path_parameter=float(parameter),delta=delta,target_path=upper,quadrature4_8=abs(upper-lengths[0]))
        for tag,val in (("chord",ch),("reach",turn),("exact_meridian",mer)):
            if val is None:continue
            i=int(np.argmax(val))
            row[tag]=dict(u=float(u[i]),spatial_lower=float(val[i]),ratio=float(val[i]/upper),
                          relative_metric_requirement=float((val[i]/upper)**2-1))
        rows.append(row)
    E,G=gm.T
    for v in np.unique(np.r_[np.linspace(0,.95,73),1-10.**(-np.linspace(1.35,7,41))]):
        momentum=v*np.sqrt(G.min())
        slope=momentum*np.sqrt(E/G)/np.sqrt(G-momentum**2)
        add(slope,"piecewise_Clairaut",momentum)
    base_slope=np.sqrt(E)/G
    for delta in np.linspace(0,np.pi,65)[1:]:
        add(delta*base_slope/(L*float(h@base_slope)),"normalized_warped_linear",delta)
    def worst(k):
        return max((r for r in rows if k in r),key=lambda r:r[k]["ratio"])
    result=dict(schema="actual-frozen-two-port-cross-angle-reach-chord-v1",source=arc.hashfile(Path(__file__)),
        target_sha=tid,packet_sha=arc.hashfile(packet),donor_sha=donor,space=space,physical=d,rotation=rot,
        reach=args.radius,angles=args.angles,spans=len(h),paths=len(rows),integral_mesh=mesh.tolist(),maximum_quadrature_change=max(r["quadrature4_8"] for r in rows),
        frozen_common_g=design.arrsha(recorded),worst_chord=worst("chord"),worst_reach=worst("reach"),
        meridian_direction_test=worst("exact_meridian"),rows=rows,
        interpretation="Floating path evaluation. Positive lower ratios require directed validation; the meridian-direction test is necessary only for an exact isometry of the prescribed metric.")
    summary={k:v for k,v in result.items() if k not in ("rows","integral_mesh")}
    if args.harmonic_energy:
        energy=module(HERE/"3f95_short_arc_harmonic_energy.py")
        energy.self_test()
        evidence=energy.probe(trace,ports,d,mesh,rule,args.harmonic_energy)
        result["harmonic_energy"]=evidence
        summary["harmonic_energy"]={k:evidence[k] for k in ("conformal_height","area_per_angle","quadrature_changes","worst","necessary_relative")}
    if args.multi_anchor:
        multi=module(HERE/"3f95_short_arc_multi_anchor_obstruction.py")
        evidence=multi.probe(trace,ports,d,mesh,rule,gm,args.multi_anchor,args.radius)
        result["multi_anchor"]=evidence
        summary["multi_anchor"]={k:v for k,v in evidence.items() if isinstance(v,(float,int,str,bool))}
        winner=evidence.get("worst",{})
        if isinstance(winner,dict):
            summary["multi_anchor"]["worst"]={k:v for k,v in winner.items() if k in ("t","u","necessary_relative")}
            if isinstance(winner.get("with_normals"),dict):
                summary["multi_anchor"]["with_normals_lower"]=winner["with_normals"].get("lower")
    with args.out.open("x") as fp:json.dump(result,fp);fp.write("\n")
    print(json.dumps(summary),flush=True)


if __name__=="__main__":
    main()
