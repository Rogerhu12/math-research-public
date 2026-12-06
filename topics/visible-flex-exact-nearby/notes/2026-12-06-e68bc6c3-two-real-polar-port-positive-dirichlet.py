"""Nonlinear positive Codazzi boundary calculation between independently chosen polar ports.
Computes the two unknown P traces and upper mean Q from both Dirichlet Q profiles.
Reflection axes are aligned or interchanged. This finite difference calculation is floating.
"""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve

helper_path=Path(__file__).with_name(Path(__file__).name.replace("positive-dirichlet","positive-transfer"))
spec=importlib.util.spec_from_file_location("two_polar_transfer",helper_path)
helper=importlib.util.module_from_spec(spec)
spec.loader.exec_module(helper)


def periodic(data,t):
    n=len(data)
    s=np.mod(t,2*np.pi)*n/(2*np.pi)
    j=np.floor(s).astype(int)
    d=s-j
    a,b,c,e=(data[(j+k)%n] for k in [-1,0,1,2])
    return b+d*(c-a+d*(2*a-5*b+4*c-e+d*(3*b-3*c+e-a)))/2


class Band:
    def __init__(self,lower,upper,peak,power,kl,kr,n,m,swap=False,skew=0,phase=None):
        self.n,self.m=n,m
        self.full=phase is not None
        npcol=n if self.full else n-1
        self.width=n+npcol
        self.lower,self.upper=lower,upper
        self.rad=helper.radial(lower,upper,kl,kr,peak,power,m,skew)
        self.dt=self.rad['dt']
        phi=(np.arange(n)+.5)*np.pi/n
        ps=np.arange(1,n)*np.pi/n
        shift=np.pi if swap else 0
        if self.full:
            phi=2*phi
            ps=np.arange(n)*2*np.pi/n
            shift=4*phase
        self.ptheta=ps
        self.ql=periodic(lower['q'],phi)
        self.qr=periodic(upper['q'],phi+shift)
        self.pl=periodic(lower['p'],ps)
        self.pr=-periodic(upper['p'],ps+shift)
        self.qrot=np.sqrt(1-self.rad['uNodes']**2)
        self.iq=sparse.eye(n,format='csr')
        self.ip=sparse.eye(npcol,format='csr')
        self.zero=sparse.csr_matrix((n,npcol))
        self.select=sparse.hstack([self.iq,self.zero],format='csr')
        self.center=sparse.diags([.5*np.ones(n-1),.5*np.ones(n-1)],[-1,0],shape=(n,n-1),format='csr')
        self.D=sparse.diags([-np.ones(n-1),np.ones(n-1)],[-1,0],shape=(n,n-1),format='csr')*(4*n/np.pi)
        if self.full:
            grid=np.arange(n)
            forward=sparse.coo_matrix((np.ones(n),(grid,(grid+1)%n)),shape=(n,n)).tocsr()
            self.center=(self.iq+forward)/2
            self.D=(forward-self.iq)*(2*n/np.pi)
        self.G=-self.D.T
        self.identity=sparse.eye(self.width,format='csr')
        self.mask=np.zeros((m+1,self.width),bool)
        self.mask[:,:n]=True

    def initial(self):
        x=np.zeros((self.m+1,self.width))
        x[:,:self.n]=self.qrot[:,None]
        return np.r_[x.ravel(),0.]

    def residual(self,x,lam,jac=False):
        n,m,e=self.n,self.m,self.width
        row=x[:-1].reshape(m+1,e)
        mid=(row[1:]+row[:-1])/2
        q,p=mid[:,:n],mid[:,n:]
        if np.min(q)<=0: raise ValueError("negative angular shape in an open cell")
        pc=(self.center@p.T).T
        S=(pc*pc+self.rad['k'][:,None])/q
        U=self.rad['u'][:,None]
        vel=np.column_stack(((self.D@p.T).T+U*S,(self.G@S.T).T-U*p))
        R=(row[1:]-row[:-1]-self.dt*vel).ravel()
        bc0=row[0,:n]-(1-lam)*self.qrot[0]-lam*self.ql
        bc1=row[-1,:n]-(1-lam)*self.qrot[-1]-lam*self.qr-x[-1]
        res=np.r_[R,bc0,bc1]
        if self.full:res=np.r_[res,np.mean(row[0,n:])]
        if not jac:return res
        jj=[];ii=[];data=[]
        def add(B,i,j):
            b=B.tocoo();ii.extend(i+b.row);jj.extend(j+b.col);data.extend(b.data)
        for i in range(m):
            cq=sparse.diags(-S[i]/q[i])
            cp=sparse.diags(2*pc[i]/q[i])@self.center
            u=self.rad['u'][i]
            j=sparse.bmat([[u*cq,self.D+u*cp],[self.G@cq,self.G@cp-u*self.ip]],format='csr')*(-self.dt/2)
            add(j-self.identity,i*e,i*e)
            add(j+self.identity,i*e,(i+1)*e)
        add(self.select,m*e,0)
        add(self.select,m*e+n,m*e)
        ii.extend(range(m*e+n,m*e+2*n));jj.extend([len(x)-1]*n);data.extend([-1.]*n)
        if self.full:
            ii.extend([m*e+2*n]*n);jj.extend(range(n,n+n));data.extend([1./n]*n)
        J=sparse.coo_matrix((data,(ii,jj)),shape=(len(x),len(x))).tocsc()
        return res,J

    def newton(self,x,a):
        for i in range(13):
            r,J=self.residual(x,a,True)
            eta=np.linalg.norm(r,np.inf)
            if eta<2e-10:return x,i,eta
            d=spsolve(J,-r)
            nd=d[:-1].reshape(self.m+1,self.width)[:,:self.n]
            nq=x[:-1].reshape(self.m+1,self.width)[:,:self.n]
            neg=nd<0
            dl=min(1.,.8*np.min(-nq[neg]/nd[neg])) if np.any(neg) else 1.
            while dl>1e-6:
                trial=x+dl*d
                if np.linalg.norm(self.residual(trial,a),np.inf)<eta*(1-1e-5*dl):
                    x=trial
                    break
                dl/=2
            else:return None,i,eta
        return None,i,eta

    def solve(self):
        x=self.initial()
        res=self.newton(x,0.)
        if res[0] is None: raise ValueError("lost the radial branch")
        x=res[0];lam=0.;step=.25
        history=[]
        while lam<1. and step>5e-4:
            a=min(1.,lam+step)
            y,n,eta=self.newton(x,a)
            history.append((a,n,eta,y is not None))
            if y is None:
                step/=2
            else:
                x=y;lam=a;step=min(.35,step*1.4)
        self.x=x
        n=self.n
        v=x[:-1].reshape(self.m+1,self.width)
        q,p=v[:,:n],v[:,n:]
        e0=p[0]-lam*self.pl;e1=p[-1]-lam*self.pr
        phi=self.ptheta
        ev=[]
        for e in [e0,e1]:
            ev.append([float(np.sum(e*np.sin(j*phi))*2/n) for j in range(1,9)])
        qm=(q[:-1]+q[1:])/2
        pm=(self.center@((p[:-1]+p[1:])/2).T).T
        sm=(pm*pm+self.rad['k'][:,None])/qm
        shape=(abs(qm+sm)/2+np.hypot((qm-sm)/2,pm))/self.rad['w'][:,None]
        return dict(achieved=lam,n=n,m=self.m,codazziDiscreteResidual=float(np.linalg.norm(self.residual(x,lam),np.inf)),
                    meanQError=x[-1],minQ=float(np.min(q)),maxQ=float(np.max(q)),peakOnRadialCells=float(np.max(shape)),
                    rmsP=[float(np.sqrt(np.dot(z,z)/n)) for z in (e0,e1)],first8SineErrors=ev,
                    wEnd=self.rad['wEnd'],wMax=self.rad['wMax'],scaleUpper=self.rad['wEnd']/self.upper['w'],
                    time=self.rad['T'],phaseBudget=-self.lower['w']*self.lower['J']-self.rad['wEnd']*self.upper['J'],
                    first8CosineErrors=([[float(np.sum(vv*np.cos(j*phi))*2/n) for j in range(1,9)] for vv in [e0,e1]] if self.full else None),
                    lastHomotopy=history[-5:])


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("lower");ap.add_argument("upper")
    for key,val in (("peak",8.),("power",1.),("left",.05),("right",.05),("skew",0.)):
        ap.add_argument("--"+key,type=float,default=val)
    ap.add_argument("--n",type=int,default=40);ap.add_argument("--m",type=int,default=32)
    ap.add_argument("--swap",action="store_true")
    ap.add_argument("--phase",type=float,default=None,help="Relative material phase in radians; use the entire quarter-period without reflection")
    a=ap.parse_args()
    obj=Band(helper.read_port(a.lower),helper.read_port(a.upper),a.peak,a.power,a.left,a.right,a.n,a.m,a.swap,a.skew,a.phase)
    print(json.dumps(obj.solve(),indent=2))

