"""Five moving material forms, signed normal-ball derivatives and registered point-to-entire-rim path constraints."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.spatial import cKDTree
import r938_bend_the_actual_horizontal_wide_sections_to_raise_short_registered_distances_under_physical_curvature_and_ball_constraints as geom
import r939_match_the_weighted_meridian_lengths_of_five_physical_frames_and_preserve_the_two_hard_collars_by_positive_material_clocks as clk
g=clk.g


class Basis:
    def __init__(self,L,n,m,lock):
        self.L=L;self.a=lock*L;self.b=(1-lock)*L;self.m=m
        t=np.r_[np.full(5,self.a),np.linspace(self.a,self.b,n-4),np.full(5,self.b)]
        self.fun=BSpline(t,np.eye(n)[:,3:-3],5,extrapolate=False)
        self.f=np.arange(1,m+1)*2.;self.nc=n-6;self.na=1+2*m;self.n=self.nc*self.na
    def at(self,s,u):
        a=[np.nan_to_num(self.fun(s,nu=d)) for d in range(3)]
        z=u[:,None]*self.f;one=np.ones(len(u))
        Z=[np.column_stack((one,np.cos(z),np.sin(z))),
           np.column_stack((0*one,-self.f*np.sin(z),self.f*np.cos(z))),
           np.column_stack((0*one,-self.f**2*np.cos(z),-self.f**2*np.sin(z)))]
        return np.stack([(a[i][:,:,None]*Z[j][:,None,:]).reshape(len(u),-1) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
    def guard(self,c):
        A=c.reshape(self.nc,self.na);C=self.fun.c@A;t=self.fun.t;idx=np.arange(len(C)-1)
        derivative=5*(C[1:]-C[:-1])/(t[idx+6]-t[idx+1])[:,None]
        norm=lambda c:abs(c[:,0])+np.hypot(c[:,1:1+self.m],c[:,1+self.m:]).sum(axis=1)
        qu=(self.f*np.hypot(C[:,1:1+self.m],C[:,1+self.m:])).sum(axis=1)
        return float(norm(C).max()),float(norm(derivative).max()),float(qu.max())


def compose(Y,q,a):
    # Y has slots (6,points,...) and q,a have the ordinary scalar slots.
    b=lambda k:k[(...,)+(None,)*(Y.ndim-2)]
    X,S,U,SS,SU,UU=Y;q0,qs,qu,qss,qsu,quu=q;a0,as_,au,ass,asu,auu=a
    def h(i,j,p,l,rij,bij):return SS*b(i*j)+SU*b(i*l+p*j)+UU*b(p*l)+S*b(rij)+U*b(bij)
    return np.stack((X,S*b(qs)+U*b(as_),S*b(qu)+U*b(au),h(qs,qs,as_,as_,qss,ass),
                     h(qs,qu,as_,au,qsu,asu),h(qu,qu,au,au,quu,auu)))


def jets_product(A,B):
    return (g.Jet.array(A)*g.Jet.array(B)).a


class Model:
    def __init__(self,base,L,o,phase):
        self.base=base;self.L=L;self.phase=phase
        self.shape=Basis(L,o['physical_controls'],o['physical_order'],o['physical_lock'])
        self.labels=Basis(L,o['chart_controls'],o['chart_order'],o['physical_lock'])
        self.nf=self.shape.n;self.nl=self.labels.n;self.size=2*self.nf+2*self.nl
        self.radius=1.4985+.57*clk.fields.smooth(phase)
    def bounds(self,c):
        n=self.nf;k=self.nl
        r=self.shape.guard(c[:n])[0];z=self.shape.guard(c[n:2*n])[0]
        f=self.labels.guard(c[2*n:2*n+k]);h=self.labels.guard(c[2*n+k:])
        return [float(np.hypot(r,z)),1-self.L*f[1],1-h[2]]
    def labels_at(self,s,u,c,linear):
        n=self.nf;k=self.nl;basis=self.labels.at(s,u)
        shape=c[2*n:];q=g.Jet(s,1.,0.).a+self.L*basis@shape[:k]
        U=g.Jet(u,0.,1.).a;bb=self.labels.at(q[0],u);h=bb@shape[k:]
        a=U+compose(h,q,U)
        if not linear:return q,a
        dq=self.L*basis[:3];da=np.empty_like(dq)
        da[0]=h[1,:,None]*dq[0]
        for i in (1,2):da[i]=(h[3]*q[i]+h[4]*U[i])[:,None]*dq[0]+h[1,:,None]*dq[i]
        return q,a,dq,da,compose(bb,q,U)[:3]
    def physical(self,s,u,c,linear=False):
        W=self.base(s,u);X,Y,Z=[g.Jet.array(W[...,j]) for j in range(3)];R=(X*X+Y*Y).power(.5)
        h=(self.radius**2-X*X-Y*Y-Z*Z)/(2*self.radius);rm=h*R/(R+h)
        angular=[rm*X/R,rm*Y/R,h]
        B=self.shape.at(s,u);n=self.nf
        v=g.Jet.array(B@c[:n]);w=g.Jet.array(B@c[n:2*n])
        result=np.stack(((X+v*angular[0]).a,(Y+v*angular[1]).a,(Z+w*h).a),axis=-1)
        if not linear:return result
        f=np.zeros((2*n,6,len(s),3))
        for j,amp in enumerate(angular):
            d=jets_product(amp.a[:,:,None],B).transpose(2,0,1)
            if j<2:f[:n,:,:,j]=d
            else:f[n:,:,:,j]=d
        return result,f
    def field(self,s,u,c,linear=False):
        shape=s.shape;s=s.ravel();u=u.ravel();pars=self.labels_at(s,u,c,linear)
        q,a=pars[:2]
        if not linear:return compose(self.physical(q[0],a[0],c),q,a).reshape((6,)+shape+(3,))
        Y,delta=self.physical(q[0],a[0],c,True)
        W=compose(Y,q,a)
        n=self.nf;k=self.nl;J=np.zeros((self.size,2,len(s),3))
        J[:2*n]=compose(delta.transpose(1,2,0,3),q,a)[1:3].transpose(2,0,1,3)
        dq,da,col=pars[2:]
        for j in (1,2):
            vt=Y[3]*q[j,:,None]+Y[4]*a[j,:,None];va=Y[4]*q[j,:,None]+Y[5]*a[j,:,None]
            def mul(v,w):return v[None,:,:]*w.T[:,:,None]
            J[2*n:2*n+k,j-1]=mul(vt,dq[0])+mul(va,da[0])+mul(Y[1],dq[j])+mul(Y[2],da[j])
            J[2*n+k:,j-1]=mul(va,col[0])+mul(Y[2],col[j])
        return W,J


def scatter(row,T):return (T[:,None]*row[None,:]).ravel()


def distance_paths(W,columns,r):
    # Arc comparisons use the complete closed surface whenever the tested radius is available.
    # All terminal azimuths are free and every outgoing edge is retained if its chord is shorter than 2r.
    P=W[0];rows,m,_=P.shape;last=np.zeros(m);routes=[]
    for k in range(rows-2,-1,-1):
        D=P[k+1][None,:,:]-P[k][:,None,:];d=np.linalg.norm(D,axis=2)
        cost=np.where(d<2*r,2*r*np.arcsin(np.clip(d/(2*r),0,1)),1e8)
        total=cost+last[None,:];j=np.argmin(total,axis=1)
        routes.append(j);last=total[np.arange(m),j]
    # On the upper boundary, the first hitting tangent is the inward-to-cap conormal.
    N=np.cross(W[2,0],W[1,0]);N/=np.linalg.norm(N,axis=1)[:,None]
    tangent=W[1,-1].copy();edge=W[2,-1];tangent-=edge*(np.sum(tangent*edge,axis=1)/np.sum(edge*edge,axis=1))[:,None]
    tangent/=np.linalg.norm(tangent,axis=1)[:,None]
    chord=P[-1][None,:,:]-P[0][:,None,:];d=np.linalg.norm(chord,axis=-1);unit=chord/d[:,:,None]
    left=np.arcsin(np.clip(abs(np.einsum('ac,abc->ab',N,unit)),0,1))
    right=np.arccos(np.clip(np.einsum('bc,abc->ab',tangent,unit),-1,1))
    def loss(a):
        b=np.minimum(a,d/(2*r))
        return r*(b-np.sin(a)+np.sin(a-b))
    lower=(d+loss(left)+loss(right)).min(axis=1)
    plain=d.min(axis=1)
    if columns is None:return last,lower,plain,None
    cols=columns[:,0].reshape((-1,rows,m,3));gr=np.zeros((m,len(cols)));old=np.arange(m)
    for k,j in enumerate(reversed(routes)):
        new=j[old];D=P[k+1,new]-P[k,old];d=np.linalg.norm(D,axis=1)
        weight=D/(np.maximum(d,1e-14)*np.sqrt(np.maximum(1-(d/(2*r))**2,1e-12)))[:,None]
        gr+=np.einsum('mi,kmi->mk',weight,cols[:,k+1,new]-cols[:,k,old]);old=new
    return last,lower,plain,gr


def bernstein(t):
    return np.array([(1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3])
