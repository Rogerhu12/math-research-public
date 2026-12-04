"""Fit the two rotational metric functions of one actual registered world with exact two-by-two stretch intervals."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog


class Metric:
    def __init__(self,reference,knots):
        self.old=reference;self.L=reference.L;self.xh=reference.xh
        self.knots=np.asarray(knots)
        if self.knots[0]<=self.xh or self.knots[-1]>=1:raise ValueError('Both hard charts require a fixed open collar')
        t=np.r_[np.repeat(self.knots[0],5),self.knots,np.repeat(self.knots[-1],5)]
        self.B=BSpline(t,np.eye(len(t)-6)[:,3:-3],5,extrapolate=False)
        self.n=self.B.c.shape[1];self.co=np.zeros((2,self.n))
        self.rk=np.unique(np.r_[reference.rk,self.knots])

    def basis(self,x,order=0):return np.nan_to_num(self.B(x,nu=order))

    def fields(self,x):
        B=self.basis(x);D=self.basis(x,1);DD=self.basis(x,2)
        j=1+B@self.co[0];ratio=1+B@self.co[1];dj=D@self.co[0]
        dq=D@self.co[1];ddq=DD@self.co[1]
        p,v,mu=self.old.p(x)
        base=p*p;bp=2*self.L*p*v;bpp=2*self.L**2*(v*v-p*mu)
        Q=base*ratio;Qp=bp*ratio+base*dq;Qpp=bpp*ratio+2*bp*dq+base*ddq
        den=self.L**2*base
        k0=-(Qpp-(self.L*v/p)*Qp)/(2*den)
        K=j*k0-dj*Qp/(4*den)
        lam=self.L/np.sqrt(j*ratio);P=np.sqrt(Q);Ps=Qp/(2*P*lam)
        return j,ratio,P,lam,Ps,K

    def curvature_rows(self,x,axis):
        B=self.basis(x);Bp=self.basis(x,1);Bpp=self.basis(x,2)
        p,v,mu=self.old.p(x);L=self.L;p2=p*p;u=2*L*p*v;h=2*L**2*(v*v-p*mu)
        j,q,P,lam,vs,K=self.fields(x)
        if axis==0:
            dq=Bp@self.co[1];ddq=Bpp@self.co[1]
            Qp=u*q+p2*dq;Qpp=h*q+2*u*dq+p2*ddq
            base=-(Qpp-L*v/p*Qp)/(2*L*L*p2)
            D=base[:,None]*B-(Qp/(4*L*L*p2))[:,None]*Bp
        else:
            dj=Bp@self.co[0]
            W=u[:,None]*B+p2[:,None]*Bp
            DD=h[:,None]*B+2*u[:,None]*Bp+p2[:,None]*Bpp
            D=-(j/(2*L*L*p2))[:,None]*(DD-(L*v/p)[:,None]*W)-(dj/(4*L*L*p2))[:,None]*W
        return K-D@self.co[axis],D

    def travel(self,c,order=24):
        t,w=np.polynomial.legendre.leggauss(order);xs=self.rk[self.rk>=self.xh];dx=np.diff(xs)
        x=xs[:-1,None]+dx[:,None]*(1+t)/2
        _,_,p,lam,_,_=self.fields(x.ravel());p=p.reshape(x.shape);lam=lam.reshape(x.shape)
        if np.any(p<=abs(c)):raise ValueError('A through meridian has turned')
        mu=np.sqrt(1-(c/p)**2)
        ds=dx[:,None]*w*lam/2
        return float(np.sum(ds/mu)),float(np.sum(ds*c/(p*p*mu)))


class Sample:
    def __init__(self,metric,x,W):
        self.x=x;self.base=metric.old;P=metric.old.p(x)[0]
        T=W[1]/metric.L;U=W[2]/P[:,None]
        self.E=np.einsum('ni,ni->n',T,T);self.G=np.einsum('ni,ni->n',U,U)
        self.F=np.einsum('ni,ni->n',T,U);self.det=self.E*self.G-self.F**2
        self.B=metric.basis(x)
        if np.min(self.det)<=0:raise ValueError('A stored working material layout is singular')

    def report(self,metric):
        j=1+self.B@metric.co[0];q=1+self.B@metric.co[1]
        a=j*q*self.E;b=self.G/q;f=np.sqrt(j)*self.F
        m=(a+b)/2;d=np.hypot((a-b)/2,f)
        bad=abs(m-1)+d;i=np.argmax(bad)
        return dict(metric=float(bad[i]),material_x=float(self.x[i]),eigen=[float((m-d).min()),float((m+d).max())],
                    entries=[float(abs(a-1).max()),float(abs(f).max()),float(abs(b-1).max())],
                    rms=float(np.sqrt(np.mean((m-1)**2+d*d))))

    def window(self,metric,axis,e):
        l,h=1-e,1+e
        if not 0<l<1:return None
        E,G,F=self.E,self.G,self.F
        if axis==0:
            q=1+self.B@metric.co[1];v=G/q
            if np.min(v-l)<=1e-13 or np.min(h-v)<=1e-13:return None
            a=q*E-F*F/(v-l)
            if a.min()<=0:return None
            return l/a,h/(q*E+F*F/(h-v))
        j=1+self.B@metric.co[0];det=j*self.det
        if det.min()<l*l or det.max()>h*h:return None
        b=np.minimum(h+det/h,l+det/l)
        disc=b*b-4*j*E*G
        if disc.min()<0:return None
        s=b+np.sqrt(disc)
        return 2*G/s,s/(2*j*E)


def stage(metric,readings,axis,settings):
    nodes=np.unique(np.r_[np.linspace(metric.xh,1,settings['radial_certificate']),metric.rk])
    offset,C=metric.curvature_rows(nodes,axis)
    # The Gauss bound is checked on all proof nodes here and must still be enclosed between them.
    cap=settings['curvature_cap'];n=metric.n
    A=[C,-C];rhs=[cap-offset,cap+offset]
    # A sufficient lower bound on the complete through-meridian length, by tangency of z^-1/2.
    gx,gw=np.polynomial.legendre.leggauss(16);cuts=metric.rk[metric.rk>=metric.xh]
    x=(cuts[:-1,None]+np.diff(cuts)[:,None]*(1+gx)/2).ravel()
    mass=(np.diff(cuts)[:,None]*gw*metric.L/2).ravel()
    B=metric.basis(x);j=1+B@metric.co[0];q=1+B@metric.co[1]
    other=q if axis==0 else j
    s0=np.sum(mass/np.sqrt(j*q))
    grad=(-mass*other/(2*(j*q)**1.5))@B
    A.append(-grad[None]);rhs.append(np.array([s0-grad@metric.co[axis]-settings['minimum_free_length']]))
    # Smooth spatial coefficients rather than increasing the density of independent radial clocks.
    baseA=np.vstack(A);baseb=np.concatenate(rhs)
    maxc=settings['coefficient_limit'];cc=metric.co[axis].copy();start=max(s.report(metric)['metric'] for s in readings)
    def solve(e):
        win=[s.window(metric,axis,e) for s in readings]
        if any(w is None for w in win):return None
        local=cc.copy();rows=[];bounds=[];used=set()
        for it in range(55):
            worst=0.;fresh=[]
            for k,(s,(low,high)) in enumerate(zip(readings,win)):
                active=1+s.B@local
                # One directional extreme in each physical radial cell suffices for generation, with a full check each pass.
                bins=np.minimum((s.x*72).astype(int),71)
                for sig,diff,goal in ((-1,low-active,1-low),(1,active-high,high-1)):
                    worst=max(worst,float(diff.max()));order=np.argsort(-diff)
                    ix=order[np.unique(bins[order],return_index=True)[1]]
                    for i in ix[diff[ix]>2e-9]:
                        key=(k,int(i),sig)
                        if key not in used:
                            used.add(key);fresh.append((sig*s.B[i],goal[i]))
            if not fresh and worst>1e-7:return None
            if not fresh and np.max(baseA@local-baseb)<=1e-8:return local
            rows.extend(z[0] for z in fresh);bounds.extend(z[1] for z in fresh)
            ar=np.vstack([baseA,*rows]) if rows else baseA
            b=np.r_[baseb,bounds]
            # The L1 distance to the current complete clock chooses one representative of each feasible box.
            I=np.eye(n);Z=np.zeros((len(b),n))
            mat=np.vstack((np.hstack((ar,Z)),np.hstack((I,-I)),np.hstack((-I,-I))))
            ans=linprog(np.r_[np.zeros(n),np.ones(n)],A_ub=mat,b_ub=np.r_[b,cc,-cc],
                        bounds=[(-maxc,maxc)]*n+[(0,2*maxc)]*n,method='highs',
                        options=dict(primal_feasibility_tolerance=2e-9,dual_feasibility_tolerance=2e-9))
            if not ans.success:return None
            local=ans.x[:n]
        return None
    high=min(.95,start+.002);low=0.;found=solve(high)
    if found is None:return dict(axis=axis,start=start,status='no feasible trial on this interval')
    for _ in range(settings['bisections']):
        e=(low+high)/2;v=solve(e)
        if v is None:low=e
        else:found=v;high=e
    metric.co[axis]=found
    result=[s.report(metric) for s in readings]
    if max(a['metric'] for a in result)>high+2e-6:raise ValueError('Schur window failed the actual eigenvalue check')
    return dict(axis=axis,start=start,last_infeasible_or_unresolved=low,feasible=high,observed=result,
                controls=found.tolist(),through_length=metric.travel(0)[0],curvature_node_max=float(abs(metric.fields(nodes)[5]).max()))
