"""Move a complete round-ended world through a supported ambient map which carries the protected cap onto an explicit nonround spindle."""
import numpy as np
from scipy.special import ellipeinc
import r938_build_the_full_wide_rolling_world_from_a_true_round_cap_with_a_positive_meridian_radius_taper as source
S=source.S;mix=source.mix;jet=source.jets

def smooth(a,l,h):
    x=(a-l)*(1/(h-l));z=mix.select(x.val()<=0,0.,mix.select(x.val()>=1,1.,x))
    return z**3*(10-15*z+6*z*z)

class Spindle:
    def __init__(self,s,H,cut,h,taper):
        self.s=s;self.H=H;self.c=H-s;self.cut=cut;self.h=h
        self.cosine=np.cos(cut+taper/3);self.top=self.c+s*self.cosine
        if self.cosine<=0 or self.top<=.365 or not .97<h<1:raise ValueError('Polar spindle neighborhood outside the supported azimuth chart')
        self.z0=.33;self.z1=min(.61,self.top-.014)
        if self.z1<=self.z0:raise ValueError('The two protected hard collars are too close in world height')
    def map(self,f):
        P=f[0];v=P.copy();v[:,2]-=self.c;radius=np.linalg.norm(v,axis=1)
        use=(P[:,2]>self.z0)&(radius>.55*self.s)&(v[:,2]>.24*self.cosine*radius)
        if not np.any(use):return f.copy()
        out=f.copy();X=jet.vector_jet(f[:,use]);d=[X[0],X[1],X[2]-self.c];R=mix.dotj(d,d)**.5;n=[w*(R**-1) for w in d]
        a=smooth(X[2],self.z0,self.z1)*smooth(R,.55*self.s,.83*self.s)*smooth(n[2],.24*self.cosine,.76*self.cosine)
        # For n=(d sin phi,z,d cos phi), the polar angles are material
        # and the new map has exactly the round intrinsic metric.
        y=n[1];c=(1-y*y)**.5;b=(1-(self.h*self.h)*y*y)**.5
        theta=mix.atan(n[0]*(n[2]**-1))*(1/self.h)
        sn=mix.trig(theta,True);cs=mix.trig(theta);v=y.val()
        zz=source.compose_scalar(y,ellipeinc(np.arcsin(v),self.h*self.h),b.val()/c.val(),
                    (1-self.h*self.h)*v/(b.val()*c.val()**3))
        cap=[c*sn*(self.h*self.s),zz*self.s,c*cs*(self.h*self.s)+self.H-self.h*self.s]
        normal=[b*sn,y*self.h,b*cs];t=R-self.s
        out[:,use]=jet.arr([p+a*(v+t*m-p) for p,v,m in zip(X,cap,normal)])
        return out
    def points(self,P,N):
        ax=np.zeros_like(P);ax[np.arange(len(P)),np.argmin(abs(N),axis=1)]=1
        T=np.cross(ax,N);T/=np.linalg.norm(T,axis=1)[:,None];U=np.cross(T,N);z=np.zeros_like(T)
        f=self.map(np.stack((P,T,U,z,z,z)));n=np.cross(f[2],f[1]);n/=np.linalg.norm(n,axis=1)[:,None]
        return f[0],n
    def hard_errors(self,proof,aux,extent):
        from fractions import Fraction as F
        from flint import arb
        import r938_enclose_the_inactivity_of_inserted_rolling_centers_over_the_two_full_registered_wide_rims as cert
        ar=lambda x:cert.old.ar(F.from_float(float(x)))
        h,s,r,a=map(ar,(self.h,self.s,aux,self.cut));a+=ar(extent)/3
        # The entire outward-open spherical collar is included. 4 is a
        # diameter bound for the two relevant contracted points in this family.
        c=a.cos();b=a.sin();d=1-h;turn=a*d/h
        dx=s*(2*d+turn+(1-h*h)*b**3/(6*c*c))
        dn=(1-h*h)*b*b/(2*c)+turn+d
        dc=dx+r*dn;curv=(1+(1-h*h)*(b/c)**2).sqrt()/(s*h)
        low=[cert.old.ar(F(v)) for v in proof[-1]['minimum_margin']]
        caplen=ar(2)*s*a
        result=dict(cap_displacement_upper=str(cert.old.outward(dx,1)),cap_normal_difference_upper=str(cert.old.outward(dn,1)),
                    contracted_center_displacement_upper=str(cert.old.outward(dc,1)),maximum_cap_curvature_upper=str(cert.old.outward(curv,1)),
                    lower_to_new_disk_margin=str(cert.old.outward(low[0]-dc,-1)),new_disk_to_lower_margin=str(cert.old.outward(low[1]-dc-4*dn,-1)),
                    cap_semicircle_turn_test=bool(curv*caplen<arb.pi()),cap_focal_budget=bool(r*curv<1))
        result['both_signed_contracted_supports']=bool(proof[-1]['regular'] and min(F(result['lower_to_new_disk_margin']),F(result['new_disk_to_lower_margin']))>0)
        return result
