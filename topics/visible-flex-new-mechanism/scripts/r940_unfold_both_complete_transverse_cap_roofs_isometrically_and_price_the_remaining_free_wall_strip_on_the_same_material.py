"""Move the complete fixed-material roofs as generalized cylinders with exact intrinsic metric."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import differential_evolution,minimize
from scipy.spatial.distance import cdist
from scipy.integrate import cumulative_trapezoid
import graph
import roof
from numpy.polynomial.legendre import leggauss

# The defining profile is the integral in the code, with fixed true initial arclength.
R=roof.R;B=roof.B0;L=R+B;rad=.9954
Z,W=leggauss(28)
def profile_coordinates(psi):
    y=L*np.cos(psi);yp=-L*np.sin(psi);zp=L*np.cos(psi)
    _,p,k=roof.bump(y);f=np.sqrt(1-p*p)
    dy=f*yp;dz=zp+p*yp;speed=np.hypot(dy,dz);ang=np.arctan2(-dy,dz)
    dyy=-f*L*np.cos(psi)-p*k/f*yp*yp
    dzz=-L*np.sin(psi)+k*yp*yp-p*L*np.cos(psi)
    prime=(dy*dzz-dz*dyy)/(speed*speed)
    return ang,speed,prime

class RoofProfile:
    def __init__(self,p):
        self.p=p;self.psi=np.arcsin(p[:,1]/B)
        split=[-1.55,1.55,0.]
        for yy in (roof.a,roof.a+roof.width):
            t=np.arccos(yy/L)
            split.extend((-t,t))
        # Precomputed generators on the ordered true material station grid.
        self.nodes=np.unique(np.r_[self.psi,np.arange(-1.55,1.551,.024),split])
        self.nodes.sort();self.origin=np.searchsorted(self.nodes,0.);self.idx=np.searchsorted(self.nodes,self.psi)
        d=np.diff(self.nodes);s=(self.nodes[:-1,None]+d[:,None]*(1+Z[None,:])/2)
        ang,v,_=profile_coordinates(s)
        self.angle=np.stack((ang,np.sin(2*ang),np.sin(4*ang)),axis=-1)
        self.weight=v*W[None,:]*d[:,None]/2
        self.at,self.v,self.ap=profile_coordinates(self.psi)
    def at_world(self,c):
        h,scale,s2,s4,dz=c;coef=np.array([scale,s2,s4])
        angle=self.angle@coef
        y=np.r_[0.,np.cumsum(np.sum(-np.sin(angle)*self.weight,axis=1))]
        z=np.r_[0.,np.cumsum(np.sum(np.cos(angle)*self.weight,axis=1))]
        y=y[self.idx]-y[self.origin]+h;z=z[self.idx]-z[self.origin]+dz
        w=scale*self.at+s2*np.sin(2*self.at)+s4*np.sin(4*self.at)
        n=np.stack((np.zeros_like(y),np.cos(w),np.sin(w)),axis=1)
        k=(scale+2*s2*np.cos(2*self.at)+4*s4*np.cos(4*self.at))*self.ap/self.v
        return np.c_[self.p[:,0],y,z],n,k,w

def mirror(Y):
    return Y*np.array([1.,-1.,1.])
def single(X,N,Z,K,D,DX,rr):
    # D is a retained initial *path upper*, DX is the true initial endpoint chord.
    distance=cdist(X,Z);k=np.sqrt(1.000001/.999999)
    res=[('path',distance-k*D),('lower_chord',2*rr*np.sin(np.minimum(np.pi/2,DX/(2*rr*k)))-distance)]
    for sig in (-1.,1.):
        res.append((f'from_first_{sig}',rr-cdist(X+sig*rr*N,Z)))
        res.append((f'from_second_{sig}',rr-cdist(X,Z+sig*rr*K)))
        res.append((f'opposing_{sig}',2*rr-cdist(X+sig*rr*N,Z-sig*rr*K)))
    return [(name,float(a.max()),tuple(map(int,np.unravel_index(a.argmax(),a.shape)))) for name,a in res]
def subset(X,h):
    # Retain a degree of freedom near every physical wall sector before selecting a material subset.
    _,i=np.unique(np.floor(X/h).astype(int),axis=0,return_index=True);return np.sort(i)
class Problem:
    def __init__(self,z,lam,hi,pi,rad):
        self.hi=np.asarray(hi);self.pi=np.asarray(pi);self.r=rad
        self.h=z['h'];self.p=z['p'];self.root=RoofProfile(self.p[self.pi]);self.X0=z['receiver_X']
        self.hard=graph.wall(self.h[self.hi],lam);self.z=z
        h=len(self.h);p=len(self.p);self.inds=[self.hi,h+self.pi,h+p+self.pi]
        self.zD=z['D'];self.bud={}
        for a,b in ((0,1),(0,2),(1,2)):
            ix=self.inds[a];iy=self.inds[b];self.bud[a,b]=(self.zD[np.ix_(ix,iy)],cdist(self.X0[ix],self.X0[iy]))
    def price(self,c,full=False):
        p,n,k,w=self.root.at_world(c);parts=[self.hard,(p,n),(mirror(p),mirror(n))]
        rows=[('roof_curvature',float(abs(k).max()-1/self.r),0,0),('projection',float(abs(w).max()-1.565),0,0)]
        for (a,b),(D,DX) in self.bud.items():
            X,N=parts[a];Y,K=parts[b]
            for tag,cost,ids in single(X,N,Y,K,D,DX,self.r):
                rows.append((f'{a}{b}_{tag}',cost,int(self.inds[a][ids[0]]),int(self.inds[b][ids[1]])))
        return rows if full else max(v[1] for v in rows)
def widths(x,rad,f=1.000001):
    return float(np.max(x))
def run(path,lam,out):
    out=Path(out);out.mkdir(exist_ok=True,parents=True);lam=float(lam)
    src=np.load(path);z={k:src[k] for k in ('h','p','D','receiver_X')};h=len(z['h']);p=len(z['p'])
    H=np.arange(h);P=np.arange(p);x0=z['receiver_X']
    ih=subset(x0[:h],.56);ip=subset(x0[h:h+p],.60)
    # Keep sample sizes bounded while preserving the complete perimeter, high roof and narrow return in multiple refinements.
    ih=np.unique(np.r_[ih[::max(1,len(ih)//52)],np.argmin(abs(z['h'][:,0]-graph.cycle.QUARTER))])
    ip=ip[::max(1,len(ip)//65)]
    c=np.array([L,1.,0.,0.,0.]);base=c.copy()
    bounds=[(1.2,5.15),(-.1,1.45),(-.41,.41),(-.22,.22),(-.50,.50)]
    hist=[]
    for level in range(3):
        obj=Problem(z,lam,ih,ip,rad);old=obj.price(c,True)
        trials=[(obj.price(c),c.copy())]
        if level==0:
            pop=differential_evolution(obj.price,bounds,popsize=5,maxiter=35,tol=2e-4,seed=2026,
                    polish=False,updating='immediate')
            trials.append((pop.fun,pop.x))
        for _,v in sorted(trials,key=lambda a:a[0])[:1]:
            v1=minimize(obj.price,v,method='Powell',bounds=bounds,options={'maxiter':75,'xtol':3e-4,'ftol':2e-5})
            trials.append((v1.fun,v1.x))
        val,c=min(trials,key=lambda a:a[0]);c=c.copy()
        jj=subset(x0[:h],.25);ii=subset(x0[h:h+p],.27)
        held=Problem(z,lam,jj,ii,rad).price(c,True)
        row=dict(level=level,training=[len(ih),len(ip)],working=float(val),held=sorted(held,key=lambda a:-a[1])[:8],
                 old=sorted(old,key=lambda a:-a[1])[:3],c=c.tolist());hist.append(row)
        print('ACTUAL_ROOF_PROFILE_FIT',json.dumps(row,separators=(',',':')),flush=True)
        active=set()
        for _,_,a,b in sorted(held,key=lambda t:-t[1])[:18]:active|={a,b}
        ih=np.unique(np.r_[ih,[i for i in active if i<h]]).astype(int)
        ip=np.unique(np.r_[ip,[(i-h)%p for i in active if i>=h]]).astype(int)
        np.savez_compressed(out/f'actual-step-{level}.npz',c=c,workh=ih,workp=ip)
    # True-material dense read, batched so all original source paths can be re-used without a new PDE.
    profile=RoofProfile(z['p']);Y,N,k,w=profile.at_world(c);Y0,N0,*_=profile.at_world(base)
    X,T=graph.wall(z['h'],lam);parts=[(X,T),(Y,N),(mirror(Y),mirror(N))]
    inds=[H,h+P,h+p+P];active={};oldfull={}
    for a,b in ((0,1),(0,2),(1,2),(0,0),(1,1)):
        ix,iy=inds[a],inds[b]
        for i in range(0,len(ix),50):
            jj=ix[i:i+50];A,U=parts[a];Bv,V=parts[b];d=z['D'][np.ix_(jj,iy)].copy();dx=cdist(x0[jj],x0[iy])
            short=(dx<.05)
            rr=single(A[i:i+50],U[i:i+50],Bv,V,d,dx,rad)
            for tag,v,(j,l) in rr:
                name=f'{a}{b}_{tag}'
                if name not in active or v>active[name][0]:active[name]=(v,int(jj[j]),int(iy[l]))
    summary=dict(lam=lam,c=c.tolist(),hard=h,roof=p,full_worst=sorted(active.items(),key=lambda a:-a[1][0])[:18],
       all_gates=active,true_max_roof_bend=float(abs(k).max()),max_frame_angle=float(abs(w).max()),
       anchors_reproduce_initial=float(np.linalg.norm(Y0-x0[h:h+p],axis=1).max()),fits=hist)
    print('FULL_ROOF_AND_BELT_PRICE',json.dumps({a:b for a,b in summary.items() if a not in ('fits','all_gates')},separators=(',',':')),flush=True)
    (out/'complete-roof-price.json').write_text(json.dumps(summary,separators=(',',':')))
    np.savez_compressed(out/'whole-moving-roof-and-annulus.npz',h=z['h'],p=z['p'],hard=X,hardN=T,
        roof=Y,roofN=N,lower=mirror(Y),lowerN=mirror(N),k=k,angle=w,c=c)
if __name__=='__main__':run(*sys.argv[1:])
