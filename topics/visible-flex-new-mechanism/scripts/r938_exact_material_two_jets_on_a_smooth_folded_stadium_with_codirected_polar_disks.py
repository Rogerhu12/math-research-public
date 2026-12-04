"""A complete C4 folded stadium with two exact codirected planar polar disks.
The material chart is single-sheet; the free Cartesian controls are supplied by the continuation entry.
"""
import numpy as np
from scipy.special import betainc
from scipy.interpolate import BPoly
from numpy.polynomial.legendre import leggauss
from r938_exact_two_jet_material_charts_on_star_shaped_skew_polar_parallel_bodies import Jet2

def dot(a,b):return np.sum(a*b,axis=-1)

def positive_square(x,eps):
    """Convolve (x_+)^2 with the symmetric Beta(5,5) density on [-eps,eps]."""
    x=np.asarray(x);z=np.clip((x/eps+1)/2,0,1)
    m0=betainc(5,5,z);m1=eps*(betainc(6,5,z)-m0)
    m2=eps**2*((12/11)*betainc(7,5,z)-2*betainc(6,5,z)+m0)
    val=x*x*m0-2*x*m1+m2
    first=2*(x*m0-m1);second=2*m0
    return val,first,second

def step7(t):return t**4*(35+t*(-84+t*(70-20*t)))
def integral_step7(t):return t**5*(7+t*(-14+t*(10-2.5*t)))

class FoldedStadium:
    def __init__(self,c):
        self.c=c;self.b=c['sheet_half_width'];self.rho=c['parallel_radius'];self.R=c['bend_radius']
        self.e1=c['axis_smoothing'];self.e2=c['edge_smoothing'];self.w=c['bend_smoothing']
        self.a=c['hard_radius'];self.bend_length=np.pi*self.R+self.w;self.L=2*self.b+self.bend_length
        if not (self.rho<self.R and self.e1<self.b and self.e2<self.b):raise ValueError('Invalid real tubular geometry')
        gl,gw=leggauss(c['bend_gauss_nodes']);self.gl=(gl+1)/2;self.gw=gw/2
        self.ramp_end=self._ramp_integral(np.array([self.w]))[0]
        theta0=self.w/(2*self.R)
        half=self.bend_length/2
        self.half_displacement=self.ramp_end+np.array([self.R*(1-np.sin(theta0)),
                                                      self.R*np.cos(theta0)])
        self.height=float(self.half_displacement[1])
        w=c['hard_coordinate_width'];rate=c['end_radial_rate'];station=c['chart_radius_station'];peak=c['chart_middle_radius']
        self.radius=BPoly.from_derivatives([0,w,station,.5],
            [[self.a,rate,0,0],[self.a+rate*w,rate,0,0],[peak,0,0,0],[peak,0,0,0]])
        if 3*rate*(station-w)/7>peak-self.a-rate*w:raise ValueError('The material radius lacks the proved monotonicity')
        aopen=self.a+rate*w
        if np.sqrt(aopen*aopen+self.e1**2/11)>=self.b-self.e2:raise ValueError('The open polar collar is not exactly planar')
        if aopen>=self.b:raise ValueError('The hard disk reaches the bend')
        self.flat_radius_lower=float(np.sqrt(self.rho**2-(self.e1*self.e1+self.e2*self.e2)/11))
    def _ramp_integral(self,v):
        v=np.asarray(v);q=v[:,None]*self.gl
        theta=(self.w/self.R)*integral_step7(q/self.w)
        return v[:,None]*np.stack((np.cos(theta)@self.gw,np.sin(theta)@self.gw),axis=-1)
    def curve(self,s):
        s=np.asarray(s);t=s-self.b;inside=(t>0)&(t<self.bend_length)
        low=np.clip(np.minimum(t,self.bend_length-t),0,self.bend_length/2)
        ramp=low<self.w
        small=np.minimum(low,self.w)
        integ=self._ramp_integral(small)
        theta0=self.w/(2*self.R);theta_flat=(low-self.w/2)/self.R
        tail=np.column_stack((self.R*(np.sin(theta_flat)-np.sin(theta0)),
                              self.R*(np.cos(theta0)-np.cos(theta_flat))))
        integ=np.where(ramp[:,None],integ,self.ramp_end+tail)
        second=t>self.bend_length/2
        dx=integ[:,0];drop=np.where(second,2*self.height-integ[:,1],integ[:,1])
        gamma=np.column_stack((self.b+dx,np.zeros_like(s),self.height-drop))
        gamma=np.where((t<=0)[:,None],np.column_stack((s,np.zeros_like(s),np.zeros_like(s)+self.height)),gamma)
        gamma=np.where((t>=self.bend_length)[:,None],np.column_stack((self.L-s,np.zeros_like(s),np.zeros_like(s)-self.height)),gamma)
        z=np.clip(low/self.w,0,1)
        theta_low=np.where(ramp,(self.w/self.R)*integral_step7(z),theta_flat)
        theta=np.where(second,np.pi-theta_low,theta_low)
        theta=np.where(t<=0,0.,np.where(t>=self.bend_length,np.pi,theta))
        kap=np.where(inside,np.where(ramp,step7(z),1.)/self.R,0.)
        kd=np.where(inside&ramp,140*z**3*(1-z)**3/(self.R*self.w),0.)
        kd=np.where(second,-kd,kd)
        tangent=np.column_stack((np.cos(theta),np.zeros_like(s),-np.sin(theta)))
        normal=np.column_stack((np.sin(theta),np.zeros_like(s),np.cos(theta)))
        return gamma,tangent,normal,kap,kd
    def flat_field(self,Y,level=2):
        s=Y[:,0]+self.L/2;y=Y[:,1];w=Y[:,2]
        p,dp,ddp=positive_square(-s,self.e1);q,dq,ddq=positive_square(s-self.L,self.e1)
        A2=y*y+p+q
        A=np.sqrt(np.maximum(A2,(self.b/4)**2))
        B1=-dp+dq;B2=ddp+ddq
        gA=np.column_stack((B1/(2*A),y/A,np.zeros_like(A)))
        p,dp,ddp=positive_square(A-self.b,self.e2)
        F=(w*w+p-self.rho*self.rho)/(2*self.rho)
        if level==0:return F
        G=dp[:,None]*gA;G[:,2]+=2*w;G/=2*self.rho
        if level==1:return F,G
        HA=-gA[:,:,None]*gA[:,None,:]
        HA[:,0,0]+=B2/2;HA[:,1,1]+=1;HA/=A[:,None,None]
        H=dp[:,None,None]*HA+ddp[:,None,None]*gA[:,:,None]*gA[:,None,:]
        H[:,2,2]+=2;H/=2*self.rho
        return F,G,H
    def directions(self,q,u):
        q,u=np.broadcast_arrays(np.asarray(q),np.asarray(u));sg=np.where(q<=.5,1.,-1.);s=np.minimum(q,1-q)
        rv=self.radius(s);rd=sg*self.radius(s,nu=1);rdd=self.radius(s,nu=2)
        rj=Jet2(rv,np.stack((rd,0*rd),axis=-1),
            np.stack((rdd,0*rd,0*rd,0*rd),axis=-1).reshape(q.shape+(2,2)))
        w=self.c['hard_coordinate_width'];span=.5-w;t=np.clip((s-w)/span,0,1);active=s>w
        f=1-6*t**3+8*t**4-3*t**5
        fd=np.where(active,(-18*t*t+32*t**3-15*t**4)/span,0.)
        fdd=np.where(active,(-36*t+96*t*t-60*t**3)/span**2,0.)
        fj=Jet2(sg*f,np.stack((fd,0*fd),axis=-1),
            np.stack((sg*fdd,0*fd,0*fd,0*fd),axis=-1).reshape(q.shape+(2,2)))
        Z=fj*self.a/rj
        uj=Jet2(u,np.stack((np.zeros_like(u),np.ones_like(u)),axis=-1))
        x=-self.L/2*Z+self.a*uj.cos();y=self.a*uj.sin();w=self.rho*Z
        return np.stack((x.v,y.v,w.v),axis=-1),np.stack((x.g,y.g,w.g),axis=-1),np.stack((x.h,y.h,w.h),axis=-1)
    def batch(self,q,u):
        V,Vi,Vij=self.directions(q,u)
        box=np.array([self.L/2+self.b+self.rho,self.b+self.rho,self.rho])
        hi=np.min(np.divide(box,abs(V),out=np.full_like(V,np.inf),where=abs(V)>0),axis=1)+1e-7
        lo=np.zeros(len(V))
        for unused in range(self.c['ray_bisections']):
            t=(lo+hi)/2;v=self.flat_field(t[:,None]*V,0);inside=v<0
            lo=np.where(inside,t,lo);hi=np.where(inside,hi,t)
        t=(lo+hi)/2
        for unused in range(2):
            f,g=self.flat_field(t[:,None]*V,1);t-=f/dot(g,V)
        Y=t[:,None]*V;f,g,H=self.flat_field(Y,2);den=dot(g,V)
        if np.any(den<=0):raise ArithmeticError('Convex radial chart lost transversality')
        ti=-t[:,None]*np.einsum('ni,nai->na',g,Vi)/den[:,None]
        Yi=ti[:,:,None]*V[:,None,:]+t[:,None,None]*Vi
        mix=ti[:,:,None,None]*Vi[:,None,:,:]+ti[:,None,:,None]*Vi[:,:,None,:]+t[:,None,None,None]*Vij
        tij=-(np.einsum('ni,nabi->nab',g,mix)+np.einsum('nai,nij,nbj->nab',Yi,H,Yi))/den[:,None,None]
        Yij=tij[:,:,:,None]*V[:,None,None,:]+mix
        s=Y[:,0]+self.L/2;y=Y[:,1];w=Y[:,2]
        C,T,N,k,kd=self.curve(s);A=(1+w*k)[:,None]*T
        X=C+w[:,None]*N;X[:,1]=y
        def push(d):
            out=d[...,0,None]*A.reshape((len(A),)+(1,)*(d.ndim-2)+(3,))
            out+=d[...,2,None]*N.reshape((len(A),)+(1,)*(d.ndim-2)+(3,))
            out[...,1]+=d[...,1]
            return out
        Xi=push(Yi);Xij=push(Yij)
        ss=(w*kd)[:,None]*T-(k*(1+w*k))[:,None]*N
        st=k[:,None]*T
        Xij+=Yi[:,:,0,None,None]*Yi[:,None,:,0,None]*ss[:,None,None,:]
        Xij+=(Yi[:,:,0,None,None]*Yi[:,None,:,2,None]+Yi[:,:,2,None,None]*Yi[:,None,:,0,None])*st[:,None,None,:]
        W=np.stack((X,Xi[:,0],Xi[:,1],Xij[:,0,0],Xij[:,0,1],Xij[:,1,1]))
        area=np.linalg.norm(np.cross(W[1],W[2]),axis=1)
        return W,dict(flat_position=Y,flat_field_residual=f,flat_gradient=g,
            ray_slope=den/np.linalg.norm(V,axis=1),bend_factor=1+w*k,area=area,
            material_direction_determinant=dot(V,np.cross(Vi[:,0],Vi[:,1])))
    def evaluate(self,q,u):
        q,u=np.broadcast_arrays(np.asarray(q),np.asarray(u));q=q.ravel();u=u.ravel()
        fields=[];diags=[]
        for i in range(0,len(q),self.c['ray_batch']):
            W,d=self.batch(q[i:i+self.c['ray_batch']],u[i:i+self.c['ray_batch']]);fields.append(W);diags.append(d)
        return np.concatenate(fields,axis=1),{k:np.concatenate([d[k] for d in diags]) for k in diags[0]}
    def grid(self,q,u):
        a,b=np.meshgrid(q,u,indexing='ij');return self.evaluate(a,b)
    def caps(self,angles,radial):
        u=2*np.pi*np.arange(angles)/angles;X=[];N=[]
        for side in [1,-1]:
            centre=np.array([0.,0.,side*self.height+self.rho])
            for r in radial:
                X.extend(centre+np.column_stack((side*r*np.cos(u),r*np.sin(u),np.zeros_like(u))))
                N.extend(np.broadcast_to(np.array([0.,0.,1.]),(len(u),3)))
        return np.asarray(X),np.asarray(N)
