"""Physically translate each latitude of the reflected Cauchy return, with free end heights."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solve

def load(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    return m

A=load('3f95_strong_waist_safeguarded_inner_return')
D,Q,R,C,S,W=A.D,A.Q,A.R,A.C,A.S,A.W

def bases(length,n):
    # A cubic velocity has both traces zero at either cut.  Its primitive is a
    # translation of the entire latitude, constant on the attached Cauchy wings.
    k=np.r_[np.zeros(3),np.linspace(0,length,n+1),np.repeat(length,3)]
    b=BSpline(k,np.eye(n+3)[:,2:-2],3)
    return b,b.antiderivative()

def model_data(fam,s,u,h,cmp):
    cut=fam.cut;lo=A.arclength(cut)-A.arclength(1.)
    xg=np.linspace(cut,1,6001)
    from scipy.interpolate import PchipInterpolator
    inv=PchipInterpolator([A.arclength(float(x)) for x in xg],xg)
    result=np.empty((6,len(s),len(u),3));f=np.empty(len(s))
    for j,mask in ((2,s<=-lo),(3,s>-lo)):
        if not mask.any():continue
        vv=inv(np.clip(A.arclength(1.)-abs(s[mask]+lo),A.arclength(cut),A.arclength(1.)))
        x=vv if j==2 else 1-vv
        z=fam.six(j,x,u,h);g,ga,_=fam.original.geometry(j,x,np.array([.14]))
        rate=np.sqrt(g[:,0,0,0]);gp=ga[:,0,0,0]
        result[:,mask]=S.apply_radial(z,1/rate,-gp/rate**2)
        f[mask]=np.sqrt(g[:,0,1,1])
    return result,f

def metrics(z,f):
    p,v,u,a,b,d=z
    X=np.stack((v,u),axis=-2);I=X@X.swapaxes(-1,-2)
    e=I[...,0,0]-1;cross=I[...,0,1]/f[:,None];g=I[...,1,1]/f[:,None]**2-1
    error=(abs(e+g)+np.hypot(e-g,2*cross))/2
    n=np.cross(v,u);n/=np.linalg.norm(n,axis=-1)[...,None]
    II=np.stack([np.sum(n*q,axis=-1) for q in (a,b,b,d)],axis=-1).reshape(I.shape)
    iv=np.linalg.inv(np.linalg.cholesky(I))
    cur=np.max(abs(np.linalg.eigvalsh(iv@II@iv.swapaxes(-1,-2))),axis=-1)
    return error,cur,e,cross,g

def trial(z,co,bs,p,s):
    q=z.copy()
    for vi,mat in ((0,p(s)-p(0.)),(1,bs(s)),(3,bs(s,1))):
        q[vi]+=(mat@co)[:,None,:]
    return q

def solve_phase(fam,h,ns,length,steps):
    bs,p=bases(length,ns)
    def grid(n,m,dr,du):
        s=np.unique(np.r_[0.,length/2,length,length*(np.arange(n)+dr)/n])
        u=2*np.pi*(np.arange(m)+du)/m
        z,f=model_data(fam,s,u,h,None)
        return s,z,f
    grids=[grid(*args) for args in ((81,115,.37,.65),(96,139,.73,.29),(118,167,.28,.83))]
    extra=grid(137,197,.51,.47)
    def flags(c,rows):
        values=[]
        for s,z,f in rows:
            e,k,*_=metrics(trial(z,c,bs,p,s),f);values.append([e.max(),k.max()])
        return np.max(values,axis=0)
    nc=bs.c.shape[1];co=np.zeros((nc,3));acc=0
    begin=current=flags(co,grids);cap=max(2.635,begin[1]+.0001)
    for it in range(steps):
        hess=np.zeros((3*nc,3*nc));rhs=np.zeros(3*nc)
        for s,z,f in grids:
            q=trial(z,co,bs,p,s);v,u=q[1:3];e,k,ee,ff,gg=metrics(q,f)
            weight=.015+(e/(current[0]+1e-15))**(4+2*(it%3))
            for vec,res in ((2*v,ee),(np.sqrt(2)*u/f[:,None,None],np.sqrt(2)*ff)):
                bmat=bs(s)
                gram=np.einsum('ru,rui,ruj->rij',weight,vec,vec)
                hess+=np.einsum('ra,rib,rc->aicb',bmat,gram,bmat).reshape(3*nc,3*nc)
                rhs-=np.einsum('ra,ru,rui,ru->ai',bmat,weight,vec,res).ravel()
        best=None
        for reg in (.00003,.003,.3):
            ep=reg*np.trace(hess)/(3*nc)
            ray=solve(hess+ep*np.eye(3*nc),rhs,assume_a='pos').reshape(co.shape)
            for alpha in (1.,.55,.25,.08,.025):
                c=co+alpha*ray;s=flags(c,grids)
                if s[0]>=current[0]*(1-1e-7) or s[1]>cap:continue
                if best is None or s[0]<best[0][0]:best=s,c,alpha,reg
        if best is None:break
        current,co,alpha,reg=best;acc+=1
        print(json.dumps(dict(stage='true-ring-translation-step',h=h,step=acc,alpha=alpha,reg=reg,
                              gram_K=current.tolist(),relative_xyz=((p(length)-p(0.))@co).tolist())),flush=True)
    print(json.dumps(dict(stage='true-ring-translation-independent',h=h,start=begin.tolist(),
                          end=flags(co,[extra]).tolist(),accepted=acc)),flush=True)
    return co

class Family:
    def __init__(self,parent,path):
        self.base=parent;self.original=parent.original;self.m=parent.m;self.rb=parent.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        with np.load(path,allow_pickle=False) as z:
            if str(z['parent'])!=parent.physical or str(z['source'])!=C.sha(__file__) or str(z['g'])!=self.original.metric_id:
                raise ValueError('different whole parent or target')
            self.co=z['c'];self.ns=int(z['spans'])
        self.length=2*(A.arclength(1.)-A.arclength(parent.cut))
        self.spl,self.prim=bases(self.length,self.ns)
        self.arc=W.Through(parent,0)
        self.body=np.stack([c@R.rotation(h) for c,h in zip(self.co,np.linspace(0,np.pi/3,len(self.co)))])
        self.identity=dict(parent=parent.identity,archive=C.sha(path),source=C.sha(__file__),g=self.original.metric_id)
        self.physical=S.identity(self.identity)
    def six(self,j,x,u,h=0.):
        x=np.asarray(x);u=np.asarray(u);z=self.base.six(j,x,u,h).copy()
        t=np.clip(h/(np.pi/3),0,1)*(len(self.co)-1);i=min(int(t),len(self.co)-2);a=t-i
        a=a**3*(10-15*a+6*a*a);co=((1-a)*self.body[i]+a*self.body[i+1])@R.rotation(h).T
        full=(self.prim(self.length)-self.prim(0.))@co
        if j in (2,3):
            s,ds,dss=self.base.coord(j,x);s+=self.length/2
            sel=(s>=0.)&(s<=self.length);v=np.clip(s,0,self.length)
            z[0]+=((self.prim(v)-self.prim(0.))@co-.5*full)[:,None,:]
            z[1,sel]+=(ds[sel,None]*(self.spl(v[sel])@co))[:,None,:]
            z[3,sel]+=(ds[sel,None]**2*(self.spl(v[sel],1)@co)+dss[sel,None]*(self.spl(v[sel])@co))[:,None,:]
        else:
            p=R.opening_jet(self.base.base.base,self.arc,j,x)
            for k,o in ((0,0),(1,1),(3,2)):z[k]+=-.5*p[o,:,None,None]*full
        return z

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for s in ('exterior','opening','donor','out'):p.add_argument(s,type=Path)
    p.add_argument('--cut',type=float,default=.82)
    a=p.parse_args()
    par=A.load_family(a.exterior,a.opening,a.donor,a.cut,True);ns=18
    length=2*(A.arclength(1.)-A.arclength(a.cut))
    c=[solve_phase(par,h,ns,length,10) for h in np.linspace(0,np.pi/3,7)]
    np.savez_compressed(a.out,c=c,parent=par.physical,g=par.original.metric_id,source=C.sha(__file__),spans=ns)
    f=Family(par,a.out)
    print(json.dumps(dict(stage='new-rings-seams',physical=f.physical,seams=C.H.H.checks(f))),flush=True)
    C.complete(f,73,151,17)
    print(json.dumps(dict(stage='new-physical-ring-return',physical=f.physical,identity=f.identity,
                          material=W.material(*W.witnesses(f)))),flush=True)
