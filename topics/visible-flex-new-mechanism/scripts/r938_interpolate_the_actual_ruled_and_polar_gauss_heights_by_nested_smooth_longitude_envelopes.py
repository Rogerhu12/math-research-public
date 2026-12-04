"""Join the measured ruled and polar rims by nested smooth Gauss heights in radial arclength."""
from math import comb
import numpy as np
from scipy.interpolate import BPoly,PPoly,CubicHermiteSpline
from scipy.special import logsumexp
from r938_join_a_short_flattened_shouldering_collar_to_the_actual_core_with_one_curvature_turn_in_the_material_radius import SingleTurn
from r938_fit_positive_inverse_longitude_densities_to_both_registered_small_core_gauss_rims import TAU,bank,periodic,measured_rim,dot,norm


def recover_clock(d):
    C=SingleTurn.__new__(SingleTurn)
    C.ends=np.array(d['ends'])
    C.length=float(d['length']);C.taper=float(d['taper']);C.start=C.flat=float(d['flat_end'])
    C.core_collar=float(d['core_collar']);C.stop=C.length-C.core_collar
    C.a0=-C.ends[0,0]*C.ends[0,2];C.rk=np.sqrt(C.ends[1,2])
    C.pf,C.vf,_=map(float,C.early(C.start))
    C.pc,C.vc,C.ac=map(float,C.receiving(C.stop))
    C.coeff=np.array(d['beta']);C.acc=BPoly(C.coeff[:,None],[C.start,C.stop])
    C.vel=C.acc.antiderivative();C.dis=C.vel.antiderivative()
    C.sbreaks=np.array([0.,C.taper,C.start,C.stop,C.length])
    if max(abs(np.asarray(C.middle(C.stop))-np.asarray(C.receiving(C.stop))))>3e-14 or max(C.coeff)>0:
        raise ValueError('Saved one-turn radius lost the original positive branch or its terminal moments')
    return C


def geometry(raw,u,p,v):
    # With K=1 in this adapter measured_rim returns U_y/P^2. Here s is physical arclength, so U_s=P U_t.
    rim=measured_rim(raw,u,p,-v,1.)
    rim['ut']*=p;rim['cy']/=p
    return rim


def bern(n,z):
    return np.array([comb(n,i)*z**i*(1-z)**(n-i) for i in range(n+1)])


def smooth(x):
    w=np.clip(x,0.,1.)
    return w**3*(10+w*(-15+6*w)),30*w**2*(1-w)**2


class Envelope:
    def __init__(self,C,raw,degree,radius,temp,collar,slope_width,bank_angles):
        self.C=C;self.a=C.start;self.b=C.length;self.L=self.b-self.a
        self.collar=collar;self.slope_width=slope_width;self.n=degree
        u=raw['u'];ends=[]
        for Y,s in zip([raw['left'],raw['right']],[self.a,self.b],strict=True):
            p,v,_=C.field([s])[:,0];ends.append(geometry(Y,u,p,v))
        x,co,ed=bank(ends,bank_angles);f=PPoly(co,x)
        left,right=1,4;w=x[:-1];z0,z1=f(w)[:,[left,right]].T
        self.end=ed;self.x=x
        self.basis=np.zeros((7,len(w),degree+1+5))
        F=self.basis[:,:,:degree+1];F[:,:,0]=co[:,:,left];F[:,:,-1]=co[:,:,right]
        for i in range(1,degree):
            sh=w[:,None]+radius*np.arange(-i,i+1)/degree
            dh=temp*logsumexp(f(sh%TAU)[:,:,left]/temp,axis=1)
            k=degree-i;sh=w[:,None]+radius*np.arange(-k,k+1)/degree
            eh=-temp*logsumexp(-f(sh%TAU)[:,:,right]/temp,axis=1)
            z=i/degree;F[3:,:,i]=periodic(w,(1-z)*dh+z*eh).c
        # Independent full angular polynomial control bounds for every neighboring envelope pair.
        bc=BPoly.from_power_basis(PPoly(F,x)).c
        self.min_difference=float(np.min(np.diff(bc,axis=2)))
        if self.min_difference<=0:raise ValueError('Nested finite smooth envelopes are not ordered on every angular interval')
        self.mean=PPoly(F,x).integrate(0.,TAU)/TAU
        ta,tb=-C.vf,-C.ends[1,1]
        if max(abs(self.mean[[0,-1]]-[ta,tb]))>1e-10:raise ValueError('Height means differ from the selected radius')
        self.mean[[0,-1]]=[ta,tb]
        for end,s,off in [(0,self.a,1),(1,self.b,4)]:
            _,j,js=self.base_weights(s)
            self.basis[:,:,degree+1+end]=co[:,:,off+1]-F@j
            self.basis[:,:,degree+3+end]=co[:,:,off+2]-F@js
        hard_bc=BPoly.from_power_basis(f).c
        slope_bc=BPoly.from_power_basis(PPoly(self.basis[:,:,degree+3:degree+5],x)).c
        for end,off in [(0,2),(1,5)]:
            self.slope_width=min(self.slope_width,float(hard_bc[:,:,off].min())/(8*self.L*max(1.,float(np.abs(slope_bc[:,:,end]).max()))))
        if self.slope_width<=0:raise ValueError("No positive endpoint density interval")
        slope_width=self.slope_width
        self.phase=CubicHermiteSpline([self.a,self.b],ed[:,0]+[0,TAU*round((ed[0,0]-ed[1,0])/TAU)],ed[:,1])
        self.nodes=np.unique(np.r_[self.a,self.b,self.a+self.L*collar,self.b-self.L*collar,self.a+self.L*slope_width,self.b-self.L*slope_width,self.C.stop])
        self.g,self.w=np.polynomial.legendre.leggauss(20)
        self.pref=np.vstack((np.zeros(7),np.cumsum([self.integrals(l,r) for l,r in zip(self.nodes[:-1],self.nodes[1:],strict=True)],axis=0)))
        total=self.pref[-1];h=-(self.basis[:,:,degree+1:degree+5]@total[:4])/total[4]
        self.basis[:,:,-1]=h
        delta=ed[1,2]-ed[0,2]-total[5]
        delta=(delta+np.pi)%TAU-np.pi
        self.phase_bump=delta/total[6]
        self.f=PPoly(self.basis,x);self.F=self.f.antiderivative();self.zero=self.F(0.)
        self.bc=BPoly.from_power_basis(self.f).c
        self.means=self.f.integrate(0.,TAU)/TAU
        self.angles=self.x[:-1]

    def base_weights(self,s):
        _,v,a=self.C.field([s])[:,0];t=-v
        n=self.n;m=self.mean;lo,hi=0.,1.
        z=np.clip((t-m[0])/(m[-1]-m[0]),0.,1.)
        for _ in range(45):
            w=bern(n,z);w1=n*np.diff(np.eye(n+1),axis=0).T@bern(n-1,z)
            err=m@w-t
            if abs(err)<4e-16:break
            if err<0:lo=z
            else:hi=z
            q=z-err/(m@w1);z=q if lo<q<hi else (lo+hi)/2
        w=bern(n,z);w1=n*np.diff(np.eye(n+1),axis=0).T@bern(n-1,z)
        w2=n*(n-1)*np.diff(np.eye(n+1),n=2,axis=0).T@bern(n-2,z)
        dm=m@w1
        return w,w1/dm,(-a)*(w2*dm-w1*(m@w2))/dm**3

    def cards(self,s):
        s=np.asarray(s);z=(s-self.a)/self.L
        h=self.L*self.collar;d=self.L*self.slope_width
        xl=(s-self.a)/h;xr=(self.b-s)/h
        l,dl=smooth(xl);r,dr=smooth(xr)
        el=np.maximum(0.,1-(s-self.a)/d);er=np.maximum(0.,1-(self.b-s)/d)
        c=64*z**3*(1-z)**3;dc=192*z**2*(1-z)**2*(1-2*z)/self.L
        value=np.stack((1-l,1-r,(s-self.a)*el**4,(s-self.b)*er**4,c),axis=-1)
        deriv=np.stack((-dl/h,dr/h,el**4-4*(s-self.a)/d*el**3,er**4+4*(s-self.b)/d*er**3,dc),axis=-1)
        return value,deriv
    def integrals(self,lo,hi):
        s=(lo+hi)/2+(hi-lo)*self.g/2
        v,a=self.C.field(s)[1:];cards,dc=self.cards(s)
        return (hi-lo)/2*self.w@np.column_stack((-a[:,None]*cards,-v*self.phase(s,1),-v*dc[:,-1]))
    def weights(self,s):
        c,dc=self.cards(s);i=np.clip(np.searchsorted(self.nodes,s,side='right')-1,0,len(self.nodes)-2)
        I=self.pref[i]+self.integrals(self.nodes[i],s);p,v,a=self.C.field([s])[:,0];w,j,js=self.base_weights(s)
        phi0=self.end[0,2]+I[5]+self.phase_bump*I[6]
        phase=self.phase(s)+self.phase_bump*c[-1];pd=self.phase(s,1)+self.phase_bump*dc[-1]
        return np.r_[w,I[:5]],np.r_[j,c],np.r_[js,dc],phase,pd,phi0,p,-v,-a
    def reading(self,s,angles,world=False):
        h,j,dj,c,cs,phi,p,t,ts=self.weights(s);a=np.asarray(angles)
        if world:theta=a%TAU
        else:
            local=(a-c)%TAU;knot=self.x[:-1];mass=(self.F(knot)-self.zero)@j;m=np.r_[mass,TAU]
            if min(np.diff(m))<=0:raise ValueError('Material inverse is not ordered')
            idx=np.clip(np.searchsorted(m,local,side='right')-1,0,len(m)-2)
            l=knot[idx].copy();r=self.x[idx+1].copy();theta=l+(r-l)*(local-m[idx])/(m[idx+1]-m[idx])
            for _ in range(40):
                e=(self.F(theta)-self.zero)@j-local
                if np.max(abs(e))<3e-13:break
                l=np.where(e<0,theta,l);r=np.where(e>=0,theta,r)
                nt=theta-e/(self.f(theta)@j);theta=np.where(abs(e)<5e-15,theta,np.where((nt>l)&(nt<r),nt,(l+r)/2))
            if np.max(abs((self.F(theta)-self.zero)@j-local))>3e-11:raise ValueError('Original material inversion failed')
        V=self.f(theta);F=self.F(theta)-self.zero
        z=V@h;zt=self.f(theta,1)@h;J=V@j;us=cs+F@dj
        if np.min(J)<=0 or np.max(abs(z))>=1:raise ValueError('Gauss chart leaves the open cylinder at a measured point')
        b=np.sqrt(1-z*z);ct=np.cos(theta);st=np.sin(theta)
        N=np.column_stack((b*ct,b*st,z));az=np.column_stack((-st,ct,0*ct));bz=np.column_stack((-z*ct,-z*st,b))
        ang=phi+t*(F@j)-(F@h);e=np.cos(ang)[:,None]*az+np.sin(ang)[:,None]*bz;T=np.cross(N,e)
        Nu=(b[:,None]*az+(zt/b)[:,None]*bz)/J[:,None];Ns=(ts*J/b)[:,None]*bz-us[:,None]*Nu
        return dict(N=N,e=e,T=T,Nu=Nu,Ns=Ns,j=J,z=z,u=c+F@j,theta=theta,p=p,t=t,ts=ts,
                    phase=ang,us=us,omega=dot(Nu,T)-p*dot(Ns,e))
