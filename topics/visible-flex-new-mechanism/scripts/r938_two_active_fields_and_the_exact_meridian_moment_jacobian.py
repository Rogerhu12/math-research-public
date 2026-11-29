"""Fit two actual R938 meridian fields to the fixed R924 transverse Gram rows."""
import argparse
import hashlib
import json
from math import pi
from pathlib import Path
from time import monotonic

import numpy as np
from scipy.optimize import brentq,lsq_linear

from r936_geometric_turn_and_registered_Enneper_shoulder import L,RM,SCALE,T,radius
from r938_registered_whole_meridian_from_three_tangent_moments import WholeTurn,certificate_window

N=8
TAU=.12
BOUND=np.array([.30]*4+[.04]*4)


def material_radius(s):
    # On these measured interior rows the R924 collar corrections vanish identically.
    if np.any(s<=2/2048) or np.any(s>=L-2/2048):raise ValueError("row outside the unmodified R924 interior quintic")
    ri=radius(T+T**3/3+1/200)
    def jet(r,scale):
        return scale*r*(1+r*r),(1+3*r*r)/(1+r*r),4*r/(scale*(1+r*r)**3)
    dl,ul,al=jet(ri,1.);dr,ur,ar=jet(RM,SCALE)
    G=np.array([dl,dl+L*ul/5,dl+2*L*ul/5+L**2*al/20,dr-2*L*ur/5+L**2*ar/20,dr-L*ur/5,dr])
    z=s/L
    return sum(c*a*(1-z)**(5-i)*z**i for i,(c,a) in enumerate(zip((1,5,10,10,5,1),G)))


class Immersion:
    def __init__(self,base,q):
        self.base=base;self.q=q
        self.hor=np.r_[base.horizontal,0.]
        self.vert=np.array([0.,0.,1.])
        self.cross=np.array([-self.hor[1],self.hor[0],0.])
        left,right=base.alpha,base.beta
        self.edges=np.unique(np.r_[base.edges,left+.05*(right-left),right-.05*(right-left)])
        mids=(self.edges[1:]+self.edges[:-1])/2;halves=np.diff(self.edges)/2
        u=(mids[:,None]+halves[:,None]*base.nodes).ravel()
        w=(halves[:,None]*base.weights).ravel()
        T=np.column_stack((np.cos(u),np.sin(u)))
        e=np.column_stack((np.ones_like(u),T))
        B,B1,_=self.basis(u)
        f=B@q[:4];wv=B1@q[4:]
        cap=base.mask(u);static=base.r+cap*(base.rho0(u)-base.r)
        target=np.array([base.L0,1.,base.m])
        eta=np.r_[base.logscale,base.eta]
        def system(effective,differentiate):
            g=(1-cap)*np.exp(e@effective+f)
            rho=static+g;d=np.hypot(rho,wv)
            res=np.r_[w@d,(w*rho)@T]-target
            if not differentiate:return res
            A=np.column_stack((rho/d,T)).T@(e*(w*g)[:,None])
            d0=np.column_stack((rho/d,T)).T@(B*(w*g)[:,None])
            d1=np.zeros((3,4));d1[0]=(w*wv/d)@B1
            return res,A,np.column_stack((d0,d1))
        for _ in range(30):
            res,A,_=system(eta,True)
            if max(abs(res))<3.e-13:break
            direction=np.linalg.solve(A,-res)
            for j in range(24):
                nxt=eta+direction*2.**(-j)
                if np.linalg.norm(system(nxt,False))<np.linalg.norm(res):eta=nxt;break
            else:raise ArithmeticError("the three true meridian moments stalled")
        res,A,M=system(eta,True)
        if not np.isfinite(res).all() or max(abs(res))>1.e-11:raise ArithmeticError("finite moment closure missed")
        self.eta=eta;self.deta=np.linalg.solve(A,-M);self.debit=float(max(abs(res)))
        self.prefix=[np.zeros(3+3*N)]
        for a,b in zip(self.edges,self.edges[1:]):
            self.prefix.append(self.prefix[-1]+self.integral(a,b))
        self.prefix=np.asarray(self.prefix)

    def basis(self,t):
        base=self.base
        angle=(base.angle-pi/2)/.055
        h=2/(.9*(base.beta-base.alpha))
        v=(2*(t-base.alpha)/(base.beta-base.alpha)-1)/.9
        z=np.maximum(0.,1-v*v)
        g=z**4;g1=-8*v*z**3*h;g2=8*(7*v*v-1)*z**2*h*h
        angular=max(0.,1-angle*angle)**4
        def fill(a,b):return angular*np.column_stack((a,a*angle,b,b*angle))
        return fill(g,g*v),fill(g1,g1*v+g*h),fill(g2,g2*v+2*g1*h)

    def traces(self,t):
        t=np.atleast_1d(t);base=self.base
        co,si=np.cos(t),np.sin(t);T=np.column_stack((co,si))
        e=np.column_stack((np.ones_like(t),T));ep=np.column_stack((np.zeros_like(t),-si,co))
        B,B1,B2=self.basis(t)
        f=B@self.q[:4];f1=B1@self.q[:4]
        W=B@self.q[4:];W1=B1@self.q[4:];W2=B2@self.q[4:]
        cap=base.mask(t)
        dleft=t-base.alpha;dright=base.beta-t
        z=np.clip((np.minimum(dleft,dright)-base.window)/base.window,0.,1.)
        cap1=-140*z**3*(1-z)**3*np.where(dleft<=dright,1.,-1.)/base.window
        exp=np.exp(e@self.eta+f)
        gain=(1-cap)*exp
        old=base.rho0(t)
        rho=base.r+cap*(old-base.r)+gain
        rp=cap1*(old-base.r-exp)+cap*3*old*np.tan(t)+gain*(ep@self.eta+f1)
        D=np.hypot(rho,W1)
        Z=np.zeros_like(B)
        dr=gain[:,None]*(e@self.deta+np.column_stack((B,Z)))
        dw=np.column_stack((Z,B));dwp=np.column_stack((Z,B1))
        dd=(rho[:,None]*dr+W1[:,None]*dwp)/D[:,None]
        moments=np.column_stack((D,rho*co,rho*si,dd,dr*co[:,None],dr*si[:,None]))
        return moments,(co,si,W,W1,W2,dw,dwp,rho,rp,D,dr)

    def integral(self,a,b):
        if a==b:return np.zeros(3+3*N)
        u=(a+b)/2+(b-a)/2*self.base.nodes
        return ((b-a)/2*self.base.weights)@self.traces(u)[0]

    def sample(self,s):
        base=self.base;H=base.H
        if not base.s0<s<base.s1:raise ValueError("row left the actual saturated material interval")
        g=(s-base.s0)/H
        ix=int(np.searchsorted(self.prefix[:,0],g,side="right")-1)
        a,b=self.edges[ix:ix+2];old=self.prefix[ix]
        theta=brentq(lambda t:old[0]+self.integral(a,t)[0]-g,a,b,xtol=2.e-14)
        total=old+self.integral(a,theta)
        _,parts=self.traces(theta)
        co,si,W,W1,W2,dW,dWp,rho,rp,D,dr=[x[0] for x in parts]
        tangent=co*self.hor+si*self.vert;normal=-si*self.hor+co*self.vert
        g,l=rho/D,W1/D;R=-l*tangent+g*self.cross
        T=g*tangent+l*self.cross
        gamma=(rho*W2-W1*rp)/D**2
        Ttheta=g*normal+R*gamma
        dqtheta=-total[3:3+N]/D
        dx=total[3+N:3+2*N];dz=total[3+2*N:]
        P=base.p0+H*(total[1]*self.hor+total[2]*self.vert+W*self.cross)
        dP=H*(np.outer(self.hor,dx)+np.outer(self.vert,dz)+np.outer(self.cross,dW)+np.outer(T,D*dqtheta))
        dT=np.outer(R,(rho*dWp-W1*dr)/D**2)+np.outer(Ttheta,dqtheta)
        curvature=np.linalg.norm(Ttheta)/(H*D)
        return P,T,dP,dT,curvature


class RegisteredGrid:
    def __init__(self,window,independent):
        self.hphi=.00008 if independent else .00015
        radii,angles,order=(14,10,40) if independent else (11,9,28)
        self.fractions=np.linspace(.08,.92,radii)
        if independent:self.fractions+=.007*np.sin(np.arange(radii)+.3)
        self.phi=pi/2+np.linspace(-.051,.051,angles)
        if independent:self.phi+=.0006*np.sin(np.arange(angles)+.2)
        self.bases={}
        for p in self.phi:
            for k in (-1,0,1):
                angle=float(p+k*self.hphi)
                if angle not in self.bases:
                    base=WholeTurn(angle,1.,window,order)
                    if base.blend!=1.:raise ValueError("unmeasured angular transition entered this grid")
                    self.bases[angle]=base

    def evaluate(self,q):
        data={p:Immersion(base,q) for p,base in self.bases.items()}
        rows=[];columns=[];points=[];normals=[];curvatures=[];radial=[]
        for p in self.phi:
            mid=data[float(p)];minus=data[float(p-self.hphi)];plus=data[float(p+self.hphi)]
            bs=mid.base
            ss=bs.s0+self.fractions*(bs.s1-bs.s0)
            radii=material_radius(ss)
            for s,D in zip(ss,radii,strict=True):
                P,T,dP,dT,K=mid.sample(s)
                pl,_,dl,_,_=minus.sample(s);pr,_,dr,_,_=plus.sample(s)
                V=(pr-pl)/(2*self.hphi*D);dV=(dr-dl)/(2*self.hphi*D)
                n=np.cross(T,V);area=np.linalg.norm(n)
                if not area>0:raise ArithmeticError("sampled immersion is singular")
                F,G=T@V,V@V-1
                rows.extend((F,G));columns.extend((V@dT+T@dV,2*V@dV))
                radial.append(abs(T@T-1));points.append(P);normals.append(n/area);curvatures.append(K)
        J=np.asarray(columns);r=np.asarray(rows)
        P=np.asarray(points);n=np.asarray(normals)
        delta=P[None,:,:]-P[:,None,:]
        square=np.einsum("ijk,ijk->ij",delta,delta)
        np.fill_diagonal(square,np.inf)
        if np.min(square)<=0:raise ArithmeticError("coincident distinct sampled shoulder points")
        balls=2*TAU*np.einsum("ik,ijk->ij",n,delta)/square
        report=dict(rms=float(np.sqrt(np.mean(r*r))),peak=float(max(abs(r))),radial_debit=max(radial),
                    max_meridian_curvature=max(curvatures),plus_source_ball=float(balls.max()),
                    minus_source_ball=float((-balls).max()),largest_closure_debit=max(v.debit for v in data.values()))
        if not np.isfinite(np.r_[r,J.ravel(),list(report.values())]).all():raise ArithmeticError("nonfinite registered fields")
        return r,J,report


def checked(now,before):
    return (now["rms"]<before["rms"] and now["peak"]<=1.001*before["peak"]+1.e-12
            and now["max_meridian_curvature"]<1/TAU and
            all(now[k]<=max(1.,before[k])*1.001+1.e-12 for k in ("plus_source_ball","minus_source_ball")))


def solve(certificate,iterations,output):
    start=monotonic();window=certificate_window(certificate)
    q=np.zeros(N);history=[]
    result=dict(source_cover_sha256=certificate["complete_cover_sha256"],coefficients=q.tolist(),attempts=history,
                saturation_only=True,all_angle_full_shell_qualified=False)
    output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    grids=[RegisteredGrid(window,i) for i in (False,True)]
    for j in range(iterations):
        work,independent=[g.evaluate(q) for g in grids]
        r,J,old=work;old2=independent[2]
        # A separate signed directional probe verifies all eight implicit parameter columns
        # against independent nonzero physical/moment solutions on the same material marks.
        d=np.array([1.,-2.,3.,-1.,2.,1.,-3.,2.]);d/=np.linalg.norm(d)
        if j==0:
            step=2.e-5
            rp=grids[0].evaluate(q+step*d)[0];rm=grids[0].evaluate(q-step*d)[0]
            fd=(rp-rm)/(2*step);jd=J@d
            error=float(np.linalg.norm(fd-jd)/max(1.e-12,np.linalg.norm(fd),np.linalg.norm(jd)))
            result["independent_directional_difference"]=error
            if not np.isfinite(error) or error>5.e-4:
                output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
                raise ArithmeticError("registered parameter derivative missed its finite difference")
        penalty=.03*np.eye(N)
        solver=lsq_linear(np.vstack((J,penalty)),np.r_[-r,np.zeros(N)],bounds=(-BOUND-q,BOUND-q),method="bvls")
        if not solver.success:raise ArithmeticError(solver.message)
        step=solver.x*min(1.,.03/max(1.e-300,np.linalg.norm(solver.x)))
        direction=float(r@(J@step))
        node=dict(iteration=j,work=old,independent=old2,derivative=direction,backtracks=[])
        history.append(node);accepted=False
        if direction<0:
            for k in range(9):
                trial=np.clip(q+step*2.**(-k),-BOUND,BOUND)
                try:
                    new=grids[0].evaluate(trial)[2]
                    if not checked(new,old):
                        node["backtracks"].append(dict(scale=2.**(-k),work=new,accepted=False));continue
                    val=grids[1].evaluate(trial)[2]
                    accepted=checked(val,old2)
                    node["backtracks"].append(dict(scale=2.**(-k),work=new,independent=val,accepted=accepted))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                    node["backtracks"].append(dict(scale=2.**(-k),error=repr(err),accepted=False))
                if accepted:
                    q=trial;result["coefficients"]=q.tolist();break
        result["elapsed_seconds"]=monotonic()-start
        output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
        if not accepted:break
    data=output.read_bytes()
    print("R938_TWO_FIELD "+json.dumps(dict(sha256=hashlib.sha256(data).hexdigest(),steps=len(history),
             final_coefficients=q.tolist(),complete_closed_shell=False)),flush=True)


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--certificate",type=Path,required=True)
    cli.add_argument("--iterations",type=int,default=3,choices=range(1,9))
    cli.add_argument("--output",type=Path,required=True)
    args=cli.parse_args()
    solve(json.loads(args.certificate.read_bytes()),args.iterations,args.output)
