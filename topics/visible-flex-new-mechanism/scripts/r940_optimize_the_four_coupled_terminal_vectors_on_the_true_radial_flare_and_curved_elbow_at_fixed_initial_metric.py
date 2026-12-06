"""Find a separating endpoint functional, preserving all four three-dimensional vectors."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
import closed
import inclined


def grids(n):
    return np.unique(np.r_[np.linspace(0.,1.,n+1),.024,.976])


class Test:
    def __init__(self,body,L,r,ht,n):
        self.body=body;self.L=L;self.r=r;self.ht=ht
        a=self.a=body.rad;self.mu=a/r;self.b=math.sqrt((1+self.mu**-2)/2)
        self.delta=math.sqrt(self.mu**2-1);self.flare=body.flare
        d=math.sqrt(body.r0**2-body.r1**2)
        self.e=math.sqrt(d*body.collar['q']*ht);self.ev=2*self.e/.1+.1/(2*r)
        if body.r0-body.r1<=.1:raise ValueError('short tail')
        br=grids(n);steps=[]
        for a0,b0 in zip(br[:-1],br[1:]):
            t=(a0+b0)/2;co,sn,rate=body.flare.at(t);Rf=body.cfg['flare'];term=Rf*body.flare.length
            p=body.r1-Rf*body.flare.curve(t)[0];h=term*(b0-a0)
            l=r*r*sn*co*rate/(term*p*p)
            w=math.sqrt(max(0.,1-(r*sn/p)**2))
            steps.append((True,h,l,w,0.))
        Rc=body.cfg['bend']
        for a0,b0 in zip(br[:-1],br[1:]):
            steps.append((False,L*(b0-a0),0.,self.delta,0.))
        for a0,b0 in zip(br[:-1],br[1:]):
            h=(b0-a0)*Rc*body.nose.length
            k=body.nose.at((a0+b0)/2)[2]/(Rc*body.nose.length)
            steps.append((False,h,k,self.delta,k*body.rad))
        sizes=[];ops=[];lim=[];cs=[];kernels=[]
        def matrix(fl,h,k):
            q=np.eye(4)
            if fl:
                v=k*h;q[0,0]=math.exp(v);q[3,0]=math.expm1(v)/k if k else h
            else:
                v=k*h*self.b;co=math.cos(v);sn=math.sin(v)
                q[0,0]=q[1,1]=co;q[0,1]=sn;q[1,0]=-sn
                q[3,0]=h*np.sinc(v/np.pi)
                q[3,1]=h*v/2*np.sinc(v/(2*np.pi))**2
            return q
        end=np.eye(4)
        for fl,h,k,w,j in reversed(steps):
            ops.append((end@matrix(fl,h/2,k)).T);sizes.append(h);lim.append(w)
            Z=np.zeros((4,4))
            if fl:
                c=1/r;Z[0,1]=Z[1,2]=math.sqrt(2)*self.b/r
            else:
                c=(1+j)/(self.a*self.mu)
                Z[0,3]=j;Z[0,1]=-2*self.b/self.a;Z[1,1]=j*self.b/(2*self.a)
                Z[2,2]=2*self.b/self.a;Z[3,2]=-j*self.b/(2*self.a)
                Z/=math.sqrt(2)
            kernels.append(Z);cs.append(c);end=end@matrix(fl,h,k)
        self.mid=np.asarray(ops);self.ds=np.asarray(sizes);self.limit=np.asarray(lim);self.coeff=np.asarray(cs)
        self.Z=np.asarray(kernels)@self.mid;self.initial=end
        self.old=np.zeros((4,3));self.old[1,0]=self.old[2,1]=self.b
        self.centercost=np.array([self.ev,self.b*math.sqrt(2)*self.e/body.r1,self.e])

    def objective(self,w):
        w=w.reshape(4,3);a=self.mid[:,0,:]@w;q=self.Z@w
        A=np.linalg.norm(a,axis=-1);Q=np.linalg.norm(q,axis=(-1,-2));P=self.coeff*A
        opt=np.minimum(self.limit,Q/(2*np.maximum(P,1e-200)))
        y=self.limit**2-opt**2
        val=np.sum(self.ds*(P*y+Q*opt))
        gv=self.mid[:,0,:].T@((self.ds*self.coeff*y/np.maximum(A,1e-150))[:,None]*a)
        gz=np.einsum('nki,nkj,n->ij',self.Z,q,self.ds*opt/np.maximum(Q,1e-150))
        ini=self.initial.T@w;vi=np.array([np.linalg.norm(ini[0]),np.linalg.norm(ini[1:3]),np.linalg.norm(ini[3])])
        vv=self.centercost/np.maximum(vi,1e-150)
        g0=ini*np.array([vv[0],vv[1],vv[1],vv[2]])[:,None]
        return val+self.centercost@vi,(gv+gz+self.initial@g0).ravel()

    def endpoint(self,target):
        d,psi,ph,L1=target
        turn=self.body.nose if abs(d)<1e-15 else closed.Turn(0.,np.pi/2+d)
        co,sn,_=turn.at(1.);aa,bb=turn.curve(1.)
        T=np.array([sn,0.,co]);N=np.array([co,0.,-sn]);E=np.array([0.,1.,0.])
        Rc=self.body.cfg['bend'];P=np.cos(ph)*N+np.sin(ph)*E;Q=np.cos(ph)*E-np.sin(ph)*N
        C=np.array([Rc*bb,0.,self.body.zv+L1+Rc*aa])
        return inclined.spin(np.vstack([T,self.b*P,self.b*Q,C]),psi)

    def select(self,target):
        D=(self.endpoint(target)-self.initial@self.old).ravel()
        w=D/(D@D)
        def equality(x):return x@D-1
        ans=minimize(self.objective,w,method='SLSQP',jac=True,constraints=[dict(type='eq',fun=equality,jac=lambda x:D)],
                     options=dict(ftol=5e-12,maxiter=260))
        w=ans.x.reshape(4,3)
        # Rounded coefficients define the final independent outward test.
        w=np.rint(1e7*w)/1e7
        return w,float(D@w.ravel()),float(self.objective(w)[0]),bool(ans.success)


def run(cfg,prior,out):
    out.mkdir(exist_ok=True,parents=True)
    proof=json.loads(next(prior.rglob('directed.json')).read_text())[0]
    body=inclined.Sphere(dict(cfg['shape'],initial_angles=[np.pi/2],terminal_angles=[np.pi/2]),inclined.collar())
    obj=Test(body,cfg['L'],cfg['r'],proof['tail_height'][1],cfg['cells'])
    rows=[]
    for i,t in enumerate(cfg['targets']):
        w,l,u,ok=obj.select(t)
        row=dict(index=i,target=t,w=w.tolist(),point_support=l,budget=u,gap=l-u,success=ok)
        rows.append(row)
        print('TWELVE_REAL_BOUNDARY_COMPONENTS',json.dumps(row),flush=True)
    (out/'terminal-tests.json').write_text(json.dumps(rows,indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
