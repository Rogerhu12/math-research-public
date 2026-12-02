"""Two-sided threefold Gauss--Codazzi boundary solve, one Euclidean holonomy, and actual positions."""
import argparse
import importlib
import json
import traceback
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp, solve_ivp
from scipy.interpolate import CubicSpline, CubicHermiteSpline

import march


def hat(v):
    out = np.zeros((len(v),3,3))
    x,y,z = v.T
    out[:,0,1],out[:,0,2],out[:,1,2] = -z,y,-x
    return out - out.swapaxes(1,2)


class Fourier:
    def __init__(self, modes):
        self.wave = 3*np.arange(1,modes+1)
        self.n = 1+2*modes
        angles = 2*np.pi*np.arange(max(72,8*self.n))/max(72,8*self.n)
        self.S,self.D = self.matrices(angles)
        self.P = self.S.T/len(angles)
        self.P[1:] *= 2
        self.ud = self.P@self.D

    def matrices(self,u):
        q = u[:,None]*self.wave
        c,s = np.cos(q),np.sin(q)
        return (np.column_stack((np.ones(len(u)),c,s)),
                np.column_stack((np.zeros(len(u)),-s*self.wave,c*self.wave)))


class Problem:
    def __init__(self,family,a):
        self.family,self.a = family,a
        self.four = Fourier(a.modes)
        self.n = self.four.n
        self.metric = []
        p = np.linspace(0,a.extent,a.metric+1)
        for chart in (5,0):
            table = march.reference_table(family,chart,p)
            self.metric.append(CubicSpline(p,table,axis=0))
        self.trace = []
        for side in (0,1):
            f,fs,K,sp,h0 = self.values(side,0.)
            init = [3.,-9*f*fs/np.sqrt(1-fs*fs)]
            def eq(p,q):
                f,fs,K,sp,h = self.values(side,p)
                return 3*sp/f*np.array([h*q[1],K*q[0]/h**3])
            end = solve_ivp(eq,[0,a.extent],init,method="DOP853",rtol=2e-10,atol=2e-12).y[:,-1]
            # H times cos(3u), B times sin(3u). L/R prescribe B -/+ eta H.
            q = np.zeros(self.n-1)
            q[0] = (2*side-1)*a.eta*end[0]
            q[a.modes] = end[1]
            self.trace.append(q)
        self.central = self.values(1,0.)
        self.amp = 0.

    def values(self,side,p):
        f,sp,fs,K,_ = self.metric[side](p).T
        sign = 2*side-1
        W = 1-fs*fs
        if np.any(W<=0): raise ValueError("rotational base loses positive W")
        return f,sign*fs,K,sign*sp,np.sqrt(W)/f

    def rhs(self,p,state):
        result = []
        for side,ys in enumerate(np.split(state,2)):
            f,fs,K,sp,h0 = self.values(side,p)
            b,y = np.split(ys,2)
            F = self.four
            bs = F.S@b
            hs = h0*np.exp(F.S@y)
            L = (K+bs*bs)/hs
            result += [sp/f*(F.ud@(F.P@L)-2*fs*b),
                       sp/f*(F.P@((F.D@b)/hs+fs*(L/hs-K/h0**2)))]
        return np.vstack(result)

    def jac(self,p,state):
        n,F = self.n,self.four
        res = np.zeros((4*n,4*n,len(p)))
        for side,ys in enumerate(np.split(state,2)):
            f,fs,K,sp,h0 = self.values(side,p)
            b,y = np.split(ys,2)
            bs = F.S@b
            hs = h0*np.exp(F.S@y)
            L = (K+bs*bs)/hs
            def project(coef,ST=F.S):
                return np.einsum('aq,qr,qb->abr',F.P,coef,ST,optimize=True)
            def du(t):
                return np.einsum('ab,bcr->acr',F.ud,t,optimize=True)
            i = 2*n*side
            res[i:i+n,i:i+n] = (du(project(2*bs/hs))-2*fs*np.eye(n)[:,:,None])*sp/f
            res[i:i+n,i+n:i+2*n] = -du(project(L))*sp/f
            res[i+n:i+2*n,i:i+n] = (project(1/hs,F.D)+project(2*fs*bs/hs**2))*sp/f
            res[i+n:i+2*n,i+n:i+2*n] = -project((F.D@b)/hs+2*fs*L/hs)*sp/f
        return res

    def angular_shape(self,ys,S,side,p):
        _,_,_,_,h0=self.values(side,p)
        b,y=np.split(ys,2)
        return S@b,h0*np.exp(S@y)

    def center(self,ys,nodes,sector,with_radius=False):
        n = self.n
        f,fs,_,_,h0 = self.central
        length = 2*np.pi/(3 if sector else 1)
        du = length/nodes
        def angular_velocity(shift):
            S=self.four.matrices((np.arange(nodes)+shift)*du)[0]
            b,h=self.angular_shape(ys,S,1,0.)
            return np.column_stack((f*h,-f*b,np.full(nodes,fs)))
        splits=1
        if getattr(self.a,"center_order",2)==4:
            off=np.sqrt(3)/6
            lo,hi=angular_velocity(.5-off),angular_velocity(.5+off)
            alpha,beta=(3+2*np.sqrt(3))/12,(3-2*np.sqrt(3))/12
            omega=du*np.stack((alpha*lo+beta*hi,beta*lo+alpha*hi),axis=1).reshape(-1,3)
            splits=2
        else:
            omega=du*angular_velocity(.5)
        d = np.linalg.norm(omega,axis=1)
        M = hat(omega); M2 = M@M; eye = np.eye(3)
        sinc = np.sinc(d/np.pi)
        cosc = .5*np.sinc(d/(2*np.pi))**2
        sincc=1/6-d**2/120+d**4/5040
        np.divide(1-sinc,d**2,out=sincc,where=d>1e-3)
        R = eye+sinc[:,None,None]*M+cosc[:,None,None]*M2
        J = eye+cosc[:,None,None]*M+sincc[:,None,None]*M2
        P,C = np.zeros(3),eye
        rows = []
        for i,(rot,delta) in enumerate(zip(R,J[:,:,1],strict=True)):
            if not sector and i%splits==0: rows.append(np.r_[P,C[:,0],C[:,1],C[:,2]])
            P,C = P+f*(du/splits)*(C@delta),C@rot
        if sector:
            ax = np.array([C[2,1]-C[1,2],C[0,2]-C[2,0],C[1,0]-C[0,1]])/2
            invariants=[(np.trace(C)-1)/2+.5,P@ax/f]
            if with_radius:invariants.append(np.linalg.norm(P)/np.sqrt(3))
            return np.array(invariants)
        return np.stack(rows),np.linalg.norm(P),np.max(abs(C-eye))

    def bc(self,at0,at1,load=None):
        n,F = self.n,self.four
        left,right = np.split(at0,2)
        if self.a.rms:
            closure=self.center(right,self.a.hol,True,True)
            closure[2]-=self.central[0]*(1+3*self.amp/8)
        else:
            closure=self.center(right,self.a.hol,True)
        scale=self.amp if load is None else load[0]
        rows = [left-right,closure]
        for side,ys in enumerate(np.split(at1,2)):
            f,fs,K,sp,h0 = self.values(side,self.a.extent)
            b,y = np.split(ys,2)
            Z = (F.P@np.expm1(2*(F.S@y)))*(f*h0)**2/2
            tr = (f*f*b+(2*side-1)*self.a.eta*Z)[1:]
            residual=tr-scale*self.trace[side]
            if self.a.modes>=2:
                residual[1]-=(2*side-1)*getattr(self.a,"cos6",0.)
                residual[self.a.modes+1]-=(2*side-1)*getattr(self.a,"sin6",0.)
            rows.append(residual)
        return np.concatenate(rows)

    def positions(self,sol,amp,index,info):
        a = self.a
        u = 2*np.pi*np.arange(a.angular)/a.angular
        S = self.four.matrices(u)[0]
        center = sol.sol(0)[2*self.n:]
        starts,gap,framegap = self.center(center,a.angular,False)
        labels = starts[[0,a.angular//3,2*a.angular//3],:3]
        rms = float(np.sqrt(np.mean(np.sum((labels-labels.mean(0))**2,axis=1))))
        radius = np.linspace(0,a.extent,a.radial+1)
        for side,chart in enumerate((5,0)):
            def geom(p):
                f,fs,K,sp,h0 = self.values(side,p)
                bs,hs = self.angular_shape(np.split(sol.sol(p),2)[side],S,side,p)
                return (K+bs**2)/hs,bs,sp
            def steps(p,Y):
                v,t,normal = Y[:,3:6],Y[:,6:9],Y[:,9:12]
                L,b,sp = geom(p)
                return sp*np.column_stack((v,L[:,None]*normal,b[:,None]*normal,
                                           -L[:,None]*v-b[:,None]*t))
            Y = starts.copy()
            samples = []
            for i,p in enumerate(radius):
                L,_,sp = geom(p)
                spp = (2*side-1)*self.metric[side](p)[4]
                samples.append(np.stack((Y[:,:3],sp*Y[:,3:6],spp*Y[:,3:6]+(sp*sp*L)[:,None]*Y[:,9:12])))
                if i+1<len(radius):
                    step = radius[i+1]-p
                    k1=steps(p,Y);k2=steps(p+step/2,Y+step*k1/2)
                    k3=steps(p+step/2,Y+step*k2/2);k4=steps(p+step,Y+step*k3)
                    Y=Y+step*(k1+2*k2+2*k3+k4)/6
            arr = np.stack(samples)
            dest = a.out/f"case-{index}-chart-{chart}.npz"
            tmp = dest.with_suffix(".tmp.npz")
            np.savez_compressed(tmp,p=radius,cartesian_jets=arr)
            tmp.replace(dest)
            sampled_sphere = float(np.max(np.linalg.norm(arr[:,0]-labels.mean(0),axis=2)))
            result = march.audit(self.family,chart,radius,arr,a.held,a.offset,[a.extent])
            row = dict(chart=chart,A=amp,extent=a.extent,central_label_RMS=rms,sampled_sphere_radius=sampled_sphere,center_position_gap=gap,
                       center_frame_gap=framegap,independent_sector=self.center(center,2*a.hol,True).tolist(),
                       bvp_nodes=len(sol.x),bvp_defect=float(np.max(sol.rms_residuals)),
                       archive=march.sha(dest),**result)
            info["positions"].append(row)
            print(json.dumps(row,allow_nan=False),flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference",type=Path);parser.add_argument("out",type=Path)
    parser.add_argument("--target",choices=march.REFERENCES,required=True)
    parser.add_argument("--extent",type=float,default=.9);parser.add_argument("--modes",type=int,default=3)
    parser.add_argument("--metric",type=int,default=512);parser.add_argument("--nodes",type=int,default=65)
    parser.add_argument("--hol",type=int,default=48);parser.add_argument("--angular",type=int,default=288)
    parser.add_argument("--radial",type=int,default=160);parser.add_argument("--held",type=int,default=499)
    parser.add_argument("--rms",action="store_true",help="Fix the actual central label radius and solve for the two-end load scalar")
    parser.add_argument("--eta",type=float,default=1.);parser.add_argument("--offset",type=float,default=.3167)
    parser.add_argument("--tol",type=float,default=3e-5);parser.add_argument("--maxnodes",type=int,default=513)
    parser.add_argument("--cos6",type=float,default=0.,help="Second threefold harmonic cosine in the antisymmetric external mixed load")
    parser.add_argument("--sin6",type=float,default=0.,help="Second threefold harmonic sine in the antisymmetric external mixed load")
    parser.add_argument("--center-order",type=int,choices=(2,4),default=2)
    parser.add_argument("--save-states",action="store_true")
    parser.add_argument("--warm-dir",type=Path)
    parser.add_argument("--price",type=float,nargs="+",help="Store physical fields only for the selected accepted amplitudes")
    parser.add_argument("--amplitudes",type=float,nargs="+",default=[.002,.01,.04,.08,.15,-.002,-.01,-.04,-.08,-.16])
    a=parser.parse_args()
    family=importlib.import_module("3f95_short_waist_complete_metric_jets").Waist(reference=a.reference)
    metric,archive=march.REFERENCES[a.target]
    if family.metric_id!=metric or march.sha(a.reference)!=archive:raise ValueError("foreign frozen input")
    a.out.mkdir(parents=True,exist_ok=True)
    problem=Problem(family,a)
    grid=np.linspace(0,a.extent,a.nodes)
    zero=np.zeros((4*problem.n,len(grid)))
    info=dict(metric=metric,archive=archive,source=march.sha(Path(__file__)),
              target=a.target,prescribed_label_rms=a.rms,positions=[],trials=[],linear_incoming=[q.tolist() for q in problem.trace])
    print(json.dumps(dict(linear_incoming=info["linear_incoming"],modes=a.modes)),flush=True)
    def save():
        dest=a.out/"receipt.tmp"
        dest.write_text(json.dumps(info,allow_nan=False)+"\n");dest.replace(a.out/"receipt.json")
    accepted={};warm={}
    if a.warm_dir is not None:
        for path in sorted(a.warm_dir.glob("state-*.npz")):
            with np.load(path,allow_pickle=False) as z:
                if (str(z["metric"])!=metric or float(z["extent"])!=a.extent or
                        bool(z["rms"])!=a.rms or float(z["eta"])!=a.eta):
                    raise ValueError("foreign BVP checkpoint")
                warm[float(z["A"])]=path
        if not warm:raise ValueError("no literal input states")
    basegrid=grid
    for i,amp in enumerate(a.amplitudes):
        sign=float(np.sign(amp));problem.amp=amp
        prev=accepted.get(sign)
        grid=basegrid
        state=zero if prev is None else prev.sol(grid)
        loadpar=None
        if amp in warm:
            path=warm[amp]
            with np.load(path,allow_pickle=False) as z:
                m=int(z["modes"]);old=1+2*m
                if m>a.modes:raise ValueError("warm projection truncates input")
                merged=np.sort(np.r_[grid,z["x"]])
                grid=merged[np.r_[True,np.diff(merged)>1e-9*a.extent]]
                grid[0],grid[-1]=0.,a.extent
                v=CubicHermiteSpline(z["x"],z["y"],z["dy"],axis=1)(grid)
                loadpar=z["par"].copy()
                state=np.zeros((4*problem.n,len(grid)))
                for k in range(4):
                    target=state[k*problem.n:(k+1)*problem.n]
                    source=v[k*old:(k+1)*old]
                    target[:1+m]=source[:1+m]
                    target[1+a.modes:1+a.modes+m]=source[1+m:]
            print(json.dumps(dict(A=amp,warm_state=march.sha(path),from_modes=m,initial_nodes=len(grid),minimum_step=float(np.min(np.diff(grid))))),flush=True)
        if a.rms:
            params=loadpar if loadpar is not None else ([amp] if prev is None else prev.p.copy())
            def field(p,y,param):return problem.rhs(p,y)
            def jac(p,y,param):return problem.jac(p,y),np.zeros((len(y),1,len(p)))
        else:
            params=None;field=problem.rhs;jac=problem.jac
        try:
            with np.errstate(over="raise",invalid="raise",divide="raise"):
                sol=solve_bvp(field,problem.bc,grid,state,p=params,fun_jac=jac,
                              tol=a.tol,bc_tol=min(a.tol,2e-9),max_nodes=a.maxnodes)
        except (ArithmeticError,ValueError) as exc:
            trial=dict(A=amp,status="failed-nonlinear-iterate",message=str(exc),site=traceback.format_exc(limit=5))
            info["trials"].append(trial);print(json.dumps(trial),flush=True);save()
            continue
        trial=dict(A=amp,status=sol.status,message=sol.message,nodes=len(sol.x),
                   load=amp if sol.p is None else float(sol.p[0]),
                   boundary=float(np.max(abs(problem.bc(sol.y[:,0],sol.y[:,-1],sol.p)))))
        info["trials"].append(trial);print(json.dumps(trial),flush=True);save()
        if not sol.success:continue
        accepted[sign]=sol
        if a.save_states:
            dest=a.out/f"state-{i}.npz"
            tmp=dest.with_suffix(".tmp.npz")
            np.savez_compressed(tmp,metric=metric,extent=a.extent,eta=a.eta,rms=a.rms,modes=a.modes,
                                A=amp,cos6=a.cos6,sin6=a.sin6,x=sol.x,y=sol.y,dy=sol.yp,par=np.array([]) if sol.p is None else sol.p)
            tmp.replace(dest)
            print(json.dumps(dict(A=amp,state=march.sha(dest),modes=a.modes)),flush=True)
        if a.price is None or amp in a.price:
            problem.positions(sol,amp,i,info);save()
    if not info["positions"]:raise RuntimeError("no physical BVP continuation converged")


if __name__=="__main__":main()
