"""Analytic depth derivative of all nine original R21 receiver jets.

The independent variable is the original physical cut depth before scaling.
Taylor coefficients in physical depth and material angle are composed to
bidegree (3,2). The result is one-sided toward the selected radial polynomial
at a C2 source knot. Every optimization trial still uses the true new inlet.
"""
import argparse
import json
import math
import os
from pathlib import Path
import importlib.util
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[key]="1"
import numpy as np
HERE=Path(__file__).resolve().parent
def module(stem):
    sp=importlib.util.spec_from_file_location(stem,HERE/(stem+".py"));m=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m
reg=module("3f95_short_arc_registrations")
api=reg.api
LD=np.longdouble
CLD=np.clongdouble


def vector_poly(power,t,step):
    """Four Taylor coefficients of a scalar or vector polynomial at t."""
    out=np.zeros((4,*power.shape[1:]),dtype=LD)
    for j,row in enumerate(power):
        for a in range(min(j,3)+1):
            out[a]+=math.comb(j,a)*t**(j-a)*step**a*row
    return out


def native_data(src,end):
    lam=src.metric.lam
    s=LD(end)*lam
    if s<0 or s>=src.end:raise ValueError("Cut is outside the open original native prefix")
    if s>=src.common_start:
        identity=getattr(src,"source_identity",{})
        if (identity.get("data_sha256")!=api.joint.ad.base.DATA_SHA or not identity.get("endpoint_cache_sha256")
                or not hasattr(src,"common_cut_target")):
            raise ValueError("Cut after the common correction requires the recovered physical CommonCutSource")
    cell=min(max(int(np.searchsorted(src.mesh,s,side="right"))-1,0),len(src.h)-1)
    h=src.h[cell]
    c=vector_poly(src.power[cell],(s-src.mesh[cell])/h,lam/h)
    x=s/src.end
    j=min(max(int(np.searchsorted(src.sx,x,side="right"))-1,0),len(src.sc)-1)
    e=vector_poly(src.sc[j],x-src.sx[j],lam/src.end)
    if x>=LD(".75"):
        cutoff=vector_poly(np.asarray([1,0,0,-10,15,-6],dtype=LD),4*x-3,4*lam/src.end)
        e=np.convolve(e,cutoff)[:4]
    e*=src.warp
    direct=np.asarray(src.chart_all(s),dtype=LD)
    checked=e[:3]*np.asarray([1,1,2],dtype=LD)/lam**np.arange(3)
    if np.max(abs(checked-direct))>3e-13*(1+np.max(abs(direct))):
        raise ArithmeticError("Native angular chart coefficients differ from its original three jets")
    return c,e,cell,j


def product(x,y):
    out=np.zeros_like(x)
    for a in range(4):
        for b in range(3):
            for i in range(a+1):
                for j in range(b+1):out[a,b]+=x[i,j]*y[a-i,b-j]
    return out


def powers(x):
    one=np.zeros_like(x);one[0,0]=1
    ds=x.copy();ds[0,0]=0.
    val=[one,ds]
    for j in range(2,6):val.append(product(val[-1],ds))
    return val


def psi_jets(E,v):
    psi=v.copy()
    for _ in range(12):psi-=(psi-E[0]*np.sin(3*psi)/3-v)/(1-E[0]*np.cos(3*psi))
    if np.max(abs(psi-E[0]*np.sin(3*psi)/3-v))>LD("2e-17"):
        raise ArithmeticError("Native material inverse failed")
    Z=np.zeros((4,3,len(v)),dtype=LD);Z[0,0]=psi
    ec=np.zeros_like(Z);ec[:,0]=E[:,None]
    U=np.zeros_like(Z);U[0,0]=v;U[0,1]=1
    sn,cs=np.sin(3*psi),np.cos(3*psi)
    trig=(sn,cs,-sn,-cs)
    rho=1-E[0]*cs
    if np.min(rho)<=0:raise ArithmeticError("The original angular inverse changed orientation")
    # At each total degree only the yet-undetermined coefficient is new.
    # Its coefficient in psi - e sin(3 psi)/3 is exactly rho at the center.
    for order in range(1,6):
        power=powers(Z)
        wave=np.zeros_like(Z)
        for k in range(6):wave+=(LD(3)**k/math.factorial(k))*trig[k%4]*power[k]
        residual=Z-product(ec,wave)/3-U
        for a in range(4):
            b=order-a
            if 0<=b<3:Z[a,b]-=residual[a,b]/rho
    return psi,powers(Z)


def native_four_by_three(src,end,v):
    coeff,chart,_,_=native_data(src,end)
    v=np.asarray(v,dtype=LD)
    psi,delta=psi_jets(chart,v)
    m=src.M;k=3*np.arange(1,m+1,dtype=np.int64)
    modes=np.r_[1,1+k,1-k]
    plane=np.exp(CLD(1j)*psi[:,None]*modes)
    high=np.exp(CLD(1j)*psi[:,None]*k)
    cart=np.zeros(delta[0].shape,dtype=CLD);height=np.zeros(delta[0].shape,dtype=LD)
    for a,row in enumerate(coeff):
        C=np.r_[row[0],(row[1:m+1]+row[m+1:2*m+1])/2,(row[1:m+1]-row[m+1:2*m+1])/2]
        for b in range(6-a):
            fac=LD(1)/math.factorial(b)
            H=plane@((CLD(1j)*modes)**b*C)
            Z=(high@((CLD(1j)*k)**b*row[2*m+1:3*m+1])).real
            if b==0:Z+=row[-1]
            d=delta[b][:4-a]*fac
            cart[a:]+=H*d
            height[a:]+=Z*d
    cart*=np.exp(-CLD(1j)*v)
    result=np.stack((cart.real,cart.imag,height),axis=-1)
    for a in range(4):
        for b in range(3):result[a,b]*=math.factorial(a)*math.factorial(b)
    return result.astype(float)


def right_cut_derivative(ports,end,scale,shift,u):
    """Derivative in native physical cut at fixed cap scale/shift and u."""
    if not scale>0:raise ValueError("The physical receiving-cap scale must be positive")
    # native_data checks the actual chart. The placement solver enforces its
    # own retained-cap certificate, including the larger R349 placement box.
    raw=ports.raw
    delta=getattr(raw,"delta",LD(0))
    uu=np.ascontiguousarray(u)
    key=(float(delta),uu.dtype.str,uu.shape,uu.tobytes())
    if not hasattr(ports,"_cut_native_cache"):ports._cut_native_cache={}
    slot=ports._cut_native_cache.get(key)
    if slot is None or slot[0]!=end:
        slot=end,native_four_by_three(raw.src,end,np.asarray(uu,dtype=LD)+delta)
        ports._cut_native_cache[key]=slot
    # Differentiation changes the native order, but cap scaling uses the
    # bridge radial order a, not a+1. A vertical translation is constant.
    return slot[1][1:4]*scale**(1-np.arange(3,dtype=float))[:,None,None,None]

def original_ports(data):
    if arc_sha(data)!=api.joint.ad.base.DATA_SHA:raise ValueError("Different true R21 source")
    import hashlib
    notes=json.loads(api.native.META.read_text());bridge=json.loads(api.native.BRIDGE.read_text())
    if hashlib.sha256(api.native.BRIDGE.read_bytes()).hexdigest()!=notes["bridge_parameter_certificate_sha256"]:
        raise ValueError("Different original material metric")
    class PreCut(api.joint.CommonCutSource):
        def __init__(self):
            api.joint.ad.base.Source.__init__(self,data,api.native.META)
            self.metric=api.joint.ExactMetric(notes,bridge,self.end)
    raw=api.Setup.__new__(api.Setup)
    raw.src,raw.scale,raw.height,raw.s0=PreCut(),1.,0.,1.84
    return reg.design.Ports(raw)


def arc_sha(p):return reg.arc.hashfile(Path(p))


def stencil(src,end):
    _,_,i,j=native_data(src,end)
    lam=src.metric.lam
    s=LD(end)*lam
    left=max(src.mesh[i],src.sx[j]*src.end)
    right=min(src.mesh[i+1],src.sx[j+1]*src.end)
    mid=LD(".75")*src.end
    if s>=mid:left=max(left,mid)
    else:right=min(right,mid)
    l=(s-left)/lam;r=(right-s)/lam
    direction=1 if r>=l or l<LD("1e-13") else -1
    room=r if direction>0 else l
    h=min(LD(".00008"),room/6)
    if h<LD("1e-10"):raise ArithmeticError("Independent radial stencil too close to two native breaks")
    return direction*float(h),i,j


def check(ports,end,u,scale=1.015,height=-.055):
    raw=ports.raw
    v=np.asarray(u,dtype=LD)+raw.delta
    T=native_four_by_three(raw.src,end,v)
    factors=scale**(1-np.arange(3,dtype=float))[:,None,None,None]
    base=T[:3]*factors
    base[0,0,:,2]+=height
    old=ports.right(end,scale,height,u)
    lower=[];direct=[]
    src=copy_source(raw,scale,height)
    point=src.point(end,v)
    for (a,b),ref in zip(api.KEYS,point):direct.append(float(np.max(np.linalg.norm(base[a,b]-ref,axis=1))))
    for a in range(3):
        for b in range(3):lower.append(float(np.max(np.linalg.norm(base[a,b]-old[a,b],axis=1))))
    D=right_cut_derivative(ports,end,scale,height,u)
    h,cell,chart=stencil(raw.src,end)
    def diff(dt):
        arrays=[ports.right(end+j*dt,scale,height,u) for j in range(5)]
        return (-25*arrays[0]+48*arrays[1]-36*arrays[2]+16*arrays[3]-3*arrays[4])/(12*dt)
    wide=diff(h);narrow=diff(h/2)
    ref=(16*narrow-wide)/15
    test=np.linalg.norm(D-ref,axis=-1).max(axis=-1)
    denominator=1+np.linalg.norm(D,axis=-1).max(axis=-1)
    scaled=test/denominator
    # The finite differences are a separate numerical diagnostic for the
    # new third-radial row. They do not define the proposed analytic column.
    if max(lower)>2e-8 or max(direct)>1e-9 or scaled.max()>4e-5:
        raise ArithmeticError(f"Analytic native depth jets differ: {lower}, {direct}, {scaled.tolist()}")
    return dict(end=end,phase=float(raw.delta),native_cell=cell,chart_cell=chart,one_sided_step=h,
        direct_original_six=direct,independent_original_nine=lower,cut_col_absolute=test.tolist(),
        cut_col_relative=scaled.tolist(),two_step_change=np.linalg.norm(wide-narrow,axis=-1).max(axis=-1).tolist())


def copy_source(raw,scale,height):
    obj=raw.source();obj.scale=scale;obj.height=height
    return obj


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data",type=Path);p.add_argument("--work",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True);p.add_argument("--angles",type=int,default=29)
    p.add_argument("--cuts",default="1.12,1.25,1.40,1.55,1.70,1.80,1.84")
    o=p.parse_args()
    o.work.mkdir(parents=True,exist_ok=True)
    if o.out.exists():raise FileExistsError(o.out)
    data=o.data or o.work/"m12-prefix-data.npz.gz"
    if not data.exists():
        recover=module("2ecf-r262-four-field-reconstruction")
        recover.fetch_blob(recover.PREFIX_BLOB,3112330,recover.PREFIX_SHA,data)
    ports=original_ports(data)
    u=np.linspace(0,np.pi/3,o.angles)
    rows=[]
    for flag in (0,1):
        cfg=reg.registered(ports,flag)
        for e in map(float,o.cuts.split(",")):rows.append(check(cfg,e,u))
    out=dict(schema="actual-original-R21-analytic-cut-depth-nine-jet-column-v1",source_sha=arc_sha(__file__),
        original_prefix=arc_sha(data),angles=o.angles,tested=len(rows),
        max_original_six=max(max(z["direct_original_six"]) for z in rows),
        max_original_nine=max(max(z["independent_original_nine"]) for z in rows),
        max_independent_column_relative=max(np.max(z["cut_col_relative"]) for z in rows),rows=rows)
    with o.out.open("x") as fp:json.dump(out,fp);fp.write("\n")
    print(json.dumps({k:v for k,v in out.items() if k!="rows"}),flush=True)
    for z in rows:print(json.dumps(z),flush=True)

if __name__=="__main__":main()
