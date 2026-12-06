"""Explicit small-circle tangent arcs joining both true mirrored disk rims with a directed whole-time length certificate."""
import json
import sys
import time
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
from scipy.special import j0
from flint import arb,fmpq,ctx
import r940_join_both_complete_spatial_rims_of_the_disk_and_its_reflection_by_a_closed_isometric_rectifying_strip_with_two_independent_soft_space_curves as soft

RATE=.985
EXTRA=.03
GL,GW=np.polynomial.legendre.leggauss(20)

def aq(x):
    a=F(str(x)) if not isinstance(x,F) else x
    return arb(fmpq(a.numerator,a.denominator))

def ball(a,b):
    return (a+b)/2+arb(0,1)*(b-a)/2

def jzero(a):
    term=arb(1);s=term
    for i in range(1,15):
        term= -term*(a/2)**2/i**2
        s+=term
    return s+arb(0,1)*abs(term)*(a/2)**2/225

def scalar(lam,W,H):
    pi=arb.pi();p=(aq(.99)*aq(3.2)).tanh();si=lam*p;co=(1-si**2).sqrt()
    q=aq(.004)/aq(.3)*(aq(.3)*aq(.85)).tanh()
    pw=(1-(p*q)**2).sqrt(); m=(lam**(-2)-p**2).sqrt();sn=m*q/pw
    cc=(1-(q/lam)**2).sqrt()/pw
    tz=sn*co;dz=-cc*co;hz=-si
    u=si/(1+tz);omega=(1+u*u).sqrt()
    cos=(-tz)*(1+u*u)-u*u;sin=-omega*dz
    a=pi/2+(-cos/sin).atan()
    L=omega*a/aq(RATE)+aq(EXTRA)
    Cint=omega/aq(RATE)*a.sin()+aq(EXTRA)*(a/2).cos()*jzero(a/2)
    Sint=omega/aq(RATE)*(1-a.cos())+aq(EXTRA)*(a/2).sin()*jzero(a/2)
    z=((tz*u*u+hz*u)*L+(tz-u*hz)*Cint)/(omega*omega)+dz*Sint/omega
    CA=(aq(.99)*aq(3.2)).cosh().log()/aq(.99)+aq(.05)*p+aq(.02)*ball(p,(aq(.99)*aq(3.21)).tanh())
    fy=aq(.004)/(aq(.3)**2)*(aq(.3)*aq(.85)).cosh().log()+aq(.02)*ball(q,aq(.004)/aq(.3)*(aq(.3)*aq(.86)).tanh())+q*ball(aq(.12),aq(.13))
    D=aq(1.015)+lam*CA+m*fy*co
    pre=(aq(H)-L-D-z)/(1+tz);post=D+z+tz*pre
    return pre-aq(W)*u,post

def certificate(W,H):
    ctx.prec=112
    assert (F(327,330)**128+F(99,100)**128)<1 and F(99,100)**127>F(4,1000)/F(33,10)
    stack=[(F(1,50),F(1),0)];passing=[];bad=[];unknown=[]
    while stack:
        l,r,g=stack.pop()
        a,b=scalar(ball(aq(l),aq(r)),W,H)
        if a>0 and b>0:
            qa=int(np.floor(float(a.lower())*1e7))-1;qb=int(np.floor(float(b.lower())*1e7))-1
            assert a>aq(F(qa,10**7)) and b>aq(F(qb,10**7))
            passing.append([str(l),str(r),qa,qb])
        elif a<0 or b<0:bad.append([str(l),str(r),str(a),str(b)])
        elif g<17:
            m=(l+r)/2;stack.extend([(l,m,g+1),(m,r,g+1)])
        else:unknown.append([str(l),str(r),str(a),str(b)])
    return dict(passing=passing,negative=bad,unknown=unknown,units='outward 1e-7 length lower bounds')

class Helix:
    def __init__(self,lam,W,length):
        self.lam,self.W,self.H=lam,W,length
        self.start,self.T0,N,B,*_=soft.native(np.array(soft.YLIM),lam)
        self.D0=-N;self.H0=-B
        self.U=-self.H0[2]/(1+self.T0[2]);self.om=np.sqrt(1+self.U**2)
        self.angle=np.arctan2(-self.om*self.D0[2],-(1+self.U**2)*self.T0[2]-self.U**2)
        self.A=self.angle/self.om
        if not 0<self.angle<np.pi:raise ArithmeticError('Small circle has the wrong oriented endpoint')
        self.length=self.angle*self.om/RATE+EXTRA
        c=self.om/RATE*np.sin(self.angle)+EXTRA*np.cos(self.angle/2)*j0(self.angle/2)
        s=self.om/RATE*(1-np.cos(self.angle))+EXTRA*np.sin(self.angle/2)*j0(self.angle/2)
        self.move=((self.T0*self.U**2+self.H0*self.U)*self.length+(self.T0-self.U*self.H0)*c)/self.om**2+self.D0*s/self.om
        self.first=(length-self.length-(self.start[2]-soft.disk.HEIGHT)-self.move[2])/(1+self.T0[2])
        self.last=length-self.first-self.length
        if self.first-W*self.U<=0 or self.last<=0:raise ArithmeticError(('positive straight chart',self.first-W*self.U,self.last))
    def frame(self,v):
        x=(1-np.cos(np.pi*v))/2;dx=np.pi/2*np.sin(np.pi*v)
        a=self.angle*x;c=np.cos(a);s=np.sin(a)
        T=soft.mul((self.U**2+c)/self.om**2,self.T0)+soft.mul(s/self.om,self.D0)+soft.mul(self.U*(1-c)/self.om**2,self.H0)
        D=soft.mul(-s/self.om,self.T0)+soft.mul(c,self.D0)+soft.mul(self.U*s/self.om,self.H0)
        HH=self.H0+self.U*(self.T0-T)
        lr=self.A*self.om**2/RATE*dx+EXTRA
        return T,-D,-HH,-self.A*dx/lr,lr
    def points(self,n):
        v=np.linspace(0,1,n+1);l=v*EXTRA+self.A*self.om**2/RATE*(1-np.cos(np.pi*v))/2
        q=(v[:-1]+v[1:])[:,None]/2+np.diff(v)[:,None]/2*GL
        T,N,B,k,lr=self.frame(q)
        d=np.diff(v)[:,None]/2*np.einsum('n,inj->ij',GW,T*lr[...,None])
        T,N,B,k,_=self.frame(v)
        X=self.start+self.first*self.T0+np.row_stack([np.zeros(3),np.cumsum(d,axis=0)])
        err=float(np.linalg.norm(X[-1]-X[0]-self.move))
        if err>2e-9:raise ArithmeticError(('arc integral',err))
        def line(X,T,N,B,len0,offset,start):
            t=np.linspace(0,len0,max(2,int(np.ceil(len0/.025))+1))
            q=(-self.U*t/len0) if start else (-self.U*(1-t/len0))
            select=slice(None,-1) if start else slice(1,None)
            t=t[select];q=q[select];o=np.ones((len(t),1))
            return [offset+t,X+soft.mul(t,T),o*T,o*N,o*B,np.zeros(len(t)),q,np.full(len(t),(-1 if start else 1)*self.U/len0)]
        pre=line(self.start,self.T0,-self.D0,-self.H0,self.first,0,True)
        post=line(X[-1],soft.ZDOWN,N[-1],B[-1],self.last,self.first+self.length,False)
        mid=[self.first+l,X,T,N,B,k,np.full(n+1,-self.U),np.zeros(n+1)]
        return [np.concatenate(t) for t in zip(pre,mid,post)],err

def diameter(parts):
    cloud=np.concatenate([j[0] for j in parts.values()]);labels=np.concatenate([np.full(len(j[0]),i) for i,j in enumerate(parts.values())])
    idx=ConvexHull(cloud).vertices;X=cloud[idx];best=-1.
    for i in range(0,len(idx),220):
        v=cdist(X[i:i+220],X);a,b=np.unravel_index(v.argmax(),v.shape)
        if v[a,b]>best:best=float(v[a,b]);j,k=idx[i+a],idx[b]
    return dict(lower=best,pair=cloud[[j,k]].tolist(),components=[list(parts)[labels[j]],list(parts)[labels[k]]])

def measure(lam,W,H,out):
    h=Helix(lam,W,H);quarter,err=h.points(161)
    y=np.unique(np.r_[np.linspace(-soft.YLIM,soft.YLIM,161),np.linspace(.85,.87,29),np.linspace(-.87,-.85,29)])
    X,T,N,B,k,_=soft.native(y,lam)
    inds=(y[:-1]+y[1:])[:,None]/2+np.diff(y)[:,None]/2*GL
    ell=np.r_[0,np.cumsum(np.diff(y)/2*(soft.native(inds,lam)[-1]@GW))]
    zero=np.zeros(len(y));hard=[ell,X,T,N,B,k,zero,zero]
    plus=soft.join([quarter,soft.rev(quarter,soft.RZ,True)])
    l,X,T,N,B,k,u,du=soft.join([hard,plus,soft.rev(hard,soft.RZ,True),soft.rev(plus,soft.RY,False)])
    s=np.linspace(0,W,33)[:,None];d=1+s*du;arc=l+s*u
    assert d.min()>0
    Y=X+s[...,None]*(B+u[:,None]*T)
    Nj=np.broadcast_to(-N,Y.shape);band=(Y.reshape(-1,3),Nj.reshape(-1,3))
    K=k*(1+u*u)/d;obs=soft.disk_obstacles(lam)
    pairs={'band_to_band':soft.ordered(band,band)}
    for name,target in obs.items():
        pairs['band_to_'+name]=soft.ordered(band,target);pairs[name+'_to_band']=soft.ordered(target,band)
    dr=diameter({'band':band,**obs}) if lam==1 else None
    worst=max((r['excess'],name,i) for name,p in pairs.items() for i,r in enumerate(p))
    tensor=np.stack([Y,np.broadcast_to(B,Y.shape),np.broadcast_to(T,Y.shape),soft.mul(k*u*u/d,N),soft.mul(-k*u/d,N),soft.mul(k/d,N)])
    name=f'root-free-helix-{lam}-{W}.npz'
    np.savez_compressed(out/name,s=s.ravel(),foot_arclength=l,material_arclength=arc,W=tensor,N=Nj,curvature=K,u=u,du=du,
                        parameters=[h.U,h.angle,h.first,h.last],true_quarter_length=H)
    return dict(lam=lam,width=W,half_connector=H,first=h.first,last=h.last,negative_foot_margin=h.first-W*h.U,min_actual_jac=float(d.min()),
                curvature=float(abs(K).max()),arc_quadrature_error=err,gram_error=float(max(abs(np.sum(B*T,axis=1)).max(),abs(np.linalg.norm(B,axis=1)**2-1).max(),abs(np.linalg.norm(T,axis=1)**2-1).max())),
                points=int(np.prod(Y.shape[:-1])),diameter=dr,pairs=pairs,worst=worst,filename=name)

def main(c,out):
    out.mkdir(exist_ok=True);rows=[]
    for W,H in c['designs']:
        cert=certificate(W,H)
        (out/f'whole-time-helix-{W}-{H}-bounds.json').write_text(json.dumps(cert)+'\n')
        print('WHOLE_TIME_RECTIFY',W,H,len(cert['passing']),len(cert['negative']),len(cert['unknown']),
              min((q[2] for q in cert['passing']),default=None),min((q[3] for q in cert['passing']),default=None),flush=True)
        for lam in c['phases']:
            start=time.perf_counter()
            try:r=measure(lam,W,H,out)
            except ArithmeticError as exc:r=dict(lam=lam,width=W,stopped=str(exc))
            r['seconds']=time.perf_counter()-start;rows.append(r)
            (out/'summary.json').write_text(json.dumps(rows)+'\n')
            print('HELICAL_RECTIFY',json.dumps({k:v for k,v in r.items() if k!='pairs'}),flush=True)
if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
