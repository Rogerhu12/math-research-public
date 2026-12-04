"""Transport the actual boundary Fourier coefficients and close both physical mirrors before length registration."""
from functools import lru_cache
from math import comb
import numpy as np
from numpy.polynomial import Polynomial

import r938_bound_the_center_and_ray_of_each_closed_mirror_latitude_before_angular_registration as geom
import r938_extend_the_continuous_transverse_mirror_acceleration_by_four_centered_angular_differences as extension

Q=geom.Q
CUTOFF=Polynomial([1.,0.,-1.])**5


def physical_weights(s,L,side,k,width):
    widths=np.asarray(width,dtype=float)
    sign=1-2*side;v=(s if side==0 else L-s)/widths
    return np.stack([np.where(v<=1,(widths*sign)**(k-i)*geom.basis[k].deriv(i)(np.minimum(v,1)),0.) for i in range(3)])


def cut_jet(v,side,width):
    w,w1,w2=width;sign=1-2*side;t=(v if side==0 else 1-v)/w
    t1=-t*w1/w;t2=t*(2*(w1/w)**2-w2/w)
    out=np.zeros((3,3,len(v)))
    for j in range(3):
        g,g1,g2=[CUTOFF.deriv(j+i)(t) for i in range(3)]
        scale=(sign/w)**j
        out[:,j]=scale*np.stack((g,g1*t1-j*w1/w*g,
            g2*t1**2+g1*(t2-2*j*(w1/w)*t1)+(j*(j+1)*(w1/w)**2-j*w2/w)*g))
    return out


class Curves(geom.Curves):
    def __init__(self,data,ends,opt):
        self.axis=geom.lift.MirrorLift(data);self.L=self.axis.L;self.ends=ends;self.op=opt
        self.ports=self.rims(np.array([0.,1.]))
        self.delta=[];self.curvature_ends=[]
        for h,raw in enumerate(self.ports):
            p,G=self.axial(h*self.L)
            self.delta.append((raw[:,0]-G,raw[:,1]-self.axis_speeds(p)))
            self.curvature_ends.append(raw[0,2]-self.acceleration(h*self.L))
        n=opt['port_fourier_nodes'];k=opt['port_fourier_modes']
        if n%4 or not 1<2*k<n:raise ValueError('The resolved hard-rim modes must lie below Nyquist')
        self.m=np.arange(k+1);self.controls=None
        block=self.rims(4*np.arange(n)/n)
        self.cf=[2*np.fft.rfft(b[:,0],axis=1)[:,:k+1]/n for b in block]
        for c in self.cf:c[:,0]*=.5
        self.widths=[a/(1+self.m/b) for a,b in zip(
            (self.L,self.L,opt['acceleration_width']),opt['frequency_width_scales'],strict=True)]
        self.restwidth=[a/(1+(k+1)/b) for a,b in zip(
            (self.L,self.L,opt['acceleration_width']),opt['frequency_width_scales'],strict=True)]
        B=self.raw(0.,np.array([0.,1.]),self.ports);E=self.raw(self.L,np.array([0.,1.]),self.ports)
        self.port_identity_error=max(float(np.max(abs(B-self.ports[0]))),float(np.max(abs(E-self.ports[1]))))
        if self.port_identity_error>1.e-7:raise ValueError('The finite projected port or one of its derivatives changed')
        # The Hermite supports close with two zero derivatives. Their interior seams
        # do not split the source value; the adaptive trace follows its actual values.
        knots=np.unique(np.r_[self.axis.knot,0.,self.L,self.L/2,opt['port_width'],self.L-opt['port_width']])
        trace,self.trace_read=extension.build_trace(self.curvature_residual,knots,opt['trace_tolerance'],opt['trace_depth'])
        self.kernel=extension.FourDifferences(trace)
        self.worst_trace_check=0.
        self.angle_endpoint_error=np.max(np.linalg.norm(self.curvature_ends,axis=-1),axis=0).tolist()

    def raw(self,s,v,port=None):
        phase=np.exp(1j*Q*v[:,None]*self.m[None,:])
        angular=np.stack([phase*(1j*Q*self.m)**j for j in range(3)])
        out=np.zeros((3,3,len(v),3))
        for h,cf in enumerate(self.cf):
            for k in range(3):
                W=physical_weights(s,self.L,h,k,self.widths[k])
                dc=geom.radial_card(s,self.L,h,self.restwidth[k],k)
                if np.any(dc):
                    if port is None:port=self.rims(v)
                    source=np.einsum('jvm,md->jvd',angular,cf[k],optimize=True).real
                    out+=np.einsum('i,jvd->ijvd',dc,port[h][k]-source)
                if not np.any(W):continue
                out+=np.einsum('im,jvm,md->ijvd',W,angular,cf[k],optimize=True).real
        return out

    def curvature_residual(self,s_values):
        out=[];u=np.array([0.,1.])
        for s in s_values:
            m=self.acceleration(float(s))
            for h,diff in enumerate(self.curvature_ends):m+=geom.radial_card(s,self.L,h,self.op['port_width'],0)[0]*diff
            r=m-self.raw(float(s),u,self.ports)[0,2]
            if s==0. or s==self.L:
                if np.max(abs(r))>1.e-7:raise ArithmeticError('Incompatible hard corner acceleration')
                r[:]=0.
            out.append(np.stack((m,r)))
        return np.asarray(out)

    def corner_width(self,s,width,center):
        if center:return np.array([width,0.,0.])
        if s==0 or s==self.L:return np.zeros(3)
        x=np.pi*s/self.L;sn=np.sin(x);cn=np.cos(x);d=np.pi/self.L
        a=self.op['end_corner_scale'];f=sn/(a+sn)
        return width*np.array([f,a*cn*d/(a+sn)**2,-a*sn*d**2/(a+sn)**2-2*a*(cn*d)**2/(a+sn)**3])

    def physical_corner(self,source,s,v,side,width,center):
        W=self.corner_width(s,width,center)
        if W[0]<=0:return
        t=v if side==0 else 1-v;ids=np.flatnonzero(t<W[0])
        if not len(ids):return
        K=self.kernel.jet(s,v[ids],self.op['difference_scale'],side)[:,:,:,int(not center),side]
        f=cut_jet(v[ids],side,W)
        for i in range(3):
            for j in range(3):
                source[i,j,ids]+=sum(comb(i,a)*comb(j,b)*f[a,b,:,None]*K[i-a,j-b]
                    for a in range(i+1) for b in range(j+1))

    def fields(self,s,v,width,bulge,port=None):
        p,G,U=self.axes(float(s));u=np.array([0.,1.]);V=self.raw(s,v,port);A=self.raw(s,u,self.ports)
        C=self.elementary(G,'chord',v,0.);AC=self.elementary(G,'chord',u,0.)
        for B,B0,small in ((C,AC,True),(V,A,False)):
            for i in (0,1):
                # The correction in value and first angle derivative is broad on the
                # transported rims. Its angular second derivative at either axis is zero.
                width1=width if small else 1.
                B+=geom.basis_term(G[:,i]-B0[:,0,i],geom.card(v,width1,i,0))
                B+=geom.basis_term(U[:,i]-B0[:,1,i],geom.card(v,width1,i,1))
                self.physical_corner(B,s,v,i,width,small)
        if self.controls is not None:V+=self.controls(s,v)
        # A homogeneous global vertical mode can supply a nonzero outward length ray.
        a=s/self.L;r=np.array([64*a**3*(1-a)**3,
            192*a*a*(1-a)**2*(1-2*a)/self.L,
            384*a*(1-a)*(1-5*a+5*a*a)/self.L**2])
        phase=2*np.pi*v
        B=np.stack([(3*(j==0)-4*(2*np.pi)**j*np.cos(phase+j*Q)+(4*np.pi)**j*np.cos(2*phase+j*Q))/8 for j in range(3)])
        V[:,:,:,2]+=bulge*np.einsum('i,jv->ijv',r,B)
        target=np.broadcast_to((p*Q)[:,None],(3,len(v))).copy();tv=np.zeros(len(v))
        for h in (0,1):
            dx=s-h*self.L;weights=geom.radial_card(s,self.L,h,self.op['port_width'],0)
            if not np.any(weights):continue
            if port is None:port=self.rims(v)
            D=self.donor(port[h],dx);vel=np.linalg.norm(D[0,1],axis=-1);e=D[0,1]/vel[:,None]
            mean=lambda x,y:np.sum(x*y,axis=-1)
            vs=mean(e,D[1,1]);vss=mean(e,D[2,1])+(mean(D[1,1],D[1,1])-vs**2)/vel
            old=self.axial(h*self.L)[0];taylor=np.array([old[0]+dx*old[1]+.5*dx**2*old[2],old[1]+dx*old[2],old[2]])
            target+=geom.times(weights,np.stack((vel,vs,vss))-Q*taylor[:,None])
            tv+=weights[0]*mean(e,D[0,2])
        return C,V-C,target,tv
