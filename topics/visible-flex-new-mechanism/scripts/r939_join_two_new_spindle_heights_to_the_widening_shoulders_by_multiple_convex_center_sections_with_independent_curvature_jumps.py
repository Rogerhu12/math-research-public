"""Ordered rolling-center sections with two new cap heights and independent smooth curvature turns."""
from functools import lru_cache
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
import r939_fit_positive_minkowski_sections_of_the_inner_parallel_body_under_a_single_upper_turning_bound as cm

hard=cm.center.hard
PER=2*np.pi

class PolarCenter:
    def __init__(self,cap,r):
        self.cap=cap
        self.r=r

    def section(self,Z,u):
        Z,u=np.broadcast_arrays(Z,u)
        cap=self.cap
        b=cap.b
        c,s=np.cos(u),np.sin(u)
        low=np.sqrt(np.maximum(0.,1-cap.h**2/np.maximum(c*c,1e-30)))
        high=np.ones_like(low)
        if (Z<=cap.H-b).any() or (Z>=cap.H-self.r).any():
            raise ValueError('Requested upper center height lies outside the regular branch')
        for _ in range(54):
            m=(low+high)*.5
            nh=np.sqrt((1-m)*(1+m))
            d=np.sqrt(np.maximum(1e-30,1-(nh*c)**2))
            cv=np.sqrt(np.maximum(0.,1-(nh*c/cap.h)**2))
            value=cap.H-b+m*(b*cv/d-self.r)
            low=np.where(value<Z,m,low)
            high=np.where(value>=Z,m,high)
        m=(low+high)*.5
        nh=np.sqrt((1-m)*(1+m))
        sv=nh*c/cap.h
        cv=np.sqrt(np.maximum(0.,1-sv*sv))
        d=np.sqrt(1-(nh*c)**2)
        native=np.arctan2(cv*nh*s/d,sv)
        V,z,p,j=cm.center.inward(cap.raw(Z+self.r*m,native),self.r)
        error=max(abs(z[0]-Z).max(),abs(np.angle(np.exp(1j*(p[0]-u)))).max())
        if error>2e-8 or V[5].min()<=0:
            raise ArithmeticError(f'Upper center inverse error {error} with minimum radius {V[5].min()}')
        return V

class Pair(cm.center.Pair):
    def __init__(self,shoulder,S,alpha,t,h,height,r):
        self.r=r
        self.t=t
        self.raw=object.__new__(hard.Sections)
        self.raw.left=shoulder
        self.raw.right=hard.Spindle(S,h,height,alpha)
        self.raw.S,self.raw.alpha,self.raw.tau=S,alpha,t
        self.left=cm.center.Lower(shoulder,r)
        self.right=PolarCenter(self.raw.right,r)
        self.lower_material=.4
        u=PER*np.arange(1024)/1024
        zl=cm.center.inward(shoulder.raw(.4+0*u,u),r)[1][0]
        zh=cm.center.inward(shoulder.raw(.485+0*u,u),r)[1][0]
        zu=cm.center.inward(self.raw.right.intrinsic(0*u,u),r)[1][0]
        self.lo=zl.max()+.005
        self.hi=zu.min()-.0025
        self.reserve=min(.013,(zh.min()-.001-self.lo)*.47)
        if self.reserve<.0025 or self.hi-self.lo<.22:
            raise ValueError('The actual two cuts leave insufficient width')
        self.anchor=dict(h=h,H=height,S=S,alpha=alpha,z0=self.lo,z1=self.hi,lower_range=[zl.min(),zl.max()],
                         upper_range=[zu.min(),zu.max()],reserve=self.reserve)

def schedule(shoulders,S,alpha,h0,h1,H0,H1,r):
    def width(h):
        b=S*h-r
        offset=b*np.cos(alpha/h)-.0025
        return np.sqrt(b*b-offset*offset)
    lower=[]
    for shoulder in shoulders:
        u=PER*np.arange(1024)/1024
        z=cm.center.inward(shoulder.raw(.4+0*u,u),r)[1][0].max()+.005
        lower.append(cm.center.Lower(shoulder,r).section(np.array([z]),np.array([np.pi/2]))[0,0])
    result=[]
    for i,l in enumerate(lower):
        t=i/(len(lower)-1)
        target=l+(1-t)*(width(h0)-lower[0])+t*(width(h1)-lower[-1])
        a,b=h0,h1
        for _ in range(50):
            m=(a+b)*.5
            if width(m)<target:a=m
            else:b=m
        h=h0 if i==0 else h1 if i==len(lower)-1 else (a+b)*.5
        H=(1-t)*H0+t*H1
        result.append((h,H,target,width(h)-target))
    return result

class Sections:
    def __init__(self,pair,opt,stops):
        self.p=pair
        self.stops=np.asarray(stops)
        self.z=pair.lo+(pair.hi-pair.lo)*self.stops
        self.nseg=len(stops)-1
        self.na=opt['angular']
        self.order=opt['order']
        self.ncol=3+self.na//2
        self.free=2*self.nseg-1
        self.smooth=opt['smoothing']
        self.nodes,self.weights=leggauss(opt['quadrature'])
        self.extra=np.zeros((self.nseg,3,3))
        self.coeff=None

    @lru_cache(maxsize=32)
    def basis_cache(self,raw):
        u=np.frombuffer(raw,dtype=float)
        p=self.p
        P=p.left.section(p.lo+0*u,u)
        Q=p.right.section(p.hi+0*u,u)
        A,B,C=cm.angular(u,self.na,self.order)
        def mirrored(matrix):
            a=matrix[:,:self.na//2+1].copy()
            a[:,1:-1]+=matrix[:,:self.na//2:-1]
            return a
        F=np.stack([np.column_stack((P[i],Q[i],mirrored(v))) for i,v in ((0,A),(3,B),(5,C))])
        return P,Q,F

    def basis(self,u):
        vals,ids=np.unique(u,return_inverse=True)
        P,Q,F=self.basis_cache(np.ascontiguousarray(vals).tobytes())
        return P[:,ids],Q[:,ids],F[:,ids]

    def rows(self,u):
        P,Q,F=self.basis(u)
        full=np.zeros((3,2*self.nseg+1,len(u),self.free*self.ncol+1))
        full[:,0,:,-1]=P[[0,3,5]]
        full[:,-1,:,-1]=Q[[0,3,5]]
        for i in range(self.free):
            full[:,i+1,:,i*self.ncol:(i+1)*self.ncol]=F
        return P,Q,full

    def fit(self,opt,mode):
        u=np.linspace(0,np.pi/2,opt['angles'])
        P,Q,F=self.rows(u)
        z=self.z
        n=self.free*self.ncol
        A=[];b=[]
        def add(row,hi,loss,factor=1.):
            row=np.atleast_2d(row);j=np.zeros((len(row),n+3))
            j[:,:n]=row[:,:-1]*factor
            if loss is not None:j[:,n+loss]=-1
            A.append(j);b.extend(np.broadcast_to((hi-row[:,-1])*factor,len(row)))
        c0=(Q[0]-P[0])/(z[-1]-z[0])
        for j in range(1,2*self.nseg):
            zj=(z[(j-1)//2]+z[(j+1)//2])*.5 if j%2 else z[j//2]
            upper=np.sqrt(max(.0001,(opt['radius']-self.p.r)**2-zj*zj))
            add(F[0,j],upper,1,12.)
            add(-F[2,j],-.0015,None)
            add(-F[0,j],-.012,None)
            if self.p.t==0:add(F[0,j,-1],opt['slab']-self.p.r,1,16.)
            x=(zj-z[0])/(z[-1]-z[0])
            central=4*x*(1-x)
            smooth=(1-x)*P[0]+x*Q[0]
            # A controlled waist or shoulder in the middle makes the axial paths physical design variables.
            target=smooth+central*(mode[0]*np.cos(u)**2+mode[1]*np.sin(u)**2)
            add(F[0,j],target,2)
            add(-F[0,j],-target,2)
        slopes=[]
        for k,L in enumerate(np.diff(z)):
            E,M,V=F[0,2*k:2*k+3]
            s=2*(M-E)/L
            t=2*(V-M)/L
            a=(t-s)/L
            slopes.append((s,t))
            for S in (s,t):
                for v0 in (c0,):
                    f=np.hypot(1,v0)**3
                    df=3*v0*np.hypot(1,v0)
                    add(a-opt['upper_turn']*df[:,None]*S,opt['upper_turn']*(f-df*v0),0)
        add(slopes[0][0],P[1]-.004,0)
        add(-slopes[-1][1],-Q[1]-.004,0)
        for k in range(1,self.nseg):add(slopes[k][0]-slopes[k-1][1],-.004,0)
        lp=linprog(np.r_[np.full(n,.000002),16.,15.,.75],A_ub=np.vstack(A),b_ub=np.asarray(b),
                   bounds=[(0,4.)]*n+[(0,None)]*3,method='highs')
        if not lp.success:raise ArithmeticError(lp.message)
        self.coeff=lp.x[:n].reshape(self.free,self.ncol)
        return dict(objective=lp.fun,slacks=lp.x[n:].tolist(),mode=mode)

    def interior(self,z,u,k):
        P,Q,F=self.basis(u)
        L=self.z[k+1]-self.z[k];x=(z-self.z[k])/L
        def row(i):
            if i==0:return P[[0,3,5]]
            if i==2*self.nseg:return Q[[0,3,5]]
            return F@self.coeff[i-1]
        a,b,c=[row(2*k+j) for j in range(3)]
        w=(1-x)**2*a+2*x*(1-x)*b+x*x*c
        d=2*((1-x)*(b-a)+x*(c-b))/L
        dd=2*(a-2*b+c)/L**2
        V=np.stack((w[0],d[0],dd[0],w[1],d[1],w[2]))
        if np.any(self.extra[k]):
            # Cut these six derivatives off inside the selected cell, beyond every smoothing collar.
            hh=self.bump(z,u,k)
            V+=np.einsum('kij,j->ki',hh,self.extra[k].ravel())
        return V

    def bump(self,z,u,k):
        L=self.z[k+1]-self.z[k];b=.065
        x=((z-self.z[k])/L-b)/(1-2*b);live=(x>0)&(x<1)
        x=np.clip(x,0,1)
        scale=L*(1-2*b)
        q=64*x**3*(1-x)**3
        d=192*x*x*(1-x)**2*(1-2*x)/scale
        dd=384*x*(1-x)*(1-5*x+5*x*x)/scale**2
        r=np.arange(3)
        A,B,C=[np.stack((v,(2*x-1)*v,(2*x-1)**2*v),axis=1) for v in (q,d,dd)]
        C[:,1]+=4*d/scale
        C[:,2]+=8*(2*x-1)*d/scale+8*q/scale**2
        B[:,1]+=2*q/scale
        B[:,2]+=4*(2*x-1)*q/scale
        angle=np.cos(2*u[:,None]*r);da=-2*r*np.sin(2*u[:,None]*r)
        rr=(1-4*r*r)*angle
        return np.stack([np.einsum('ia,ib->iab',v,w).reshape(len(z),9)*live[:,None]
                         for v,w in ((A,angle),(B,angle),(C,angle),(A,da),(B,da),(A,rr))])

    def piece(self,z,u,k):
        if k<0:return self.p.left.section(z,u)
        if k>=self.nseg:return self.p.right.section(z,u)
        return self.interior(z,u,k)

    def support(self,z,u):
        z,u=np.broadcast_arrays(z,u)
        zone=np.searchsorted(self.z,z,side='right')-1;V=np.empty((6,len(z)))
        for k in np.unique(zone):
            m=zone==k;V[:,m]=self.piece(z[m],u[m],k)
        eps,width=self.smooth
        for i,cut in enumerate(self.z):
            mask=abs(z-cut)<width
            if not mask.any():continue
            zz,v=z[mask],u[mask];g=(zz-cut)/eps;s=np.clip(g,-1.,1.)
            H=np.zeros((6,len(v)))
            def kernel(t):return (315/256)*np.maximum(0.,1-t*t)**4
            for l,h,k in ((-np.ones_like(s),s,i),(s,np.ones_like(s),i-1)):
                m=h>l
                if not m.any():continue
                t=(h[m]+l[m])[:,None]/2+(h[m]-l[m])[:,None]*self.nodes/2
                w=kernel(t)*self.weights*(h[m]-l[m])[:,None]/2
                U=np.broadcast_to(v[m,None],t.shape)
                Y=self.piece((zz[m,None]-eps*t).ravel(),U.ravel(),k).reshape(6,len(t),-1)
                H[:,m]+=np.einsum('kij,ij->ki',Y,w)
            m=abs(g)<1
            if m.any():
                zz0=np.full(m.sum(),cut)
                jump=self.piece(zz0,v[m],i)[1]-self.piece(zz0,v[m],i-1)[1]
                H[2,m]+=kernel(g[m])*jump/eps
            x=np.clip((abs(zz-cut)-2*eps)/(width-2*eps),0,1)
            sw=1-x**3*(10+x*(-15+6*x))
            ds=np.sign(zz-cut)/(width-2*eps)
            dsw=-30*x*x*(1-x)**2*ds
            ddsw=-60*x*(1-x)*(1-2*x)*ds**2
            diff=H-V[:,mask];Y=V[:,mask]+sw*diff
            Y[1]+=dsw*diff[0];Y[2]+=2*dsw*diff[1]+ddsw*diff[0];Y[4]+=dsw*diff[3]
            V[:,mask]=Y
        return V
