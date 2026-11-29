"""Evaluate the intrinsic curvature of the actual frozen rotational bridge metric.

Differentiate all 181 quadrature samples in physical s. The second radial
derivative of the angular coefficient needs X_ssu, evaluated directly in
the complete position representation. Compare against an independent angular
difference of the physical acceleration before reporting the signed profile.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[key]="1"
import numpy as np

def module(path):
    s=importlib.util.spec_from_file_location(path.stem,path)
    obj=importlib.util.module_from_spec(s);s.loader.exec_module(obj)
    return obj


def xssu(design,ports,d,t,u,space,x):
    end,scale,height,L=d
    base=design.base
    P,V,A=ports.raw.left_coef
    rates=.6*L*np.maximum(np.asarray(ports.raw.modes)[:,1]-12,0)
    controls=np.stack((P,L*V+rates*P,L*L*A+2*rates*L*V+rates*rates*P))
    poly=[base.upper.polynomials(t,j) for j in range(3)]
    q=[H[:,:3]@controls for H in poly]
    left=np.exp(-t[:,None]*rates)*(q[2]-2*rates*q[1]+rates*rates*q[0])/L**2
    angles=base.angular(ports.raw.modes,u,1)
    value=np.einsum("tk,uck->tuc",left,angles,optimize=True)
    value+=poly[2][:,0,None,None]*ports.curve(u)[1][None,:,:]/L**2
    if hasattr(ports,"native_bubble_xssu"):value+=ports.native_bubble_xssu(t,u)
    right=ports.right(end,scale,height,u)[:,1]
    value+=np.einsum("tr,ruc->tuc",poly[2][:,3:]*L**(np.arange(3)-2.),right)
    n,m=space
    modes=[(a,3*i) for i in range(m+1) for a in range(3) if i or a!=1]
    coeff=base.radial(t,n,2)@x.reshape(n-1,len(modes))/L**2
    value+=np.einsum("tk,uck->tuc",coeff,base.angular(modes,u,1),optimize=True)
    return value


def raw_jet(design,ports,d,t,u,space,x):
    model=design.Field(ports,d,t,u,*space)
    V,U,A,B=[np.asarray(z.reshape(model.shape+(3,)),dtype=np.longdouble) for z in model.jets(x,((1,0),(0,1),(2,0),(1,1)))]
    Uss=np.asarray(xssu(design,ports,d,t,u,space,x),dtype=np.longdouble)
    def dot(a,b):return (a*b).sum(axis=2).mean(axis=1)
    return np.stack((dot(V,V),2*dot(V,A),dot(U,U),2*dot(U,B),2*(dot(B,B)+dot(U,Uss))),axis=1)


def apply_germs(metric,ports,d,t,v):
    end,scale,_,L=d
    q=v.copy()
    for side,sign in ((0,1.),(1,-1.)):
        dist=np.longdouble(L)*(np.asarray(t,dtype=np.longdouble) if side==0 else 1-np.asarray(t,dtype=np.longdouble))
        use=dist<metric.WIDTH
        if not np.any(use):continue
        a=dist[use]
        if side==0:
            f,p,_=metric.profile_at_port(ports,d,0)
            mu=np.sqrt(np.longdouble(ports.raw.mu2))
            c,s=np.cosh(mu*a),np.sinh(mu*a)
            R=f*c+p*s/mu if mu else f+p*a
            Rp=f*mu*s+p*c;Rpp=mu*mu*R
        else:
            native=np.longdouble(end)-a/np.longdouble(scale)
            f,p,fpp=ports.raw.src.metric.profile(native)
            R=scale*f;Rp=p;Rpp=fpp/scale
        G=R*R;Gp=2*R*Rp;Gpp=2*(Rp*Rp+R*Rpp)
        den=np.longdouble(metric.WIDTH)*(1-np.longdouble(metric.INNER))
        y=np.clip((a-np.longdouble(metric.WIDTH)*metric.INNER)/den,0,1)
        w=(1-y)**3*(1+3*y+6*y*y)
        wp=-30*sign*y*y*(1-y)**2/den
        wpp=-60*y*(1-y)*(1-2*y)/den**2
        E,Ep,H,Hp,Hpp=v[use].T
        q[use,0]=(1-w)*E+w
        q[use,1]=(1-w)*Ep+wp*(1-E)
        q[use,2]=(1-w)*H+w*G
        q[use,3]=(1-w)*Hp+w*Gp+wp*(G-H)
        q[use,4]=(1-w)*Hpp+w*Gpp+2*wp*(Gp-Hp)+wpp*(G-H)
    return q


def curvature(v):
    E,Ep,G,Gp,Gpp=v.T
    return -Gpp/(2*E*G)+Gp**2/(4*E*G**2)+Ep*Gp/(4*E**2*G)


def independent(design,ports,d,space,x):
    t=np.r_[0.,.43e-4/d[3],.21,.57,.84,1.]
    u=np.linspace(.02,np.pi/3-.01,37)
    expected=xssu(design,ports,d,t,u,space,x)
    def sample(off):
        m=design.Field(ports,d,t,u+off,*space)
        a=m.jets(x,[(2,0)])[0].reshape(m.shape+(3,))
        b=a.copy()
        b[...,0]=np.cos(off)*a[...,0]-np.sin(off)*a[...,1]
        b[...,1]=np.sin(off)*a[...,0]+np.cos(off)*a[...,1]
        return b
    def fd(h):return (sample(-2*h)-8*sample(-h)+8*sample(h)-sample(2*h))/(12*h)
    low=fd(.00008);high=fd(.00004)
    ext=(16*high-low)/15
    rel=float(np.max(np.linalg.norm(ext-expected,axis=2)/(1+np.linalg.norm(expected,axis=2))))
    if rel>3e-6:raise ArithmeticError(("Original physical Xss angular derivative disagrees",rel))
    return rel


def main():
    p=argparse.ArgumentParser(description=__doc__)
    replay=module(Path(__file__).resolve().parent/"3f95_short_arc_frozen_ports.py")
    replay.arguments(p)
    for arg in ("baseline-scripts","from-work","data","out"):
        p.add_argument("--"+arg,type=Path,required=True)
    p.add_argument("--manifest",type=Path,required=True,action="append")
    p.add_argument("--name",default="fixed-target.npz")
    p.add_argument("--sites",type=int,default=4097)
    o=p.parse_args()
    if o.sites<257:raise ValueError("Use at least 257 meridian sites")
    base=module(o.baseline_scripts/"3f95_short_arc_gentle_r349.py")
    arc,design,reg,metric=base.arc,base.design,base.reg,base.metric
    found=list(o.from_work.rglob(o.name))
    if len(found)!=1:raise ValueError(("Need one selected actual frozen packet",found))
    with np.load(found[0],allow_pickle=False) as f:
        d=tuple(map(float,f["physical"]));space=tuple(map(int,f["space"]));x=f["x"].copy()
        rot=int(f["rotation"]);target=str(f["target_sha"]);donor=str(f["donor"])
        recorded=f["g"].copy();check_t=f["t"].copy()
    candidates=[m for m in o.manifest if json.loads(m.read_text())["payload_sha256"]==donor]
    if len(candidates)!=1:raise ValueError("Supply the actual matching complete donor")
    ports=replay.actual(base,candidates[0],o.data,found[0],rot,donor,o)
    if not np.array_equal(recorded,metric.target(design,ports,d,check_t,space,x)):
        raise ArithmeticError("Actual frozen metric values differ from the saved packet")
    dif=independent(design,ports,d,space,x)
    L=d[3];q=np.linspace(0,metric.WIDTH,257)/L
    knots=np.arange(space[0]+1)/space[0]
    t=np.unique(np.clip(np.r_[np.linspace(0,1,o.sites),q,1-q,knots,knots-.000001,knots+.000001],0,1))
    vals=[];raw=[];tex=[]
    for start in range(0,len(t),48):
        z=t[start:start+48]
        v=raw_jet(design,ports,d,z,metric.angles(),space,x)
        raw.extend(curvature(v))
        bound=apply_germs(metric,ports,d,z,v)
        vals.extend(curvature(bound))
        tex.extend(np.asarray(bound[:,[0,2]],dtype=float))
        ports.left_fields.clear();ports._full_lift.clear()
    K=np.asarray(vals);raw=np.asarray(raw)
    def extrema(ix):
        idx=np.flatnonzero(ix)
        return {name:dict(K=float(K[j]),t=float(t[j]),physical_s=float(L*t[j]))
           for name,j in (("minimum",idx[np.argmin(K[ix])]),("maximum",idx[np.argmax(K[ix])]))}
    q=metric.WIDTH/L
    report=dict(schema="actual-complete-germ-frozen-bridge-intrinsic-curvature-v1",input=arc.hashfile(found[0]),
        target=target,source=arc.hashfile(Path(__file__)),donor=donor,physical=d,space=space,rotation=rot,
        native_angle_Xssu_relative_check=dif,sites=len(t),angles=metric.MEANS,
        whole_sampled=extrema(np.ones_like(t,dtype=bool)),left_window=extrema(t<=q),right_window=extrema(t>=1-q),
        interior=extrema((t>=q)&(t<=1-q)),complete_data_sha=design.arrsha(np.c_[t,K,raw]),
        scope="Analytic derivatives throughout the evaluated radial sites; this is not a continuous enclosure.")
    with o.out.open("x") as fp:json.dump(report,fp);fp.write("\n")
    print(json.dumps(report),flush=True)


if __name__=="__main__":
    main()
