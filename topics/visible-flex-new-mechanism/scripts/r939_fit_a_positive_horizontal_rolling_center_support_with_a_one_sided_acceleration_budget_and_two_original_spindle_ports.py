"""Fit center supports in a tensor product of positive fifth/cubic spline bases.

An exact control-box sufficient test applies to every height and normal angle of
the finite fitted net. The numerical LP and the exact hard-collar reattachment
are reported separately. No assumed origin-centered normal is used.
"""
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.linalg import block_diag
import r939_locate_the_two_true_rolling_center_circles_of_the_wide_negative_shoulder_and_the_widening_polar_disk_and_bound_their_allowed_support_acceleration as ports
PER=2*np.pi

class Basis:
    def __init__(self,z0,z1,spans,n):
        self.z0=z0;self.z1=z1;self.span=z1-z0;self.n=n;self.du=PER/n
        self.t=np.r_[[0.]*6,np.linspace(0,1,spans+1)[1:-1],[1.]*6]
        self.nr=len(self.t)-6;self.na=n//4+1
        self.rad=BSpline(self.t,np.eye(self.nr),5)
        self.greville=np.array([self.t[i+1:i+6].mean() for i in range(self.nr)])
        self.zg=z0+self.greville*self.span
        D=np.diff(np.eye(self.nr),axis=0)*5/((self.t[6:-1]-self.t[1:-6])*self.span)[:,None]
        self.D1=D;self.D2=4*np.diff(D,axis=0)/((self.t[6:-2]-self.t[2:-6])*self.span)[:,None]
    def mirror(self,j):
        a=j%(self.n//2);return np.minimum(a,self.n//2-a)
    def angle(self,u,k):
        u=np.asarray(u);y=(u%PER)/self.du;j=np.floor(y).astype(int);v=y-j
        if k==0:K=np.stack(((1-v)**3,3*v**3-6*v**2+4,-3*v**3+3*v**2+3*v+1,v**3),axis=1)/6
        elif k==1:K=np.stack((-(1-v)**2/2,1.5*v*v-2*v,-1.5*v*v+v+.5,v*v/2),axis=1)/self.du
        else:K=np.stack((1-v,3*v-2,1-3*v,v),axis=1)/self.du**2
        ids=self.mirror(j[:,None]+np.arange(-1,3));row=np.broadcast_to(np.arange(len(u))[:,None],ids.shape)
        return sp.csr_matrix((K.ravel(),(row.ravel(),ids.ravel())),shape=(len(u),self.na)).toarray()
    def radius_controls(self):
        I=np.eye(self.na);rows=[]
        for k in range(self.n//4):
            a,b,c,d=I[self.mirror(k+np.arange(-1,3))]
            L=(a-2*b+c)/self.du**2;R=(b-2*c+d)/self.du**2
            rows.extend(((a+4*b+c)/6+L,(2*b+c)/3+(2*L+R)/3,(b+2*c)/3+(L+2*R)/3,(b+4*c+d)/6+R))
        return np.array(rows)
    def evaluate(self,C,z,u):
        x=(np.asarray(z)-self.z0)/self.span;r=[self.rad(x,j)@C/self.span**j for j in range(3)]
        a=[self.angle(u,j) for j in range(3)];s=lambda y,w:np.sum(y*w,axis=1)
        h=s(r[0],a[0]);return np.stack((h,s(r[1],a[0]),s(r[2],a[0]),s(r[0],a[1]),s(r[1],a[1]),h+s(r[0],a[2])))
    def allowable(self,C):
        v=self.D1@C
        lower=np.zeros_like(v);upper=np.zeros_like(v)
        factors=np.full((self.nr-2,self.na),np.inf)
        for t in np.unique(self.t)[:-1]:
            k=np.searchsorted(self.t,t,side='right')-1
            # Degree four/three coefficient neighbors are indexed on the respective trimmed knot vectors.
            a=np.arange(k-5,k);b=np.arange(k-5,k-1)
            for j in range(self.n//4):
                ids=np.unique(self.mirror(j+np.arange(-1,3)));q=v[np.ix_(a,ids)]
                sl=.88*max(0.,q.min()) if q.min()>0 else .88*min(0.,q.max())
                if sl>0:lower[np.ix_(a,ids)]=np.maximum(lower[np.ix_(a,ids)],sl)
                if sl<0:upper[np.ix_(a,ids)]=np.minimum(upper[np.ix_(a,ids)],sl)
                factors[np.ix_(b,ids)]=np.minimum(factors[np.ix_(b,ids)],(1+sl**2)**1.5)
        if not np.isfinite(factors).all():raise ValueError('Incomplete derivative control support coverage')
        return lower,upper,factors

def fit(B,left,right,r,outer_ball,slab,angular_samples):
    u=np.linspace(0,np.pi/2,angular_samples);A=B.angle(u,0)
    L=left.section(np.full_like(u,B.z0),u);R=right.section(np.full_like(u,B.z1),u)
    if max(abs(B.zg))>=outer_ball-r:raise ValueError('No compact origin budget for the center sections')
    nr,na=B.nr,B.na;nc=nr*na;I=sp.eye(na)
    T1=sp.kron(B.D1,I,format='csr');T2=sp.kron(B.D2,I,format='csr')
    floor=sp.kron(sp.eye(nr),B.radius_controls(),format='csr')
    cap=np.repeat(np.sqrt((outer_ball-r)**2-B.zg**2),na)
    ysupport=sp.kron(sp.eye(nr),B.angle(np.array([np.pi/2]),0),format='csr')
    sides=[];target=[];smooth=[]
    for ix,src in ((0.,L),(1.,R)):
        for j in range(3):
            q=sp.kron(B.rad(ix,j)[None,:]/B.span**j,A,format='csr')
            sides.append(q);target.append(src[j])
            smooth.append(np.full(len(u),[.0003,.032,1.6][j]))
    side=sp.vstack(sides);target=np.concatenate(target);scale=np.concatenate(smooth)
    cost=np.r_[np.zeros(nc),1.,.015]
    bounds=[(.002,float(z)) for z in cap]+[(0,None),(0,None)]
    history=[];C=None
    for step in range(2):
        if C is None:lo=hi=np.zeros((nr-1,na));fac=np.ones((nr-2,na))
        else:lo,hi,fac=B.allowable(C)
        mats=[];rhs=[]
        def add(M,v,err=0.,acc=0.):
            n=M.shape[0];mats.append(sp.hstack((M,sp.csr_matrix(np.broadcast_to(err,(n,))[:,None]),sp.csr_matrix(np.broadcast_to(acc,(n,))[:,None]))))
            rhs.append(np.broadcast_to(v,(n,)))
        add(-floor,-.003);add(ysupport,slab-r)
        add(side,target,-scale);add(-side,-target,-scale)
        add(T2,0.,0.,-fac.ravel());add(T2,fac.ravel()/(2*r))
        l=lo.ravel()>0;h=hi.ravel()<0
        if l.any():add(-T1[l],-lo.ravel()[l])
        if h.any():add(T1[h],hi.ravel()[h])
        # A global small curvature floor for the parametric center avoids a numerically violent
        # negative corner. Its outward parallel would still be regular without this optional lower budget.
        add(-T2,32.)
        res=linprog(cost,A_ub=sp.vstack(mats,format='csr'),b_ub=np.concatenate(rhs),bounds=bounds,method='highs')
        if not res.success:
            if C is None:raise ArithmeticError(f'Center dimensioning LP: {res.message}')
            break
        C=res.x[:nc].reshape(nr,na)
        discrepancies=[]
        for j,q in enumerate(sides):discrepancies.append(float(np.max(abs(q@C.ravel()-np.split(target,6)[j]))))
        history.append(dict(pass_number=step,endpoint_cost=float(res.x[-2]),one_sided_bound=float(res.x[-1]),source_differences=discrepancies,
                            measured_linear_violation=float(np.max(sp.vstack(mats,format='csr')@res.x-np.concatenate(rhs)))))
    return C,dict(passes=history,radial_controls=nr,angular_controls=na,
           scalar_window=ports.support_window(L,R,B.span,r),control_minimum_radius=float(np.min(floor@C.ravel())),
           endpoint_minimum_horizontal_radius=[float(L[5].min()),float(R[5].min())])
