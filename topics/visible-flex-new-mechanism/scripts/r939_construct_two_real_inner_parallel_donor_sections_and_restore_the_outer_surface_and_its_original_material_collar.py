"""True inward shoulder and spindle sections, with the corresponding outer material coordinates."""
import numpy as np
from scipy.special import ellipeinc
import r939_recover_native_negative_shoulders_and_complete_spherical_spindles_on_true_horizontal_normal_angle_sections as hard
import r939_transform_all_six_horizontal_support_traces_between_a_physical_surface_and_its_rolling_center_at_the_true_offset_height as offset

PER=2*np.pi

def inward(W,r):
    H,phi,(zs,zu,ps,pu,J)=hard.horizontal(W)
    A=np.hypot(1,H[1]);V,_,E=offset.offset_data(H,-r)
    D=H[4]/A**3
    C=np.array([W[0,:,2]+r*H[1]/A,E*zs+r*D*ps,E*zu+r*D*pu])
    return V,C,np.array([phi,ps,pu]),E*J

class Lower:
    def __init__(self,src,r):
        self.src=src;self.r=r
    def section(self,Z,phi):
        Z,phi=np.broadcast_arrays(np.asarray(Z),np.asarray(phi))
        a=self.src.angular[0]+(phi-self.src.angular[0])%PER
        u=np.interp(a,self.src.angular,self.src.labels)
        lo=self.src.rad[self.src.first];hi=self.src.rad[-1];s=np.clip(Z-.012,lo,hi)
        for _ in range(32):
            b,c,p,j=inward(self.src.raw(s,u),self.r)
            dz=c[0]-Z;dp=np.angle(np.exp(1j*(p[0]-phi)))
            if max(abs(dz).max(),abs(dp).max())<2e-11:
                if b[5].min()<=0:raise ArithmeticError('Inward shoulder section loses convexity')
                return b
            s=np.clip(s-np.clip((p[2]*dz-c[2]*dp)/j,-.029,.029),lo,hi)
            u-=np.clip((c[1]*dp-p[1]*dz)/j,-.16,.16)
        raise ArithmeticError(f'Inner lower inverse residual {np.max(abs(dz))}, {np.max(abs(dp))}')

class Upper:
    def __init__(self,src,r):
        self.src=src;self.r=r
    def section(self,Z,phi):
        Z,phi=np.broadcast_arrays(np.asarray(Z),np.asarray(phi));S=self.src.S;h=self.src.h;b=S*h;r=self.r
        w=Z-self.src.H+b
        if w.min()<=0 or w.max()>=b-r:raise ArithmeticError('Center section is outside the upper spindle graph')
        c=np.cos(phi);s=np.sin(phi);lo=np.zeros_like(w);hi=lo+np.pi/2
        # X_c=(S E(eta,h²)-rh sin eta, A sin psi, H-b+A cos psi).
        # The outward normal remains (h sin eta,d sin psi,d cos psi).
        for _ in range(54):
            a=(lo+hi)/2;si=np.sin(a);d=np.sqrt(1-h*h*si*si)
            A=b*np.cos(a)-r*d
            pos=(A<=w)|((h*si*s)**2*A*A>d*d*c*c*(A*A-w*w))
            hi=np.where(pos,a,hi);lo=np.where(pos,lo,a)
        a=np.copysign((lo+hi)/2,c);a=np.where(abs(c)<2e-15,0.,a)
        si=np.sin(a);co=np.cos(a);d=np.sqrt(1-h*h*si*si);A=b*co-r*d
        cp=np.clip(w/A,0.,1.);sp=np.copysign(np.sqrt(np.maximum(0.,1-cp*cp)),s);sp=np.where(abs(s)<2e-15,0.,sp)
        z=self.src.H-b+b*co*cp
        angle=np.arctan2(co*sp,si)
        H,got,_=hard.horizontal(self.src.raw(z,angle))
        v,q,E=offset.offset_data(H,-r)
        if np.max(abs(z+r*q-Z))>2e-8 or np.max(abs(np.angle(np.exp(1j*(got-phi)))))>3e-7:
            raise ArithmeticError('True analytic spindle center did not invert to the requested height and normal')
        if v[5].min()<=0:raise ArithmeticError('The inward true spindle curvature radius changes sign')
        return v

class Pair:
    def __init__(self,data,t,r=.36):
        self.r=r;self.raw=hard.Sections(data,t);self.t=t
        self.left=Lower(self.raw.left,r);self.right=Upper(self.raw.right,r)
        u=PER*np.arange(1024)/1024
        cut=.400
        L=inward(self.raw.left.raw(np.zeros_like(u)+cut,u),r)[1][0]
        Lmax=inward(self.raw.left.raw(np.zeros_like(u)+.485,u),r)[1][0]
        R=inward(self.raw.right.intrinsic(np.zeros_like(u),u),r)[1][0]
        self.lo=L.max()+.005
        self.hi=R.min()-.0025
        self.left_limit=Lmax.min()-.001
        self.lower_material=cut
        self.reserve=min(.013,(self.left_limit-self.lo)*.47)
        if self.reserve<.0025 or self.hi<=self.lo+.16:raise ArithmeticError('Insufficient room inside the actual hard shoulders and caps')
        self.anchor=dict(lower_cut=self.lo,upper_cut=self.hi,lower_extension=self.reserve,
                         fixed_lower_s=cut,lower_center_range=[L.min(),L.max()],upper_center_range=[R.min(),R.max()])
    def base(self,Z,phi):
        Z,phi=np.broadcast_arrays(np.asarray(Z),np.asarray(phi));B=np.empty((6,len(Z)))
        lo=Z<=self.lo;hi=Z>=self.hi;mid=~(lo|hi)
        if lo.any():B[:,lo]=self.left.section(Z[lo],phi[lo])
        if hi.any():B[:,hi]=self.right.section(Z[hi],phi[hi])
        if mid.any():
            z=Z[mid];u=phi[mid]
            yl,lp,lpp=hard.stopped(z-self.lo,self.reserve*.62)
            yr,rp,rpp=hard.stopped(self.hi-z,.009)
            l=self.lo+yl;h=self.hi-yr;rpp=-rpp
            w=(z-l)/(h-l);wp=(1-lp-w*(rp-lp))/(h-l)
            wpp=(-lpp-w*(rpp-lpp)-2*wp*(rp-lp))/(h-l)
            A=self.left.section(l,u);C=self.right.section(h,u)
            V=(1-w)*A+w*C
            V[1]=(1-w)*A[1]*lp+w*C[1]*rp+wp*(C[0]-A[0])
            V[2]=(1-w)*(A[2]*lp**2+A[1]*lpp)+w*(C[2]*rp**2+C[1]*rpp)+2*wp*(C[1]*rp-A[1]*lp)+wpp*(C[0]-A[0])
            V[4]=(1-w)*A[4]*lp+w*C[4]*rp+wp*(C[3]-A[3])
            B[:,mid]=V
        return B
    def chart(self,x,u):
        L=1.18;a,ap,_=hard.stopped(x,.011);b,bp,_=hard.stopped(1-x,.011)
        A=self.raw.left.raw(self.lower_material+L*a,u);C=self.raw.right.intrinsic(-L*b,u)
        _,z,ph,_=inward(A,self.r);_,y,th,_=inward(C,self.r)
        z[1]*=L;y[1]*=L;ph[1]*=L;th[1]*=L
        ph[0]=u+np.angle(np.exp(1j*(ph[0]-u)));th[0]=u+np.angle(np.exp(1j*(th[0]-u)))
        d=1-b-a;w=(x-a)/d;wp=(1-ap-w*(bp-ap))/d
        def blend(l,r):
            return np.stack(((1-w)*l[0]+w*r[0],(1-w)*l[1]*ap+w*r[1]*bp+wp*(r[0]-l[0]),(1-w)*l[2]+w*r[2]))
        return np.stack((blend(z,y),blend(ph,th)))

def outer(H,Z,phi,r):
    C,N,T,I,II,k=hard.geometry(H,Z,phi)
    p=H[1];a=np.hypot(1,p);vz=H[2]/a**3;vu=H[4]/a**3
    n=np.c_[np.cos(phi),np.sin(phi),0*phi];e=np.c_[-n[:,1],n[:,0],0*phi];v=p[:,None]*n;v[:,2]=1.
    U=T.copy();U[:,0]-=(r*vz)[:,None]*v;U[:,1]+=(r/a)[:,None]*e-(r*vu)[:,None]*v
    G=U@U.transpose(0,2,1);K=k/(1+r*k)
    return dict(X=C+r*N,N=N,T=U,I=G,K=K,center=C,center_curvature=k,upper_turn=vz,
                outer_z_order=1-r*vz,double_z_order=1-2*r*vz,H=H)
