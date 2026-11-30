"""Spherical area and positive angular transport proposals from the actual fixed material radius."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import brentq
from r940c_one_meridian_coordinate_and_two_spherical_mass_maps_on_the_disk import bump,PositiveMap
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import power,dotjets
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class Density:
    def __init__(self,mer,world,c,radial,angles,shift):
        splits=np.r_[0.,mer.ends];s=np.unique(np.r_[np.linspace(0,1,radial+1),splits])
        x=s[:-1]+shift*np.diff(s);ws=np.diff(s)
        self.x=x;self.dx=ws;self.p=2*np.pi*np.arange(angles)/angles
        xx,pp=np.meshgrid(x,self.p,indexing='ij')
        Y,g=mer.read(world,xx.ravel(),pp.ravel());Y[:,0]-=c
        R=power(dotjets(Y,Y),.5)
        v=Y[:,0];T=Y[:,1];C=Y[:,2]
        jac=np.einsum('ni,ni->n',v,np.cross(T,C))/R[:,0]**3
        self.orientation=float(np.sign(jac.mean()))
        self.donor=(jac*self.orientation).reshape(xx.shape)
        if np.min(self.donor)<=0:raise ArithmeticError('radial projection changed orientation on the density grid')
        self.xx=xx;self.pp=pp;self.R=R[:,[0,1,2]].reshape(*xx.shape,3)
        self.G=g.reshape(*xx.shape,2);self.vol=np.sqrt(np.prod(self.G,axis=2));self.mass=self.area(self.donor)
    def area(self,f):return float(2*np.pi*(self.dx@np.mean(f,axis=1)))
    def field(self,label):
        return bump(self.xx.ravel(),self.pp.ravel(),label)[:,:3].reshape(*self.xx.shape,3)
    def density(self,field,amplitude,level=1.):
        q=self.R+amplitude*field;u=np.sum(q[:,:,1:]**2/self.G,axis=2)
        d=self.vol*np.sqrt(level*np.maximum(level-u,0.))/q[:,:,0]**2
        if np.min(q[:,:,0])<=0:raise ArithmeticError('nonpositive physical radius')
        return d,float(u.max())
    def values(self,label,amplitude):
        f=self.field(label);d,u=self.density(f,amplitude)
        q=self.R+amplitude*f;dot=np.sum(q[:,:,1:]*f[:,:,1:]/self.G,axis=2)
        rad=np.sqrt(np.maximum(1-np.sum(q[:,:,1:]**2/self.G,axis=2),1.e-30))
        der=self.vol*(-2*f[:,:,0]*rad/q[:,:,0]**3-dot/(q[:,:,0]**2*rad))
        return self.area(d),u,self.area(der)
    def diagnose(self,label,amplitude):
        f=self.field(label);a,u,der=self.values(label,amplitude)
        def width(eta):
            lo,_=self.density(f,amplitude,1.-eta);hi,_=self.density(f,amplitude,1.+eta)
            return self.area(lo),self.area(hi)
        return dict(donor_free_mass=self.mass,prescribed_free_mass=a,difference=a-self.mass,maximum_radial_gradient_squared=u,
                    directional_area_derivative=der,eta_windows=[[e,*width(e)] for e in (1e-6,.01,.10,.15)],
                    signed_projection_orientation=self.orientation,positive_donor_lower=float(self.donor.min()),directed_bound=False)


def primitive(d):
    n=d.shape[1];mean=d.mean(axis=1);F=np.fft.rfft(d/mean[:,None]-1.,axis=1)
    j=np.arange(1,F.shape[1]);F[:,0]=0;F[:,1:]/=(1j*j[None])
    if n%2==0:F[:,-1]=0
    return np.fft.irfft(F,n=n,axis=1)


def fitted_map(table,field,amp,gain,cuts,K,stream):
    desired,u=table.density(field,amp)
    if u>=1:raise ArithmeticError('target angular metric lost positivity on the physical table')
    x,p=table.x,table.p;lo,hi=cuts[[0,-1]]
    src=table.donor
    m0=src.mean(axis=1);m1=desired.mean(axis=1)
    # A finite density model on an interior annulus fixes both original open ends.
    # Residual true mass and all geometric effects are read again independently.
    A0=np.r_[0.,np.cumsum(table.dx*m0)];A1=np.r_[0.,np.cumsum(table.dx*m1)]
    xb=np.r_[0.,np.cumsum(table.dx)];A1*=A0[-1]/A1[-1]
    now=np.broadcast_to(np.interp(x,xb,A1)[:,None]/A0[-1],desired.shape)
    H0=primitive(src);H1=primitive(desired);dst=p[None]+H1
    # Generating function U_new*angle + a*chi(U_new)*sin(m*angle) in normalized area/angle coordinates.
    strength,m,phase=stream;U=now.copy();arg=m*dst+phase
    def envelope(u):
        v=np.clip((u-.035)/.93,0.,1.);h=v*(1-v)
        return 256*h**4,1024*h**3*(1-2*v)/.93
    if abs(strength*m)*16/.93>=1:raise ValueError('nonmonotone proposed angular area generating function')
    for _ in range(8):
        w,dr=envelope(U);U-=(U+strength*m*w*np.cos(arg)-now)/(1+strength*m*dr*np.cos(arg))
    w,dr=envelope(U);gap=U+strength*m*w*np.cos(arg)-now
    if np.max(abs(gap))>2e-12 or np.min(U)<-1e-12 or np.max(U)>1+1e-12:raise ArithmeticError('area clock inverse residual')
    dst=dst+strength*dr*np.sin(arg);xm=np.interp(U*A0[-1],A0,xb)
    high=np.clip(np.searchsorted(x,xm,side='right'),1,len(x)-1)
    frac=np.clip((xm-x[high-1])/(x[high]-x[high-1]),0.,1.)
    # True source angular primitive is interpolated at each new radial position.
    N=len(p);tau=2*np.pi
    base=p[None]+H0;end=np.column_stack((base,base[:,0]+tau))
    if np.min(np.diff(end,axis=1))<=0:raise ArithmeticError('sampled donor angular maps lost positivity')
    start=(1-frac)*H0[high-1,0]+frac*H0[high,0]
    cycles=np.floor((dst-start)/tau);target=dst-tau*cycles
    loidx=np.zeros_like(high);hiidx=np.full_like(high,N)
    for _ in range(int(np.ceil(np.log2(N)))+1):
        mid=(loidx+hiidx)//2
        y=(1-frac)*end[high-1,mid]+frac*end[high,mid]
        left=y<=target;loidx=np.where(left,mid,loidx);hiidx=np.where(left,hiidx,mid)
    loidx=np.minimum(loidx,N-1);hiidx=loidx+1
    left=(1-frac)*end[high-1,loidx]+frac*end[high,loidx];right=(1-frac)*end[high-1,hiidx]+frac*end[high,hiidx]
    actual_p=tau*((loidx+(target-left)/(right-left))/N+cycles)
    displacement=np.stack((xm-x[:,None],actual_p-p[None]),axis=2)
    coeff=np.fft.rfft(displacement,axis=1)/N;F=coeff[:,1:K+1]
    b=np.concatenate((coeff[:,:1].real,2*F.real,-2*F.imag),axis=1).transpose(0,2,1)
    kn=np.r_[[lo]*3,cuts,[hi]*3];inside=(x>lo)&(x<hi);M=BSpline.design_matrix(x[inside],kn,3).toarray()
    co=np.zeros((M.shape[1],2,1+2*K))
    co[3:-3]=np.linalg.lstsq(M[:,3:-3],b[inside].reshape(inside.sum(),-1),rcond=1e-10)[0].reshape(M.shape[1]-6,2,1+2*K)
    for _ in range(15):
        try:return PositiveMap(cuts,gain*co),gain
        except ValueError:gain*=.67
    raise ArithmeticError('no positive fitted two-dimensional mass chart')


@measured('actual_spherical_density_radius_calibration_and_both_positive_free_disk_maps')
def offers(world,mer,c,it):
    p=Density(mer,world,c,117+14*it,79+8*it,.5)
    check=Density(mer,world,c,157+8*it,103+10*it,.557)
    windows=[(.03,.92,0,False),(.05,.63,0,False),(.45,.98,0,False),(.19,.90,1,False),(.14,.87,1,True)]
    cuts=np.linspace(.002,.998,47+4*it);proposals=[];report=[]
    for label in windows:
        F=p.field(label);zero,u,der=p.values(label,0.)
        row=dict(label=label,zero=p.diagnose(label,0.),independent_zero=check.diagnose(label,0.),proposed=[]);report.append(row)
        samples=[]
        for amp in (-.16,-.10,-.05,-.02,0.,.02,.05,.10,.16):
            d,umax=p.density(F,amp)
            if umax<1:samples.append((amp,p.area(d)-p.mass))
        roots=[]
        for (a,z),(b,v) in zip(samples,samples[1:]):
            if z*v<=0:
                try:
                    def miss(h):
                        d,umax=p.density(F,h)
                        if umax>=1:raise ValueError('crossed target transversality')
                        return p.area(d)-p.mass
                    roots.append(brentq(miss,a,b,xtol=2e-13))
                except ValueError:pass
        amps=([min(roots,key=abs)] if roots else [])+[0.]
        if not roots and abs(der)>1e-8:amps.append(np.clip((p.mass-zero)/der,-.04,.04))
        if label!=windows[0]:amps=[h for h in amps if abs(h)>1e-10]
        for amp in amps:
            if p.density(F,amp)[1]>=1:continue
            info=check.diagnose(label,amp)
            streams=[(0.,1,0.),(.011,1,0.),(-.011,1,0.),(.011,1,np.pi/2),(-.011,1,np.pi/2),(.005,2,0.),(-.005,2,0.)]
            for stream,gain in [(v,1.) for v in streams]+[(streams[0],v) for v in (.46,.17,-.21)]:
                try:f,actual=fitted_map(p,F,amp,gain,cuts,12+2*it,stream)
                except ArithmeticError as exc:row['proposed'].append(dict(error=str(exc)));continue
                rec=dict(radius=float(amp),requested_gain=gain,actual_gain=actual,radial_positive=f.radial_lower,
                         angular_positive=f.angular_lower,full_positive_determinant=f.det_lower,canonical_area_stream=stream,check=info)
                proposals.append((f,label,float(amp),rec));row['proposed'].append(rec)
    return proposals,report
