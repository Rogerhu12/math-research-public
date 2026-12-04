"""A single physical graph in tubular rim coordinates, with the original two surfaces as open charts."""
import numpy as np
from numpy.polynomial import Polynomial
import r938_restore_two_open_wide_donor_collars_through_the_same_tangent_plane_on_the_selected_canal as J

dot=lambda a,b:np.einsum('ni,ni->n',a,b)
traces=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

def embed(x):return x[...,None]

def compose(f,y,q):
    # f is ordered by (height,longitude); y and q are its two input maps.
    g=f[1]*embed(y[1])+f[2]*embed(q[1]);h=f[1]*embed(y[2])+f[2]*embed(q[2])
    out=[f[0],g,h]
    for i,j,a in [(1,1,3),(1,2,4),(2,2,5)]:
        out.append(f[3]*embed(y[i]*y[j])+f[4]*embed(y[i]*q[j]+q[i]*y[j])+f[5]*embed(q[i]*q[j])+f[1]*embed(y[a])+f[2]*embed(q[a]))
    return np.stack(out)

def smooth(x):
    u=np.clip(x,0.,1.);inner=(x>0)&(x<1)
    return np.stack([u**3*(10-15*u+6*u*u),30*u*u*(1-u)**2*inner,60*u*(1-u)*(1-2*u)*inner])

def product(w,v):
    a=w[:, :, None]
    return np.stack([a[0]*v[0],a[0]*v[1]+a[1]*v[0],a[0]*v[2]+a[2]*v[0],
        a[0]*v[3]+2*a[1]*v[1]+a[3]*v[0],a[0]*v[4]+a[1]*v[2]+a[2]*v[1]+a[4]*v[0],
        a[0]*v[5]+2*a[2]*v[2]+a[5]*v[0]])

class PhysicalRim:
    def __init__(self,hard,raw,side,L,extent):
        self.hard=hard;self.raw=raw;self.side=side;self.sign=1-2*side;self.L=L;self.extent=extent
        self.c=hard.coefficients(np.array([side],float));self.co=np.stack([a[0] for a in self.c])
        self.report={}
        self.reset()
    def reset(self):
        self.report=dict(max_plane_residual=0.,minimum_plane_orientation=1e6,maximum_foot_motion=0.,
            max_tubular_residual=0.,minimum_tubular_denominator=1e6,minimum_signed_world_projection=1e6,minimum_material_flow=1e6)
    def frame(self,q):
        k=np.arange(self.co.shape[1]);b=np.exp(1j*q[:,None]*k)
        def val(i,j):return ((b*(1j*k)**j)@self.co[i]).real
        gamma=[val(0,j) for j in range(4)]
        e=J.normalise(gamma[1:]);T=[val(1,j) for j in range(3)]
        N=J.normalise(J.cross_series(e,T));E=J.cross_series(N,e)
        return gamma,e,E,N
    def project(self,f,q0):
        q=q0.copy();g,e,E,N=self.frame(q)
        for _ in range(11):
            d=f[0]-g[0];r=dot(e[0],d);den=dot(e[0],g[1])-dot(e[1],d)
            if min(den)<=.02:raise ValueError('Crossed a tubular-coordinate focal point')
            if max(abs(r))<1.2e-13:break
            q+=np.clip(r/den,-.12,.12);g,e,E,N=self.frame(q)
        else:
            d=f[0]-g[0];r=dot(e[0],d);den=dot(e[0],g[1])-dot(e[1],d)
        if max(abs(r))>2e-10:raise ValueError('Hard centerline azimuth failed to invert')
        self.report['max_tubular_residual']=max(self.report['max_tubular_residual'],float(max(abs(r))))
        self.report['minimum_tubular_denominator']=min(self.report['minimum_tubular_denominator'],float(min(den)))
        Q=[q,dot(e[0],f[1])/den,dot(e[0],f[2])/den]
        yy=dot(E[0],d);a=dot(E[1],d)-dot(E[0],g[1]);Y=[yy]
        for i in (1,2):Y.append(dot(E[0],f[i])+a*Q[i])
        ep=dot(e[2],d)-2*dot(e[1],g[1])-dot(e[0],g[2])
        yp=dot(E[2],d)-2*dot(E[1],g[1])-dot(E[0],g[2])
        for i,j,h in [(1,1,3),(1,2,4),(2,2,5)]:
            b=f[i]*embed(Q[j])+f[j]*embed(Q[i])
            q2=(dot(e[0],f[h])+dot(e[1],b)+ep*Q[i]*Q[j])/den
            Q.append(q2);Y.append(dot(E[0],f[h])+dot(E[1],b)+yp*Q[i]*Q[j]+a*q2)
        return np.stack(Y),np.stack(Q)
    def charts(self,y,q,donor):
        g,e,E,N=self.frame(q)
        f=np.stack((g[0]+embed(y)*E[0],E[0],g[1]+embed(y)*E[1],np.zeros_like(g[0]),E[1],g[2]+embed(y)*E[2]))
        plane=[np.stack((a,b),axis=1) for a,b in zip(e,E)]
        if donor:
            fun=self.hard;a=np.full(q.shape,self.side,dtype=float);u=q.copy()
            lo,hi=(0.,self.extent/self.L) if self.side==0 else (1-self.extent/self.L,1.)
        else:
            fun=lambda s,u:self.raw.geometry(s,u)[2]
            a=np.full(q.shape,self.side,dtype=float);u=self.raw.rims[self.side].lift(q)
            lo,hi=-.004,1.004
        # The rim itself is exact in the donor chart. A small extension of the old
        # raw support handles roundoff in its independent angular splines.
        return J.plane_foot(fun,plane,f,a,u,lo,hi,self.report)

class CollarGraph:
    def __init__(self,rim,core,extent):
        self.rim=rim;self.core=core;self.extent=extent
        z=Polynomial([0.,1.]);self.beta=1-10*z**3+15*z**4-6*z**5
        self.b1=self.beta.integ();self.b2=self.b1.integ()
    def profile(self,d):
        # Define t^2/2 by two integrations of a nonnegative acceleration.
        # For d beyond the small core, t^2 is affine rather than quadratic.
        h=self.core*.75;b=self.core-h;x=np.clip((d-b)/h,0.,1.)
        D=b+h*self.b1(x);V=b*b/2+b*h*x+h*h*self.b2(x)
        V+=np.maximum(d-self.core,0.)*D
        t=np.sqrt(np.maximum(2*V,1e-120));dt=D/t;ddt=(self.beta(x)-dt*dt)/t
        before=d<=b
        return [np.where(before,d,t),np.where(before,1.,dt),np.where(before,0.,ddt)]
    def graph(self,y,q):
        p=self.rim;sg=p.sign;d=sg*y
        if min(d)<-5e-9:raise ValueError('Graph query crossed its registered hard rim')
        near=d<=self.core/4;far=d>=self.extent;mid=~(near|far)
        out=np.empty((6,len(y),3))
        if near.any():out[:,near]=p.charts(y[near],q[near],True)
        if far.any():out[:,far]=p.charts(y[far],q[far],False)
        if mid.any():
            yy=y[mid];uu=q[mid];dd=d[mid];t,dt,ddt=self.profile(dd);a=sg*t
            old=p.charts(yy,uu,False)
            diff=p.charts(a,uu,True)-p.charts(a,uu,False)
            f=diff.copy();f[1]=diff[1]*embed(dt);f[3]=diff[3]*embed(dt**2)+diff[1]*embed(sg*ddt);f[4]=diff[4]*embed(dt)
            w,dw,ddw=smooth(2*dd/self.extent-1)
            zero=np.zeros_like(w);z=np.stack((1-w,-dw*2*sg/self.extent,zero,-ddw*(2/self.extent)**2,zero,zero))
            out[:,mid]=old+product(z,f)
        g,e,E,N=p.frame(q)
        den=dot(e[0],g[1])-dot(e[1],out[0]-g[0])
        direct=dot(np.cross(out[2],out[1]),N[0])
        p.report['minimum_signed_world_projection']=min(p.report['minimum_signed_world_projection'],float(min(direct)))
        p.report['maximum_projection_identity_error']=max(p.report.get('maximum_projection_identity_error',0.),float(max(abs(den-direct))))
        return out
    def registered(self,x,u,old):
        side=self.rim.side;sg=self.rim.sign;s=(x-side)*sg*self.rim.L
        # Only the original material labeling is interpolated here. The spatial
        # image is always read from the same graph over the true transverse length.
        micro=self.core*.025;direct=s<=micro
        f=old.copy()
        if direct.any():f[:,direct]=self.rim.hard(x[direct],u[direct])
        take=~direct
        if not take.any():return f
        xx=x[take];uu=u[take];oo=old[:,take];z=s[take]/micro-1;Y,Q=self.rim.project(oo,uu)
        blend=z<1
        if blend.any():
            v=self.rim.hard(xx[blend],uu[blend]);Yh,Qh=self.rim.project(v,uu[blend])
            w,w1,w2=smooth(z[blend]);w1*=sg*self.rim.L/micro;w2*=(self.rim.L/micro)**2
            def merged(aa,bb):return J.mix(aa[:,:,None],bb[:,:,None],w,w1,w2)[:,:,0]
            Y[:,blend]=merged(Yh,Y[:,blend]);Q[:,blend]=merged(Qh,Q[:,blend])
        delta=self.rim.sign*Y[0]
        use=delta<self.extent
        if use.any():
            v=Y[:,use];q=Q[:,use]
            self.rim.report['minimum_material_flow']=min(self.rim.report['minimum_material_flow'],float(min(v[1]*q[2]-v[2]*q[1])))
            # Failure of the optional material chart leaves the separate physical
            # graph available for evaluation in both directions.
            inds=np.flatnonzero(take)[use];f[:,inds]=compose(self.graph(v[0],q[0]),v,q)
        return f
