"""Close every vertical section by interpolating two ordered planar turning fields on the same true rims."""
import numpy as np
from scipy.special import logsumexp
from numpy.polynomial.legendre import leggauss
import r938_construct_nonconvex_wide_meridians_at_one_common_physical_length_from_the_two_true_hard_graphs as G
from r938_bound_the_complete_wide_surface_by_an_origin_ball_with_a_positive_horizontal_radius_and_two_unchanged_hard_rims import cartesian

def constant(x):
    return np.stack((x,np.zeros_like(x),np.zeros_like(x)))

def apply(a,value,first,second):
    return np.stack((value,first*a[1],first*a[2]+second*a[1]**2/2))

def unit(s):
    w=1+s[0]**2
    return apply(s,s[0]/np.sqrt(w),w**-1.5,-3*s[0]*w**-2.5)

def tangent(v):
    w=1-v[0]**2
    if np.min(w)<=0:raise ValueError('The vertical section ceases to be a graph')
    return apply(v,v[0]/np.sqrt(w),w**-1.5,3*v[0]*w**-2.5)

def curvature(p,q):
    a=p[0];w=1+a*a
    return G.us(q,apply(p,w**-1.5,-3*a*w**-2.5,(12*a*a-3)*w**-3.5))

def softmax(rows,tau):
    f=np.stack(rows)
    z=logsumexp(f[:,0]/tau,axis=0);weights=np.exp(f[:,0]/tau-z)
    v=(weights*f[:,1]).sum(axis=0)
    return np.stack((tau*z,v,(weights*(f[:,2]+(f[:,1]-v)**2/(2*tau))).sum(axis=0)))

class Sections:
    def __init__(self,P,Q,n,turn,margin,limit,smooth,center,order,nonmirror=0):
        self.P=P;self.Q=Q;self.n=n;self.turn=turn;self.margin=margin;self.limit=limit
        self.smooth=smooth;self.center=center;self.nonmirror=nonmirror
        self.y,self.w=leggauss(order);self.y=(self.y+1)/2;self.w/=2
        self.cache={};self.report={}
        if not 0<=center<1 or not 0<limit<1 or not 0<margin<turn or smooth<=0:raise ValueError('Invalid curvature window')
    def data(self,phi):
        key=phi.tobytes()
        if key in self.cache:return self.cache[key]
        Z,R,p,k,_=self.P.read(phi);Y,S,q,h,_=self.Q.read(phi);D=Y-Z;n=self.n
        if D[0].min()<=0:raise ValueError('The two full rims cross in height')
        first=unit(p);last=unit(q);a=first+G.us(D,curvature(p,k))/n;b=last-G.us(D,curvature(q,h))/n
        eps=self.smooth;vmax=constant(np.full_like(phi,self.limit))
        extra=np.stack((np.sin(2*phi)**2,2*np.sin(4*phi),4*np.cos(4*phi)))*self.nonmirror
        bound=constant(np.full_like(phi,self.turn))+extra;d=G.us(D,bound-constant(np.full_like(phi,self.margin)))/n
        low=[first,a];high=[first,a];middle=[first,a]
        for i in range(2,n-1):
            low.append(softmax((-vmax,a-(i-1)*d,b-(n-1-i)*d),eps))
            high.append(-softmax((-vmax,-a-(i-1)*d,-b-(n-1-i)*d),eps))
            s=(i-1)/(n-2);middle.append((1-s)*a+s*b)
        A=np.stack([*low,b,last],axis=1);B=np.stack([*high,b,last],axis=1);M=np.stack([*middle,b,last],axis=1)
        A=(1-self.center)*A+self.center*M;B=(1-self.center)*B+self.center*M
        gap=B-A;inside=gap[0,2:-2]
        signed=float(inside.min())
        maxv=float(max(np.max(abs(A[0])),np.max(abs(B[0]))))
        maxcurve=float(max(np.max(n*abs(np.diff(A[0],axis=0))/D[0]),np.max(n*abs(np.diff(B[0],axis=0))/D[0])))
        if min(signed,1-maxv)<=0:raise ValueError('The ordered velocity interval closes: '+str((signed,maxv)))
        relative=np.maximum(np.max(n*abs(np.diff(A[0],axis=0))/D[0],axis=0),np.max(n*abs(np.diff(B[0],axis=0))/D[0],axis=0))-bound[0]
        if float(relative.max())>5e-11:raise ValueError('No permitted end turning control: '+str(float(relative.max())))
        slope=G.us(S-R,G.ui(D))
        basis=G.basis(self.y,n);V=np.einsum('ij,ajk->aik',basis,A);H=np.einsum('ij,ajk->aik',basis,gap)
        def integ(mu):
            t=V[0]+mu*H[0]
            return self.w@(t/np.sqrt(1-t*t))
        bot=slope[0]-integ(0);top=integ(1)-slope[0]
        if min(bot.min(),top.min())<=0:raise ValueError('The horizontal displacement is outside the available curvature interval: '+str((bot.min(),top.min())))
        lo=np.zeros_like(phi);hi=np.ones_like(phi)
        for _ in range(49):
            mid=(lo+hi)/2;above=integ(mid)>slope[0];lo=np.where(above,lo,mid);hi=np.where(above,mid,hi)
        mu=(lo+hi)/2;g=V[0]+mu*H[0];der=(1-g*g)**-1.5;d2=3*g*(1-g*g)**-2.5
        trans=self.w@(H[0]*der);g1=V[1]+mu*H[1];m1=(slope[1]-self.w@(g1*der))/trans
        full1=g1+H[0]*m1
        g2=V[2]+mu*H[2]+m1*H[1]
        m2=(slope[2]-self.w@(g2*der+d2*full1**2/2))/trans
        mujet=np.stack((mu,m1,m2));C=A+G.us(gap,mujet[:,None,:])
        result=dict(Z=Z,R=R,D=D,C=C,mu=mu,room=[float(bot.min()),float(top.min())],
                    residual=float(np.max(abs(integ(mu)-slope[0]))),maxv=maxv,turn_control=maxcurve,
                    transversality=float(trans.min()),turn_excess=float(relative.max()))
        self.cache[key]=result
        return result
    def evaluated(self,x,phi):
        d=self.data(phi);C=d['C'];D=d['D'];n=self.n;x,p=np.broadcast_arrays(x,phi)
        def at(y,order=0):
            return np.einsum('...j,aj...->a...',G.basis(y,n,order),C)
        # Partial integrals and the full terminal equation use the same smooth mathematical integrand.
        y=x[:,None]*self.y;B=G.basis(y,n)
        vq=np.einsum('nqj,ajn->aqn',B,C);integral=x*np.einsum('q,aqn->an',self.w,tangent(vq))
        v=at(x);vx=at(x,1);g=tangent(v);R=d['R']+G.us(D,integral);rx=G.us(D,g)
        rxx=D[0]*vx[0]*(1-v[0]**2)**-1.5
        r=np.stack((R[0],rx[0],R[1],rxx,rx[1],2*R[2]))
        z=d['Z']+x*D;er=np.column_stack((np.cos(phi),np.sin(phi),np.zeros_like(phi)));et=np.column_stack((-er[:,1],er[:,0],er[:,2]))
        f=cartesian(r,er,et)
        f[:,:,2]=np.stack((z[0],D[0],z[1],np.zeros_like(x),D[1],2*z[2]))
        return f
    def tensor(self,x,u):
        return np.stack([self.evaluated(np.full_like(u,t),u) for t in x],axis=1)
    def clear(self):self.cache.clear();self.P.cache.clear();self.Q.cache.clear()
