"""Distribute the actual tilt derivative of the R1573 finite polar cap.

The true positive continuation joins the same unscaled (2,5) Hermite cap
at X=-.8. All angular Cauchy lines use the same physical radial control.
"""
from pathlib import Path
import json

import numpy as np
from scipy.integrate import cumulative_simpson, solve_ivp
from scipy.interpolate import BSpline
from scipy.optimize import Bounds, LinearConstraint, linprog, minimize
from numba import njit

from hermite25_right_bridge import A, AA, Core, ORDER, price, radius_ode
from alternating_physical_tail import step

OUT=Path("distributed_cap_native")
OUT.mkdir(exist_ok=True)
XEND=-.8
X0=.013
M=np.array([4.,25.])


class Hard:
    def __init__(self):
        core=Core()
        so=solve_ivp(radius_ode,(0.,-1.12),[1.,1.],method="DOP853",
                     rtol=1e-13,atol=2e-15,dense_output=True)
        assert so.success
        self.rs=so.sol
        rr,rx=so.sol(XEND)
        self.b=core.scale*rr
        self.gamma=core.gamma
        self.q=rx/rr
        self.w=core.gamma*np.exp(-2*AA*XEND)*rx
        self.nu=self.w/np.hypot(1.,self.w)
        self.k=np.array([AA-2*XEND,AA-5*XEND+1/XEND])/self.q
        self.f=np.array([np.exp(AA*XEND-XEND**2),XEND*np.exp(AA*XEND-2.5*XEND**2)])
        def extend(y,z):
            x,q=z
            return np.array([1.,2*AA*q+x*x-A-q*q])/q
        s=solve_ivp(extend,(0.,np.log(.87)),[XEND,self.q],method="DOP853",
                    rtol=1e-13,atol=2e-15,dense_output=True)
        assert s.success
        self.ext=s.sol

    def density(self,x):
        # d(nu)/dx of the true positive continuation near x=1.
        z,q=self.ext(np.log(np.maximum(x,.87)))
        raw,v=self.rs(z)
        w=self.gamma*np.exp(-2*AA*z)*v
        nu=w/np.hypot(1.,w)
        return nu*(1-nu*nu)*(z*z-A)/(q*q*np.maximum(x,.87))


@njit(cache=True)
def slopes(x,H,dH):
    # H=d(log w)/dx. Evolve the two Riccati values, the two log amplitudes,
    # and their exact first variations at the four RK stages.
    n=len(x)
    p=dH.shape[1]
    state=np.zeros((2,p+2))
    state[0,0]=2.
    state[1,0]=5.
    record=np.empty(((n+1)//2,2,2))
    record[0,:,:]=state[:,:2]
    for i in range(0,n-2,2):
        dt=x[i+2]-x[i]
        base=state.copy()
        total=np.zeros_like(base)
        delta=np.zeros_like(base)
        for stage in range(4):
            k=i+(0 if stage==0 else 2 if stage==3 else 1)
            v=base if stage==0 else base+dt*(1. if stage==3 else .5)*delta
            for j in range(2):
                m=4. if j==0 else 25.
                s=v[j,0]
                fac=(1.-2*s)/x[k]-H[k]
                delta[j,0]=(s-s*s)/x[k]+(m-s)*H[k]
                delta[j,1]=s/x[k]
                for l in range(p):
                    delta[j,2+l]=fac*v[j,2+l]+(m-s)*dH[k,l]
            total+=(1. if stage==0 or stage==3 else 2.)*delta
        state=base+dt*total/6.
        record[(i+2)//2,:,:]=state[:,:2]
    return record,state[:,2:]


def integral(a,x):
    return cumulative_simpson(a,x=x,axis=0,initial=0.)


class Partition:
    def __init__(self,hard,n,db,nx):
        self.hard=hard
        self.x=np.linspace(X0,1.,nx)
        x=self.x
        self.c=hard.nu*db/hard.b
        q=self.c*hard.b
        h0=q/(1+(q*x)**2)**1.5
        end_weight=step((x-.943)/.031)[0]
        start_weight=1-step((x-.031)/.030)[0]
        floor=hard.nu*.00005
        baseline=floor+(h0-floor)*start_weight
        baseline=(1-end_weight)*baseline+end_weight*hard.density(x)
        gate=step((x-.032)/.033)[0]*(1-step((x-.925)/.046)[0])
        deg=3
        knots=np.r_[np.full(deg,X0), np.linspace(X0,1.,n-deg+1),np.ones(deg)]
        B=BSpline.design_matrix(x,knots,deg).toarray()*gate[:,None]
        P=integral(B,x)
        nu0=q*X0/np.hypot(1.,q*X0)
        self.primitive=nu0+integral(baseline,x)
        mass=hard.nu-self.primitive[-1]
        assert mass>0 and np.all(P[-1]>0)
        self.h=baseline
        self.B=B*(mass/P[-1])[None,:]
        self.P=P*(mass/P[-1])[None,:]
        self.cache=(None,None)

    def fields(self,c):
        nu=self.primitive+self.P@c
        h=self.h+self.B@c
        den=nu*(1-nu*nu)
        H=h/den
        dH=(self.B-H[:,None]*(1-3*nu[:,None]**2)*self.P)/den[:,None]
        return nu,h,H,dH

    def eval(self,c):
        prev,val=self.cache
        if prev is not None and np.array_equal(c,prev):
            return val
        nu,h,H,dH=self.fields(c)
        if np.min(nu)<=0 or np.max(nu)>=1:raise ValueError("nonpositive polar chart")
        rec,J=slopes(self.x,H,dH)
        end=rec[-1,:,0]
        ret=(end-self.hard.k,J,rec)
        self.cache=c.copy(),ret
        return ret

    def optimize(self,maxC,lim):
        n=self.B.shape[1]
        idx=slice(None,None,6)
        U=self.B[idx];r=maxC*self.hard.b-self.h[idx]
        m=self.x[np.argmax(self.B,axis=0)]
        # Choose a genuine feasible positive density close to the old impulse.
        lp=linprog((m-.72)**2,A_ub=U,b_ub=r,A_eq=np.ones((1,n)),
                   b_eq=[1.],bounds=[(0.,1.)]*n,method="highs")
        if not lp.success:return None,dict(seedStatus=int(lp.status))
        def obj(c):
            res,J,_=self.eval(c)
            return .5*float(res@res),res@J
        cc=[LinearConstraint(U,-np.inf,r),LinearConstraint(np.ones((1,n)),1.,1.)]
        fit=minimize(obj,lp.x,jac=True,method="SLSQP",bounds=Bounds(np.zeros(n),np.ones(n)),
                     constraints=cc,options=dict(maxiter=lim,ftol=3e-15))
        res=self.eval(fit.x)[0]
        return fit.x,dict(seedStatus=0,steps=int(fit.nit),status=int(fit.status),
                          residual=res.tolist(),sum=float(sum(fit.x)))

    def true(self,c):
        nu,h,H,dH=self.fields(c)
        resid,J,rec=self.eval(c)
        u=self.x[::2]
        f=np.exp(rec[:,:,1]-rec[-1,:,1])*self.hard.f[None,:]
        r=u*self.hard.b
        fp=f*rec[:,:,0]/r[:,None]
        # Add the entire interior to the actual finite polar cap. At x=0 the
        # actual Cartesian curvature and metric follow separately from its jets.
        ci=f[0]/r[0]**ORDER
        rr=r[0]*np.linspace(.001,1.,81)[:-1]
        ff=ci[:,None]*rr[None,:]**ORDER[:,None]
        data=(np.r_[rr,r],np.r_[self.c*rr,nu[::2]/np.sqrt(1-nu[::2]**2)],
              np.r_[1/rr,H[::2]/self.hard.b],np.column_stack([ff,f.T]),
              np.column_stack([ff*ORDER[:,None]/rr,fp.T]))
        kappa1=h/self.hard.b
        kappa2=nu/(self.hard.b*self.x)
        finite=[]
        for eps,weights in [(0.,(1.,1.)),(.000025,(1.,1.)),(.003,(1.,1.)),(-.003,(1.,1.)),
                            (.025,(1.,0.)),(.025,(0.,1.)),(.025,(1.,1.)),(-.025,(1.,1.))]:
            p=price(data,eps,weights,72)
            pole=self.c+2*abs(eps*weights[0]*ci[0])
            p.update(poleC=float(pole),poleGram=[0.,0.,0.],C=max(float(pole),p['C']))
            finite.append(p)
        return dict(residual=resid.tolist(),Cref=float(max(self.c,kappa1.max(),kappa2.max())),
                    minKref=float(min(self.c**2,(kappa1*kappa2).min())),
                    outerNuError=float(nu[-1]-self.hard.nu),
                    fpp=np.max(abs(data[2]*(M[:,None]*data[3]/data[0]-data[4])),axis=1).tolist(),
                    finite=finite),data


def main():
    hard=Hard()
    rows=[]
    for n in (7,13,21):
        for db in (.04,.35):
            coarse=Partition(hard,n,db,701)
            fine=Partition(hard,n,db,2401)
            for cmax in (4.,8.,24.,120.):
                row=dict(n=n,db=db,Ctarget=cmax,rb=hard.b,wb=hard.w,target=hard.k.tolist())
                c,res=coarse.optimize(cmax,90)
                row["fit"]=res
                if c is not None:
                    audit,data=fine.true(c)
                    row["audit"]=audit
                    np.savez_compressed(OUT/f'density_{n}_{db}_{cmax}.npz',
                                        coefficients=c,r=data[0],w=data[1],k=data[2],f=data[3],fp=data[4])
                rows.append(row)
                (OUT/"receipts.json").write_text(json.dumps(rows,allow_nan=False))
                a=row.get("audit",{})
                summary={k:row[k] for k in ("n","db","Ctarget","fit")}
                if a:summary.update(fine=a["residual"],C=a["Cref"],fpp=a["fpp"],finite=a["finite"][2])
                print("SMOOTH_POLE "+json.dumps(summary,allow_nan=False),flush=True)
    print("ALL_SMOOTH_POLE "+str(len(rows)),flush=True)


if __name__=="__main__":
    main()
