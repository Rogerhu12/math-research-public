import json
import sys
import time
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.spatial import cKDTree
from scipy.spatial.distance import pdist

RI, RO, A, R, L = .55, 1.65, .55, 1.10, 2.45
AMP, WIDTH, DENT, BLUR = .68, .025, 1.e-7, .003
F = AMP * 2.25 / RO
P = 2*L + 2*np.pi*A
GL, GW = leggauss(12)
TRAIN = [-1., -.50, 0., .50, .90, 1.]
# (meridian frequency, world azimuthal frequency, sine/cosine); axisymmetric and spatially oblique modes.
WAVES = [(0,0,0),(1,0,0),(1,0,1),(2,0,0),(2,0,1),(3,0,0),(3,0,1),
         (4,0,0),(4,0,1),(1,1,0),(1,1,1),(2,-1,0),(2,-1,1),
         (1,2,0),(1,2,1),(2,-2,0),(2,-2,1),(0,2,0),(0,2,1)]
METRIC = [(0,0,0),(1,0,0),(1,0,1),(2,0,0),(2,0,1),(1,1,0),(1,1,1),(0,2,0),(0,2,1)]
NT, NW, NG = 3, len(WAVES), len(METRIC)
NX, NPAR = NT*NW*3, NT*NW*3+NG*3

def capsule(x):
    s = np.asarray(x)%P
    j = np.searchsorted([L,L+np.pi*A,2*L+np.pi*A],s,side='right')
    z=np.where(j==0,-L/2+s,np.where(j==2,L/2-(s-L-np.pi*A),0))
    r=np.where(j==0,RO,np.where(j==2,RI,0))
    dr=np.zeros_like(s); dz=np.where(j==0,1.,np.where(j==2,-1.,0))
    ddr=np.zeros_like(s); ddz=np.zeros_like(s)
    for side,origin,sign in [(1,L,1),(3,2*L+np.pi*A,-1)]:
        m=j==side
        th=(s[m]-origin)/A
        r[m]=R+sign*A*np.cos(th); z[m]=sign*(L/2+A*np.sin(th))
        dr[m]=-sign*np.sin(th); dz[m]=sign*np.cos(th)
        ddr[m]=-sign*np.cos(th)/A; ddz[m]=-sign*np.sin(th)/A
    return np.stack((r,z,dr,dz,ddr,ddz),axis=-1)

def meridian(x):
    output=[]
    for s in np.asarray(x):
        split=[-1.,1.]
        for knot in [0,L,L+np.pi*A,2*L+np.pi*A,P]:
            delta=(s-knot+P/2)%P-P/2
            if abs(delta)<BLUR:
                split.append(delta/BLUR)
        value=np.zeros(6)
        for a,b in zip(sorted(split),sorted(split)[1:]):
            nodes=(a+b+(b-a)*GL)/2
            weights=(b-a)*GW/2*15/16*(1-nodes**2)**2
            value+=weights@capsule(s-BLUR*nodes)
        output.append(value)
    return np.array(output).T

def bump(z,left,length):
    a=np.clip((z-left)/WIDTH,0.,1.)
    b=np.clip((left+length+WIDTH-z)/WIDTH,0.,1.)
    step=lambda v:v**3*(10+v*(-15+6*v))
    rate=lambda v:30*v**2*(1-v)**2/WIDTH
    return step(a)*step(b),rate(a)*step(b)-step(a)*rate(b)

def rates(z,side,t):
    b1,d1=bump(z,-1.17,1.50); b2,d2=bump(z,.40,.75)
    mag=AMP*(b1+b2); dm=AMP*(d1+d2)
    az=AMP*(b1+side*b2)/np.where(side>0,RO,RI)
    azz=AMP*(d1+side*d2)/np.where(side>0,RO,RI)
    h=np.sqrt(1+(1-t*t)*mag**2)
    return az,azz,h-1,(1-t*t)*mag*dm/h

def primitive(z,t):
    edges=np.array([-L/2,-1.17,-1.17+WIDTH,-1.17+1.50,-1.17+1.50+WIDTH,
                    .40,.40+WIDTH,.40+.75,.40+.75+WIDTH,L/2])
    out=np.zeros((len(z),3)); total=0.
    for a,b in zip(edges,edges[1:]):
        e=np.clip(z,a,b); nodes=(a+e[:,None]+(e-a)[:,None]*GL)/2
        po,_,hz,_=rates(nodes,1,t); pi,_,_,_=rates(nodes,-1,t)
        out+=(e-a)[:,None]/2*np.stack([po@GW,pi@GW,hz@GW],axis=1)
        total+=(b-a)/2*(rates((a+b+(b-a)*GL)/2,1,t)[2]@GW)
    return out,total

def local(q):
    c=np.cos(q); s=np.sin(q)
    e=np.stack((c,s,0*c),-1); b=np.stack((-s,c,0*s),-1)
    k=np.zeros_like(e);k[...,2]=1
    return e,b,k

def trigonometric(phase,sw):
    h=np.where(sw,np.sin(phase),np.cos(phase))
    hp=np.where(sw,np.cos(phase),-np.sin(phase))
    return h,hp

def marks(t):
    # Half-chords are aligned in the initial coordinates, including the initial azimuthal phase.
    return np.array([L-.02,L-.02,.02,.02]),np.array([F/2,F/2+np.pi,-F/2,-F/2+np.pi])

class Frame:
    def __init__(self,s,q,t):
        s,q=np.broadcast_arrays(s,q)
        self.s=s.ravel();self.q=q.ravel();self.t=t
        unique,iv=np.unique(self.s,return_inverse=True)
        r,z,rs,zs,rss,zss=meridian(unique)
        prim,change=primitive(z,t)
        side=np.where(r>=R,1,-1); f=np.where(side>0,prim[:,0],prim[:,1])-F/2
        fz,fzz,hz,hzz=rates(z,side,t)
        az=q.ravel()+t*f[iv]
        fs=(fz*zs)[iv]*t
        fss=(fzz*zs**2+fz*zss)[iv]*t
        er,ep,ez=local(az);Q=self.q
        znew=(z+prim[:,2]-change/2)[iv]+DENT*np.cos(2*Q)
        Zs=((1+hz)*zs)[iv]; Zss=((1+hz)*zss+hzz*zs**2)[iv]
        r,rs,rss=r[iv],rs[iv],rss[iv]
        col=lambda a:a[:,None]
        self.base=[
            col(r)*er+col(znew)*ez,
            col(rs)*er+col(r*fs)*ep+col(Zs)*ez,
            col(r)*ep-col(2*DENT*np.sin(2*Q))*ez,
            col(rss-r*fs**2)*er+col(2*rs*fs+r*fss)*ep+col(Zss)*ez,
            col(-r*fs)*er+col(rs)*ep,
            -col(r)*er-col(4*DENT*np.cos(2*Q))*ez]
        # The two diagonal coefficients are independent of time at each fixed label.
        self.ss=np.einsum('ij,ij->i',self.base[1],self.base[1])
        self.qq=np.einsum('ij,ij->i',self.base[2],self.base[2])
        self.root=np.sqrt(np.stack((self.ss,self.qq),1))
        self.rot=np.stack((er,ep,ez),axis=-1)
        speed=2*np.pi/P
        wave=np.asarray(WAVES)
        k=wave[:,0]*speed;n=wave[:,1]
        h,hp=trigonometric(self.s[:,None]*k+az[:,None]*n,wave[:,2])
        w=k+fs[:,None]*n
        temporal=np.array([1,t,1-t*t])
        self.B=[]
        for v in [h,hp*w,hp*n,-h*w*w+hp*(fss[:,None]*n),-h*w*n,-h*n*n]:
            self.B.append((v[:,None,:]*temporal[None,:,None]).reshape(len(r),-1))
        self.fs=fs;self.fss=fss
        g=np.asarray(METRIC)
        self.gb=trigonometric(self.s[:,None]*speed*g[:,0]+Q[:,None]*g[:,1],g[:,2])[0]

    def jets(self,c):
        coeff=c[:NX].reshape(-1,3)
        a,as_,aq,ass,asq,aqq=[b@coeff for b in self.B]
        def j(v):
            return np.stack((-v[:,1],v[:,0],v[:,2]*0),-1)
        J=j(a); JJ=j(J); f=self.fs[:,None]; ff=self.fss[:,None]
        arr=[a,as_+f*J,aq+J,ass+2*f*j(as_)+ff*J+f*f*JJ,
             asq+j(as_)+f*j(aq)+f*JJ,aqq+2*j(aq)+JJ]
        return [b+np.einsum('nij,nj->ni',self.rot,v) for b,v in zip(self.base,arr)]

    def values(self,c,indices=None):
        x,a,b,aa,ab,bb=self.jets(c)
        n=np.cross(a,b); area=np.linalg.norm(n,axis=1)
        n/=np.maximum(area[:,None],1.e-12)
        ds,dq=self.root.T
        dot=lambda x,y:np.einsum('ij,ij->i',x,y)
        I=np.stack((dot(a,a)/ds**2,dot(a,b)/(ds*dq),dot(b,b)/dq**2),1)
        G=self.gb@c[NX:].reshape(NG,3)+[1.,0.,1.]
        II=np.stack((dot(n,aa)/ds**2,dot(n,ab)/(ds*dq),dot(n,bb)/dq**2),1)
        return x,n,I,II,G,area/(ds*dq)

def eigh2(A,G):
    aa,ab,bb=A.T; g,h,k=G.T
    det=np.maximum(g*k-h*h,1e-14)
    mid=(aa*k+bb*g-2*ab*h)/(2*det)
    diff=np.sqrt(np.maximum(mid*mid-(aa*bb-ab*ab)/det,0))
    return mid-diff,mid+diff

def sample(time,ns,nq,shift):
    s=P*((np.arange(ns)+shift)/ns)%P
    join=[0,L,L+np.pi*A,2*L+np.pi*A]
    # Sharp transitions must be read in the actual physical positions on both straight legs.
    zs=np.array([-1.17,-1.17+WIDTH,-1.17+1.50,-1.17+1.50+WIDTH,
                 .4,.4+WIDTH,.4+.75,.4+.75+WIDTH])
    layer=np.r_[L/2+zs,L+np.pi*A+L/2-zs]
    s=np.unique(np.r_[s, ((layer[:,None]+WIDTH*np.array([-.75,-.31,.12,.56])[None,:])%P).ravel(),
                      ((np.array(join)[:,None]+BLUR*np.array([-.75,0.,.69])[None,:])%P).ravel()])
    q=(np.arange(nq)+.67*shift)*2*np.pi/nq
    return Frame(s[:,None],q[None,:],time)

def diam_lower(X):
    # Farthest from a finite collection of well-spaced physical vertices; a lower bound.
    idx=np.linspace(0,len(X)-1,min(160,len(X)),dtype=int)
    best=(-1,None)
    for i in idx:
        d=np.linalg.norm(X-X[i],axis=1);j=int(np.argmax(d))
        if d[j]>best[0]:
            best=(float(d[j]),(int(i),j))
    return best

def mark_lower(frames,c):
    i=frames[0].jets(c)[0].reshape(2,2,3)
    v=(i[:,0]-i[:,1])/2
    j=frames[1].jets(c)[0].reshape(2,2,3)
    w=(j[:,0]-j[:,1])/2
    return np.sqrt(max(0.,(np.sum(v*v)+np.sum(w*w))/2-np.linalg.svd(v.T@w,compute_uv=False).sum()))

def summary(f,c,radius):
    x,n,I,II,G,jac=f.values(c); lo,hi=eigh2(I,G); kl,kh=eigh2(II,I)
    tree=cKDTree(x); rows=np.arange(len(x))
    balls=[]; pairs=[]
    for sign in [-1,1]:
        distances,ids=tree.query(x+sign*radius*n,k=2)
        d=np.where(ids[:,0]==rows,distances[:,1],distances[:,0])
        j=np.where(ids[:,0]==rows,ids[:,1],ids[:,0]); i=int(np.argmin(d))
        balls.append(float(radius-d[i]));pairs.append([i,int(j[i])])
    return dict(t=f.t,n=len(x),g=float(np.maximum(1-lo,hi-1).max()),mu=float(lo.min()),
                k=float(np.maximum(abs(kl),abs(kh)).max()),j=float(jac.min()),ball=balls,
                pairs=pairs), (x,n,I,II,G,jac)

def project(frames,marks_,c,radius):
    sh=[summary(f,c,radius)[0] for f in frames]
    return dict(strain=max(q['g'] for q in sh),curvature=max(q['k'] for q in sh),
                penetration=max(max(q['ball']) for q in sh),minimum_metric_eigenvalue=min(q['mu'] for q in sh),
                minimum_relative_area=min(q['j'] for q in sh),diameter_lower=diam_lower(frames[0].jets(c)[0])[0],
                macro_lower=float(mark_lower(marks_,c)),frames=sh)

def active_residual(frames,marks_,c,base,sel,fil):
    out=[]
    for f,ind,ref in zip(frames,sel,base):
        x,n,I,II,G,area=f.values(c)
        gd=I-G
        vals=np.r_[gd[ind,0],np.sqrt(2)*gd[ind,1],gd[ind,2]]
        soft=gd[np.arange(0,len(I),11)].reshape(-1)
        # Keep geometric bending at true cells, including the nonconstant twist transition.
        kd=(II-ref[3])[ind].reshape(-1)
        out.extend((vals, .42*soft, fil*kd))
    out.append(np.array([10*max(0.,1.39-mark_lower(marks_,c))]))
    return np.concatenate(out)

def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2])
    c=np.zeros(NPAR); records=[]
    marks_=[Frame(*marks(-1),-1),Frame(*marks(.9),.9)]
    frames=[sample(t,*cfg['work']) for t in TRAIN]
    radius=cfg['radius']
    initial=project(frames,marks_,c,radius)
    print("initial", {k:v for k,v in initial.items() if k!='frames'},flush=True)
    ref=[f.values(c) for f in frames]
    # Largest material errors and genuinely independent azimuths are accumulated after each accepted state.
    for step,(limit,fil) in enumerate(cfg['stages']):
        sel=[]
        for f in frames:
            _,_,I,_,G,_=f.values(c);lo,hi=eigh2(I,G);err=np.maximum(1-lo,hi-1)
            buckets=np.array_split(np.arange(len(err)),16)
            hot=np.unique(np.concatenate([np.r_[ix[np.argsort(err[ix])[-5:]],ix[::max(1,len(ix)//3)]] for ix in buckets]))
            sel.append(hot)
        r0=active_residual(frames,marks_,c,ref,sel,fil)
        J=np.empty((len(r0),NPAR));h=2.e-5
        for j in range(NPAR):
            cp=c.copy();cp[j]+=h
            J[:,j]=(active_residual(frames,marks_,cp,ref,sel,fil)-r0)/h
        # Per-coefficient Tikhonov with spatial frequency and both time endpoints free.
        waves=np.asarray(WAVES); freq=1+waves[:,0]**2+waves[:,1]**2
        ridge=np.r_[np.tile(np.repeat(freq,3),NT)*2,np.full(NG*3,5.)]
        mat=J.T@J+np.diag(ridge**2)
        direction=np.linalg.solve(mat,-(J.T@r0))
        direction*=min(1.,limit/max(abs(direction).max(),1e-15))
        old=project(frames,marks_,c,radius); trials=[]; rank=[]
        for amp in [1.,.65,.4,.2,.1,.04]:
            q=c+amp*direction
            p=project(frames,marks_,q,radius)
            score=p['strain']+3.0*max(0,p['curvature']*radius-.995)+20*max(0,p['penetration']-.00015)
            p['score']=score;p['amp']=amp;trials.append({k:v for k,v in p.items() if k!='frames'})
            hard=p['macro_lower']>.3*p['diameter_lower']+.009 and p['minimum_metric_eigenvalue']>.27
            if hard and score<old['strain']+3*max(0,old['curvature']*radius-.995)+20*max(0,old['penetration']-.00015)-1e-6:
                rank.append((score,amp))
        if rank:
            amp=min(rank)[1];c+=amp*direction
        else:
            amp=0.
        records.append(dict(step=step,taken=amp,rms=float(np.linalg.norm(r0)/np.sqrt(len(r0))),trials=trials))
        print("step",step,amp,[(t['amp'],round(t['strain'],5),round(t['curvature'],3)) for t in trials],flush=True)
        if amp==0:
            break
    held=[]
    for g in cfg['held']:
        fs=[sample(t,*g) for t in cfg['times']]
        p=project(fs,marks_,c,radius)
        # A new selected body has only sampled reach here, and its true diameter may exceed this lower bound.
        held.append(p)
        print("held",g,{k:v for k,v in p.items() if k!='frames'},flush=True)
    np.savez_compressed(out/'racetrack_coefficients.npz',coeff=c,waves=np.asarray(WAVES),metric=np.asarray(METRIC),
                        stages=np.asarray(cfg['stages']),timebasis=np.array(['1','t','1-t^2']))
    result=dict(initial=initial,stages=records,held=held,nominal_radius=radius,coefficients=len(c),
                definition='C2 convolved generating stadium; two mass-balanced exact material twists on its vertical sides')
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    print('science_complete',flush=True)

if __name__=='__main__':
    main()
