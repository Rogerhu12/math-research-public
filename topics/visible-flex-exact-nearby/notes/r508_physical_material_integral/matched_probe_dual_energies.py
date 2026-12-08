"""Two-sided energy bounds on all radial tests of existing signed material trials."""
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import math
import sys

import numpy as np
from scipy.linalg import solveh_banded

from matched_compact_condensation import cells, load_zip
from matched_mean_signed_probes import trial_mesh


def rule():
    xs=[Fraction(round((1-math.cos(math.pi*i/15))*2**19),2**20) for i in range(16)]
    weights=[]
    for i,s in enumerate(xs):
        p=[Fraction(1)]
        for j,t in enumerate(xs):
            if j!=i:
                p=[(b-t*a)/(s-t) for a,b in zip(p+[0],[0]+p)]
        weights.append(sum(a/(j+1) for j,a in enumerate(p)))
    if min(weights)<=0 or any(sum(w*x**i for x,w in zip(xs,weights))!=Fraction(1,i+1) for i in range(16)):
        raise ValueError('invalid positive degree-fifteen rule')
    def basis(s):
        return (1-s,s,s*s-s,2*s**3-3*s*s+s,5*s**4-10*s**3+6*s*s-s)
    def slope(s):
        return (2*s-1,6*s*s-6*s+1,20*s**3-30*s*s+12*s-1)
    return tuple(np.asarray(z,dtype=float) for z in (xs,weights,[basis(x) for x in xs],[slope(x) for x in xs]))


def bank(folder,runs,count):
    out=np.zeros((len(runs),count+1,4,4))
    tail=np.zeros(4)
    last=None
    for i,(name,offset,*_) in enumerate(runs):
        if name!=last:
            src={k:co for k,a,b,eps,co in cells(load_zip(folder/name))}
            last=name
        wide=np.zeros(4)
        for k,row in enumerate(src[offset]):
            n=min(count+1,len(row))
            out[i,:n,k//4,k%4]=row[:n]
            wide[k//4]+=2*np.sum(abs(row[count-5:]))
        tail=np.maximum(tail,wide)
    return out,tail*(1+1e-10)+1e-250


def load_trials(path,center,nodes):
    source=path/f'trial-{center}.npz'
    shas={3359:'8d2e10c7dc01db41606492ae87cd57094730f5473b5bb7302e784c4030795bde',
          13441:'242fa5157a33d3b1223d99dfe607696b8fddba87e66fe42ed5f39f028edf8369'}
    if hashlib.sha256(source.read_bytes()).hexdigest()!=shas[center]:raise ValueError('trial provenance')
    with np.load(source) as data:
        modes=data['modes']; y=data['coefficients']
        if not np.array_equal(nodes,data['nodes']) or not np.array_equal(modes,np.arange(center-3,center+4)):
            raise ValueError('incoming mesh or modes')
        if np.any(y[:,1:,0]!=y[:,:-1,1]) or np.any(y[:,0,0]) or np.any(y[:,-1,1]):
            raise ValueError('trial is not continuous and compact')
    return modes,y


def spd(nodes,h,m,dual):
    # Globally continuous piecewise affine, with zero values at the two cuts.
    dm=1/m if dual else m
    stiff=1/(m*m) if dual else 1.
    mass=1. if dual else dm*dm
    diag=mass*h/3+stiff/h;off=mass*h/6-stiff/h
    mat=np.zeros((2,len(nodes)-2))
    mat[0]=diag[:-1]+diag[1:];mat[1,:-1]=off[1:-1]
    return mat


def matrices(n,modes,coef,ii,x0,dx,nodes,h,trial,norm):
    sx,sw,bs,ds=RULE
    k=3*modes;m=math.hypot(1,3*n);dd=abs(n-modes);sg=np.sign(n-modes)
    L=len(h)
    primary=np.zeros((L+1,7));dual=np.zeros_like(primary)
    gram=np.zeros((7,7));major=np.zeros((7,7));minor=np.zeros((7,7))
    diag_budget=np.zeros(7);norm_actual=np.zeros(7);size_budget=np.zeros(7)
    ix=np.arange(7)
    def batch(sl):
        hh=h[sl,None]
        tr=trial[:,sl,:].transpose(1,0,2);jump=tr[:,:,1]-tr[:,:,0]
        yy=(tr@bs.T).transpose(0,2,1)/norm
        pp=((jump[:,:,None]+tr[:,:,2:]@ds.T).transpose(0,2,1)/hh[:,:,None])/norm
        ya=(abs(tr)@abs(bs.T)).transpose(0,2,1)/norm
        pa=((abs(jump)[:,:,None]+abs(tr[:,:,2:])@abs(ds.T)).transpose(0,2,1)/hh[:,:,None])/norm
        c=coef[ii[sl]][:,dd]; t=(x0[sl,None]+dx[sl,None]*sx)[...,None,None]
        v=((c[:,None,:,:,3]*t+c[:,None,:,:,2])*t+c[:,None,:,:,1])*t+c[:,None,:,:,0]
        ab=np.sum(abs(c),axis=-1)[:,None,:,:]*(1+1e-11)
        D,S,G,V=(v[:,:,:,i] for i in range(4))
        d,s,g,vv=(ab[:,:,:,i] for i in range(4))
        F=-D*pp-sg*k*S*yy
        B=sg*(3*n/m)*S*pp-((3*n/m)*k*G+V/m)*yy
        A=d*pa+k*s*ya;C=(3*n/m)*s*pa+((3*n/m)*k*g+vv/m)*ya
        return yy,pp,ya,pa,F,B,A,C,hh*sw
    nb=512
    for l in range(0,L,nb):
        sl=slice(l,min(l+nb,L));hh=h[sl,None]
        yy,pp,ya,pa,F,B,A,C,w=batch(sl)
        def dots(u,z):return np.einsum('hq,hqi,q->hi',w,u,z)
        f=dots(F,np.ones(16))/hh
        b=dots(B,np.ones(16))/(m*hh)
        primary[sl]+=-f+m*dots(B,1-sx);primary[l+1:sl.stop+1]+=f+m*dots(B,sx)
        dual[sl]+=dots(F,1-sx)-b;dual[l+1:sl.stop+1]+=dots(F,sx)+b
        norm_actual+=np.einsum('hq,hqi->i',w,pp*pp+(1+k*k)*yy*yy)
        size_budget+=np.einsum('hq,hqi->i',w,pa*pa+(1+k*k)*ya*ya)
        def prod(a,b):return (a.reshape(-1,7).T@(w[:,:,None]*b).reshape(-1,7))
        gram+=prod(F,F)+prod(B,B)
    sol=[]
    for scale,rhs in [(False,primary),(True,dual)]:
        z=np.zeros_like(rhs)
        z[1:-1]=solveh_banded(spd(nodes,h,m,scale),rhs[1:-1],lower=True,check_finite=True)
        sol.append(z)
    for l in range(0,L,nb):
        sl=slice(l,min(l+nb,L));hh=h[sl,None]
        yy,pp,ya,pa,F,B,A,C,w=batch(sl)
        def lin(z):
            a=z[sl];d=z[l+1:sl.stop+1]-a
            return a[:,None,:]+d[:,None,:]*sx[None,:,None],d[:,None,:]/hh[:,:,None]
        y,yp=lin(sol[0]); z,zp=lin(sol[1])
        fu,bu=F-z,B-zp/m
        fl,bl=F-yp,B-m*y
        def prod(a):return a.reshape(-1,7).T@(w[:,:,None]*a).reshape(-1,7)
        major+=prod(fu)+prod(bu);minor+=prod(fl)+prod(bl)
        # Absolute basis envelopes include Dyadic slopes and all endpoint data.
        za=np.maximum(abs(sol[1][sl]),abs(sol[1][l+1:sl.stop+1]))[:,None,:]
        yabs=np.maximum(abs(sol[0][sl]),abs(sol[0][l+1:sl.stop+1]))[:,None,:]
        diag_budget+=np.einsum('hq,hqi->i',w,(A+za+abs(yp))**2+(C+abs(zp)/m+m*yabs)**2)
    # Both arbitrary computed solutions define exactly the piecewise affine
    # functions with the stored binary64 nodal values; no inverse-error charge.
    err=5e-9*(np.sum(diag_budget)+1)+1e-160
    normerr=float(np.max(abs(norm_actual-1)+2e-9*size_budget)+1e-13)
    return gram-minor,major,err,normerr


def main():
    bankdir,plan,mean,trials,report,out=map(Path,sys.argv[1:7]);center=int(sys.argv[7])
    heads=json.loads(report.read_text())
    if hashlib.sha256(report.read_bytes()).hexdigest()!='6b1c97288d0478898a4b342c87bb602709c7d9bda4d68923f6486b72cb0ec360':
        raise ValueError('wrong stored normalization')
    rows=np.load(mean)['runs'];runs=json.loads(plan.read_text())
    nodes,h,ii,_=trial_mesh(rows);modes,y=load_trials(trials,center,nodes)
    if len(rows)!=len(runs):raise ValueError('wrong time rows')
    widths=rows[ii,1]-rows[ii,0]
    def rel(t):return np.clip(((t-rows[ii,0])-(rows[ii,1]-t))/widths,-1.,1.)
    x0=rel(nodes[:-1]);dx=rel(nodes[1:])-x0
    count=15;co,tail=bank(bankdir,runs,count)
    prev=heads[str(center)];norm=np.sqrt(prev['norm_squared'])
    signed=np.asarray(prev['gram']); radii=np.asarray(prev['radii'])
    low=np.zeros((7,7));high=low.copy();err=0.;nd=0.
    for n in range(center-(count-3),center+count-2):
        a,b,e,t=matrices(n,modes,co,ii,x0,dx,nodes,h,y,norm)
        low+=a;high+=b;err+=e;nd=max(nd,t)
        print('output',n,'diagonal brackets',float(a[3,3]-e),float(b[3,3]+e),flush=True)
    if nd>=1e-4:raise ValueError('inaccurate unit vectors')
    # Outside these 25 output channels the signed reference has |n-j|>=10.
    # All available Hankel sums vanish and n>=center-3-708.
    outside=max(tail[0],tail[2])+tail[1]+tail[3]/((3*(center-3))*(3*(center-711)))
    data=dict(center=center,modes=modes.tolist(),tail=tail.tolist(),outside=float(outside),
              error=float(err),norm_error=nd,lower=low.tolist(),upper=high.tolist(),
              ground=signed.tolist(),ground_error=radii.tolist())
    target=out/f'functional-{center}.json';target.write_text(json.dumps(data,separators=(',',':'))+'\n')
    g=signed.T@signed
    print('SUMMARY',center, 'error',err,'norm',nd,'outside',outside,
          'single complement',np.diag(low-g).tolist(),np.diag(high-g).tolist(),
          'full complement Ritz',np.linalg.eigvalsh(low-g).tolist(),np.linalg.eigvalsh(high-g).tolist(),flush=True)


if __name__=='__main__':
    RULE=rule()
    main()
