"""Continue the two-ended Cartesian field through the outer material shoulder."""
import argparse
from pathlib import Path
import importlib
import json

import numpy as np
from scipy.integrate import solve_bvp, solve_ivp
from scipy.interpolate import CubicSpline

import bvp
import march


class Rim(bvp.Problem):
    def __init__(self,family,a):
        super().__init__(family,a)
        self.rim=[]
        self.rim_data=[]
        for side in (0,1):
            f,fs,K,sp,h0=self.values(side,0.)
            init=[3.,-9*f*fs/np.sqrt(1-fs*fs)]
            def jacobi(p,z):
                f,fs,K,sp,_=self.values(side,p)
                h=np.sqrt(1-fs**2)/f
                return 3*sp/f*np.array([h*z[1],K*z[0]/h**3])
            end=solve_ivp(jacobi,[0,min(a.extent,.9)],init,method="DOP853",rtol=2e-10,atol=2e-12).y[:,-1]
            self.trace[side].fill(0.)
            self.trace[side][0]=(2*side-1)*a.eta*end[0]
            self.trace[side][a.modes]=end[1]
            f,fs,K,_,_=self.values(side,a.extent)
            phase=.19*(1-side)
            def shape(u):
                q=u+phase
                t=a.tilt*np.sin(3*q)+a.ninth*np.cos(9*q)
                dt=3*a.tilt*np.cos(3*q)-9*a.ninth*np.sin(9*q)
                ddt=-9*a.tilt*np.sin(3*q)-81*a.ninth*np.cos(9*q)
                speed=np.hypot(np.cos(t),dt)
                det=np.sin(t)*(np.cos(t)**2+2*dt**2)+np.cos(t)*ddt
                return speed,det
            u=np.linspace(0,2*np.pi,4097)
            q=shape(u)[0];q[-1]=q[0]
            arc=CubicSpline(u,q,bc_type="periodic").antiderivative()
            mean=float(arc(2*np.pi)/(2*np.pi))
            if mean<=abs(fs):raise ValueError(("noncharacteristic shoulder fails",side,a.extent,mean,fs))
            m=len(self.four.S)
            label=2*np.pi*np.arange(m)/m
            pre=np.interp(label,arc(u)/mean,u)
            for _ in range(3):
                pre-=(arc(pre)/mean-label)*mean/shape(pre)[0]
            speed,det=shape(pre)
            torsion=mean*det/(f*speed**3)
            self.rim.append(-f*f*(self.four.P@torsion)[1:])
            self.rim_data.append(dict(side=side,W=float(1-fs**2),K=float(K),f=float(f),
                                      constant_spatial_curvature=mean/f,
                                      normal_h=float(np.sqrt(mean**2-fs**2)/f),
                                      torsion_max=float(np.max(abs(torsion)))))
        print(json.dumps(dict(width=a.extent,actual_end_data=self.rim_data)),flush=True)

    def values(self,side,p):
        f,sp,fs,K,_=self.metric[side](p).T
        W=1-fs**2
        delta=np.hypot(W,self.a.regularize)
        h=np.sqrt((W+delta)/2)/f
        return f,(2*side-1)*fs,K,(2*side-1)*sp,h

    def rhs(self,p,state):
        out=super().rhs(p,state)
        for side in (0,1):
            f,fs,K,sp,h=self.values(side,p)
            delta=np.hypot(1-fs**2,self.a.regularize)
            # Exact scalar baseline differentiation, including W<0.
            out[(2*side+1)*self.n]+=sp/f*fs*K*(1/h**2-f**2/delta)
        return out

    def bc(self,a,b,load=None):
        res=super().bc(a,b,load)
        res[-2*(self.n-1):]-=np.concatenate(self.rim)
        return res


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("reference",type=Path);p.add_argument("out",type=Path)
    p.add_argument("--target",choices=march.REFERENCES,required=True)
    p.add_argument("--modes",type=int,default=4);p.add_argument("--nodes",type=int,default=65)
    p.add_argument("--maxnodes",type=int,default=721);p.add_argument("--regularize",type=float,default=.003)
    p.add_argument("--metric",type=int,default=1024);p.add_argument("--angular",type=int,default=432)
    p.add_argument("--radial",type=int,default=160);p.add_argument("--held",type=int,default=683)
    p.add_argument("--eta",type=float,default=1.);p.add_argument("--offset",type=float,default=.3917)
    p.add_argument("--hol",type=int,default=96);p.add_argument("--tol",type=float,default=3e-5)
    p.add_argument("--tilt",type=float,default=.015);p.add_argument("--ninth",type=float,default=.0001)
    p.add_argument("--widths",type=float,nargs="+",default=[.9,.96,.98,.99,1.])
    p.add_argument("--amplitudes",type=float,nargs="+",default=[0.,.02,-.02])
    a=p.parse_args()
    a.rms=True
    family=importlib.import_module("3f95_short_waist_complete_metric_jets").Waist(reference=a.reference)
    metric,archive=march.REFERENCES[a.target]
    if family.metric_id!=metric or march.sha(a.reference)!=archive:raise ValueError("foreign frozen reference")
    parent=a.out;parent.mkdir(parents=True,exist_ok=True)
    info=dict(target=a.target,metric=metric,archive=archive,source=march.sha(Path(__file__)),positions=[],trials=[])
    def save():
        tmp=parent/"receipt.tmp";tmp.write_text(json.dumps(info,allow_nan=False)+"\n");tmp.replace(parent/"receipt.json")
    accepted={}
    for width in a.widths:
        a.extent=width;a.out=parent/("width-"+str(width));a.out.mkdir(exist_ok=True)
        problem=Rim(family,a)
        grid=np.linspace(0,width,a.nodes)
        same={}
        def field(p,y,par):return problem.rhs(p,y)
        def jac(p,y,par):return problem.jac(p,y),np.zeros((len(y),1,len(p)))
        for i,amp in enumerate(a.amplitudes):
            problem.amp=amp
            previous=accepted.get(amp) or same.get(float(np.sign(amp))) or same.get(0.)
            if previous is None:
                state=np.zeros((4*problem.n,len(grid)));par=[amp]
            else:
                state=previous.sol(grid*previous.x[-1]/width);par=previous.p
            try:
                with np.errstate(invalid="raise",divide="raise",over="raise"):
                    sol=solve_bvp(field,problem.bc,grid,state,p=par,fun_jac=jac,tol=a.tol,
                                  max_nodes=a.maxnodes,bc_tol=2e-9)
                row=dict(width=width,A=amp,load=float(sol.p[0]),nodes=len(sol.x),status=sol.status,
                         boundary=float(np.max(abs(problem.bc(sol.y[:,0],sol.y[:,-1],sol.p)))))
            except (ArithmeticError,ValueError) as ex:
                row=dict(width=width,A=amp,status="failed",reason=str(ex))
                info["trials"].append(row);print(json.dumps(row),flush=True);save();continue
            info["trials"].append(row);print(json.dumps(row),flush=True);save()
            if not sol.success:continue
            same[float(np.sign(amp))]=sol;accepted[amp]=sol
            problem.positions(sol,amp,i,info);save()
    if not info["positions"]:raise RuntimeError("no accepted physical shoulder positions")


if __name__=="__main__":main()
