"""Define one arclength warp with a short nonpositive-curvature taper, flat segment and a single positive region."""
from math import comb
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import linprog


class SingleTurn:
    def __init__(self,data,length,flat,taper,core_collar):
        self.ends=np.asarray(data,dtype=float);self.length=float(length);self.flat=float(flat);self.taper=float(taper);self.core_collar=float(core_collar)
        (p0,v0,k0),(p1,v1,k1)=self.ends
        if not (p0>p1>0 and k0<0<k1 and v0>0>v1 and 0<taper<flat<length-core_collar<length):raise ValueError('Inconsistent fixed polar boundary values')
        self.a0=-p0*k0;self.rk=np.sqrt(k1);self.start=flat;self.stop=length-core_collar
        self.pf,self.vf,_=self.early(np.array([self.start]));self.pf=float(self.pf[0]);self.vf=float(self.vf[0])
        pp,vv,aa=self.receiving(np.array([self.stop]));self.pc=float(pp[0]);self.vc=float(vv[0]);self.ac=float(aa[0])
        beta=np.zeros(10);h=self.stop-self.start;n=len(beta)-1
        beta[0:2]=0;beta[-1]=self.ac;beta[-2]=self.ac+k1*self.vc*h/n
        mass=np.full(len(beta),h/(n+1));moment=h*h*(n+1-np.arange(n+1))/((n+1)*(n+2))
        free=np.arange(2,n-1)
        D=np.stack((mass,moment));target=np.array([self.vc-self.vf,self.pc-self.pf-h*self.vf])-D@beta
        # Keep acceleration nonpositive on the entire middle by the Bernstein convex-hull property.
        # Minimize its maximum magnitude; a small neighboring-difference objective regularizes the feasible profile.
        m=len(free);u=np.eye(m);rows=[];rhs=[]
        for j in range(m):
            rows.append(np.r_[-u[j],-1.,np.zeros(m+1)]);rhs.append(0.)
        S=np.zeros((n+1,m));S[free]=np.eye(m)
        for j in range(m+1):
            i=j+1
            for sign in (-1.,1.):
                v=-np.eye(m+1)[j]
                rows.append(np.r_[sign*(S[i+1]-S[i]),0.,v]);rhs.append(-sign*(beta[i+1]-beta[i]))
        res=linprog(np.r_[np.zeros(m),1.,np.full(m+1,.02)],A_ub=np.array(rows),b_ub=rhs,
            A_eq=np.c_[D[:,free],np.zeros((2,m+2))],b_eq=target,
            bounds=[(None,0.)]*m+[(0.,None)]*(m+2),method='highs')
        if not res.success:raise ValueError('No convex one-turn radius on these physical spans: '+str(res.message))
        beta[free]=res.x[:m]
        positive=free[beta[free]<-1e-4]
        if len(positive)<2:raise ValueError('Degenerate acceleration moment pair')
        pivot=positive[[0,-1]];rhs=np.array([self.vc-self.vf,self.pc-self.pf-h*self.vf])
        mask=np.ones(n+1,dtype=bool);mask[pivot]=False
        beta[pivot]=np.linalg.solve(D[:,pivot],rhs-D[:,mask]@beta[mask])
        if np.max(beta)>2e-13:raise ArithmeticError('The restored acceleration lost its nonpositive middle')
        self.pivot=pivot;self.coeff=beta;self.acc=BPoly(beta[:,None],[self.start,self.stop])
        self.vel=self.acc.antiderivative();self.dis=self.vel.antiderivative()
        # Updates use antiderivatives measured from the start; the two selected coefficients also define the exact real endpoint restoration.
        self.sbreaks=np.array([0.,self.taper,self.start,self.stop,self.length])
        self.root_spectral_bound=max(-float(beta.min())/min(self.pf,self.pc),abs(k0),abs(k1))

    def early(self,s):
        d=self.taper;p0,v0,_=self.ends[0]
        x=np.clip(np.asarray(s)/d,0.,1.);r=np.maximum(np.asarray(s)-d,0.)
        a=self.a0*(1-x)**4
        v=v0+self.a0*d*(1-(1-x)**5)/5
        p=p0+v0*d*x+self.a0*d*d*(x+( (1-x)**6-1)/6)/5+v*r
        return p,v,a

    def receiving(self,s):
        p,v,k=self.ends[1];d=np.asarray(s)-self.length;z=np.sqrt(k)*d
        pos=p*np.cos(z)+v*np.sin(z)/np.sqrt(k)
        vel=-p*np.sqrt(k)*np.sin(z)+v*np.cos(z)
        return pos,vel,-k*pos

    def middle(self,s):
        s=np.asarray(s);h=s-self.start
        return (self.pf+h*self.vf+self.dis(s)-self.dis(self.start)-h*self.vel(self.start),
                self.vf+self.vel(s)-self.vel(self.start),self.acc(s))

    def field(self,s):
        x=np.atleast_1d(np.asarray(s));shape=x.shape;q=x.ravel()
        if q.min()<-1e-11 or q.max()>self.length+1e-11:raise ValueError('Outside the new material radius')
        out=np.empty((3,len(q)))
        for mask,fun in [(q<=self.start,self.early),((q>self.start)&(q<self.stop),self.middle),(q>=self.stop,self.receiving)]:
            if np.any(mask):out[:,mask]=fun(q[mask])
        return out.reshape((3,)+shape)

    def report(self):
        (p,v,a)=self.middle(np.array([self.stop]));target=self.receiving(np.array([self.stop]))
        return dict(length=self.length,taper=self.taper,flat_end=self.start,right_spherical_collar=self.core_collar,
                    left=list(self.ends[0]),right=list(self.ends[1]),flat_radius=self.pf,flat_slope=self.vf,
                    acceleration_bernstein=self.coeff.tolist(),restored_pivots=self.pivot.tolist(),
                    right_collar_join_max=float(max(np.max(abs(q-b)) for q,b in zip((p,v,a),target,strict=True))),
                    maximum_middle_acceleration=float(np.max(self.coeff)),curvature_absolute_upper=self.root_spectral_bound)
