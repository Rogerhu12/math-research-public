"""Propagate the two Codazzi variables and the actual position from the visible R395 equator."""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

spec=importlib.util.spec_from_file_location("equator_rhs",Path(__file__).with_name("3f95_short_waist_equator_space_curve_flow.py"))
equator=importlib.util.module_from_spec(spec)
spec.loader.exec_module(equator)
F=equator.F


class Cauchy:
    def __init__(self, body, count, degree):
        self.count=count
        self.k=np.fft.fftfreq(count)*count
        self.mask=np.abs(self.k)<=degree
        self.flow=equator.Flow(body,count,degree)
        self.u=2*np.pi*np.arange(count)/count
        x,v,u,_,_,c=[z[0] for z in body.six(5,[1.],self.u,mark=False)]
        _,_,f,_,_=self.flow.metric(1.)
        e1=np.zeros_like(x)
        e1[:,2]=1
        e2=u/f
        n=np.cross(e1,e2)
        normal=np.sum(c*n, axis=1)
        self.initial=self.pack(normal,np.zeros(count),x,e1,e2,n)
        self.field=F.R.sha(body.coeff)

    @staticmethod
    def pack(n,m,x,e1,e2,normal):
        return np.column_stack((n,m,x,e1,e2,normal)).ravel()

    def project(self, x, order=0):
        z = np.fft.fft(x,axis=0)
        factor=((1j*self.k)**order*self.mask).reshape((-1,)+(1,)*(x.ndim-1))
        return np.fft.ifft(z*factor,axis=0).real

    def parts(self, v, state):
        N,M,X,e1,e2,n=np.split(state.reshape(self.count,14),[1,2,5,8,11],axis=1)
        e,ev,f,fv,fvv=self.flow.metric(v)
        alpha=np.sqrt(e)
        fs=fv/alpha
        kg=-(fvv-fv*ev/(2*e))/(f*e)
        if np.min(N)<=.015:
            raise ArithmeticError(("lost noncharacteristic margin",v,float(N.min())))
        L=(kg*f*f+M**2)/N
        return N,M,X,e1,e2,n,e,ev,f,alpha,fs,kg,L

    def rhs(self,v,state):
        N,M,_,e1,e2,n,_,_,f,alpha,fs,kg,L=self.parts(v,state)
        dN=alpha*(self.project(M,1)+fs/f*N+f*fs*L)
        dM=alpha*(self.project(L,1)-fs/f*M)
        dx=alpha*e1
        de1=alpha*L*n
        de2=alpha*M/f*n
        dn=-alpha*(L*e1+M/f*e2)
        return self.project(self.pack(dN,dM,dx,de1,de2,dn).reshape(self.count,14)).ravel()

    def observe(self,v,state):
        N,M,x,e1,e2,n,e,ev,f,alpha,fs,kg,L=self.parts(v,state)
        # All reported tensors use actual Fourier positions, not the Gauss constraint.
        x=self.project(x)
        V=self.project(alpha*e1);U=self.project(x,1)
        A=ev/(2*alpha)*self.project(e1)+e*self.project(L*n)
        B=self.project(V,1);C=self.project(x,2)
        normal=np.cross(V,U);normal/=np.linalg.norm(normal,axis=1)[:,None]
        dot=lambda a,b: np.sum(a*b,axis=-1)
        E,H,G=dot(V,V),dot(V,U),dot(U,U)
        l,m,k=dot(A,normal),dot(B,normal),dot(C,normal)
        det=E*G-H**2;tr=(G*l-2*H*m+E*k)/det
        kmax=.5*(abs(tr)+np.sqrt(np.maximum(0.,tr**2-4*(l*k-m*m)/det)))
        ee=E/e-1;ff=H/(alpha*f);gg=G/f**2-1
        wall=.5*(abs(ee+gg)+np.hypot(ee-gg,2*ff))
        return np.stack((x,V,A)),dict(v=float(v),gram=float(wall.max()),k=float(kmax.max()),
            Kg=float(kg),Nmin=float(np.min(N)),frame=float(np.linalg.norm(U-f*e2,axis=1).max()),
            angle=float(self.u[np.argmax(wall)]))

    def run(self,o):
        coords=[]; record=[]
        y=self.initial.copy();v=1.
        for target in np.linspace(1.,o.end,o.stations):
            if target<v:
                try:
                    sol=solve_ivp(self.rhs,(v,target),y,method="DOP853",rtol=8e-11,atol=2e-12,max_step=o.step)
                except ArithmeticError as err:
                    print("stopped",err,flush=True);break
                if not sol.success:
                    print("stopped",sol.message,flush=True);break
                y=sol.y[:,-1];v=float(target)
            g,row=self.observe(v,y)
            print("station",json.dumps(row),flush=True)
            if row["k"]>o.limit or row["gram"]>.03:
                break
            coords.append(v)
            record.append(np.fft.rfft(g,axis=1)[:,:o.degree+1]/self.count)
        if len(coords)>=2 and o.out:
            np.savez(o.out,v=np.array(coords[::-1]),coef=np.array(record[::-1]),parent=self.field,
                samples=self.count,degree=o.degree,target='R395-original-angular-mean-and-original-inner-marks',
                angular_registration='constant speed material u')
        print("last retained",coords[-1] if coords else None,flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("parent",type=Path);p.add_argument("--expected",required=True)
    p.add_argument("--samples",type=int,default=240);p.add_argument("--degree",type=int,default=48)
    p.add_argument("--end",type=float,default=.72);p.add_argument("--stations",type=int,default=57)
    p.add_argument("--step",type=float,default=.002);p.add_argument("--limit",type=float,default=2.695)
    p.add_argument("--out",type=Path)
    o=p.parse_args()
    if o.samples<=3*o.degree+2: raise ValueError("angular sampling")
    with np.load(o.parent,allow_pickle=False) as d:
        if str(d['basis'])!=F.LAYOUT or str(d['target'])!='R395-original-angular-mean-and-original-inner-marks' or F.R.sha(d['c'])!=o.expected:
            raise ValueError("parent identity")
        model=F.Outer(int(d['spans']),d['c'].copy())
    Cauchy(model,o.samples,o.degree).run(o)
