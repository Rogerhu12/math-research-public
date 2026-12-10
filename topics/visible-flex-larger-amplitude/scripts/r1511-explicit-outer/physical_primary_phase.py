"""Fit two physical modes through a phase chart that pays all three mode-2 moments."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson, solve_ivp
from scipy.interpolate import BSpline, CubicSpline
from scipy.linalg import null_space
from scipy.optimize import LinearConstraint, linprog, minimize

from hermite25_right_bridge import Core, End, AA, A, T, integ, measure, groups
from alternating_physical_tail import step, exptr

OUT=Path("phase_control_native")
OUT.mkdir(exist_ok=True)
WORDS=[(1.90,2.75,.020,.66,.40,.60,4),
       (2.05,2.85,.024,1.25,.25,.70,4),
       (1.78,2.80,.020,2.,.12,.90,5),
       (2.35,3.10,.020,.70,.34,1.1,5)]
MU=4.
OM=np.sqrt(12.)
BIG=25.
OM5=np.sqrt(600.)

class TiltEnd(End):
    def tr(self,n,j,count):
        key=(n,j,count)
        if key in self.cache:
            return self.cache[key]
        m=j*j
        h=self.h0/(1+n)**2
        ratio=.5*((1+n)/(2+n))**self.power
        cn=self.c*2.**-n/(1+n)**self.power
        start=np.log(self.rim)-(2+3*self.eta)*self.h0*sum_inv(n)
        levels=np.array([1.,h/self.a,h/self.a,self.b/h,self.b/h,ratio])
        ns=cn*levels/np.hypot(1.,cn*levels)
        parts=[];s=0.
        for k,part in enumerate((self.eta,1.,self.eta,1.,self.eta)):
            width=h*part
            def sample(t):
                a,da=step(t)
                nu=ns[k]+(ns[k+1]-ns[k])*a
                ky=(ns[k+1]-ns[k])*da/(width*nu*(1-nu*nu))
                return nu/np.sqrt(1-nu*nu),ky
            def gen(t):
                w,_=sample(t)
                p=w/cn*np.exp((2*m-1)*(s+width*t))
                return width/p,width*m*(m-1)*p
            t=np.arange(count)/count
            u1,v1=gen(t+(.5-1/np.sqrt(12))/count)
            u2,v2=gen(t+(.5+1/np.sqrt(12))/count)
            b=-np.sqrt(3)*(u2*v1-u1*v2)/(12*count*count)
            Bs=exptr((u1+u2)/(2*count),(v1+v2)/(2*count),b)
            tt=np.arange(count+1)/count;w,ky=sample(tt)
            z=s+width*tt;r=np.exp(start+z)
            parts.append((Bs,r,w,ky/r,np.log(w/cn),z))
            s+=width
        self.cache[key]=(parts,s,ratio)
        return self.cache[key]

    def stable(self,j,depth,steps):
        # In the two wide physical-tilt ramps the limiting high shear survives.
        m=j*j
        tr=3-2*self.a*self.b*(1+self.eta)*m*(m-1)
        ev=4/(tr-np.sqrt(tr*tr-8))
        v=np.array([1.,(ev-1)/self.a]);v/=np.linalg.norm(v)
        lines=[None]*depth;gains=np.zeros(depth)
        for n in reversed(range(depth)):
            parts,s,ratio=self.tr(n,j,steps)
            x=v*np.array([np.exp(-m*s),ratio*np.exp((m-1)*s)])
            lg=0.
            for leg in reversed(parts):
                for B in leg[0][::-1]:
                    x=np.array([B[1,1]*x[0]-B[0,1]*x[1],B[0,0]*x[1]-B[1,0]*x[0]])
                norm=np.linalg.norm(x);x/=norm;lg+=np.log(norm)
            lines[n]=x.copy();gains[n]=np.exp(-lg);v=x
        if v[0]<0:
            lines=[-x for x in lines]
        return lines,gains

from scipy.special import polygamma
def sum_inv(n):
    return float(polygamma(1,1+n))

def polar(f,fy,m):
    w=np.sqrt(m*(m-1))
    b=(fy-m*f)/w
    return np.arctan2(b,f),np.hypot(f,b)

def integrated(f,x):
    return cumulative_simpson(f,x=x,axis=0,initial=0.)

class Chart:
    def __init__(self,core,end,modes,targets,extra,ncoef=30):
        self.core=core;self.end=end;self.L=np.log(end.rj)
        self.f0=core.join[3][:,0];self.v0=core.join[4][:,0]
        self.w0=float(core.join[1][0]);self.first,self.mag=polar(self.f0[0],self.v0[0],MU)
        li=modes[0][0][0][0];lq=modes[0][0][0][1]
        ang,nom=polar(li,MU*li+lq,MU)
        cycles=int(np.ceil((ang-self.first)/np.pi))+extra
        self.last=ang-cycles*np.pi
        self.total=self.first-self.last
        self.goalA=targets[0]*nom
        self.mode5=modes[1][0][0];self.amp5=targets[1]
        self.target5=polar(self.amp5*self.mode5[0],
                           self.amp5*(BIG*self.mode5[0]+self.mode5[1]),BIG)
        self.ncoef=ncoef
        self.rule=(self.total,.014,.024)
        def rhs(u,X):
            x=X[0];r,v=core.plus(x)
            k=(x*x-A)*(r/v)**2
            t=self.first-u;D=OM-(1-2*MU-k)*np.sin(t)*np.cos(t)
            if D<=0 or x>T+.44:raise ValueError('initial hard mode does not descend on its required open interval')
            return [r/(v*D)]
        self.left=integ(rhs,0.,.024,[T],dense_output=True,max_step=.002).sol
        self.a0=self.arrays(1001)
        self.want=np.array([OM*self.L-self.total,
            (1-2*MU)*self.L-np.log(end.c/self.w0),
            np.log(self.goalA/self.mag)-MU*self.L])
        self.eq=self.a0['mom'][-1,:,:]
        self.b=self.want-self.eq[:,0]
        self.eq=self.eq[:,1:]
        self.null=null_space(self.eq,rcond=1e-12)

    def arrays(self,N):
        u=np.linspace(0,self.total,N);th=self.first-u
        c=np.cos(th);s=np.sin(th);sc=s*c
        xx=self.left(np.minimum(u,.024))[0]
        cr,cv=self.core.plus(xx)
        oldk=(xx*xx-A)*(cr/cv)**2
        def to_g(k,ss):
            d=1-2*MU-k
            return d/(OM-d*ss)
        lkeep=1-step((u-.011)/.013)[0]
        rkeep=step((u-self.total+.028)/.014)[0]
        g=np.zeros(N)
        use=lkeep>0;g[use]+=lkeep[use]*to_g(oldk[use],sc[use])
        use=rkeep>0
        den=OM-(1-2*MU)*sc[use]
        if np.any(den<=0):raise ValueError('terminal flat-slope open germ has wrong monotonicity')
        g[use]+=rkeep[use]*to_g(0.,sc[use])
        # Both complete hard collars remain unchanged under these coefficients.
        gate=step((u-.011)/.022)[0]*step((self.total-.014-u)/.024)[0]
        z=u/self.total
        deg=4;knot=np.r_[np.zeros(deg),np.linspace(0,1,self.ncoef-deg+1),np.ones(deg)]
        B=BSpline.design_matrix(z,knot,deg).toarray()*gate[:,None]
        G=np.column_stack([g,B])
        Yu=G*sc[:,None]/OM;Yu[:,0]+=1/OM
        Ku=(1-2*MU)*Yu-G
        Au=MU*Yu+G*(s*s)[:,None]
        mom=integrated(np.stack([sc[:,None]*G,G,(s*s)[:,None]*G],axis=1),u)
        return dict(u=u,th=th,G=G,Yu=Yu,Ku=Ku,Au=Au,Y=integrated(Yu,u),
                    K=integrated(Ku,u),logA=integrated(Au,u),mom=mom)

    def constraints(self,d,idx):
        Y=d['Yu'][idx];K=d['Ku'][idx];W=d['K'][idx]
        rows=[-Y,Y,K-90*Y,-K-90*Y,W,-W]
        bound=[-.008,32.,0.,0.,np.log(2./self.w0),-np.log(.001/self.w0)]
        return (np.vstack([x[:,1:] for x in rows]),
                np.concatenate([b-x[:,0] for x,b in zip(rows,bound)]))

    def seed(self):
        J,rhs=self.constraints(self.a0,np.arange(0,1001,4))
        n=self.ncoef;I=np.eye(n);z=np.zeros_like(J)
        A=np.vstack([np.c_[J,z],np.c_[I,-I],np.c_[-I,-I]])
        oo=linprog(np.r_[np.zeros(n),np.ones(n)],A_ub=A,b_ub=np.r_[rhs,np.zeros(2*n)],
                   A_eq=np.c_[self.eq,np.zeros_like(self.eq)],b_eq=self.b,
                   bounds=[(-180.,180.)]*n+[(0.,180.)]*n,method='highs')
        if not oo.success:return None,oo.status
        return oo.x[:n],oo.status

    def fifth(self,co,d):
        # Simultaneous nonlinear direction, amplitude and complete analytic Jacobian.
        yu=d['Yu'];ku=d['Ku'];u=d['u']
        c=np.r_[1.,co];yv=yu@c
        H=(1-2*BIG)*yu-ku;hv=H@c
        ang,mag=polar(self.f0[1],self.v0[1],BIG)
        z=np.zeros((2,self.ncoef+1));z[0,0]=ang;z[1,0]=np.log(mag)
        def rhs(x,k):
            s=np.sin(x[0,0]);c=np.cos(x[0,0]);sc=s*c;s2=s*s
            out=np.empty_like(x)
            out[0,0]=-OM5*yv[k]+hv[k]*sc;out[1,0]=BIG*yv[k]+hv[k]*s2
            out[0,1:]=-OM5*yu[k,1:]+sc*H[k,1:]+hv[k]*(c*c-s2)*x[0,1:]
            out[1,1:]=BIG*yu[k,1:]+s2*H[k,1:]+hv[k]*2*sc*x[0,1:]
            return out
        dt=2*u[1]
        for i in range(0,len(u)-2,2):
            a=rhs(z,i);b=rhs(z+dt*a/2,i+1);c1=rhs(z+dt*b/2,i+1);e=rhs(z+dt*c1,i+2)
            z+=dt*(a+2*b+2*c1+e)/6
        phase=z[0,0]-self.target5[0]
        res=np.r_[np.sin(phase),.18*(z[1,0]-np.log(self.target5[1]))]
        jac=np.stack([np.cos(phase)*z[0,1:],.18*z[1,1:]])
        return res,jac

    def fit(self,seed,budget):
        d=self.arrays(601);J,b=self.constraints(self.a0,np.arange(0,1001,6))
        N=self.null
        jc=np.vstack([J,np.eye(self.ncoef),-np.eye(self.ncoef)])
        bc=np.r_[b,np.full(2*self.ncoef,180.)]-jc@seed
        cons=LinearConstraint(jc@N,-np.inf,bc+1e-9)
        def fun(x):
            c=seed+N@x;v,D=self.fifth(c,d)
            reg=.0004
            return .5*(v@v+reg**2*(c@c)),(v@D+reg**2*c)@N
        oo=minimize(fun,np.zeros(N.shape[1]),jac=True,method='SLSQP',constraints=[cons],
                    options=dict(maxiter=budget,ftol=2e-11))
        return seed+N@oo.x,dict(nit=int(oo.nit),status=int(oo.status),message=str(oo.message))

    def real(self,co,N=4801):
        d=self.arrays(N);c=np.r_[1.,co]
        u=d['u'];yu=d['Yu']@c;ku=d['Ku']@c
        y=d['Y']@c;r=np.exp(y);w=self.w0*np.exp(d['K']@c)
        th=d['th'];amp=self.mag*np.exp(d['logA']@c)
        if yu.min()<=0:return None,dict(minRadialClock=float(yu.min()))
        delta=d['mom'][-1]@c-self.want
        trueY=CubicSpline(u,yu);trueK=CubicSpline(u,ku)
        # Direct two-jet Cauchy propagation at both frequencies independently checks the chart.
        def ode(t,z):
            h=trueY(t);k=trueK(t)
            return np.r_[h*z[2:],k*np.array([MU,BIG])*z[:2]+(h-k)*z[2:]]
        so=integ(ode,0.,self.total,np.r_[self.f0,self.v0],t_eval=u,max_step=self.total/280)
        f=so.y[:2];fy=so.y[2:]
        f2=amp*np.cos(th);fy2=amp*(MU*np.cos(th)+OM*np.sin(th))
        t5,a5=polar(f[1,-1],fy[1,-1],BIG)
        check=dict(minRadialClock=float(yu.min()),radialRange=[float(r[0]),float(r[-1])],
                   momentError=delta.tolist(),endSlope=float(w[-1]),mode2ChartPrice=[
                   float(np.max(abs(f[0]-f2))),float(np.max(abs(fy[0]-fy2)))],
                   fifthPrice=[float(np.sin(t5-self.target5[0])),float(np.log(a5/self.target5[1]))],
                   maxRealKappa=float(np.max(abs(ku/yu))),minActualF2=float(f[0].min()))
        return (r,w,ku/(yu*r),f,fy/r),check

def main():
    core=Core()
    rows=[]
    for idx,word in enumerate(WORDS):
        end=TiltEnd(word)
        modes=[];unit=[];cuts=[]
        for j in (2,5):
            for depth,ng in [(24,36),(48,72),(64,96)]:
                md=end.stable(j,depth,ng)
                cuts.append([j,depth,ng,float(j*j+md[0][0][1]/md[0][0][0])])
            modes.append(md)
            unit.append(end.field(j,md,1.,96,12))
        curvature=[]
        for j,v in zip((2,5),unit):
            g=v[2]*(j*j*v[3]/v[0]-v[4])
            curvature.append(max(np.max(abs(g)),np.max(abs(v[4]/v[0])),np.max(abs(j*j*v[3]/v[0]**2))))
        # Allow the two natural fields to use independent finite physical amplitudes.
        for budget2 in (4.,14.):
            targets=np.array([budget2,8.])/curvature
            for extra in (0,1):
                result=dict(case=idx,word=list(word),mode2JetBudget=budget2,extraHalfTurn=extra,
                            naturalCuts=cuts,unitJet=curvature,targetScale=targets.tolist())
                try:
                    chart=Chart(core,end,modes,targets,extra)
                    co,st=chart.seed()
                    result['LP']=int(st)
                    result['phaseArc']=chart.total
                    result['targetMoments']=chart.want.tolist()
                    if co is not None:
                        start=co.copy()
                        co,ret=chart.fit(co,32)
                        result['fifthFit']=ret
                        dense=chart.arrays(4801)['mom'][-1];D=dense[:,1:]
                        residual=dense@np.r_[1.,co]-chart.want
                        co+=np.linalg.lstsq(D,-residual,rcond=1e-12)[0]
                        data,check=chart.real(co,9601)
                        result['fineChart']=check
                        if data is not None:
                            bridge=tuple(a[...,::3] for a in data)
                            result['wholeBridge']=measure(bridge)
                            result['endRadiusError']=float(data[0][-1]-end.rj)
                            first=[];projected=[]
                            for i,j in enumerate((2,5)):
                                f=data[3][i,-1];fy=data[4][i,-1]*data[0][-1]
                                x=np.array([f,fy-j*j*f]);line=modes[i]
                                first.append(end.field(j,line,float(x@line[0][0]),96,1,real=x))
                                projected.append(end.field(j,line,float(x@line[0][0]),96,12))
                            result['genuineFirstCell']=measure(groups(*first))
                            result['projectedTwelve']=measure(groups(*projected))
                            np.savez_compressed(OUT/f'case{idx}_{budget2}_{extra}.npz',
                                seed=start,coeff=co,r=data[0],w=data[1],k=data[2],f=data[3],fp=data[4],
                                first=np.stack(first),projected=np.stack(projected))
                except (ValueError,FloatingPointError,RuntimeError) as exc:
                    result['domainFailure']=str(exc)
                rows.append(result)
                (OUT/'records.json').write_text(json.dumps(rows,allow_nan=False))
                b=result.get('wholeBridge',{});f=result.get('genuineFirstCell',{})
                info=dict(case=idx,budget=budget2,extraHalfTurn=extra,LP=result.get('LP'),
                          domainFailure=result.get('domainFailure'),fifthFit=result.get('fifthFit'),
                          fineChart=result.get('fineChart'),bridge=None if not b else b['finite'][3],
                          first=None if not f else f['finite'][3])
                print('PHASE_PHYSICAL_RECORD '+json.dumps(info,allow_nan=False),flush=True)
    print('ALL_PHASE_PHYSICAL_RECORDS '+str(len(rows)),flush=True)

if __name__=='__main__':
    main()
