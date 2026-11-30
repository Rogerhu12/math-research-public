"""Continuous marked full Gram of a real XYZ packet successor via a polynomial surrogate."""
import argparse
from bisect import bisect_right
from fractions import Fraction as Q
from functools import lru_cache
from math import ceil
from pathlib import Path
import hashlib,importlib.util,json
import numpy as np

HERE=Path(__file__).resolve().parent
def module(name):
    sp=importlib.util.spec_from_file_location(name,HERE/(name+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
C=module('3f95_strong_packet_whole_gram');P=C.P;R=C.R
def filehash(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def qs(x):return [Q.from_float(float(i)) for i in x]
def near(interval):
    value=float(Q(interval.l+interval.h,2*P.D))
    if max(abs(Q.from_float(value)-Q(a,P.D)) for a in (interval.l,interval.h))>=Q(1,10**12):
        raise ValueError('precomputation accuracy')
    return value

def local_basis(t,z,deg):
    # Exact nonnegative clamped B-spline weights. Beyond either boundary every
    # stored correction and its two derivatives continue as zero.
    n=len(t)-deg-1
    if z<t[0] or z>t[-1]:return 0,[Q(0)]*(deg+1)
    k=min(n-1,bisect_right(t,z)-1);N=[Q(1)]
    for j in range(1,deg+1):
        nxt=[];saved=Q(0)
        for r in range(j):
            lo=t[k+1-j+r];hi=t[k+1+r]
            tmp=N[r]/(hi-lo)
            nxt.append(saved+(hi-z)*tmp);saved=(z-lo)*tmp
        N=nxt+[saved]
    if min(N)<0 or sum(N)!=1:raise ArithmeticError('exact partition')
    return k-deg,N

def spatial_nodes(edges,n):
    # z=j/n gives two half-cell rational Chebyshev coordinates: if x=cos h
    # then every h lies within 1/n of a node (d(2 atan z)/dz <= 2).
    values=set()
    q=[Q(i,n) for i in range(n+1)]
    vals=sorted({Q(s,2)*(1-u*u)/(1+u*u)+Q(1,2) for u in q for s in (-1,1)})
    for a,b in zip(edges,edges[1:]):values.update(a+(b-a)*v for v in vals)
    return sorted(values)

def phase_nodes(n,m):
    # Entire physical 2 pi period by exact rational rotations of 1+iz / 1-iz.
    roots=set()
    for j in range(n+1):
        z=Q(j,n);a=(1-z*z)/(1+z*z);b=2*z/(1+z*z)
        roots.update(((a,b),(-b,a),(-a,-b),(b,-a)))
    angles=[]
    for c,s in sorted(roots):
        a=Q(1);b=Q(0);row=[1.]
        for k in range(m):
            a,b=a*c-b*s,b*c+a*s
            row.extend((float(a),float(b)))
        angles.append(row)
    return np.array(angles)

def derivative_controls(c,tx,ty,dx,dy):
    """Direct interval derivative nets using directed factor and differences."""
    p=5;q=5
    ll=hh=np.pad(c,((3,3),(3,3),(0,0),(0,0)))
    down=lambda x:np.nextafter(x,-np.inf);up=lambda x:np.nextafter(x,np.inf)
    for axis,count,t in ((0,dx,tx),(1,dy,ty)):
        ll=np.moveaxis(ll,axis,0);hh=np.moveaxis(hh,axis,0);n=5
        for unused in range(count):
            dim=ll.shape[0]-1
            fac=[Q(n)/(t[i+n+1]-t[i+1]) for i in range(dim)]
            v=np.array(list(map(float,fac)))[:,None,None,None]
            l=down(ll[1:]-hh[:-1]);h=up(hh[1:]-ll[:-1])
            ll=down(np.minimum(l*down(v),l*up(v)));hh=up(np.maximum(h*down(v),h*up(v)))
            t=t[1:-1];n-=1
        ll=np.moveaxis(ll,0,axis);hh=np.moveaxis(hh,0,axis)
    a=(ll+hh)/2
    if max(float(np.max(abs(a-ll))),float(np.max(abs(hh-a))))>1e-12:
        raise ValueError('derivative net width')
    b=up(np.max(np.sum(np.maximum(-ll,hh),axis=2),axis=(0,1))*(1+1e-14)+1e-17)
    return a,b

def xterms(x):
    left=Q(27,250);right=Q(187,500)
    if x<=left:return [1.,0.,0.]
    if x>=right:return [0.,0.,0.]
    return list(map(near,P.get_a(x)))

def yterms(y,ps,total):
    u=abs(y)/C.W;TA=C.TH;w=C.W
    if u>=3:return [0.]*8
    k=min(2,u.numerator//u.denominator);z=u-k
    ang=[(P.I(1),P.I(0)),(-P.I(Q(1,2)),P.I(3).sqrt()/2),(-P.I(Q(1,2)),-P.I(3).sqrt()/2)]
    ar=ai=dr=di=P.I(0)
    for j in range(k,3):
        ms,s,m=total if j>k else C.integrals(z,ps);e=(j-u)*s+m
        cr,si=ang[j]
        ar-=cr*ms*TA*w;ai-=si*ms*TA*w
        dr+=cr*e*TA**2*w**2;di-=si*e*TA**2*w**2
        if j>k:continue
    piece=next((a,l,v) for a,l,v in ps if a<=z<=a+l)
    a,l,ints=piece;poly=[j*t for j,t in enumerate(ints[0]) if j]
    p=P.at(poly,(z-a)/l);dp=P.at([j*t for j,t in enumerate(poly) if j],(z-a)/l)/l
    cr,si=ang[k];sgn=1 if y>=0 else -1
    return list(map(near,[ar,ai,dr,di,cr*TA*p*sgn,si*TA*p*sgn,cr*TA*dp/w,si*TA*dp/w]))

def design(t,nodes,d):
    from scipy.sparse import csr_matrix
    t=t[d:len(t)-d] if d else t;k=5-d
    rows=[];cols=[];vals=[]
    for i,z in enumerate(nodes):
        base,weights=local_basis(t,z,k)
        for j,w in enumerate(weights):
            if w:rows.append(i);cols.append(base+j);vals.append(float(w))
    return csr_matrix((vals,(rows,cols)),shape=(len(nodes),len(t)-k-1))

def samples(z,n,nt):
    c=z['C'];m=int(z['modes']);tx,ty=map(qs,(z['tx'],z['ty']))
    if not 1<=m<=12 or c.shape!=(len(tx)-12,len(ty)-12,2*m+1,3):raise ValueError('field shape')
    ps=C.pieces();total=C.integrals(Q(0),ps)
    ey=sorted(set(ty)|{sgn*(j+s)*C.W for j in range(3) for a,l,v in ps for s in (a,a+l) for sgn in (-1,1)})
    f=Q(27,250);L=Q(133,500);ex=sorted(set(tx)|{f+s*L for s in [0,Q(1,25),Q(23,50),Q(27,50),Q(24,25),1]})
    xs=spatial_nodes(ex,n);ys=spatial_nodes(ey,n)
    x=np.asarray(list(map(xterms,xs)));y=np.asarray([yterms(s,ps,total) for s in ys])
    phase=phase_nodes(nt,max(m,2));T=phase[:,:2*m+1]
    # Each phase basis has entries in [-1,1], each spline partition sums to one.
    # Exact derivative controls first, sparse positive blend second.
    out=[];bounds=[]
    for dx,dy in ((1,0),(0,1)):
        raw,pad=derivative_controls(c,tx,ty,dx,dy);bounds.append(pad)
        xx=design(tx,xs,dx);yy=design(ty,ys,dy)
        base=(xx@raw.reshape(raw.shape[0],-1)).reshape(len(xs),*raw.shape[1:])
        out.append((base,yy))
    if max(max(o) for o in bounds)>.003:raise ValueError('declared discrete error budget')
    peak=0.;site=None
    for j in range(0,len(ys),24):
        nblock=min(24,len(ys)-j)
        vals=[]
        for base,yy in out:
            w=(yy[j:j+nblock]@base.swapaxes(0,1).reshape(base.shape[1],-1)).reshape(nblock,len(xs),2*m+1,3)
            vals.append(w.transpose(1,0,3,2).reshape(-1,2*m+1))
        a,ap,app=[v[:,None,None] for v in x.T]
        ar,ai,dr,di,vr,vi,_,_=y[j:j+nblock].T
        for h in range(0,len(T),16):
            h1=min(h+16,len(T));l=h1-h
            V,U=[(v@T[h:h1].T).reshape(len(xs),nblock,3,l) for v in vals]
            c1,s1,c2,s2=phase[h:h1,1:5].T
            Z=ar[:,None]*c1-ai[:,None]*s1
            wy=vr[:,None]*c1-vi[:,None]*s1
            d=dr[:,None]*c2-di[:,None]*s2
            a2=(ar*ar-ai*ai)[:,None]*c2-(2*ar*ai)[:,None]*s2
            e=(a*app+ap**2)*d-a*app*a2/2+2*(V[:,:,0]+ap*Z*V[:,:,2])+np.sum(V*V,axis=2)
            f=U[:,:,0]+V[:,:,1]+ap*Z*U[:,:,2]+a*wy*V[:,:,2]+np.sum(U*V,axis=2)
            g=2*(U[:,:,1]+a*wy*U[:,:,2])+np.sum(U*U,axis=2)
            norm=(np.abs(e+g)+np.hypot(e-g,2*f))/2
            new=float(np.max(norm))
            if new>peak:
                peak=new;s=np.unravel_index(np.argmax(norm),norm.shape)
                site=[float(xs[s[0]]),float(ys[j+s[1]]),*map(float,phase[h+s[2],1:3])]
    return peak,site,bounds,[len(xs),len(ys),len(T)],m

def proof(path,n,nt):
    with np.load(path,allow_pickle=False) as z:
        if str(z['g_spec'])!='native exact arithmetic mean at j*pi/48, j=0..47':raise ValueError('target mismatch')
        peak,site,(v,u),counts,m=samples(z,n,nt)
        lineage=[str(z[k]) for k in ('seed_sha','previous')]
    r=R.bounds();t=C.TH
    v,u=[list(map(Q.from_float,z)) for z in (v,u)]
    ey=r['b']+t*t/2;ez=r['b']*t+t**3/6
    dv=r['dx']*v[0]+8*r['y1']*v[1]+8*r['rZ1']*v[2]
    du=r['dx']*u[0]+8*r['y1']*u[1]+8*r['rZ1']*u[2]
    gy=r['dy']*v[0]+ey*v[1]+ez*v[2]
    gu=r['dy']*u[0]+ey*u[1]+ez*u[2]
    rr=[2*r['re']+2*dv,r['rf']+du+gy,r['rg']+2*gu]
    frac=(1-Q(100,2*n*n))**2*(1-Q(max(2,2*m)**2,2*nt*nt))
    if min(n,nt)<12 or frac<=0:raise ValueError('insufficient norming set')
    # Discrete loss covers the interval-midpoint recovery (1e-12 per control),
    # exact-rational to binary basis/seed conversion, and all dot products.
    discrete_loss=Q(1,10**9)
    whole=((Q.from_float(peak)+discrete_loss)/frac+max(rr[0]+rr[1],rr[1]+rr[2]))/r['lo']
    shell=(2*r['re']+r['rg']+r['rf'])/r['lo']
    whole=max(whole,shell)
    return dict(field=filehash(path),lineage=lineage,counts=counts,material_site=site,modes=m,
                max_surrogate_sample=peak,sampling_multiplier=float(1/frac),remainder=list(map(float,rr)),
                whole_upper_num=P.I(whole).h,unit=P.D,upper=float(whole),
                below_true_seed_lower=P.I(whole).h<P.proof()['target_free_lower'])

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('position',type=Path)
    p.add_argument('--nodes',type=int,default=22);p.add_argument('--phase',type=int,default=24)
    o=p.parse_args();print(json.dumps(proof(o.position,o.nodes,o.phase)),flush=True)

