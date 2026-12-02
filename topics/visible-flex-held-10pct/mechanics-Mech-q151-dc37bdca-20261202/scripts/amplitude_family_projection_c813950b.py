"""Independent registered phase witness and projection into the pilot spline space."""
import argparse
import hashlib
import json
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy import linalg, sparse
from amplitude_free_spline import (_basis, _design, _gauss, _meridians,
                                   _sample)
from amplitude_frame_c813950b import harmonics
from amplitude_readback import _metrics
from q151_geometry import Q151Geometry


def rotated_jets(jets, angle, inverse=False):
    co, si = np.cos(angle)[None,:,None], np.sin(angle)[None,:,None]
    if inverse:
        si = -si
    y = jets.copy()
    y[...,0] = co*jets[...,0]+si*jets[...,1]
    y[...,1] = -si*jets[...,0]+co*jets[...,1]
    return y


def fourier_samples(geo, chart, side, q, u, scale, cutoff):
    v = 2*np.pi*np.arange(256)/256
    base = np.stack(geo.jets(chart,q,v,side=side),axis=2)*scale
    cyl = rotated_jets(base,v)
    spectrum = np.fft.rfft(cyl,axis=1)/len(v)
    modes = np.arange(2,cutoff+1,2)
    factors = np.exp(1j*u[:,None]*modes)
    # Independent derivatives already include derivatives of local unit vectors.
    coeff = np.einsum('qkjc,uk->qujck',spectrum[:,modes],factors)
    return coeff


def approx_delta(coeff, u, angle, cutoff):
    freq = np.arange(2,cutoff+1,2)
    factors = np.exp(-1j*np.deg2rad(angle)*freq)-1
    delta = 2*np.einsum('qujck,k->qujc',coeff[...,:len(freq)],factors).real
    return rotated_jets(delta,u,True)


def experiment(cache):
    started=perf_counter()
    geo=Q151Geometry.from_cache(cache); scale=150/geo.height
    n,m,order,stride=12,16,4,8
    u,wu=_gauss(np.linspace(0,2*np.pi,m+1),order)
    ring_u=2*np.pi*np.arange(256)/256
    raw_ring=scale*np.stack(geo.jets('shoulder',np.array([0.]),ring_u),axis=2)
    blocks=[]
    area=0.
    c0=np.zeros(3)
    for side,chart,q,w,t,tq,tqq in _meridians(n,order,geo,False,1,stride):
        for lo in range(0,len(q),12):
            sl=slice(lo,lo+12);rr=q[sl]
            natural,ex=_sample(geo,side,chart,rr,u)
            natural*=scale;ex*=scale
            aq=np.outer(w[sl],wu)
            aw=aq*np.linalg.norm(np.cross(natural[:,:,1],natural[:,:,2]),axis=2)
            c0+=np.einsum('qu,quc->c',aw,natural[:,:,0])
            area+=aw.sum()
            blocks.append(dict(side=side,chart=chart,q=rr,aq=aq,aw=aw,natural=natural,extra=ex,
                               t=t[sl],tq=tq[sl],tqq=tqq[sl]))
    c0/=area
    def frame(deg,store=False):
        ct=np.zeros(3);cov=np.zeros((3,3))
        for b in blocks:
            raw=scale*np.stack(geo.jets(b['chart'],b['q'],u,side=b['side'],alpha=np.deg2rad(deg)),axis=2)
            pos=raw[:,:,0];target=b['natural'][:,:,0]-c0;aw=b['aw']
            ct+=np.einsum('qu,quc->c',aw,pos)
            cov+=(pos.reshape(-1,3).T@(aw[:,:,None]*target).reshape(-1,3))
            if store:b['raw']=raw
        ct/=area
        l,_,r=np.linalg.svd(cov)
        rot=(l*np.array([1.,1.,np.sign(np.linalg.det(l@r))]))@r
        t=c0-ct@rot
        rraw=scale*geo.jets('shoulder',np.array([0.]),ring_u,alpha=np.deg2rad(deg))[0][0]
        obs=harmonics(rraw@rot+t,ring_u)
        return obs,rot,t
    raw15=frame(15.)[0]
    # One local secant iteration with measured slope, then independently check S.
    probe=frame(15.05)[0]
    tuned=15.+(15.-raw15['alpha_deg'])*.05/(probe['alpha_deg']-raw15['alpha_deg'])
    obs,rot,t=frame(tuned,store=True)
    if abs(obs['alpha_deg']-15.)>1e-9:
        tuned+=(15.-obs['alpha_deg'])*.05/(probe['alpha_deg']-raw15['alpha_deg'])
        obs,rot,t=frame(tuned,store=True)
    eq,ex=_sample(geo,1,'shoulder',np.array([0.]),ring_u)
    scalar=_basis(np.array([0.]),np.array([1.]),np.array([0.]),ring_u,n,m,True)
    eqpos=_design(scalar,eq*scale,ex*scale,scale)[0]
    sn=np.sin(2*(ring_u-np.deg2rad(15.)))
    er=np.c_[np.cos(ring_u),np.sin(ring_u),np.zeros_like(ring_u)]
    moment=(2*sn[:,None]*er/len(sn)).ravel()
    A=moment@eqpos
    rhsA=-moment@raw_ring[:,:,0].ravel()
    dim=eqpos.shape[1]
    gram=sparse.csc_matrix((dim,dim));rhs=np.zeros(dim);G=np.zeros((6,dim))
    for b in blocks:
        bas=_basis(b['t'],b['tq'],b['tqq'],u,n,m,True)
        B=_design(bas,b['natural'],b['extra'],scale)[0]
        pos=b['natural'][:,:,0].reshape(-1,3)
        target=(b['raw'][:,:,0]@rot+t).reshape(-1,3)
        w=b['aw'].ravel()/area
        gram+=B.T@B.multiply(np.repeat(w,3)[:,None])
        rhs+=B.T@((target-pos)*w[:,None]).ravel()
        tests=np.concatenate((np.tile(np.eye(3),(len(w),1,1)),
                              np.cross(np.eye(3)[None,:,:],(pos-c0)[:,None,:])/scale),axis=1)
        G+=(tests*w[:,None,None]).transpose(1,0,2).reshape(6,-1)@B
    B=np.vstack((G,A))
    diag=np.sqrt(gram.diagonal())
    gr=gram.toarray()/diag[:,None]/diag[None,:]
    cb=B/diag
    K=np.block([[gr,cb.T],[cb,np.zeros((7,7))]])
    coeff=linalg.solve(K,np.r_[rhs/diag,np.zeros(6),rhsA],assume_a='sym')[:dim]/diag
    totals={k:dict(U_J=0.,Um_J=0.,Ub_J=0.) for k in ('exact','L2_projection','F4','F8','F12','F16','F20','F24')}
    error2=0.;errmax=0.
    for b in blocks:
        natural=b['natural'];eq=b['raw']@rot;eq[:,:,0]+=t
        bas=_basis(b['t'],b['tq'],b['tqq'],u,n,m)
        mats=_design(bas,natural,b['extra'],scale)
        projected=natural+np.stack([(v@coeff).reshape(*natural.shape[:2],3) for v in mats],axis=2)
        difference=np.linalg.norm(projected[:,:,0]-eq[:,:,0],axis=2)
        error2+=(b['aw']*difference**2).sum()/area
        errmax=max(errmax,difference.max())
        all_shapes={'exact':eq,'L2_projection':projected}
        four=fourier_samples(geo,b['chart'],b['side'],b['q'],u,scale,24)
        for k in (4,8,12,16,20,24):
            all_shapes[f'F{k}']=natural+approx_delta(four,u,tuned,k)
        for family,y in all_shapes.items():
            rec,_=_metrics(natural.reshape(-1,6,3),y.reshape(-1,6,3),b['aq'].ravel(),.6)
            for field in totals[family]:totals[family][field]+=rec[field]
    projection_ring=raw_ring[:,:,0].reshape(-1,3)+(eqpos@coeff).reshape(-1,3)
    return dict(n_meridian=n,n_angular=m,source_stride=stride,quad=order,
                raw15_registered=raw15,tuned_prescribed_deg=tuned,tuned_registered=obs,
                projected_registered=harmonics(projection_ring,ring_u),projected_position_RMS_mm=float(np.sqrt(error2)),
                projected_position_max_mm=float(errmax),projected_affine_residual=float(np.linalg.norm(B@coeff-np.r_[np.zeros(6),rhsA],np.inf)),
                phase_truncation_body_raw_energy=totals,elapsed_sec=perf_counter()-started)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--cache',required=True);p.add_argument('--out',required=True)
    a=p.parse_args();out=experiment(a.cache)
    out['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    Path(a.out).write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
    print(json.dumps(out,indent=2),flush=True)
