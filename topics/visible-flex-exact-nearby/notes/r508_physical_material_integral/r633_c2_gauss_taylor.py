"""Signed quadratic and cubic Gauss coefficients on the two closed R602 directions."""
import argparse
import ctypes
import hashlib
import json
import math
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r508_material_scalar import Ball, Scalar
from material_terminal_slab import Basis, PhysicalField, on_cell
from material_terminal_all_radial_recovery import REF_XI, REF_ETA, held_jets
from r623_adaptive_reference_residual import Synthesis
from r623_native_reference_material_defects import leg, ld
from r628_complete_original_source_tests import one, digest, NODE
from r628_full_cauchy_response import load_input
from r633_c2_meridian_rows import field_inputs, delta_shapes

UP=1.0000008
TINY=1.e-135
N=8192
HALF=N//2+1
ORDER=(1,3)
FREQ=3*np.arange(355)
CELLS=4119
COUNT=24
QUAD=25
PHYSICS=('meta.json','jets.bin','all-clock.ndjson')
CHECKS=('ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b',
        '55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5',
        '279e53c1f37d8317e61f2ac62dfe4720a554c3f44d3c6eeb85e47e3b2662af6a')

def gauss():
    def recurrence(t):
        a,b=Q(1),t
        for j in range(1,QUAD):a,b=b,((2*j+1)*t*b-j*a)/(j+1)
        return a,b
    xs=[];ws=[];old=Q(-1)
    for seed in np.polynomial.legendre.leggauss(QUAD)[0]:
        m=Q(float(seed));a=m-Q(1,10**13);b=m+Q(1,10**13)
        if a<=old or not recurrence(a)[1]*recurrence(b)[1]<0:raise ArithmeticError('Gauss node isolation')
        for _ in range(70):
            m=(a+b)/2
            if recurrence(a)[1]*recurrence(m)[1]<=0:b=m
            else:a=m
        old=b;m=(a+b)/2
        p,pn=recurrence(m);d=QUAD*(p-m*pn)/(1-m*m)
        if abs(d)<1 or b-a>Q(1,10**30):raise ArithmeticError('Gauss weight')
        xs.append(ld((m+1)/2));ws.append(float(1/((1-m*m)*d*d)))
    return np.array(xs),np.array(ws)

def basis_coefficients(z):
    zero=Ball(np.zeros_like(z.c[0]))
    poly=[(z.at(0)+z.at(1))/2,(z.at(1)-z.at(0))/2]+[zero]*5
    for k in range(2,7):
        d=z.at(k)/(2*k-1);poly[k]=poly[k]+d;poly[k-2]=poly[k-2]-d
    return poly

def derivative(poly,h):
    q=[Ball(np.zeros_like(poly[0].c)) for _ in range(7)]
    for j in range(6):
        for k in range(j+1,7,2):q[j]=q[j]+poly[k]*(2*(2*j+1))/h
    return q

def meridian_coefficients(nodes,i,raw,dc,rad):
    h=Ball(nodes[i+1])-nodes[i]
    qr=basis_coefficients(Ball(raw))
    vs=basis_coefficients(Ball(raw)+Ball(dc,rad))
    ps=derivative(vs,h);ss=derivative(ps,h)
    f=FREQ[:,None]
    cols=[]
    for t in range(2):
        for poly,fac in ((vs,1),(ps,1),(vs,-f),(ss,1),(ps,-f),(vs,-f*f)):
            vals=[q*fac for q in poly]
            cols.append((np.stack([b.c[:,t] for b in vals]),np.stack([np.broadcast_to(b.r,b.c.shape)[:,t] for b in vals])))
    for t in range(2):
        cols.append((np.stack([b.c[:,t] for b in qr]),np.stack([np.broadcast_to(b.r,b.c.shape)[:,t] for b in qr])))
    return np.stack([z[0] for z in cols],axis=1),np.stack([z[1] for z in cols],axis=1)

def coefficient_bounds(row,mag,complex_strip):
    # Per-mode triangle bounds on both unit-polydisk directions enclose every monomial coefficient.
    g=row['G'];b=row['B'];w=g['w'];iw=g['iw'];u=g['u']
    v,p,a,tt,ta,aa=mag[:6]+mag[6:12]
    xr=(tt+u*p)*iw**2;mr=(ta+u*a)*iw**2;cr=(aa+u*p)*iw**2
    grad=p*iw;az=a*iw
    T=v+1.54*grad+.72*az;U=grad**2+az**2
    W=.612 if complex_strip else g['W']/UP
    modC,modX,modM=(12.252,8.217,1.476) if complex_strip else (b['C']+.00001001,b['X']+.010301,b['M']+.00001801)
    Kj=g['K'] if not complex_strip else min(14.65*iw*iw,g['K']*UP+TINY)
    J=W**(-1.5)
    wf=((w*w*(modC*modX+modM**2+Kj*7.278)*J) if complex_strip else w*w*row['F'][1]*J)*UP+TINY
    wf1=w*w*J*(modC*xr+modX*cr+2*modM*mr+2*Kj*T)
    wf2=w*w*J*(xr*cr+mr*mr+Kj*U)
    b2=1.5*U/W+7.5*T*T/W**2
    q2=wf2+3*wf1*T/W+wf*b2
    q3=3*wf2*T/W+wf1*b2+wf*(7.5*T*U/W**2+17.5*T**3/W**3)
    return np.concatenate([mag[t]*np.r_[np.full(3,q2),np.full(4,q3)] for t in (12,13)])*UP+TINY

def q_riesz(raw,left,right):
    # Original H1 Riesz loads have two endpoint shapes and all five zero-node shapes.
    h=Ball(right)-left;v=basis_coefficients(Ball(raw));p=derivative(v,h)
    mass=np.where(FREQ==0,1.,.5)[:,None];fn=(1+FREQ**2)[:,None]
    m0,m1=v[0]*(h/2)*fn,v[1]*(h/6)*fn
    load=[(-p[0]+m0-m1)*mass,(p[0]+m0+m1)*mass]
    for k in range(2,7):
        load.append((p[k-1]*2+(v[k]/(2*k+1)-v[k-2]/(2*k-3))*h*fn)*mass/(2*k-1))
    # For z' perpendicular to P5 the primitive of the value/angular load has
    # only P6 and P7. Its common sign cancels in the derivative-dual Gram.
    x6=v[5]*(h/22)*fn;x7=v[6]*(h/26)*fn
    def gram(entries):
        out=[]
        for i,j in ((0,0),(0,1),(1,1)):
            val=Ball(0.)
            for b,w in entries:
                t=Ball(b.c[:,i],np.broadcast_to(b.r,b.c.shape)[:,i])
                u=Ball(b.c[:,j],np.broadcast_to(b.r,b.c.shape)[:,j])
                val=val+(t*u*w).sum()
            out.append(val)
        return np.array([[out[k].c,out[k].r] for k in (0,1,1,2)],dtype=float).reshape(2,2,2)
    ordinary=gram([(b,(h/(2*k+1))*mass[:,0]*fn[:,0]) for k,b in enumerate(v)]
                  +[(b,(h/(2*k+1))*mass[:,0]) for k,b in enumerate(p)])
    complement=gram([(x6,h*mass[:,0]/13),(x7,h*mass[:,0]/15)])
    neg=[-x6*mass,-x7*mass]
    return (np.stack([v.c for v in load]),np.stack([np.broadcast_to(v.r,v.c.shape) for v in load]),
            ordinary,complement,np.stack([v.c for v in neg]),np.stack([v.r for v in neg]))

def prepare(root,out):
    n,v,cols,pt,at=field_inputs(root/'waves',Path(__file__).resolve().parents[1]/'2026-12-08-e68bc6c3-R602-c2-meridian-frames-receipt.json')
    ng,_,rows=load_input(one(root/'geo','all-material-real-jets.npz'),one(root/'geo','full-material-coefficient-budgets.json.gz'))
    if not np.array_equal(n,ng):raise ValueError('different true base')
    out.mkdir(parents=True,exist_ok=True)
    bounds=np.empty((CELLS,2,14));manifest=[];tmp=[];qrows=[];qhash=[];totals=[]
    for lo,hi,bub in cols:
        for e in range(lo,hi):
            raw=np.concatenate((v[e:e+2],bub[e-lo]),axis=0)[:,:,ORDER]
            dc,er=delta_shapes(raw,n[e],n[e+1],pt[e:e+2],at[e:e+2],e==0,e==CELLS-1)
            cn,rr=meridian_coefficients(n,e,raw,dc,er)
            mh=np.sum(abs(cn)+rr,axis=0)*UP+TINY
            for k,strip in enumerate((0,.015)):
                mag=(mh@np.exp(strip*np.arange(355)))*UP+TINY
                bounds[e,k]=coefficient_bounds(rows[e],mag,k>0)*(n[e+1]-n[e])*UP
            tmp.append((raw,dc,er));qrows.append(q_riesz(raw,n[e],n[e+1]))
            if e+1==CELLS or (e+1)*COUNT//CELLS!=e*COUNT//CELLS:
                j=e*COUNT//CELLS;first=e+1-len(tmp);sub=out/('part-%02d'%j);sub.mkdir()
                # Cells whose summed complete algebraic remainder is already tiny need no angle sampling.
                # These zero centers leave the entire true body enclosed by the recorded positive fees.
                mask=np.max(bounds[first:e+1,0],axis=1)>1e-9
                ds=np.asarray(tmp)[mask]
                np.savez_compressed(sub/'smooth.npz',first=first,end=e+1,nodes=n[first:e+2],mask=mask,
                        polynomials=ds,bounds=bounds[first:e+1],priceVersion='positive plus signed degree 24')
                body,radii,ordinary,complement,zcoef,zfee=map(np.stack,zip(*qrows))
                qp=sub/('material-q-riesz-%02d.npz'%j)
                np.savez_compressed(qp,first=first,end=e+1,nodes=n[first:e+2],body=body,coefficientRadius=radii,
                                    h1Gram=ordinary,zeroDerivativeGram=complement,negativeMassPrimitive=zcoef,
                                    primitiveRadius=zfee,primitiveOrders=[6,7],order=[1,3])
                qhash.append((j,first,e+1,digest(qp)));qrows=[]
                totals.append(np.stack((ordinary,complement),axis=1))
                (sub/'rows.json').write_text(json.dumps(rows[first:e+1])+'\n')
                manifest.append((j,first,e+1,int(sum(mask)),digest(sub/'smooth.npz'),digest(sub/'rows.json')))
                tmp=[]
    g=np.concatenate(totals)
    intervals=np.stack((g[...,0].sum(axis=0),(g[...,1]+4e-11*np.abs(g[...,0])).sum(axis=0)*UP+TINY),axis=-1)
    summary=dict(h1=intervals[0].tolist(),zeroDerivative=intervals[1].tolist(),order=[1,3])
    (out/'q-riesz-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('Q_H1_AND_FULL_Z_GRAMS',json.dumps(summary),flush=True)
    (out/'q-riesz-packets.json').write_text(json.dumps(qhash,indent=2)+'\n')
    print('ORIGINAL_TWO_Q_RIESZ_PACKETS',json.dumps(qhash),flush=True)
    (out/'tensor-inputs.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print('TAYLOR_COVER',json.dumps(manifest),flush=True)

def circ_grid(fft,cc,rr):
    tags=np.array([0,0,1,0,1,0]*2+[0,0])
    c=fft.grid(cc,tags)[:,:,:HALF].copy()
    r=(np.sum(rr+3.e-12*(abs(cc)+rr),axis=-1)*UP+TINY)
    return c,r

def wave_grid(gw,coef,err,parent_l,parent_r,l,r):
    a,b,L,R=map(Q,(l,r,parent_l,parent_r));x=ld((2*a-L-R)/(R-L))+ld(2*(b-a)/(R-L))*gw
    pol=np.asarray(leg(x,6),float)
    c=np.einsum('tk,kfa->tfa',pol,coef,optimize=True)
    fee=np.einsum('tk,kf->tf',abs(pol),err,optimize=True)
    r=fee[:,:,None]+2e-12*np.sum(abs(coef)+err[:,:,None],axis=0)[None]+TINY
    return np.ascontiguousarray(np.stack((c,r*UP),axis=2))
 
def real_base(AF,clock,l,r,row):
    w,u,k,p,a,W,C,M,X,J,_,_=on_cell(AF,clock,l,r,physical=True)
    g,b=row['G'],row['B'];gd=dict(g);gd['iw']=max(b['iw'],g['iw'])*UP;gd['u']=max(b['u'],g['u'])*UP
    z,dp,da,ss,st,aa=np.asarray(row['jets'])*UP+held_jets(0,gd,REF_XI)[:6]*UP
    ds=g['ds'];du=g['du'];s=1+ds
    dx=(ds*(b['X']+1)+s*(ss+du*gd['iw']*(1.54+dp)))*UP
    dm=(ds*b['M']+s*(st+du*gd['iw']*(.72+da)))*UP
    dc=(ds*(b['C']+1)+s*(aa+du*gd['iw']*(1.54+dp)))*UP
    dw=(2*z+ds*(1.54**2+.72**2)+s*((3.08+dp)*dp+(1.44+da)*da))*UP
    dk=(ds*b['K']+s*(2502*REF_ETA*g['active']+REF_XI*gd['iw']**2*g['shell']))*UP
    def widened(a,dr):
        v=a.rng();return Ball(v.c,(v.r+dr)*UP+TINY)
    w2=w*w
    H=widened(W,dw);lo=np.maximum(g['W']/UP,H.c-H.r-1e-12);hi=H.c+H.r+1e-12
    if np.any(hi<lo) or np.min(lo)<.611:raise ArithmeticError('real W interval')
    H=Ball.endpoints(lo,hi)
    iw=1/w2
    F=Ball(0.,row['F'][1]*UP+TINY)
    data=[widened(w2,ds*g['w']**2*UP),widened(iw,ds*gd['iw']**2*UP),
          widened(u,du*UP),widened(X,dx),widened(M,dm),widened(C,dc),
          widened(k*iw,dk),widened(p,dp*g['w']*UP),widened(a,da*g['w']*UP),
          H.recip(),(H*H.sqrt()).recip(),F]
    return np.ascontiguousarray(np.array([[np.broadcast_to(v.c,(HALF,)),np.broadcast_to(v.r,(HALF,))] for v in data]))

def material_boxes(AF,clock,l,r,row,depth=0):
    # Keep the original physical scalar and metric model, subdividing only the new contractions.
    try:
        field=real_base(AF,clock,l,r,row)
    except ArithmeticError:
        mid=(l+r)/2
        if depth==14 or not l<mid<r:
            yield l,r,None
        else:
            yield from material_boxes(AF,clock,l,mid,row,depth+1)
            yield from material_boxes(AF,clock,mid,r,row,depth+1)
        return
    yield l,r,field

def measure(root,prepared,lib,part,out):
    if np.finfo(np.longdouble).nmant<63:raise ArithmeticError('extended precision required')
    f=ctypes.CDLL(str(lib.resolve()))
    kernel=f.meridian_gauss_coefficients
    A=np.ctypeslib.ndpointer(dtype=np.float64, flags='C_CONTIGUOUS')
    kernel.argtypes=[ctypes.c_int,ctypes.c_int,A,A,A,A,A];kernel.restype=ctypes.c_int
    fft=Synthesis(f,N)
    fields=[]
    for name,sha in zip(PHYSICS,CHECKS):
        p=one(root,name)
        if digest(p)!=sha:raise ValueError(name)
        fields.append(p)
    z=Scalar(*fields[:2]);b=Basis(N)
    for prop in ('v','dy','dyy','J','JJ'):
        t=getattr(b,prop)
        setattr(b,prop,Ball(t.c[...,:HALF],np.broadcast_to(t.r,np.shape(t.c))[...,:HALF]))
    af=PhysicalField(z,b)
    clock=[json.loads(line) for line in fields[2].read_text().splitlines()]
    if any(a['r']!=b['l'] for a,b in zip(clock,clock[1:])):raise ValueError('radial metric gap')
    mesh=np.unique(np.r_[z.times,[r['l'] for r in clock],[clock[-1]['r']],5.05,6.])
    faces=np.array([r['r'] for r in clock]);gw,ww=gauss()
    meta=json.loads(one(prepared,'tensor-inputs.json').read_text());j,a,b,m,hs,hr=meta[part]
    d=one(prepared,'smooth.npz').parent
    if j!=part or digest(d/'smooth.npz')!=hs or digest(d/'rows.json')!=hr:raise ValueError('reconstructed directions')
    with np.load(d/'smooth.npz') as f:
        raw=f['polynomials'];nodes=f['nodes'];mask=f['mask'];bounds=f['bounds']
        if int(f['first'])!=a or int(f['end'])!=b or len(nodes)!=b-a+1 or int(mask.sum())!=m:raise ValueError('packet range')
    rows=json.loads((d/'rows.json').read_text());center=np.zeros((b-a,14));fees=np.zeros_like(center);alias=fees.copy()
    which=0;count=0;fallback=0
    for i in range(b-a):
        if not mask[i]:fees[i]=bounds[i,0];continue
        L,R=nodes[i:i+2];rc,dc,rad=raw[which];which+=1
        cc,rr=meridian_coefficients(nodes,i,rc,dc,rad);coef,err=circ_grid(fft,cc,rr)
        cuts=np.r_[L,mesh[(mesh>L)&(mesh<R)],R]
        for l,r in zip(cuts,cuts[1:]):
            idx=np.searchsorted(faces,l,'right')
            if not clock[idx]['l']<=l<r<=clock[idx]['r']:raise ValueError('true metric clock')
            for ll,rrr,ground in material_boxes(af,clock[idx],l,r,rows[i]):
                if ground is None:
                    fees[i]+=bounds[i,0]*(rrr-ll)/(R-L)*UP+TINY;fallback+=1;continue
                wave=wave_grid(gw,coef,err,L,R,ll,rrr)
                c=np.zeros(14);e=np.zeros(14)
                if kernel(HALF,QUAD,ground,wave,ww,c,e):raise ArithmeticError('physical integral')
                center[i]+=(rrr-ll)*c;fees[i]+=(rrr-ll)*(e+3e-11*abs(c))*UP+TINY;count+=1
        # N=8192 samples on X=3 theta. All base coefficients and both trial columns
        # are analytic on the same |Im X|<=.015 material annulus from R608.
        alias[i]=bounds[i,1]*2/(math.exp(.015*N)-1)*UP+TINY
        fees[i]+=alias[i]
    if which!=len(raw) or not np.isfinite(center).all() or not np.isfinite(fees).all():raise ValueError('incomplete integral')
    out.mkdir(parents=True,exist_ok=True);p=out/('signed-c2-taylor-%02d.npz'%part)
    np.savez_compressed(p,first=a,end=b,nodes=nodes,mask=mask,center=center,radius=fees*UP+TINY,angularAlias=alias,
                        unsigned=bounds[:,0],fieldSHA=hs,realBaseSHA=hr,radialPieces=count,unsignedSubpieces=fallback)
    print('C2_GAUSS_COEFFICIENT_SECTION',a,b,m,count,digest(p),center.sum(axis=0).tolist(),fees.sum(axis=0).tolist(),flush=True)

def check_kernel(lib):
    f=ctypes.CDLL(str(lib.resolve()));k=f.meridian_gauss_coefficients
    A=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
    k.argtypes=[ctypes.c_int,ctypes.c_int,A,A,A,A,A];k.restype=ctypes.c_int
    _,w=gauss();g=np.zeros((12,2,3));v=np.zeros((QUAD,14,2,3))
    # w=J=W=1, X=C=K=M=0, S_1=1, H_1=2, T_3=1/2.
    # The density coefficients at this signed check are 2 a^2 and -3 a^2 b.
    g[[0,1,9,10],0]=1;v[:,3,0]=1;v[:,5,0]=2;v[:,6,0]=.5;v[:,12,0]=2;v[:,13,0]=3
    c=np.zeros(14);r=np.zeros(14)
    if k(3,QUAD,g,v,w,c,r):raise ArithmeticError('Gauss kernel')
    want=np.array([4,0,0,0,-6,0,0,6,0,0,0,-9,0,0],dtype=float)
    if np.any(abs(c-want)>r) or max(r)>1.e-8:raise ValueError('polarized quadratic/cubic normalization')
    print('C2_GAUSS_POLARIZATION_CHECK',c.tolist(),flush=True)

def join(root,out):
    files=sorted(root.rglob('signed-c2-taylor-*.npz'));last=0;hashes=[];c=[];r=[];n=[];m=0
    for p in files:
        with np.load(p,allow_pickle=False) as f:
            a,b=int(f['first']),int(f['end']);v=f['center'];e=f['radius']
            if a!=last or v.shape!=e.shape or v.shape!=(b-a,14) or np.min(e)<0:raise ValueError('uncovered material directions')
            c.append(v);r.append(e);n.extend(f['nodes'][:-1]);last=b;m+=int(f['mask'].sum())
            hashes.append((a,b,digest(p),str(f['fieldSHA']),int(f['radialPieces']),int(f['unsignedSubpieces'])))
    if last!=CELLS or len(files)!=COUNT:raise ValueError('incomplete Gauss polynomial')
    with np.load(files[-1]) as f:n.append(f['nodes'][-1])
    C=np.concatenate(c);E=np.concatenate(r);cc=np.sum(C.astype(np.longdouble),axis=0).astype(float)
    ee=(E.sum(axis=0)+abs(C).sum(axis=0)*4e-11)*UP+TINY
    out.mkdir(parents=True,exist_ok=True);p=out/'physical-two-variable-gauss.npz'
    np.savez_compressed(p,nodes=n,center=C,radius=E,monomials=['11','13','33','111','113','133','333'],testIndices=list(ORDER))
    info=dict(rawPositiveDensity=True,fixedMetric=True,gaugesAndPhaseSeparate=True,numberSignedElements=m,
              centers=cc.reshape(2,7).tolist(),radius=ee.reshape(2,7).tolist(),parts=hashes,dataSHA=digest(p))
    (out/'physical-two-variable-gauss.json').write_text(json.dumps(info,allow_nan=False,indent=2)+'\n')
    print('R607_PHYSICAL_TAYLOR_ON_CLOSED_DIRECTIONS',json.dumps(info,allow_nan=False),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest='op',required=True)
    z=sub.add_parser('prepare');z.add_argument('root',type=Path);z.add_argument('out',type=Path)
    z=sub.add_parser('piece');z.add_argument('root',type=Path);z.add_argument('prepared',type=Path)
    z.add_argument('lib',type=Path);z.add_argument('part',type=int);z.add_argument('out',type=Path)
    z=sub.add_parser('join');z.add_argument('root',type=Path);z.add_argument('out',type=Path)
    z=sub.add_parser('check');z.add_argument('lib',type=Path)
    a=vars(p.parse_args());op=a.pop('op');{'prepare':prepare,'piece':measure,'join':join,'check':check_kernel}[op](**a)
