"""Carry the first hard density through its short turn, then vary the full inverse angular label."""
import hashlib
import numpy as np
from numpy.polynomial import Polynomial
from scipy.interpolate import BPoly
from r938_join_positive_longitude_densities_separately_on_each_attained_intrinsic_curvature_branch import BranchTransport,Frame
from r938_fit_positive_inverse_longitude_densities_to_both_registered_small_core_gauss_rims import TAU,norm


class Carry(BranchTransport):
    def carry(self):
        if len(self.segments)<3 or abs(self.segments[0].d)>.001:raise ValueError('No short first scalar excursion')
        A,B=self.segments[:2];basis=BPoly.from_power_basis(self.h.f).c
        A.jB=A.jA.copy();A.jC=A.jA.copy()
        A.zB=A.zA+A.d*(A.jA+A.prefix[-1,2:])
        A.central_lower=float(np.min(basis@A.jC));B.zA=A.zB.copy();B.jA=A.jA.copy()
        full=(B.zB-B.zA)/B.d
        if np.min(basis@full)<=0:raise ValueError('The propagated turn did not leave a positive second-branch mean')
        for _ in range(20):
            w=B.radius;B.inner=min(B.inner,.05*w);B.breaks=np.array([0,w/8,w,1-w,1-w/8,1])
            raw=B.integral(B.breaks[:-1],B.breaks[1:]);s=raw.sum(axis=0);l,r=s[:2]
            B.jC=(full-l*B.jA-r*B.jB-s[2:])/(1-l-r)
            B.central_lower=float(np.min(basis@B.jC))
            if B.central_lower>.025:break
            B.radius*=.75
        else:raise ArithmeticError('No admissible second-branch width')
        B.prefix=np.vstack((np.zeros(9),np.cumsum(raw,axis=0)));self._rad={}
        self.jC=np.array([s.jC for s in self.segments]);self.amplitude=0.
        r_hi,r_lo=self.F.r_of_y(self.turn[1:3]);from scipy.optimize import brentq
        rr=[brentq(lambda r:self.g.geometry(np.array([r]))[1][0]-(B.ta+B.d*x),r_lo,r_hi) for x in B.breaks[1:-1]]
        self.breaks=np.unique(np.r_[self.breaks,self.C.coordinate(np.array(rr))])
        return self


class Shear:
    """M=integral t_y w has compact support on individual branches; odd pi-periodic angular modes."""
    def __init__(self,base,ranges,frequencies):
        self.base=base;self.C=base.C;self.g=base.g;self.F=base.F;self.T=base.T
        self.ranges=np.asarray(ranges);self.modes=np.asarray(frequencies,dtype=int)
        if np.any(self.modes%2) or np.any(self.modes<=0):raise ValueError('Even angular harmonic required')
        self.n=len(self.ranges)*len(self.modes);self.control=np.zeros(self.n)
        v=Polynomial([0.,1.]);self.b=(4*v*(1-v))**5;self.bd=self.b.deriv();self.bdd=self.b.deriv(2)
        self.breaks=base.breaks
    def radial(self,y):return self.base.radial(y)
    def functions(self,co,y):
        P,t,K=co[:3];which=np.clip(np.searchsorted(self.base.turn,y,side='right')-1,0,len(self.base.segments)-1)
        s=self.base.segments[which];x=(t-s.ta)/s.d;v=np.zeros((3,len(self.ranges)))
        for i,(section,a,b) in enumerate(self.ranges):
            if int(section)!=which or x<=a or x>=b:continue
            u=(x-a)/(b-a);den=4.1
            v[0,i]=self.bd(u)/den
            v[1,i]=s.d*(b-a)*self.b(u)/den
            v[2,i]=K*P*P*self.bdd(u)/(den*s.d*(b-a))
        return v
    def kernel(self,y,theta,co=None):
        if co is None:co=self.base.coefficients([y])[0]
        P,t,K,H,j,jy,c,cp,phi0,w,wy,dp=co
        W,M,Wy=self.functions(co,y);v=np.asarray(theta)
        base=self.base.per_angle(co,v,np.zeros(len(v)))
        Z,Zd,J,JJ,Jy,ph=base;flow=cp+self.base.amplitude*wy+Jy
        sin=np.sin(v[:,None]*self.modes);ds=np.cos(v[:,None]*self.modes)*self.modes;dds=-sin*self.modes**2
        def col(rad,ang):return (rad[None,:,None]*ang[:,None,:]).reshape(len(v),self.n)
        D=[col(M,ds),col(M,dds),col(W,ds),col(t*W-M,sin),col(Wy,sin),col(W,sin)]
        orig=np.stack((Z,Zd,J,ph,flow,c+self.base.amplitude*w+JJ))
        return np.array([P,K*P*P]),orig,D
    def station(self,y,theta,co=None):
        g,original,D=self.kernel(y,theta,co)
        delta=np.array([A@self.control for A in D])
        return g,original+delta
    def evaluate(self,y,u):
        y,u=np.broadcast_arrays(y,u);sh=y.shape;u=u.ravel()
        yy,ind=np.unique(y.ravel(),return_inverse=True);output={}
        for i,co in enumerate(self.base.coefficients(yy)):
            take=np.flatnonzero(ind==i);P,t,K,H,j0,jy,c,cp,p0,w,wy,dp=co
            angle=u[take]-(c+self.base.amplitude*w);turn=np.floor(angle/TAU);q=angle-turn*TAU
            W,M,Y=self.functions(co,yy[i]);B=self.control.reshape(len(W),-1)
            wcoef=W@B
            mass=self.base.h.primitive(self.base.h.x)@j0-self.base.h.zero@j0+np.sin(self.base.h.x[:,None]*self.modes)@wcoef
            if np.min(np.diff(mass))<=0:raise ValueError('Nonmonotone changed material angle')
            j=np.clip(np.searchsorted(mass,q,side='right')-1,0,len(mass)-2)
            lo=self.base.h.x[j];hi=self.base.h.x[j+1];theta=lo+(hi-lo)*(q-mass[j])/(mass[j+1]-mass[j])
            for _ in range(34):
                diff=(self.base.h.primitive(theta)-self.base.h.zero)@j0+np.sin(theta[:,None]*self.modes)@wcoef-q
                if np.max(abs(diff),initial=0)<3e-13:break
                rate=self.base.h.f(theta)@j0+(np.cos(theta[:,None]*self.modes)*self.modes)@wcoef
                lo=np.where(diff<0,theta,lo);hi=np.where(diff>=0,theta,hi);a=theta-diff/rate
                theta=np.where(abs(diff)<2e-14,theta,np.where((a>lo)&(a<hi),a,(lo+hi)/2))
            if np.max(abs(diff),initial=0)>8e-12:raise ValueError('Angular change failed inversion')
            _,vals=self.station(yy[i],theta,co);z,zth,j,phi,flow,_=vals
            if min(j)<=0 or max(abs(z))>=1:raise ValueError('Changed angular chart is singular')
            b=np.sqrt(1-z*z);az=np.column_stack((-np.sin(theta),np.cos(theta),np.zeros(len(take))))
            N=np.column_stack((b*np.cos(theta),b*np.sin(theta),z));bz=np.cross(N,az)
            e=np.cos(phi)[:,None]*az+np.sin(phi)[:,None]*bz;T=np.cross(N,e)
            Nu=(b[:,None]*az+(zth/b)[:,None]*bz)/j[:,None]
            Ny=(K*P*P*j/b)[:,None]*bz-flow[:,None]*Nu
            pair=lambda a,b:np.sum(a*b,axis=-1)[:,None]
            eu=t*T-pair(Nu,e)*N;ey=-pair(Ny,e)*N;Tu=-t*e-pair(Nu,T)*N;Ty=-pair(Ny,T)*N
            Uuy=P*(ey-t*e);Uyu=P*Tu
            values=dict(N=N,e=e,T=T,N_u=Nu,N_y=Ny,e_u=eu,e_y=ey,T_u=Tu,T_y=Ty,Uu=P*e,Uy=P*T,
                Uu_u=P*eu,Uu_y=Uuy,Uy_u=Uyu,Uy_y=P*(Ty-t*T),curl=Uuy-Uyu,div=P*(eu+Ty-t*T),
                height=z,j=j,phi=phi,flow=flow,longitude=theta+turn*TAU,target_area=np.full(len(take),K*P*P),gauss_area=pair(N,np.cross(Nu,Ny))[:,0])
            for k,v in values.items():
                if k not in output:output[k]=np.empty((len(u),*v.shape[1:]))
                output[k][take]=v
        return {k:a.reshape((*sh,*a.shape[1:])) for k,a in output.items()}
    def angular_rate_estimate(self):
        # Each z-interval has a polynomial in normalized scalar time. Its values in the angular
        # Bernstein basis include the exact source term plus the trigonometric controls.
        from math import comb
        h=self.base.h;A=BPoly.from_power_basis(h.f).c
        k=self.modes;theta=(h.x[1:]+h.x[:-1])/2;angle_radius=np.diff(h.x)/2
        cos=np.cos(theta[:,None]*k);coserr=np.minimum(2.,angle_radius[:,None]*k)
        ctrl=self.control.reshape(len(self.ranges),len(k));lowest=np.inf
        degree=12;z=(1-np.cos(np.pi*np.arange(degree+1)/degree))/2
        E=np.stack([comb(degree,l)*z**l*(1-z)**(degree-l) for l in range(degree+1)],axis=1)
        inv=np.linalg.inv(E)
        for si,seg in enumerate(self.base.segments):
            chosen=self.ranges[:,0]==si
            qq=np.unique(np.r_[seg.breaks,self.ranges[chosen,1:].ravel()])
            for a,b in zip(qq[:-1],qq[1:]):
                rates=[];harmonics=[]
                for v in a+(b-a)*z:
                    t=seg.ta+v*seg.d;J=seg.at(np.array([t]))[1][0];harm=np.zeros(len(k))
                    for l,(idx,lft,rgt) in enumerate(self.ranges):
                        if int(idx)==si and lft<v<rgt:harm+=self.bd((v-lft)/(rgt-lft))*ctrl[l]/4.1
                    rates.append(J);harmonics.append(k*harm)
                br=inv@rates;hh=inv@harmonics
                for rr,hh0 in zip(br,hh):
                    base=(A@rr).min(axis=(0,))
                    lowest=min(lowest,float(np.min(base+cos@hh0-coserr@abs(hh0))))
        return lowest
    def archive(self,path,identifier):
        np.savez_compressed(path,base_sha256=identifier,widths=self.base.widths,phase_windows=self.base.windows,order=self.base.order,
            inner=self.base.inner,frequency=self.modes,ranges=self.ranges,control=self.control)
    @classmethod
    def load(cls,raw,path):
        with np.load(path,allow_pickle=False) as f:
            with open(raw,'rb') as fd:h=hashlib.file_digest(fd,'sha256').hexdigest()
            if h!=str(f['base_sha256']):raise ValueError('Other registered frame')
            B=Carry(Frame.load(raw),*f['widths'],f['phase_windows'],int(f['order']),float(f['inner'])).carry()
            w=cls(B,f['ranges'],f['frequency']);w.control=f['control'].copy()
        return w
