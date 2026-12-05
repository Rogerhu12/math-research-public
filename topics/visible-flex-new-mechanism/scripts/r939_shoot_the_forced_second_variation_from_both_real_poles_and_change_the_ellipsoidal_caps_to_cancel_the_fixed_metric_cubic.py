"""Close the forced second variations on actual ellipsoidal caps before testing a fixed metric."""
import json
import sys
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly
from scipy.optimize import brentq
import r939_design_a_closed_thick_initial_meridian_with_both_the_second_angular_kernel_and_its_cubic_compatibility as design


class Closed(design.Meridian):
    def __init__(self,x,delta,tau,lam):
        self.x=x;self.delta=delta;self.tau=tau;self.mu=0.;self.lam=lam
        self.left=x-delta;self.right=x+delta;self.bend=.72*x;self.solved={}
        self.center=(1+(lam*tau)**2)*x
        self.S=tau*np.sqrt(1+(1+(lam*tau)**2)*x*x)
        self.H=lam*self.S;self.top=self.center+self.H
        self.join=BPoly.from_derivatives([self.left,self.right],[self.hyp(self.left),self.cap(self.right)])
        self.join_first=self.join.derivative();self.join_second=self.join.derivative(2)
        self.shots={};self.tb=None;self.amp=None

    def cap(self,z):
        r=np.sqrt((self.top-z)*(self.H+z-self.center))/self.lam
        return r,(self.center-z)/(self.lam**2*r),-self.S**2/(self.lam**2*r**3)

    def normal_cap_solution(self,z,n):
        c=(z-self.center)/self.H;s=self.cap(z)[0]/self.S
        return np.stack((n*s*(s/(1+c))**n,(1+n*c)*(s/(1+c))**n/self.lam),axis=-1)

    def collar_for(self,n):
        if n not in self.shots:self.shots[n]=super().collar_for(n)
        return self.shots[n]

    def mismatch(self,n):
        u,h=self.collar_for(n).y[:,-1]
        c=(self.right-self.center)/self.H;s=self.cap(self.right)[0]/self.S
        return (1+n*c)*u-n*self.lam*s*h

    def anchor(self):
        y=self.collar_for(2).y[:,-1];reg=self.normal_cap_solution(self.right,2)
        self.amp=np.dot(y,reg)/np.dot(reg,reg)
        self.tb=self.cap(self.right)[0]/(self.S*(1+(self.right-self.center)/self.H))

    def basic(self,m,x):
        x=np.atleast_1d(x)
        if m=='cap':
            t=x;den=1+t*t;c=(1-t*t)/den;s=2*t/den
            R=self.S*s;p=-c/(self.lam*s);d=-1/(self.S*self.lam**2*s**3)
            u=self.amp*2*s*t*t;h=self.amp*(1+2*c)*t*t/self.lam
        else:
            if m=='waist':
                R,p,d=self.hyp(x);u,h=self.waist_solution(x,2).T
            else:
                R,p,d=self.join(x),self.join_first(x),self.join_second(x)
                u,h=self.collar_for(2).sol(x)
        uz=(-3*p*u-4*h)/R;hz=-p*uz
        v=-u/2;vz=-uz/2
        P=1.5*u;Q=2*h;Pz=1.5*uz;Qz=2*hz
        D=(P*P+Q*Q)/(4*R);Dz=(P*Pz+Q*Qz)/(2*R)-p*D/R
        A4=-(uz*uz-vz*vz+hz*hz)/4
        A0=-(uz*uz+vz*vz+hz*hz)/4
        C4=(P*uz+Q*hz)/2
        fu=-4*C4/R;fh=A4+d*D-p*fu
        return R,p,d,u,v,h,uz,vz,hz,D,Dz,A0,A4,C4,fu,fh

    def hom4(self,t,n):
        den=1+t*t
        return n*2*t/den*t**n,(1+n*(1-t*t)/den)*t**n/self.lam

    def dzdt(self,t):return -4*self.H*t/(1+t*t)**2

def gauss(n):
    return cached_gauss(n)
@lru_cache(None)
def cached_gauss(n):return np.polynomial.legendre.leggauss(n)
def nodes(lo,hi,n):
    x,w=gauss(n)
    return (lo+hi)/2+(hi-lo)*x/2,w*(hi-lo)/2

def select(tau,lam,delta):
    val=lambda x:Closed(x,delta,tau,lam).mismatch(2)
    near=np.array([.09,.16,.25,.36,.48,.60,.72,.85,.97,1.12,1.32])
    f=[val(float(x)) for x in near]
    bracket=next((i for i in range(len(f)-1) if f[i]*f[i+1]<0),None)
    if bracket is None:raise ArithmeticError('missing regular order-two shooting root')
    x=brentq(val,near[bracket],near[bracket+1],xtol=3e-15)
    o=Closed(x,delta,tau,lam);o.anchor()
    return o

def forced_shot(o,order):
    def capload(t,reg):
        R,p,d,u,v,h,uz,vz,hz,D,Dz,A0,A4,C4,fu,fh=o.basic('cap',t)
        a,b=o.hom4(t,4 if reg else -4)
        return (a*fh-b*fu)/R*o.dzdt(t)
    xt,wt=nodes(0.,o.tb,order)
    # W(z)=det(reg,(U,H))/R, W(pole)=0.  t increases toward the seam.
    target=np.dot(wt,capload(xt,True))
    paths={}
    initial=np.array([0.,0.])
    for key,lo,hi in [('waist',0.,o.left),('splice',o.left,o.right)]:
        def f(z,Y):
            R,p,*rest=o.basic(key,np.array([z]));fu,fh=rest[-2],rest[-1]
            d=(-15*p*Y[0]-16*Y[1])/R
            return [float((d+fu)[0]),float((-p*d+fh)[0])]
        sol=solve_ivp(f,(lo,hi),initial,rtol=3e-12,atol=2e-14,method='DOP853',
                      max_step=(hi-lo)/14,dense_output=True)
        if not sol.success:raise ValueError(sol.message)
        paths[key]=sol.sol;initial=sol.y[:,-1]
    reg=o.normal_cap_solution(o.right,4);irreg=o.normal_cap_solution(o.right,-4)
    G=o.collar_for(4).y[:,-1];rb=o.cap(o.right)[0]
    det=lambda a,b:a[0]*b[1]-a[1]*b[0]
    scale=(target*rb-det(reg,initial))/det(reg,G)
    end=initial+scale*G
    abase=det(end,irreg)/det(reg,irreg)
    K=o.H/8.
    def solution(key,x):
        if key!='cap':
            H=o.waist_solution(x,4).T if key=='waist' else o.collar_for(4).sol(x)
            return paths[key](x)+scale*H
        t=np.asarray(x);g,w=gauss(order)
        # The pole regular solution fixes the singular coefficient through a short
        # integral from t=0. Evaluate the regular coefficient on logarithmic intervals.
        pts=(t[:,None]/2)*(1+g[None,:])
        beta=K*np.sum((t[:,None]/2)*w[None,:]*capload(pts.ravel(),True).reshape(pts.shape),axis=1)
        alpha=np.zeros_like(t)+abase
        for i,ti in enumerate(t):
            le=np.log(ti/o.tb);cuts=np.linspace(0.,le,max(2,1+int(np.ceil(abs(le)/.9))))
            logs=(cuts[:-1]+cuts[1:])[:,None]/2+np.diff(cuts)[:,None]*g[None,:]/2
            p=o.tb*np.exp(logs);weights=np.diff(cuts)[:,None]*w[None,:]/2
            alpha[i]-=K*np.sum(weights*p*capload(p.ravel(),False).reshape(p.shape))
        ar,br=o.hom4(t,4);ai,bi=o.hom4(t,-4)
        return np.stack((alpha*ar+beta*ai,alpha*br+beta*bi))
    return solution,dict(waist_fourth_scale=scale,cap_fourth_regular_coefficient=abase,cap_wronskian=target,
                         forced_endpoint_error=float(det(reg,end)/rb-target))

def numerical(o,quad):
    solve,stats=forced_shot(o,quad)
    phi=2*np.pi*np.arange(32)/32
    h2=np.cos(2*phi)[None,:];s2=np.sin(2*phi)[None,:]
    h4=np.cos(4*phi)[None,:];s4=np.sin(4*phi)[None,:]
    pieces=[];field={}
    for key,lo,hi in [('waist',0.,o.left),('splice',o.left,o.right),('cap',0.,o.tb)]:
        x,weights=nodes(lo,hi,quad)
        R,p,d,u,v,h,uz,vz,hz,D,Dz,A0,A4,C4,fu,fh=o.basic(key,x)
        U,H=solve(key,x)
        Us=(-15*p*U-16*H)/R+fu
        u4=U+D;v4=-U/4;h_4=H-p*D
        u4z=Us+Dz;v4z=-Us/4;h4z=A4-p*u4z
        u0=-D;u0z=-Dz;h0z=A0-p*u0z
        def vector(a,b,c):return np.stack(np.broadcast_arrays(a,b,c),axis=-1)
        Xz=vector(uz[:,None]*h2,vz[:,None]*s2,hz[:,None]*h2)
        Xa=vector((-2*u-v)[:,None]*s2,0*h2,(-2*h)[:,None]*s2)
        Yz=vector(u0z[:,None]+u4z[:,None]*h4,v4z[:,None]*s4,h0z[:,None]+h4z[:,None]*h4)
        Ya=vector((-4*u4-v4)[:,None]*s4,u0[:,None]+(u4+4*v4)[:,None]*h4,(-4*h_4)[:,None]*s4)
        dot=lambda a,b:np.einsum('...i,...i->...',a,b)
        A=-2*np.mean(dot(Xz,Yz)*h2,axis=1);B=-2*np.mean(dot(Xa,Ya)*h2,axis=1)
        C=-2*np.mean((dot(Xz,Ya)+dot(Yz,Xa))*s2,axis=1)
        parts=np.stack((u*A/R,u*d*B/R**2,2*(u*p+h)*C/R**2),axis=1)
        weights=weights*(-o.dzdt(x)) if key=='cap' else weights
        pieces.append(np.sum(weights[:,None]*parts,axis=0))
        field[key]=np.column_stack((x,weights,u,h,uz,hz,u0,u0z,h0z,u4,v4,h_4,u4z,h4z,A,B,C,parts))
    p=np.asarray(pieces)
    return float(p.sum()),p.tolist(),stats,field

def geometry(o):
    z=np.r_[np.linspace(0,o.left,401),np.linspace(o.left,o.right,801),np.linspace(o.right,o.top-1e-6,1001)]
    R,p,d=o.profile(z)
    k=max(np.max(1/(R*np.hypot(1,p))),np.max(abs(d)/np.hypot(1,p)**3),o.lam/o.S)
    cb=(o.right-o.center)/o.H;c=np.clip(o.center*o.H/(o.S**2-o.H**2),cb,1) if o.H<o.S else 1.
    D=2*max(o.top,np.max(np.hypot(R,z)),np.hypot(o.S*np.sqrt(1-c*c),o.center+o.H*c))
    return float(D),float(k)

def run(cfg,out):
    out.mkdir(exist_ok=True,parents=True)
    rec={'fields':[],'roots':[]};cache={}
    def save():(out/'shooting.json').write_text(json.dumps(rec,indent=2)+'\n')
    def stage(tau,lam,n,tag):
        key=(float(tau),float(lam),n)
        if key in cache:return cache[key]
        o=select(key[0],key[1],cfg['width'])
        val,p,stats,fields=numerical(o,n);D,K=geometry(o)
        name=f'forced-physical-sphere-{len(cache)}.npz';np.savez_compressed(out/name,**fields)
        row=dict(tau=tau,aspect=lam,order=n,stage=tag,seam=o.x,mode2=o.mismatch(2),mode4=o.mismatch(4),
                 cubic=val,subintegrals=p,shooting=stats,finite_initial_D=D,finite_curvature=K,
                 thickness_margin=1/K-D/10,file=name)
        cache[key]=row;rec['fields'].append(row);save();print('TWO_ENDED_FORCED_SPHERE',json.dumps(row),flush=True)
        return row
    for tau,lam in cfg['models']:stage(tau,lam,cfg['survey'],'new forced generator and cap fields')
    lines=[]
    for axis in (0,1):
        for fixed in sorted(set(m[1-axis] for m in cfg['models'])):
            seq=sorted([m for m in cfg['models'] if m[1-axis]==fixed],key=lambda m:m[axis])
            for a,b in zip(seq,seq[1:]):
                x=cache[(a[0],a[1],cfg['survey'])];y=cache[(b[0],b[1],cfg['survey'])]
                if x['cubic']*y['cubic']<0:
                    lines.append((min(x['thickness_margin'],y['thickness_margin']),axis,fixed,a[axis],b[axis]))
    lines.sort(reverse=True)
    for margin,axis,fixed,lo,hi in lines[:cfg['max_brackets']]:
        def at(x,n,tag):
            return stage(x,fixed,n,tag) if axis==0 else stage(fixed,x,n,tag)
        n=cfg['refine']
        a,b=at(lo,n,'check bracket'),at(hi,n,'check bracket')
        if a['cubic']*b['cubic']>=0:continue
        f=brentq(lambda t:at(float(t),n,'design condition')['cubic'],lo,hi,xtol=4e-11)
        r=at(float(f),cfg['held'],'same frozen geometry at different integration order')
        rec['roots'].append(r);save()
        print('FROZEN_TWO_CONDITION_SPHERE',json.dumps(r),flush=True)
    if not rec['roots']:
        p=min(rec['fields'],key=lambda x:abs(x['cubic']) if x['thickness_margin']>0 else np.inf)
        stage(p['tau'],p['aspect'],cfg['held'],'held closest admissible sampled geometry')
if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
