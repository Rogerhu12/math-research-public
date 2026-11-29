"""Directed bridge geometry and Gram bounds against the literal frozen R346 target."""
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace
import json
import math

import numpy as np
from mpmath import iv
import importlib.util

ROOT=Path(__file__).resolve().parent


def module(name):
    path=ROOT/(name+".py")
    s=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


P=module("3f95_strong_r346_fields")
I=module("3f95_strong_finite_collar_geometry")
iv.dps=45


def interval(x):
    return float(I.lo(float(x.a))),float(I.hi(float(x.b)))


def qi(x):
    return iv.mpf(x.numerator)/x.denominator


def scalar_axis(z):
    # The only queried points are on the upper half of the closed mother.
    # Monotonic extension by oddness covers possible overestimation below zero.
    # A short vectorized expression plus outward absolute roundoff also encloses
    # bin-boundary comparisons. The exact Lipschitz constant is one.
    def calc(v):
        y=np.maximum(np.abs(v)-.78,0.)
        return np.sign(v)*np.where(y<.02,y*y/.04,y-.01)
    bound=1+np.maximum(abs(z[0]),abs(z[1]))
    return I.lo(calc(z[0])-8e-15*bound),I.hi(calc(z[1])+8e-15*bound)


def split(control,t):
    levels=[control]
    while len(levels[-1])>1:
        x=levels[-1]
        levels.append([(1-t)*x[i]+t*x[i+1] for i in range(len(x)-1)])
    return [a[0] for a in levels],[a[-1] for a in levels[::-1]]


class TargetBoxes:
    def __init__(self,path):
        with np.load(path) as z:
            self.knots=[Q(float(x)) for x in z["knots"]]
            pva=z["pva"]
        self.co=[]
        for j,h in enumerate(np.diff(self.knots)):
            cc=[]
            for component in range(2):
                v,d,a=map(lambda x:Q(float(x)),pva[j,:,component])
                V,D,A=map(lambda x:Q(float(x)),pva[j+1,:,component])
                cc.append([v,v+h*d/5,v+2*h*d/5+h*h*a/20,
                           V-2*h*D/5+h*h*A/20,V-h*D/5,V])
            self.co.append(cc)
        self.seam=Q(.0001)

    def __call__(self,a,b):
        import bisect
        j0=max(0,bisect.bisect_right(self.knots,a)-1)
        j1=min(len(self.co)-1,bisect.bisect_left(self.knots,b))
        out=[]
        for k in range(2):
            vals=[]
            for j in range(j0,j1+1):
                v,w=self.knots[j:j+2]
                left=(max(a,v)-v)/(w-v)
                right=(min(b,w)-v)/(w-v)
                if right<left:continue
                c=self.co[j][k]
                if right<1:c,_=split(c,right)
                if left>0:_,c=split(c,left/right)
                vals.extend(c)
            out.append((float(I.lo(float(min(vals)))),float(I.hi(float(max(vals))))))
        # Wherever smootherstep is active the field is a convex combination.
        # Taking the hull with each analytic germ covers intersected seam cells.
        L=iv.mpf(P.LENGTH)
        if a<self.seam:
            x=iv.mpf(P.JOIN)
            f0=1+10*x**4
            p0=40*x**3
            mu=iv.sqrt(120*x*x/f0)
            y=iv.mpf(P.COAST)+L*iv.mpf([float(I.lo(float(a))),float(I.hi(float(b)))])
            # mpmath.iv has exp on all supported versions.
            z=iv.exp(mu*y)
            f=f0*(z+1/z)/2+p0*(z-1/z)/(2*mu)
            out=[I.union(i,j) for i,j in zip(out,[(1.,1.),interval(f*f)])]
        if b>1-self.seam:
            t=iv.mpf([float(I.lo(float(a))),float(I.hi(float(b)))])
            rad=iv.mpf(".675")+L*(1-t)
            w=iv.mpf(".000055")*(rad/iv.mpf(".5"))**(-17)
            out=[I.union(i,j) for i,j in zip(out,[interval(1+w*w),interval(rad*rad)])]
        if min(x[0] for x in out)<=0:raise ArithmeticError("Nonpositive target interval")
        return out


def gram_box(E,F,G,target):
    e,g=target
    diag1=I.div(I.sub(E,e),e)
    diag2=I.div(I.sub(G,g),g)
    cross=I.div(F,I.iroot(I.mult(e,g)))
    ac=np.maximum(abs(cross[0]),abs(cross[1]))
    a=np.maximum(abs(diag1[0]),abs(diag1[1]))
    b=np.maximum(abs(diag2[0]),abs(diag2[1]))
    return float(np.max(I.hi(np.maximum(a,b)+ac)))


def bridge(folder,port,state_path,frenet,tally,radial=1536,angles=256,modes=480):
    original=ROOT/"3f95_strong_outer_bridge_geometry.py"
    src=original.read_text()
    if P.digest(original)!="16d34c7c22aea7dc1e3eb908f216e0073f61d6a35a1ce3242587ab58d2d0c7c7":
        raise ValueError("Unexpected interval basis builder")
    inlet_path=ROOT/"3f95_strong_inlet_bridge_geometry.py"
    if P.digest(inlet_path)!="98eec5d5e066ec5351f5bf6d43b2c151ae39564ee69c4cd0b7eb0b384237271e":
        raise ValueError("Unexpected interval inlet")
    ins=inlet_path.read_text()
    mark="(I.lo(.35+.16),I.hi(.35+.16))"
    if ins.count(mark)!=1:raise ValueError("Unexpected reference height")
    ins=ins.replace(mark,"I.add(I.add((I.lo(.35),I.hi(.35)),I.pt(JOIN)),I.pt(COAST))")
    scope=dict(__file__=str(inlet_path),__name__="R346_inlet",JOIN=P.JOIN,COAST=P.COAST)
    exec(compile(ins,str(inlet_path),"exec"),scope)
    incoming=SimpleNamespace(**scope)
    br,ends=P.endpoints(folder,port)
    rp=module("3f95_strong_replay_raised")
    state=rp.read_state(state_path,ends.state_sha,ends.port_sha)
    fixed=folder/"frozen-target.npz"
    with np.load(state_path) as z:
        if str(z["frozenSHA"])!=P.digest(fixed):
            raise ValueError("Field and target are not the same fixed metric")
    if state[0]!=P.LENGTH:raise ValueError("Different bridge physical length")
    target=TargetBoxes(fixed)
    # Exact right donor correction has first been checked by the independent
    # true-rational M15 consumer at length .57. Every repair term scales as
    # L**(d-a), so the supplied bound at .94 is independently valid here.
    if tally["repairPeakAtActualLength"]>5e-10:
        raise ValueError("Right physical analytic repair exceeds charged budget")
    start=src.index("    br,mat,ends=rp.physical_ports",src.index("def verify("))
    end=src.index("    local=None",start)
    src=src[:start]+"    state,ends=actual_state,actual_ends\n"+src[end:]
    def replace(a,b):
        nonlocal src
        if src.count(a)!=1:raise ValueError("Interval source fragment changed "+a)
        src=src.replace(a,b)
    replace('inm=module("3f95_strong_inlet_bridge_geometry")','inm=incoming')
    replace('2e-12),hi(y+2e-12)','1e-9),hi(y+1e-9)')
    replace('support=I.div(I.dot(P,norm),area);','support=I.div(I.dot([P[0],P[1],scalar_axis(P[2])],norm),area);')
    replace('            aa,bb,cc=', '            bounds_log.append(gram_box(E,F,G,target(t0,t1)))\n            aa,bb,cc=')
    replace('(support[0]>.115)&(pn[1]<1.915)&(mix[1]<3.830)','(support[0]>.113)&(pn[1]<1.879)&(mix[1]<3.759)')
    hash_start=src.index('    if incoming_hash!="d893')
    hash_end=src.index('    return dict(scope=',hash_start)
    src=src[:hash_start]+src[hash_end:]
    bounds=[]
    ns=dict(__name__="R346_bridge_geometry_gram",__file__=str(original),incoming=incoming,
            actual_state=state,actual_ends=ends,scalar_axis=scalar_axis,bounds_log=bounds,
            gram_box=gram_box,target=target)
    exec(compile(src,str(original),"exec"),ns)
    o=SimpleNamespace(collar=folder/"terminal.npz",port=port,seed=state_path,local=None,
                      frenet=frenet,radial=radial,angles=angles,kappa=8.84,inlet_only=False,
                      collar_modes=min(modes,ends.cs.shape[1]-1))
    result=ns["verify"](o)
    if result["first"]!=0. or result["last"]!=1. or result["cells"]!=angles*len(bounds):
        raise ValueError("Missing continuous radial coverage")
    result.update(targetSHA=P.digest(fixed),observerSHA=P.digest(__file__),
                  gramBound=max(bounds),rightRepair=tally["repairPeakAtActualLength"],
                  meridionalAxisSupport=True,finiteCertificateOnly=True)
    dest=folder/"bridge-directed.json"
    dest.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"observer":"continuous-bridge","receiptSHA":P.digest(dest),**result}),flush=True)
    return result
