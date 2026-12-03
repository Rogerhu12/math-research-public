"""Exact cylindrical polar disks, a free Cartesian bridge, and an old whole-sphere warm start."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import CubicSpline
from scipy.linalg import qr
from numpy.polynomial.legendre import leggauss
from bbc97128_constructive_candidate import DEFAULT_PARAMS, ShoulderTrial, MESH_SHA, source_file_sha
from bbc97128_sparse_free import Model, optimize
from bbc97128_free_polar_audit import Raw
from bbc97128_arclength_clock import clock

GAUSS=leggauss(20)
SLOTS=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
def step(t):
    t=np.clip(t,0.,1.)
    return t**3*(10-15*t+6*t*t)

class Cap:
    def __init__(self,rho,eta,ramp,curvature):
        if not (rho>eta+ramp and min(eta,ramp,curvature)>0): raise ValueError('invalid cylindrical polar disk')
        self.rho,self.eta,self.ramp,self.c=rho,eta,ramp,curvature
    def values(self,z):
        q=abs(z);sign=np.sign(z);d=self.ramp;c=self.c
        v=np.clip(q-self.eta,0,d);outer=np.maximum(0,q-self.eta-d)
        nodes,weights=GAUSS
        w=.5*(v[...,None]/d)*(nodes+1)
        tangent=-c*d*(2.5*w**4-3*w**5+w**6)
        # Integrate only the polynomial transition; the exterior has constant curvature.
        xf=.5*v*(np.sin(tangent)@weights);hh=np.minimum(q,self.eta)+.5*v*(np.cos(tangent)@weights)
        a=-c*d/2;end=a-c*outer
        xf+=(np.cos(end)-np.cos(a))/c
        hh+=(np.sin(a)-np.sin(end))/c
        v0=v/d
        ang=-c*d*sign*(2.5*v0**4-3*v0**5+v0**6+outer/d)
        angp=-c*step((q-self.eta)/d)
        J=np.stack((xf,np.zeros_like(z),sign*hh-z));D=np.stack((np.sin(ang),np.zeros_like(z),np.cos(ang)-1))
        DD=np.stack((np.cos(ang)*angp,np.zeros_like(z),-np.sin(ang)*angp))
        return J,D,DD,ang,angp
    def polar(self,p,r,u):
        s=np.sin(u);c=np.cos(u);z=r[...,None]*c
        A,_,_,theta,k=self.values(z)
        X=A+np.stack((np.full_like(z,p),-r[...,None]*s,z))
        n=np.stack((np.cos(theta),np.zeros_like(theta),-np.sin(theta)))
        return X,n,k
    def jets(self,t,u,L):
        # Physical l increases towards the pole, R_l=-1 on the collar.
        t=np.atleast_1d(t);u=np.atleast_1d(u);s=L*(1-t);R=self.rho+s
        z=R[:,None]*np.cos(u);J,D,DD,_,_=self.values(z)
        v=np.clip((s-self.rho/4)/(.75*self.rho),0,1);h=1-step(v)
        hp=30*v*v*(1-v)**2/(.75*self.rho)
        hpp=-60*v*(1-v)*(1-2*v)/(.75*self.rho)**2
        h,hp,hpp=[a[:,None] for a in (h,hp,hpp)]
        zu=-R[:,None]*np.sin(u);zl=-np.cos(u);zlu=np.sin(u)
        return np.array([h*J,hp*J+h*D*zl,h*D*zu,
                         hpp*J+2*hp*D*zl+h*DD*zl**2,
                         hp*D*zu+h*(DD*zl*zu+D*zlu),h*(DD*zu**2-D*z)])
    def description(self):return dict(eta=self.eta,ramp=self.ramp,curvature=self.c)

class CurvedModel(Model):
    def __init__(self,K,J,L,tstar,angle,amp,nu,radial,settings,cap):
        self.endcap=cap
        if L*(1-tstar)<=cap.rho:raise ValueError('place the eight-label ring outside the lifting collar')
        super().__init__(K,J,L,tstar,angle,amp,nu,radial,settings)
        extra=np.zeros(self.next)
        for c,k,A,p0,ids in self.rows:
            if c==1 and k==1:extra[ids[-1]]=1
        self.anchor=np.vstack((self.anchor,extra));self.rhs=np.r_[self.rhs,-cap.rho];self.reset_constraints()
    def reset_constraints(self):
        piv=qr(self.anchor,mode='economic',pivoting=True)[2][:len(self.rhs)]
        kk=self.kept=np.setdiff1d(np.arange(self.next),piv)
        self.xp=np.zeros(self.next);self.xp[piv]=np.linalg.solve(self.anchor[:,piv],self.rhs)
        tr=sparse.lil_matrix((self.next,len(kk)));tr[kk,np.arange(len(kk))]=1
        tr[piv,:]=-np.linalg.solve(self.anchor[:,piv],self.anchor[:,kk]);self.T=tr.tocsr()
    def ring(self,t,settings):
        b,ids=super().ring(t,settings)
        if self.l*(1-t)<self.endcap.rho:
            b.base+=self.endcap.jets([t],self.u,self.l)[:,:,0,:]
            b.basedisp=b.base[0]
        return b,ids
    def write(self,z,file):
        super().write(z,file)
        p=Path(file);d=json.loads(p.read_text())
        d['cylindrical_cap']=self.endcap.description()
        p.write_text(json.dumps(d,separators=(',',':'))+'\n')

class CurvedRaw(Raw):
    def __init__(self,file):
        super().__init__(file);d=self.d['cylindrical_cap']
        self.endcap=Cap(self.rho,d['eta'],d['ramp'],d['curvature'])
    def at(self,t,u,ds=0,du=0):
        xx=super().at(t,u,ds,du);t=np.atleast_1d(t);mask=self.l*(1-t)<self.rho
        if mask.any():xx[:,mask]+=self.endcap.jets(t[mask],u,self.l)[SLOTS.index((ds,du))]*self.l**ds
        return xx

def weak_inputs(trial,mesh,rcut,scale,cap):
    def unique(folder,name):
        if (folder/name).is_file():return folder/name
        vv=list(folder.rglob(name))
        if len(vv)!=1:raise ValueError(f'{name} not unique')
        return vv[0]
    trialfile=unique(trial,'cartesian.trial')
    if source_file_sha(trialfile)!='79354b1f1695e20359c6386f6d3e3e82f09d0ccee8bd5b8912ad32cb49ddb92b':raise ValueError('wrong frozen trial')
    context=trialfile.parent/'cartesian.trial.context.json.gz'
    if source_file_sha(context)!='54076f1d2168b7425acc9612103be3f520953220b92d2987bf9ab1df6f4a2d3a':raise ValueError('wrong frozen trial context')
    old=ShoulderTrial(trialfile.parent,json.loads(DEFAULT_PARAMS.read_text())['old_support'])
    u=np.arange(64)*2*np.pi/64; ss=list(np.linspace(0,float(old.grid[-1]),241))
    xyz=[old.jets(s,u)[0] for s in ss];yl=1 if xyz[0][1,16]>0 else -1
    def north(x):return scale*np.stack((x[2],-yl*x[1],x[0]))
    a=[north(x) for x in xyz];ss=[s*scale for s in ss]
    ply=unique(mesh,'t-0-of-4.ply')
    if source_file_sha(ply)!=MESH_SHA[0]:raise ValueError('wrong frozen PLY')
    with ply.open() as f:
        for line in f:
            if line.strip()=='end_header':break
        v=np.loadtxt(f,max_rows=14018)
    p=scale*float(v[v[:,6]==3][0,3])
    for chart,rev in [(2,False),(1,True)]:
        rows=v[v[:,6]==chart];rr=np.unique(rows[:,7]);rr=rr[::-1] if rev else rr
        for r in rr:
            if (chart==2 and scale*r<=ss[-1]+1e-5) or (chart==1 and r<rcut):continue
            rr0=rows[rows[:,7]==r]
            if len(rr0)!=64:continue
            x=north(rr0[np.argsort(rr0[:,8])][:,[0,1,3]].T)
            if chart==1:
                h=step((r-rcut)/.07)
                x=h*x+(1-h)*cap.polar(p,np.array([r*scale]),u)[0][:,0]
                ds=np.linalg.norm(x-a[-1],axis=0).mean()
                if ds<.00025:continue
                s=ss[-1]+ds
            else:s=scale*float(r)
            ss.append(s);a.append(x)
    rim=cap.polar(p,np.array([cap.rho]),u)[0][:,0];ds=np.linalg.norm(rim-a[-1],axis=0).mean()
    if ds<.0002:a[-1]=rim
    else:ss.append(ss[-1]+ds);a.append(rim)
    L=ss[-1];t=np.asarray(ss)/L;out=np.asarray(a)
    lift=cap.jets(t,u,L)[0].transpose(1,0,2)
    mode=np.fft.rfft(out-lift,axis=2)/64;cc=2*mode.real;cc[:,1]=-2*mode[:,1].imag;cc[:,:,0]*=.5
    return t,cc,L

def fit(model,t,cc):
    tt=np.linspace(0,1,12*model.j+1);B=model.B(tt);Bd=model.B(tt,1)
    h=CubicSpline(t,cc,bc_type='natural');f=h(tt);df=h(tt,1)
    x=np.zeros(model.next);w=.026
    for c,k,A,p0,ids in model.rows:
        mat=np.vstack((B@A,w*Bd@A));y=np.r_[f[:,c,k]-B@p0,w*(df[:,c,k]-Bd@p0)]
        x[ids]=np.linalg.lstsq(mat,y,rcond=1e-11)[0]
    model.rhs[0]=(model.anchor@x)[0];model.reset_constraints()
    return x[model.kept]

def check(file,per,nu,pairs=False):
    raw=CurvedRaw(file);t=np.linspace(0,1,per*raw.j+1);u=np.arange(nu)*2*np.pi/nu
    fields=[raw.at(t,u,a,b).reshape(3,-1) for a,b in SLOTS];X,A,T,AA,AT,TT=fields
    nr=np.cross(T.T,A.T).T;area=np.linalg.norm(nr,axis=0);n=nr/area
    dot=lambda a,b:np.einsum('ij,ij->j',a,b)
    e,f,g=dot(A,A),dot(A,T),dot(T,T);l,m,nn=dot(n,AA),dot(n,AT),dot(n,TT)
    H=(l*g-2*m*f+nn*e)/(2*area**2);K=(l*nn-m*m)/area**2
    ep,fp,_,_=clock(A,T,AT,len(t),nu);spec=abs(ep)/2+np.hypot(ep/2,fp)
    Xp,np0,k=raw.endcap.polar(raw.p,np.linspace(0,raw.rho,11),u)
    P=np.column_stack((X,Xp.reshape(3,-1)));N=np.column_stack((n,np0.reshape(3,-1)))
    radius=np.linalg.norm(P,axis=0).max();cd=float(max((abs(H)+np.sqrt(np.maximum(0,H*H-K))).max(),abs(k).max()))
    # The exact non-polynomial cap is included at both poles by the two rigid reflections.
    rim_pos=raw.endcap.polar(raw.p,np.array([raw.rho]),u)[0][:,0]
    target=raw.endcap.jets([1.],u,raw.l)[:,:,0,:]
    flat=[np.stack((0*u+raw.p,-raw.rho*np.sin(u),raw.rho*np.cos(u))),
          np.stack((0*u,np.sin(u),-np.cos(u))),np.stack((0*u,-raw.rho*np.cos(u),-raw.rho*np.sin(u))),
          np.zeros((3,nu)),np.stack((0*u,np.cos(u),np.sin(u))),np.stack((0*u,raw.rho*np.sin(u),-raw.rho*np.cos(u)))]
    ja=[float(np.max(abs(raw.at(np.array([1.]),u,a,b)[:,0]/raw.l**a-flat[j]-target[j]))) for j,(a,b) in enumerate(SLOTS)]
    delta=float(np.sqrt(float(raw.witness2())));ans=dict(D_sample=2*radius,delta8=delta,delta8_over_Dsample=delta/(2*radius),
       arc_Gram=[float(abs(ep).max()),float(abs(fp).max()),0.0],arc_spectral=float(spec.max()),kappa_sample=cd,kappa_times_D=2*radius*cd,
       support_sample=float(dot(P,N).min()),min_area_shoulder=float(area.min()/raw.l),
       cap_2jet_errors=ja,rim_position_residual=float(np.max(abs(X[:,-nu:]-rim_pos))),cap_principal_bound=raw.endcap.c,cap_rim_x_spread=float(np.ptp(rim_pos[0])),true_flat_disk_radius=raw.endcap.eta,
       mirror_pair_radius=float(np.divide(abs(P),abs(N),out=np.full_like(P,np.inf),where=abs(N)>1e-9).min()))
    if pairs:
        flip=np.array([-1,1,1])[:,None];allp=np.column_stack((P,flip*P));src=np.flatnonzero((P[1]>=-1e-12)&(P[2]>=-1e-12));best=np.inf
        for left in range(0,len(src),24):
            ix=src[left:left+24];dx=allp[:,None,:]-P[:,ix,None]
            dd=np.einsum('cij,cij->ij',dx,dx);dn=2*abs(np.einsum('cij,ci->ij',dx,N[:,ix]))
            v=np.divide(dd,dn,out=np.full_like(dd,np.inf),where=(dd>1e-10)&(dn>1e-12));best=min(best,v.min())
        ans['two_point_radius_sample']=float(best)
    return ans

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='mode',required=True)
    a=sub.add_parser('fit');a.add_argument('trial',type=Path);a.add_argument('mesh',type=Path);a.add_argument('out')
    a.add_argument('--cut',type=float,default=.10);a.add_argument('--scale',type=float,default=.85);a.add_argument('--curvature',type=float,default=.58)
    a.add_argument('--eta-ratio',type=float,default=.20);a.add_argument('--ramp-ratio',type=float,default=.35);a.add_argument('--tstar',type=float,default=0.)
    b=sub.add_parser('solve');b.add_argument('source');b.add_argument('out');b.add_argument('--amp',type=float,required=True)
    b.add_argument('--steps',type=int,default=65);b.add_argument('--angle',type=float,default=np.pi/2)
    for pp in (a,b):
        pp.add_argument('--k',type=int,default=18);pp.add_argument('--j',type=int,default=24)
    v=sub.add_parser('audit');v.add_argument('file');v.add_argument('--per',type=int,default=7);v.add_argument('--nu',type=int,default=144);v.add_argument('--pairs',action='store_true')
    d=p.parse_args()
    if d.mode=='audit':print(json.dumps(check(d.file,d.per,d.nu,d.pairs)));return
    opts=dict(stream=True,peak=.012,arc=True,rel=True,exactk=True,cw=.7,rw=5.,kr=3.84,rb=1.28,gauge=.005,arc_fair=.12,mirror_ball=.255,ball_weight=8.,support=.254,support_weight=6.)
    if d.mode=='fit':
        if d.k>32:raise ValueError('the old cap previews have 64 material angles')
        rho=d.cut*d.scale;cap=Cap(rho,rho*d.eta_ratio,rho*d.ramp_ratio,d.curvature)
        t,v,L=weak_inputs(d.trial,d.mesh,d.cut,d.scale,cap)
        model=CurvedModel(d.k,d.j,L,d.tstar,np.pi/2,0.,4*d.k,3,opts,cap);z=fit(model,t,v);model.write(z,d.out)
    else:
        raw=CurvedRaw(d.source);model=CurvedModel(d.k,d.j,raw.l,float(raw.tw),d.angle,d.amp,4*d.k,3,opts,raw.endcap)
        # parent .initial reads the polynomial coefficients alone; the same fixed lifting is present on both spaces
        optimize(model,model.initial(raw),d.steps,d.out)
    print(json.dumps(check(d.out,7,max(128,8*d.k))))
if __name__=='__main__':main()
