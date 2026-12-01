"""Form fully coupled physical trial directions and price the actual signed parent Gram rays."""
import argparse
import hashlib
from importlib import import_module
from pathlib import Path
import json
import sys,tempfile
import numpy as np
from scipy.optimize import linprog
M=import_module('3f95_r262_enriched_fixed_waist_basis')
C=import_module('3f95_r262_frozen_physical_composition')


def sample(f,spec):
    # Additional independent sites on every native chart and the actual material markers.
    r,na,nt,shift=spec
    u=np.unique(np.mod(np.r_[2*np.pi*(np.arange(na)+shift)/na,
        np.concatenate([2*np.pi*i/3+np.array([-.003,-.0015,0,.0015,.003]) for i in range(3)])],2*np.pi))
    hs=np.unique(np.r_[0.,np.pi/3,(np.arange(nt)+shift)*np.pi/(3*nt)])
    for j in range(6):
        x=M.B.radial_points(f.m,j,r,shift)
        target=f.six(j,x,u,0.)
        for h in hs:
            if h:yield j,x,u,h,target,f.six(j,x,u,h)


def directions(basis,source,peak):
    powers=(3,15,63);acc=np.zeros((3,*basis.shape));mass=np.zeros(3)
    for j,x,u,h,ref,six in source():
        val,gv,gu=M.rows(ref,six);factor=basis.factors(j,x,u,h)
        for k,p in enumerate(powers):
            w=(val/peak)**p;mass[k]+=w.sum()
            acc[k]+=basis.pull(factor,w[...,None]*gv,w[...,None]*gu)
    result=[]
    for k,p in enumerate(powers):
        for par in ((.0003,.04,.04),(.0015,.2,.15),(.00004,.006,.008)):
            g=-basis.smooth(acc[k]/mass[k],*par)
            fn=np.linalg.norm(g,axis=-1).max()
            if not np.isfinite(fn) or fn==0:raise ArithmeticError('nonzero full adjoint required')
            result.append(g*(peak/fn))
    return np.stack(result)


def pricing(basis,source,ds,peak):
    blocks=[]
    for j,x,u,h,ref,six in source():
        v,gv,gu=M.rows(ref,six);loc=np.flatnonzero(v.ravel()>.60*peak)
        if not len(loc):continue
        f=basis.factors(j,x,u,h);der=[]
        for d in ds:
            a,b=basis.jets(d,f,((1,0),(0,1)))
            der.append(np.sum((gv*a+gu*b).reshape(-1,3)[loc],axis=1)/peak)
        blocks.append((v.ravel()[loc]/peak,np.stack(der,axis=1)))
    v=np.concatenate([i for i,_ in blocks]);J=np.vstack([i for _,i in blocks]);n=J.shape[1]
    ix=set(np.flatnonzero(v>=max(v)-1e-10))
    for k in range(n):
        for sign in (-1,1):ix.add(np.argmax(v+sign*J[:,k]))
    for it in range(30):
        ii=np.array(sorted(ix));A=np.c_[J[ii],-J[ii],-np.ones(len(ii))]
        fit=linprog(np.r_[np.full(2*n,1e-9),1.],A_ub=np.vstack((A,np.r_[np.ones(2*n),0.])),
            b_ub=np.r_[-v[ii],1.],bounds=[(0,None)]*(2*n)+[(None,None)],method='highs')
        if not fit.success:raise ArithmeticError(fit.message)
        c=fit.x[:n]-fit.x[n:2*n];price=v+J@c
        bad=np.flatnonzero(price>fit.x[-1]+1e-9)
        if not len(bad):break
        ix.update(bad[np.argsort(-price[bad])[:300]])
    return np.tensordot(c,ds,axes=(0,0)),dict(near_sites=len(v),selected=len(ix),
        numerical_limited_model_gap=float(max(price)-fit.x[-1]),predicted_peak_ratio=float(max(price)),coordinates=c.tolist())


def main(args):
    f=C.load_family(args.definition,*args.inputs)
    b=M.Basis(f,args.spans,args.modes,args.order)
    if args.expected_parent!=f.physical or args.expected_metric!=f.original.metric_id:raise ValueError('physical or fixed metric identity mismatch')
    s=[(9,71,4,.37),(13,103,6,.63)]
    def blocks():return (row for spec in s for row in sample(f,spec))
    peak=max(float(M.rows(r[-2],r[-1])[0].max()) for r in blocks())
    print(json.dumps(dict(parent=f.physical,metric=f.original.metric_id,peak=peak,shape=b.shape)),flush=True)
    ds=directions(b,blocks,peak);direction,report=pricing(b,blocks,ds,peak)
    j,x,u,h,ref,six=next(iter(blocks()));fa=b.factors(j,x,u,h)
    dv,du=b.jets(direction,fa,((1,0),(0,1)))
    old,gv,gu=M.rows(ref,six);idx=np.unravel_index(np.argmax(old),old.shape)
    slope=float(np.sum((gv*dv+gu*du)[idx]));dh=1e-4
    tmp=six.copy();tmp[1]+=dh*dv;tmp[2]+=dh*du;vp=M.rows(ref,tmp)[0][idx]
    tmp=six.copy();tmp[1]-=dh*dv;tmp[2]-=dh*du;vm=M.rows(ref,tmp)[0][idx]
    if abs((vp-vm)/(2*dh)-slope)>2e-9:raise ArithmeticError('signed point finite difference mismatch')
    if np.max(np.abs(b.jets(direction,b.factors(j,x,u,0.))))!=0:raise ArithmeticError('initial spatial two-jet changed')
    report.update(fd=float((vp-vm)/(2*dh)),analytic=slope,shape=b.shape,
        fully_free_coordinates=int(np.prod(b.shape)),direction_azimuth_peak=np.max(np.abs(direction),axis=(0,1,3)).tolist())
    alphas=np.array([0.,1.,.5,.25,.125,.0625,.03125,.015625,.0078125])
    for sp in s+[(19,129,9,.3125)]:
        peaks=np.zeros(len(alphas))
        for j,x,u,h,ref,six in sample(f,sp):
            dv,du=b.jets(direction,b.factors(j,x,u,h),((1,0),(0,1)))
            for k,a in enumerate(alphas):
                trial=six.copy();trial[1]+=a*dv;trial[2]+=a*du
                peaks[k]=max(peaks[k],np.max(M.rows(ref,trial)[0]))
        print(json.dumps(dict(grid=sp,true_fixed_peaks=peaks.tolist(),alphas=alphas.tolist())),flush=True)
    field,ident=b.identity(direction)
    np.savez_compressed(args.out,control=direction,field=field,identity=json.dumps(ident,sort_keys=True))
    print(json.dumps(dict(**report,full_direction=field,archive=hashlib.sha256(args.out.read_bytes()).hexdigest(),
        retained_physical_observer_pending=True)),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument('--definition',type=Path,required=True);p.add_argument('--inputs',nargs='+',required=True,type=Path)
    for s in ('parent','metric'):p.add_argument('--expected-'+s,required=True)
    for n,d in [('spans',96),('modes',12),('order',6)]:p.add_argument('--'+n,type=int,default=d)
    p.add_argument('--out',required=True,type=Path)
    a=p.parse_args()
    # Upstream basis constructor consults an output directory only while loading its immutable physical data.
    with tempfile.TemporaryDirectory(prefix='enriched-native-') as tmp:
        sys.argv=[sys.argv[0],'--out',tmp]
        main(a)
