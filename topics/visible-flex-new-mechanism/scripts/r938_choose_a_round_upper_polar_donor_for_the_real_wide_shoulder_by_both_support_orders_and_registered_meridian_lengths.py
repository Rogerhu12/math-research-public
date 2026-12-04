"""Select true round polar donors using the registered wide shoulder, complete polar supports, and both mirror lengths."""
import numpy as np
from scipy.integrate import trapezoid
import r938_keep_the_two_registered_support_rims_by_a_continuous_angular_maximum_and_invert_the_actual_spatial_height as smooth
from r938_compare_translated_wide_rim_distances_and_vary_the_physical_lengths_of_their_registered_paths import turns,norm

def crown_support(N,cut):
    z=N[...,2];rr=norm(N);horizontal=np.hypot(N[...,0],N[...,1])
    return np.where(z>=rr*np.cos(cut),rr,z*np.cos(cut)+horizontal*np.sin(cut))

def softplus(s,w):
    t=np.clip((s+w)/(2*w),0,1)
    return np.where(s<=-w,0.,np.where(s>=w,s,2*w*(7*t**5-14*t**6+10*t**7-2.5*t**8)))

def sphere_co(height,S,theta,reverse=True,modes=2):
    theta=np.asarray(theta);n=len(theta);f=np.zeros((n,3,modes,3),complex)
    sn=np.sin(theta);cs=np.cos(theta)
    sine=(sn,cs,-sn);cosine=(cs,-sn,-cs)
    signs=np.array([1.,-1.,1.]) if reverse else np.ones(3)
    for i in range(3):
        h=S**(1-i)*signs[i]
        f[:,i,1,0]=h*sine[i];f[:,i,1,1]=-1j*h*sine[i]
        f[:,i,0,2]=h*cosine[i]+(height-S if i==0 else 0.)
    return f

GL_NODES,GL_WEIGHTS=np.polynomial.legendre.leggauss(12)

class Taper:
    # End the contracted spherical meridian on a horizontal circle by a
    # nonnegative meridian radius. The spherical hard cap stays exact on an open collar.
    def __init__(self,S,H,cut,r,w):
        self.b=S-r;self.c=H-S;self.a=cut+w/3;self.end=cut+w;self.w=self.end-self.a
        self.nodes,self.weights=GL_NODES,GL_WEIGHTS
        self.rad=np.polynomial.Polynomial([1.,0,0,-10.,15.,-6.])
    def value(self,t,jet=False):
        b,c,a=self.b,self.c,self.a
        u=np.clip((t-a)/self.w,0,1);dt=self.w*u
        tt=a+dt[:,None]*(self.nodes+1)/2
        beta=self.rad(u[:,None]*(self.nodes+1)/2)
        R=b*np.sin(a)+b*dt*((beta*np.cos(tt))@self.weights)/2
        Z=c+b*np.cos(a)-b*dt*((beta*np.sin(tt))@self.weights)/2
        core=t<=a
        R=np.where(core,b*np.sin(t),R);Z=np.where(core,c+b*np.cos(t),Z)
        if not jet:return R,Z
        rho=b*self.rad(u);rhob=b*self.rad.deriv()(u)/self.w*((t>a)&(t<self.end))
        return R,Z,rho*np.cos(t),-rho*np.sin(t),rhob*np.cos(t)-rho*np.sin(t),-rhob*np.sin(t)-rho*np.cos(t)

class Survey:
    def __init__(self,co,o):
        self.o=o;u=2*np.pi*np.arange(o['round_port_angles'])/o['round_port_angles']
        f=smooth.S.sample(co,u);X,T,U=f[:3];N=np.cross(U,T);N/=norm(N)[:,None];r=o['auxiliary_radius']
        self.X,self.N,self.C,self.u=X,N,X-r*N,u;self.r=r
        self.ss=np.array([0,len(u)//4]);self.width=o['round_smooth_width']
        self.phi=np.linspace(0,np.pi,641);si=np.sin(self.phi);cz=np.cos(self.phi)
        self.cache=np.array([np.max(self.C[:,i,None]*si[None,:]+self.C[:,2,None]*cz[None,:],axis=0) for i in (0,1)])
        self.boundary=np.arccos(self.N[self.ss,2])
    def candidate(self,S,H,cut):
        o=self.o;r=self.r
        tp=Taper(S,H,cut,r,o['polar_taper']);rr,zz=tp.value(np.array([np.pi]))
        left=np.sum(self.N*self.C,axis=1)-rr[0]*np.hypot(self.N[:,0],self.N[:,1])-zz[0]*self.N[:,2]
        # Use the curved cap through the full open spherical strip and the
        # complete contracted shoulder. The lower normals point below the taper.
        if cut+o['polar_taper']>=np.min(np.arccos(self.N[:,2])):return None
        relative=self.C-np.array([0.,0.,H-S]);right=(S-r)-crown_support(relative,cut+o['polar_taper']/3)
        margin=float(min(left.min(),right.min()))
        # The contracted center lies within this ball on the full tapered piece.
        t=np.linspace(0,cut+o['polar_taper'],81);rad,z=tp.value(t);outer=float(np.max(np.hypot(rad,z))+r+self.width*35/256)
        if margin<=self.width+o['true_port_room'] or outer>o['origin_budget'] or H-S+S*np.cos(cut)<=o['minimum_upper_rim_height']:return None
        G=len(self.u);rad=S*np.sin(cut)
        upper=np.column_stack((rad*np.cos(self.u),rad*np.sin(self.u),np.full(G,H-S+S*np.cos(cut))))
        normal=np.column_stack((np.sin(cut)*np.cos(self.u),np.sin(cut)*np.sin(self.u),np.full(G,np.cos(cut))))
        chord,fl=turns(self.X,upper,self.N,normal,10/max(2*H,2*float(np.max(abs(self.X[:,0])))))
        lengths=[]
        for j,lo in enumerate(self.ss):
            t=np.linspace(cut,self.boundary[j],81);cr,cz=tp.value(t);right=cr*np.sin(t)+cz*np.cos(t)
            left=np.interp(t,self.phi,self.cache[j]);f=left+softplus(right-left,self.width)
            ends=self.C[lo,j]*np.cos(t[-1])-self.C[lo,2]*np.sin(t[-1])+(H-S)*np.sin(cut)
            lengths.append(float(trapezoid(f+r,t)+ends))
        req=float(max(fl));short=min(lengths)
        score=abs(lengths[0]-lengths[1])+2.5*max(req-short,0.)+.04*(float(max(chord))-float(min(chord)))
        return dict(S=S,H=H,cut=cut,circumference_radius=float(rad),max_hard_chord=float(max(chord)),min_hard_chord=float(min(chord)),
            reach_conditional_hard_lower=req,approx_mirror_lengths=lengths,screening_score=score,hard_support_slack=margin,
            contracted_curve_outer_plus_rolling_radius=outer)
