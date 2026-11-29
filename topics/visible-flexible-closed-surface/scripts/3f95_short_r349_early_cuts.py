"""Enclose earlier native R21 receiving cuts with the complete retained annulus.

Read the original physical binary Hermite jets. Geometry is invariant under the
orientation-preserving material angle chart, so use its native angle psi.
Include every quintic radial span, all angular cells, and the exact signed
post-placement R347 field. The outer suffix from 1.84 to the pole is R349.
"""
import argparse
from fractions import Fraction as Q
import gzip
import importlib.util
import io
import json
import os
from pathlib import Path
import time

for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[name]="1"
import numpy as np
from mpmath import iv
HERE=Path(__file__).resolve().parent
NOTES=HERE.parent/"notes"

def module(stem):
    sp=importlib.util.spec_from_file_location(stem,HERE/(stem+".py"))
    val=importlib.util.module_from_spec(sp);sp.loader.exec_module(val)
    return val
F=module("3f95_finite_collar_gram")
I=module("3f95_strong_finite_collar_geometry")
lo,hi=F.lo,F.hi
iv.dps=44
ENDS=(1.12,1.25,1.40,1.55,1.70,1.80,1.84)
SCALES=(.985,1.015,1.045)
SHIFTS=(-.225,-.175,-.125,-.085,-.055)

def box(x):
    z=float(x)
    return (lo(z),hi(z))

def trig(n,m):
    # Cover the closed half sector [0,pi/3]. Native x/z use cos(3j psi);
    # y uses sin(3j psi) in the moving cylindrical basis. Reflection and
    # rotations transport all norms, z and the outward W dot product.
    co=np.empty((m,n,2));si=co.copy()
    for j in range(1,m+1):
        for k in range(n):
            a=iv.mpf([F.ivbox(iv.pi*(j*k)/n)[0],F.ivbox(iv.pi*(j*(k+1))/n)[1]])
            co[j-1,k]=F.ivbox(iv.cos(a));si[j-1,k]=F.ivbox(iv.sin(a))
    return F.center((co[...,0],co[...,1])),F.center((si[...,0],si[...,1]))


def dotrange(x,tr):
    a,ar=F.center(x);c,cr=tr
    v=a@c
    mag=(abs(a)+ar)@(abs(c)+cr)
    e=hi((((abs(a)+ar)@cr)+ar@abs(c)+1.e-12*mag)*(1+1e-12)+1e-290)
    # Each row is a true radial Bernstein control. The complete span is its
    # convex hull at the same angular location.
    return lo(v-e),hi(v+e)


def fields(p,ct,st):
    m=len(ct[0]);modes=np.arange(1,m+1)*3
    def row(a,b):return p[0][:,a:b],p[1][:,a:b]
    r,t,z=row(1,m+1),row(m+1,2*m+1),row(2*m+1,3*m+1)
    w=I.pt(modes[None,:])
    Rc=I.add(dotrange(r,ct),(p[0][:,:1],p[1][:,:1]));Tc=dotrange(t,st)
    Zc=I.add(dotrange(z,ct),(p[0][:,-1:],p[1][:,-1:]))
    ru=I.sub(I.neg(dotrange(I.mult(w,r),st)),Tc)
    tu=I.add(dotrange(I.mult(w,t),ct),Rc)
    zu=I.neg(dotrange(I.mult(w,z),st))
    def hull(v):return [(a.min(axis=0),b.max(axis=0)) for a,b in v]
    return hull([Rc,Tc,Zc]),hull([ru,tu,zu])


def make_controls(i,raw,mn,mesh):
    # The original mean-height coordinates are exact sums of binary
    # increments, preceding every selected cell. All other PVA inputs are
    # the original binary numbers. Time is the increasing native s chart.
    l,r=mesh[i:i+2];h=F.sub(F.pt(r),F.pt(l));h2=F.mul(h,h)
    def pos(j):
        a=raw[0,j].copy();b=a.copy();a[-1],b[-1]=mn[j]
        return a,b
    x,y=pos(i),pos(i+1)
    v,w=[F.div(F.mul(h,F.pt(raw[1,j])),F.pt(5.)) for j in (i,i+1)]
    d,e=[F.div(F.mul(h2,F.pt(raw[2,j])),F.pt(20.)) for j in (i,i+1)]
    b=F.stk([x,F.add(x,v),F.add(F.add(x,F.mul(F.pt(2.),v)),d),
             F.add(F.sub(y,F.mul(F.pt(2.),w)),e),F.sub(y,w),y])
    db=F.div(F.mul(F.pt(5.),F.sub((b[0][1:],b[1][1:]),(b[0][:-1],b[1][:-1]))),h)
    return b,db


def axial(z):
    def lam(a):
        t=np.maximum(abs(a)-.78,0.)
        return np.sign(a)*(np.minimum(t,.02)**2/.04+np.maximum(t-.02,0.))
    return lo(lam(z[0])-1e-14),hi(lam(z[1])+1e-14)


def run(o):
    start=time.monotonic()
    rec=module("2ecf-r262-four-field-reconstruction")
    if o.data is None:
        o.work.mkdir(parents=True,exist_ok=True)
        o.data=o.work/"m12-prefix-data.npz.gz"
        if not o.data.exists():rec.fetch_blob(rec.PREFIX_BLOB,3112330,rec.PREFIX_SHA,o.data)
    if F.sha(o.data)!="359d491cd592962d467fdd538013977ee9a92070346de41c227d9ca3e1ef3bd0":
        raise ValueError("Original M12 binary input required")
    mp=NOTES/"2026-11-09-db6f-root-flat17-common-cut-m12-critical-r01.json"
    bp=NOTES/"2026-11-09-db6f-root-exact-bridge-m12.json"
    meta=json.loads(mp.read_text());bridge=json.loads(bp.read_text())
    if F.sha(mp)!="253179d585d4ac0e59206d4e579de5663943f126473668c45a3bbda665c9c8f2" or F.sha(bp)!=meta["bridge_parameter_certificate_sha256"]:
        raise ValueError("Receiving geometry or exact material root changed")
    with np.load(io.BytesIO(gzip.decompress(o.data.read_bytes())),allow_pickle=False) as raw:
        mesh=raw["mesh"];nodal=raw["jets"];inc=raw["mean_increments"]
    if nodal.shape!=(3,2570,74) or len(mesh)!=2570 or len(inc)!=2569 or np.any(np.diff(mesh)<=0):
        raise ValueError("Native M12 PVA shape")
    mean=[box(Q(0))];total=Q(0)
    for z in inc:total+=Q(float(z));mean.append(box(total))
    cfg=meta["frozen_profile"];delta,vu,vd,ramp=[Q(float(cfg[k])) for k in ("delta","vu","vd","ramp")]
    fixed=(delta/vu+delta/vd)/(1-ramp)
    physical=(fixed+Q(bridge["exact_L"]["lo"]),fixed+Q(bridge["exact_L"]["hi"]))
    def radial(i):
        a=Q(float(mesh[i]))/Q(float(mesh[-1]))
        return a*physical[0],a*physical[1]
    last=int(meta["correction_start_index"])
    if radial(last)[0]<=Q(1.84):raise ValueError("The actual prefix would enter the old common correction")
    ct,st=trig(o.angles,24)
    import subprocess
    cap=json.loads(subprocess.check_output(["node",str(HERE/"3f95_short_long_r262_retained.cjs")],text=True))
    legal={(d["scale"],d["height"]):d for d in cap["placements"] if d["norm_gate_1p8795"]}
    rows={(e,s,h):dict(W=float("inf"),norm=0.,mixed=0.,z=float("inf"),count=0)
          for e in ENDS for s,h in legal}
    count=0
    for i in range(last):
        if radial(i+1)[1]<Q(min(ENDS)) or radial(i)[0]>Q(1.84):continue
        p,v=make_controls(i,nodal,mean,mesh)
        P,U=fields(p,ct,st);V,_=fields(v,ct,st)
        cross=I.cross(U,V);area=I.iroot(I.normsq(cross))
        if area[0].min()<=0:raise ArithmeticError("Refine angular cover for the native normal")
        normal=[I.div(x,area) for x in cross]
        eligible=[e for e in ENDS if radial(i+1)[1]>=Q(e)]
        for key in legal:
            scale,shift=key
            X=[I.mult(I.pt(scale),x) for x in P]
            X[2]=I.add(X[2],I.pt(shift))
            W=I.dot([X[0],X[1],axial(X[2])],normal)
            rho=I.iroot(I.add(I.square(X[0]),I.square(X[1])))
            # 2.194 and .233 are the same R317 confinement as R349.
            zmax=np.maximum(abs(X[2][0]),abs(X[2][1]))
            mix=I.iroot(I.add(I.square(I.add(rho,I.pt(hi(2.194)))),
                                I.square((np.zeros_like(zmax),hi(zmax+.23300000000001)))))
            w,n,m,z=float(W[0].min()),float(I.iroot(I.normsq(X))[1].max()),float(mix[1].max()),float(X[2][0].min())
            for e in eligible:
                row=rows[e,scale,shift]
                row["W"]=min(row["W"],w);row["norm"]=max(row["norm"],n)
                row["mixed"]=max(row["mixed"],m);row["z"]=min(row["z"],z);row["count"]+=1
        count+=1
    results=[]
    for (e,s,h),row in rows.items():
        old=legal[s,h]
        if row["count"]==0:raise ValueError("Empty native receiving annulus")
        row.update(cut=e,scale=s,height=h)
        row["whole_W"]=min(row["W"],.13097)
        row["whole_z"]=min(row["z"],.63064)
        row["whole_norm"]=max(row["norm"],float(hi(np.sqrt(old["norm_squared_upper"]+2e-14))))
        row["whole_mixed"]=max(row["mixed"],float(hi(np.sqrt(old["mixed_squared_upper"]+2e-14))))
        row["whole_K"]=float(hi(8.46256000000001/s))
        row["pass"]=bool(row["whole_W"]>.115 and row["whole_K"]<8.69565 and row["whole_norm"]<1.8795
                  and row["whole_mixed"]<3.759 and row["whole_z"]>.463)
        results.append(row)
    report=dict(schema="native-R21-pre-common-complete-early-cap-geometry-v1",angles=o.angles,
        spans=count,eligible=sum(x["pass"] for x in results),input_sha=F.sha(o.data),meta_sha=F.sha(mp),
        bridge_sha=F.sha(bp),checker_sha=F.sha(Path(__file__)),retained_checker=F.sha(HERE/"3f95_short_long_r262_retained.cjs"),
        exact_shape="original R21 no W correction, retained to both R349 poles",rows=results,seconds=time.monotonic()-start)
    with o.out.open("x") as fp:json.dump(report,fp);fp.write("\n")
    print(json.dumps({k:v for k,v in report.items() if k!="rows"}),flush=True)
    for e in ENDS:
        ok=[z for z in results if z["cut"]==e and z["pass"]]
        print(json.dumps(dict(cut=e,pass_count=len(ok),placements=[(z["scale"],z["height"]) for z in ok],
             annulus_W=min((z["W"] for z in ok),default=None),annulus_mixed=max((z["mixed"] for z in ok),default=None))),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data",type=Path);p.add_argument("--work",type=Path,required=True)
    p.add_argument("--angles",type=int,default=256);p.add_argument("--out",type=Path,required=True)
    o=p.parse_args()
    if o.angles<64:raise ValueError("Insufficient half-sector cells")
    run(o)
