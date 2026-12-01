"""Develop a fitted Codazzi strip into a single actual periodic position and measure its induced metric."""
import argparse
import importlib.util
import json
from pathlib import Path
import hashlib
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline

s=importlib.util.spec_from_file_location("boundary",Path(__file__).with_name("3f95_short_waist_equator_codazzi_boundary.py"))
B=importlib.util.module_from_spec(s);s.loader.exec_module(B)
C=B.C


class Position:
    def __init__(self,body,bvp,count,degree):
        with np.load(bvp,allow_pickle=False) as a:
            self.grid=a['v'].copy()
            x=a['shape'].copy()
            self.source=str(a['field'])
            if self.source!=C.F.R.sha(body.coeff):raise ValueError('target source identity')
            orders=a['order'].copy()
        scheme=B.Boundary(body,self.grid[-1],len(self.grid)-1,len(orders))
        if not np.array_equal(scheme.grid,self.grid) or not np.array_equal(scheme.order,orders):
            raise ValueError('radial or angular source mismatch')
        deriv=np.stack([scheme.dynamics(X,q)[0] for X,q in zip(x,scheme.coeff)])
        self.poly=CubicHermiteSpline(self.grid[::-1],x[::-1],deriv[::-1])
        self.flow=C.equator.Flow(body,count,degree)
        self.count=count
        self.k=np.fft.fftfreq(count)*count
        self.keep=(abs(self.k)<=degree)[:,None]
        self.u=np.arange(count)*2*np.pi/count
        self.cos=np.column_stack((np.ones(count),np.cos(np.outer(self.u,orders))))
        self.sin=np.sin(np.outer(self.u,orders))
        self.d=len(orders)
        f=scheme.coeff[0][3]
        theta=self.u+self.sin@(x[0,1:self.d+1]*f/orders)
        t=np.stack((-np.sin(theta),np.cos(theta),np.zeros(count)),axis=1)
        self.lost_mean=float(abs(t.mean(axis=0)).max())
        if self.lost_mean>1e-12:raise ArithmeticError('threefold closure')
        factors=np.zeros(count,complex)
        active=(self.k!=0)&self.keep[:,0];factors[active]=1/(1j*self.k[active])
        position=np.fft.ifft(np.fft.fft(f*t,axis=0)*factors[:,None],axis=0).real
        e1=np.zeros_like(t);e1[:,2]=1
        normal=np.cross(e1,t)
        self.initial=np.stack((position,e1,t,normal),axis=1).ravel()
        self.beta=x[0,1:self.d+1]*f/orders
        self.sha=hashlib.sha256(bvp.read_bytes()).hexdigest()

    def diff(self,z,p):
        return np.fft.ifft(np.fft.fft(z,axis=0)*self.keep*((1j*self.k)**p)[:,None],axis=0).real

    def form(self,v):
        x=self.poly(v)
        n=self.cos@x[:self.d+1];m=self.sin@x[self.d+1:]
        e,ev,f,fv,fvv=self.flow.metric(v)
        kg=-(fvv-fv*ev/(2*e))/(f*e)
        l=(kg+m*m)/n
        return e,ev,l,m,n,f

    def rhs(self,v,y):
        x,t,u,N=np.moveaxis(y.reshape(self.count,4,3),1,0)
        e,_,l,m,_,_=self.form(v)
        return (np.sqrt(e)*np.stack((t,l[:,None]*N,m[:,None]*N,-l[:,None]*t-m[:,None]*u),axis=1)).ravel()

    def measure(self,v,y):
        p,t,q,N=np.moveaxis(y.reshape(self.count,4,3),1,0)
        e,ev,l,m,n,f=self.form(v);alpha=np.sqrt(e)
        p=self.diff(p,0)
        V=self.diff(alpha*t,0);U=self.diff(p,1)
        A=self.diff(ev/(2*alpha)*t+e*l[:,None]*N,0)
        B=self.diff(V,1);D=self.diff(U,1)
        normal=np.cross(V,U)
        normal/=np.linalg.norm(normal,axis=1,keepdims=True)
        dot=lambda x,y:np.sum(x*y,axis=-1)
        E,H,G=dot(V,V),dot(V,U),dot(U,U)
        det=E*G-H*H;L,M,K=dot(A,normal),dot(B,normal),dot(D,normal)
        tr=(L*G+K*E-2*M*H)/det
        cur=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*(L*K-M*M)/det)))/2
        a,b,c=E/e-1,H/(f*alpha),G/f**2-1
        wall=(np.abs(a+c)+np.hypot(a-c,2*b))/2
        return np.stack((p,V,A)),dict(v=v,gram=float(wall.max()),E=float(abs(a).max()),
            F=float(abs(b).max()),G=float(abs(c).max()),K=float(cur.max()),compat=float(np.linalg.norm(U-f*q,axis=1).max()))

    def run(self,o):
        v=np.linspace(1,self.grid[-1],o.stations)
        sol=solve_ivp(self.rhs,(1.,self.grid[-1]),self.initial,method='DOP853',t_eval=v,rtol=1e-11,atol=1e-12,max_step=.002)
        if not sol.success:raise ArithmeticError(sol.message)
        jets=[];scores=[]
        for q,state in zip(v,sol.y.T):
            data,row=self.measure(q,state);scores.append(row)
            print('station',json.dumps(row),flush=True)
            jets.append(np.fft.rfft(data,axis=1)[:,:o.degree+1]/self.count)
        np.savez(o.out,v=v[::-1],coef=np.array(jets[::-1]),parent=self.source,boundary_archive=self.sha,
                 samples=self.count,degree=o.degree,equator_model='material tangent angle Fourier',
                 angle_coeff=self.beta,angular_registration='constant speed material u',
                 target='R395-original-angular-mean-and-original-inner-marks')
        print('full position',json.dumps(dict(whole_sample=max(r['gram'] for r in scores),
            curv=max(r['K'] for r in scores),last=scores[-1],boundary=self.sha,closure=self.lost_mean)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('parent','boundary','out'):p.add_argument(name,type=Path)
    p.add_argument('--expected',required=True);p.add_argument('--samples',type=int,default=384)
    p.add_argument('--degree',type=int,default=108);p.add_argument('--stations',type=int,default=97)
    o=p.parse_args()
    with np.load(o.parent,allow_pickle=False) as f:
        c=f['c'].copy()
        if C.F.R.sha(c)!=o.expected or str(f['basis'])!=C.F.LAYOUT:raise ValueError('parent identity')
        body=C.F.Outer(int(f['spans']),c)
    if o.samples<3*o.degree:raise ValueError('position sampling')
    Position(body,o.boundary,o.samples,o.degree).run(o)
