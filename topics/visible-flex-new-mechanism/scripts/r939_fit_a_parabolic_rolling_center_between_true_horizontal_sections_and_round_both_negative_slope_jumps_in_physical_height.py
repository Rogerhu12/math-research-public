"""Fit one whole angular bow between two actual center supports and retain the analytic throughout-height bounds."""
import numpy as np
from scipy.optimize import linprog
from numpy.polynomial.legendre import leggauss
import r939_invert_the_complete_polar_center_section_and_continue_the_native_waist_across_both_physical_splices as donor

def windows(left,right,L,r):
    d=right[0]-left[0];B=1/(2*r)
    lower=np.maximum.reduce([np.zeros_like(d),d-L*left[1],L*right[1]-d])
    lo=np.zeros_like(d);hi=B*L**2*(1+(d/L)**2)**1.5/2+.001
    for _ in range(55):
        m=(lo+hi)/2;good=2*m<B*L**2*np.hypot(1.,np.maximum(0.,abs(d)-m)/L)**3
        lo=np.where(good,m,lo);hi=np.where(good,hi,m)
    ce=(np.sqrt(left[5])+np.sqrt(right[5]))**2
    return lower,lo,ce

class HalfTurnBasis(donor.Basis):
    def __init__(self,lo,hi,spans,n):
        super().__init__(lo,hi,spans,n);self.na=n//2
    def mirror(self,j):return j%(self.n//2)

def fit(left,right,lo,hi,r,n,ngrid,ndense,half_turn=False):
    L=hi-lo;period=np.pi if half_turn else np.pi/2
    A=(HalfTurnBasis if half_turn else donor.Basis)(lo,hi,6,n)
    def layout(u):
        P=left.section(np.full_like(u,lo),u);Q=right.section(np.full_like(u,hi),u)
        l,h,c=windows(P,Q,L,r)
        return P,Q,l,h,c
    u=np.linspace(0,period,ngrid);P,Q,l,h,c=layout(u)
    j=np.argmin(h-l);data=dict(pointwise_window=float((h-l)[j]),angle=float(u[j]),
                               lower_at_worst=float(l[j]),upper_at_worst=float(h[j]))
    if h[j]-l[j]<=0:return None,data
    a=A.angle(u,0);dd=a+A.angle(u,2);one=np.ones(len(u))
    X=np.vstack((np.column_stack((-a,one)),np.column_stack((a,one)),np.column_stack((dd,one))))
    y=np.r_[-l,h,c]
    s=linprog(np.r_[np.zeros(A.na),-1.],A_ub=X,b_ub=y,bounds=[(None,None)]*(A.na+1),method='highs')
    if not s.success:raise ArithmeticError(s.message)
    b=s.x[:-1];v=np.linspace(0,period,ndense)
    P,Q,l,h,c=layout(v);Y=A.angle(v,0)@b;rad=Y+A.angle(v,2)@b
    d=Q[0]-P[0];qz=(2*Y/L**2)/np.hypot(1.,np.maximum(0.,abs(d)-Y)/L)**3
    sl=np.stack((Y-l,h-Y,c-rad))
    data.update(lp_slack=float(s.x[-1]),independent_slacks=sl.min(axis=1).tolist(),angles=v[np.argmin(sl,axis=1)].tolist(),
                maximum_signed_normal_acceleration=float(qz.max()),negative_jump_sizes=[
                    float((P[1]-(d-Y)/L).min()),float(((d+Y)/L-Q[1]).min())])
    return Bow(A,b,left,right,lo,hi),data

class Bow:
    def __init__(self,basis,c,left,right,z0,z1):
        self.A,self.c,self.left,self.right,self.z0,self.z1=basis,c,left,right,z0,z1
    def section(self,z,u,where=None):
        z,u=np.broadcast_arrays(z,u);L=self.z1-self.z0
        if where=='left':return self.left.section(z,u)
        if where=='right':return self.right.section(z,u)
        if where is None:
            l=z<=self.z0;r=z>=self.z1;i=~(l|r);H=np.empty((6,len(z)))
            for mask,name in ((l,'left'),(r,'right'),(i,'bridge')):
                if mask.any():H[:,mask]=self.section(z[mask],u[mask],name)
            return H
        angle,idx=np.unique(u,return_inverse=True)
        P=self.left.section(np.full_like(angle,self.z0),angle)[:,idx];Q=self.right.section(np.full_like(angle,self.z1),angle)[:,idx]
        x=(z-self.z0)/L;w=x*(1-x);D=Q-P
        b,bp,bpp=[self.A.angle(u,j)@self.c for j in range(3)]
        return np.stack((P[0]+x*D[0]-w*b,(D[0]-(1-2*x)*b)/L,2*b/L**2,
                         P[3]+x*D[3]-w*bp,(D[3]-(1-2*x)*bp)/L,P[5]+x*D[5]-w*(b+bpp)))
    def jump(self,which,u):
        s=self.z0 if which==0 else self.z1
        left='left' if which==0 else 'bridge';right='bridge' if which==0 else 'right'
        z=np.full_like(u,s)
        return self.section(z,u,right)[1]-self.section(z,u,left)[1]

class Rounded:
    def __init__(self,bow,eps,width,order=10):
        if min(width,1.)<=3*eps or bow.z1-bow.z0<=4*width:raise ValueError('Disjoint physical smoothing collars required')
        self.b=bow;self.eps=eps;self.width=width;self.gauss=leggauss(order)
    @staticmethod
    def kernel(y):return (315/256)*np.maximum(0.,1-y*y)**4
    def convolve(self,z,u,plane,which):
        e=self.eps;n,w=self.gauss;g=(z-plane)/e
        split=np.clip(g,-1,1);H=np.zeros((6,len(z)))
        # Positive measure integration on each true side; the distributional jump acts only in the zz component.
        for l,r,name in ((-np.ones_like(z),split,'bridge' if which==0 else 'right'),
                         (split,np.ones_like(z),'left' if which==0 else 'bridge')):
            ok=r>l
            if not ok.any():continue
            v=(r[ok]+l[ok])[:,None]/2+(r[ok]-l[ok])[:,None]*n/2
            ww=self.kernel(v)*w*(r[ok]-l[ok])[:,None]/2
            uu=np.broadcast_to(u[ok,None],v.shape)
            V=self.b.section((z[ok,None]-e*v).ravel(),uu.ravel(),name).reshape(6,len(v),len(n))
            H[:,ok]+=np.einsum('kij,ij->ki',V,ww)
        crossing=abs(g)<1
        if crossing.any():H[2,crossing]+=self.kernel(g[crossing])*self.b.jump(which,u[crossing])/e
        return H
    def section(self,z,u):
        V=self.b.section(z,u);w=self.width
        for idx,s in enumerate((self.b.z0,self.b.z1)):
            d=z-s;take=abs(d)<w
            if not take.any():continue
            x=np.clip((abs(d[take])-2*self.eps)/(w-2*self.eps),0,1)
            t=1-x**3*(10+x*(-15+6*x));dx=np.sign(d[take])/(w-2*self.eps)
            tp=-30*x*x*(1-x)**2*dx;tpp=-60*x*(1-x)*(1-2*x)*dx*dx
            D=self.convolve(z[take],u[take],s,idx)-V[:,take];W=V[:,take]+t*D
            W[1]+=tp*D[0];W[2]+=2*tp*D[1]+tpp*D[0];W[4]+=tp*D[3];V[:,take]=W
        return V
