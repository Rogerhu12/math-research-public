"""Differentiate the normal geodesic, its physical arclength and its Jacobi field on one wide Cartesian annulus."""
import numpy as np
from scipy.interpolate import BSpline,BPoly
import r938_preserve_the_two_registered_mirror_lengths_while_releasing_the_other_nonconvex_wide_sections as mirror
from r938_measure_the_signed_wide_normal_fan_and_fixed_endpoint_lengths_on_a_moving_physical_spindle import Physical,dot,length

def angular(phi,degree,j):
    k=2*np.arange(degree+1)[:,None]
    def cos(a):return a**j*np.cos(a*phi+j*np.pi/2)
    return .5*cos(k)-.25*(cos(k+4)+cos(k-4))

class Interior:
    def __init__(self,reference,knots,degree):
        self.reference=reference;self.extra_degree=degree;self.endpoints=(knots[0],knots[-1])
        t=np.r_[[knots[0]]*5,knots,[knots[-1]]*5];n=len(t)-6
        self.spline=BSpline(t,np.eye(n)[:,3:-3],5,extrapolate=False)
        self.extra_shape=(n-6,degree+1);self.size=reference.size+np.prod(self.extra_shape)
        self.knots=np.unique(np.r_[reference.knots,knots])
    def basis(self,x,i):
        v=np.nan_to_num(self.spline(np.asarray(x),nu=i))
        return v

class World(mirror.G.World):
    def __init__(self,space,p):
        self.family=space;self.v=np.asarray(p);self.parent=mirror.Model(space.reference,p[:space.reference.size])
        self.extra=p[space.reference.size:].reshape(space.extra_shape);self.cache={}
        for key in ('P','Q','B','edges','end_width','target','ra','slope'):
            setattr(self,key,getattr(self.parent,key))
    def base(self,x,i):return np.column_stack((self.parent.base(x,i),self.family.basis(x,i)))
    def data(self,phi):
        key=phi.tobytes()
        if key not in self.cache:
            d=self.parent.data(phi);g=self.family.extra_degree
            coeff=np.stack([self.extra@angular(phi,g,j)/(2 if j==2 else 1) for j in range(3)],axis=1)
            self.cache[key]=dict(d,co=np.vstack((d['co'],coeff)))
        return self.cache[key]
    def columns(self,x,phi,position_only=False):
        old=self.parent.columns(x,phi,position_only);g=self.family.extra_degree
        e=np.column_stack((np.cos(phi),np.sin(phi),np.zeros_like(phi)));u=np.column_stack((-e[:,1],e[:,0],e[:,2]))
        def r(i,j):
            b=self.family.basis(x,i)
            return np.einsum('xi,ku->ikxu',b,angular(phi,g,j)).reshape(-1,len(x),len(phi),1)
        rad=r(0,0);X=rad*e
        if position_only:new=X.reshape(len(X),-1,3)
        else:
            a,b=r(1,0),r(0,1)
            new=np.stack([X,a*e,b*e+rad*u,r(2,0)*e,r(1,1)*e+a*u,(r(0,2)-rad)*e+2*b*u],axis=1).reshape(len(X),6,-1,3)
        return np.concatenate((old,new))

class LinearFan(Physical):
    def __init__(self,world,count):
        super().__init__(world,count);space=world.family;root=world.parent;old=space.reference
        ph=2*np.pi*np.arange(count)/count;data=root.seed.data(ph);traces=[]
        for j in range(3):
            cards=mirror.card(ph,j);amp=root.df.T@cards
            amp[-1]-=(2 if j==2 else 1)*data['amp'][j]-old.axes_data['amp'][0]@cards
            traces.append(np.concatenate((amp,mirror.harmonics(ph,old.degree,j),angular(ph,space.extra_degree,j)),axis=0).T)
        vals=np.stack(traces,axis=1);self.db=BPoly.from_derivatives(np.linspace(0,2*np.pi,count+1),np.concatenate((vals,vals[:1])))
        self.control_basis={}
    def differential(self,x,phi):
        world=self.world;space=world.family;parent=space.reference;n=parent.size
        if x not in self.control_basis:
            self.control_basis[x]=[(parent.bs(x,nu=i),space.basis(x,i),float(world.B(np.array([x]),i)[0])) for i in range(3)]
        coeff=[self.db(np.mod(phi,2*np.pi),nu=j).T for j in range(3)]
        def r(i,j):
            a,b,c=self.control_basis[x][i];z=coeff[j];v=c*z[:n].copy()
            off=n+parent.degree+1
            v[:n-2]+=(a[:,None,None]*z[None,n:off,:]).reshape(n-2,len(phi))
            tail=(b[:,None,None]*z[None,off:,:]).reshape(-1,len(phi))
            return np.r_[v,tail][:,:,None]
        e=np.stack((np.cos(phi),np.sin(phi),np.zeros_like(phi)),axis=1);u=np.stack((-e[:,1],e[:,0],e[:,2]),axis=1)
        a,ax,ap=r(0,0),r(1,0),r(0,1)
        return np.stack((a*e,ax*e,ap*e+a*u,r(2,0)*e,r(1,1)*e+ax*u,(r(0,2)-a)*e+2*ap*u))
    def angular_derivative(self,x,phi,f):
        z=[self.poly(np.mod(phi,2*np.pi),nu=j) for j in range(4)]
        def r(i,j):
            b,w=self.cached[x][i];return z[j][:,:-3]@b+w*z[j][:,-3]
        e=np.stack((np.cos(phi),np.sin(phi),np.zeros_like(phi)),axis=1);u=np.stack((-e[:,1],e[:,0],e[:,2]),axis=1)
        def pair(a,b):return a[:,None]*e+b[:,None]*u
        out=np.stack((f[2],f[4],f[5],pair(r(2,1),r(2,0)),pair(r(1,2)-r(1,0),2*r(1,1)),pair(r(0,3)-3*r(0,1),3*r(0,2)-r(0,0))))
        out[4,:,2]=z[2][:,-1];out[5,:,2]=z[3][:,-2]+x*z[3][:,-1]
        return out
    def rate(self,x,y,dy):
        ph,w,s,J,Q=y.T;f=self.single(x,ph);df=self.differential(x,ph)
        df+=self.angular_derivative(x,ph,f)[:,None]*dy[None,:,:,0,None]
        T,U=f[1:3];dT,dU=df[1:3];dw=dy[:,:,1]
        E,F,G=dot(T,T),dot(T,U),dot(U,U);de=2*dot(dT,T);dm=dot(dT,U)+dot(dU,T);dg=2*dot(dU,U)
        det=E*G-F**2;det1=G*de+E*dg-2*F*dm
        if np.min(det)<=1e-11 or np.max(abs(w))>=16:raise ValueError('The physical shooting chart failed')
        V=T+w[:,None]*U;v=length(V);dv=dot(V,dT+w[None,:,None]*dU+dw[:,:,None]*U)/v
        D=f[3]+2*w[:,None]*f[4]+w[:,None]**2*f[5]
        dD=df[3]+2*w[None,:,None]*df[4]+w[None,:,None]**2*df[5]+2*dw[:,:,None]*(f[4]+w[:,None]*f[5])
        a,b=dot(D,T),dot(D,U);cx=(G*a-F*b)/det;cu=(E*b-F*a)/det
        a1=dot(dD,T)+dot(D,dT)-de*cx-dm*cu
        b1=dot(dD,U)+dot(D,dU)-dm*cx-dg*cu
        dcx=(G*a1-F*b1)/det;dcu=(E*b1-F*a1)/det
        area=np.sqrt(det);N=np.cross(U,T)/area[:,None]
        dN=(np.cross(dU,T)+np.cross(U,dT)-N*(.5*det1/area)[:,:,None])/area[None,:,None]
        II=np.einsum('ani,ni->an',f[3:],N)
        dii=np.einsum('akni,ni->akn',df[3:],N)+np.einsum('ani,kni->akn',f[3:],dN)
        l,m,n=II;dl,m1,dn=dii;K=(l*n-m**2)/det
        dK=(n*dl+l*dn-2*m*m1-K*det1)/det
        rhs=np.stack((w,w*cx-cu,v,v*Q,-v*K*J),axis=-1)
        dr=np.stack((dw,dw*cx+w*dcx-dcu,dv,dv*Q+v*dy[:,:,4],-(dv*K+v*dK)*J-v*K*dy[:,:,3]),axis=-1)
        return rhs,dr
    def integrate(self,n,steps,shift,dist):
        u=2*np.pi*(np.arange(n)+shift)/n;start,err=self.launch(u)
        y=np.column_stack((start[:,1],start[:,3]/start[:,2],np.zeros(n),start[:,4],start[:,5]))
        dy=np.zeros((self.world.family.size,n,5));hist=[y.copy()];vari=[dy.copy()]
        xs=np.unique(np.r_[np.linspace(0,1,steps+1),self.world.family.knots,self.world.B.knots,self.world.end_width,1-self.world.end_width])
        for x,b in zip(xs[:-1],xs[1:]):
            dt=b-x;z=(b+x)/2
            a1,v1=self.rate(x,y,dy);a2,v2=self.rate(z,y+.5*dt*a1,dy+.5*dt*v1)
            a3,v3=self.rate(z,y+.5*dt*a2,dy+.5*dt*v2);a4,v4=self.rate(b,y+dt*a3,dy+dt*v3)
            y+=dt*(a1+2*a2+2*a3+a4)/6;dy+=dt*(v1+2*v2+2*v3+v4)/6;hist.append(y.copy());vari.append(dy.copy())
        hist=np.asarray(hist);vari=np.asarray(vari);grad=[];values=[];idx=np.arange(n)
        for t in dist:
            if min(y[:,2])<=t:raise ValueError('A requested common arclength lies outside the integrated fan')
            hi=(hist[:,:,2]>=t).argmax(axis=0);lo=hi-1
            v0,v1=hist[lo,idx],hist[hi,idx];d0,d1=vari[lo,:,idx].transpose(1,0,2),vari[hi,:,idx].transpose(1,0,2)
            ds=v1[:,2]-v0[:,2];b=(t-v0[:,2])/ds
            val=(1-b)*v0[:,3]+b*v1[:,3]
            der=(1-b)*d0[:,:,3]+b*d1[:,:,3]-(v1[:,3]-v0[:,3])/ds*((1-b)*d0[:,:,2]+b*d1[:,:,2])
            values.append(val-val.mean());grad.append(der-der.mean(axis=1,keepdims=True))
        target=self.world.Q.material(u)[0][0,0];angle=np.angle(np.exp(1j*(y[:,0]-target)))
        ph,w=y[:,:2].T;f=self.single(1.,ph);df=self.differential(1.,ph)+self.angular_derivative(1.,ph,f)[:,None]*dy[None,:,:,0,None]
        T,U=f[1:3];V=T+w[:,None]*U;dv=df[1]+w[None,:,None]*df[2]+dy[:,:,1,None]*U
        nv,nu=length(V),length(U);inc=dot(V,U)/(nv*nu)
        di=(dot(dv,U)+dot(V,df[2]))/(nv*nu)-inc*(dot(V,dv)/nv**2+dot(U,df[2])/nu**2)
        for val,der,wt in ((angle,dy[:,:,0],.8),(inc,di,.7),(y[:,2]-y[:,2].mean(),dy[:,:,2]-dy[:,:,2].mean(axis=1,keepdims=True),2.3)):
            values.append(wt*val);grad.append(wt*der)
        return np.concatenate(values),np.concatenate(grad,axis=1).T,dict(u=u,x=xs,state=hist,start_tangent_error=err)
