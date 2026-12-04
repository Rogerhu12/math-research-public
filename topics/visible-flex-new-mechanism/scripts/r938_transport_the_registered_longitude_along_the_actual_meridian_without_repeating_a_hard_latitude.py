"""Change the interior Gauss field on one fixed small-core metric, preserving both marked rims."""
import hashlib
import json
import numpy as np
from scipy.interpolate import BPoly
from r938_recover_the_complete_small_core_gauss_field_and_its_parallel_frame_in_the_original_material_chart import Frame
from r938_fit_positive_inverse_longitude_densities_to_both_registered_small_core_gauss_rims import TAU,dot,norm


def step(x):
    z=np.clip(x,0.,1.)
    return z**3*(10+z*(-15+6*z)),30*z*z*(1-z)**2


def cutoff(x,width):
    # A true plateau permits an independent, much shorter restoration of the end rate.
    margin=.125*width
    s,ds=step((x-margin)/(width-margin))
    return 1-s,-ds/(width-margin)


def pulse(x,a,b):
    z=np.clip((x-a)/(b-a),0.,1.)
    return 64*(z*(1-z))**3,192*(z*(1-z))**2*(1-2*z)/(b-a)


class Transport:
    def __init__(self,F,left,right,phase_windows,order=24,inner=.000001):
        self.F=F;self.g=F.g;self.C=F.C;self.T=F.T;self.h=F.height;self.order=order
        self.widths=(left,right);self.windows=np.array(phase_windows,dtype=float);self.inner=inner
        if not 0<inner<min(left,right)/8 or left+right>=1:raise ValueError('Overlapping or missing interpolation collars')
        if self.windows.shape!=(2,2) or not (0<self.windows[0,0]<self.windows[0,1]<=self.windows[1,0]<self.windows[1,1]<1):
            raise ValueError('Two disjoint phase windows are needed')
        self.p0,self.t0,_=map(float,[q[0] for q in self.g.geometry(np.array([1.]))])
        self.pR,self.tR,_=map(float,[q[0] for q in self.g.geometry(np.array([self.C.r0]))])
        self.ZL,self.jL,_=self.h.weights(self.t0);self.ZR,self.jR,_=self.h.weights(self.tR)
        self.z,self.w=np.polynomial.legendre.leggauss(order)
        self._rad={};self.amplitude=0.
        points=np.r_[0,1,self.windows.ravel(),self.C.coordinate(self.C.knots)/self.T,
            left,left/8,1-right,1-right/8,inner,inner/8,1-inner,1-inner/8,np.linspace(0,1,49)]
        self.breaks=self.T*np.unique(np.clip(points,0,1))
        # A(t) is represented in seven angular functions. Integrals below have eleven columns.
        self.prefix=np.vstack((np.zeros(11),np.cumsum(self._integral(self.breaks[:-1],self.breaks[1:]),axis=0)))
        total=self.prefix[-1];a,b=total[:2];span=self.tR-self.t0-a-b
        if abs(span)<1e-8:raise ValueError('Central density moment degenerates')
        self.jC=(self.ZR-self.ZL-a*self.jL-b*self.jR-total[2:9])/span
        self.center_min=float(np.min(BPoly.from_power_basis(self.h.f).c@self.jC))
        if self.center_min<=0:raise ValueError('Central density has no positive angular Bernstein bound')
        rates=total[9:]
        if min(abs(rates))<1e-7:raise ValueError('Phase windows do not supply independent interior rotation')
        self.phase_weights=np.array([-1/rates[0],1/rates[1]])
    def _clock(self,y):
        r=self.F.r_of_y(y);P,t,K=self.g.geometry(r)
        return r,P,t,K,K*P**2
    def _factors(self,y,t,ty):
        y=np.atleast_1d(y);x=y/self.T
        a,ad=cutoff(x,self.widths[0]);b,bd=cutoff(1-x,self.widths[1]);ad/=self.T;bd/=-self.T
        l,ld=cutoff(x,self.inner);r,rd=cutoff(1-x,self.inner);ld/=self.T;rd/=-self.T
        e=np.zeros((len(y),7));ed=np.zeros_like(e)
        for mask,scale,der,j0 in ((l>0,l,ld,self.jL),(r>0,r,rd,self.jR)):
            for i in np.flatnonzero(mask):
                _,j,jt=self.h.weights(t[i]);e[i]=scale[i]*(j-j0)
                ed[i]=der[i]*(j-j0)+scale[i]*ty[i]*jt
        ps=[];pds=[]
        for aa,bb in self.windows:
            f,df=pulse(x,aa,bb);ps.append(f);pds.append(df/self.T)
        return a,ad,b,bd,e,ed,np.stack(ps,axis=-1),np.stack(pds,axis=-1)
    def _integral(self,a,b):
        m=(b-a)/2
        y=((b+a)[:,None]/2+m[:,None]*self.z).ravel()
        _,_,t,_,ty=self._clock(y)
        f=self._factors(y,t,ty)
        val=np.column_stack((f[0],f[2],f[4],f[6]))*ty[:,None]
        return m[:,None]*np.einsum('ijk,j->ik',val.reshape(len(a),len(self.w),11),self.w)
    def coefficients(self,y):
        """Physical y derivatives and angular coefficient fields. The last two phase columns multiply amplitude."""
        y=np.atleast_1d(y);keys=np.unique(y);missing=np.array([v for v in keys if float(v) not in self._rad])
        if len(missing):
            _,P,t,K,c,cp,phi0=self.F.radial(missing);ty=K*P**2
            i=np.clip(np.searchsorted(self.breaks,missing,side='right')-1,0,len(self.breaks)-2)
            G=self.prefix[i]+self._integral(self.breaks[i],missing)
            a,ad,b,bd,e,ed,f,fd=self._factors(missing,t,ty)
            for j,v in enumerate(missing):
                J=a[j]*self.jL+b[j]*self.jR+(1-a[j]-b[j])*self.jC+e[j]
                Jy=ad[j]*(self.jL-self.jC)+bd[j]*(self.jR-self.jC)+ed[j]
                H=self.ZL+G[j,0]*self.jL+G[j,1]*self.jR+(t[j]-self.t0-G[j,0]-G[j,1])*self.jC+G[j,2:9]
                w=f[j]@self.phase_weights;wy=fd[j]@self.phase_weights;phase=t[j]*w-G[j,9:]@self.phase_weights
                self._rad[float(v)]=(P[j],t[j],K[j],H,J,Jy,c[j],cp[j],phi0[j],w,wy,phase)
        return [self._rad[float(v)] for v in y]
    def per_angle(self,co,theta,lift):
        P,t,K,H,j,jy,c,cp,psi,w,wy,dp=co
        local=np.remainder(theta,TAU);V=self.h.f(local);D=self.h.f(local,nu=1);A=self.h.integrate(local)
        J=A@j+lift*TAU;W=A@H+lift*TAU*t
        return V@H,D@H,V@j,J,A@jy, t*J-W+psi+self.amplitude*dp
    def inverse(self,co,u):
        _,_,_,_,j,_,c,_,_,w,_,_=co;v=np.asarray(u)-(c+self.amplitude*w)
        turn=np.floor(v/TAU);v=v-turn*TAU
        # Work on unwrapped endpoints to avoid resetting the last positive mass to zero.
        mass=self.h.primitive(self.h.x)@j-(self.h.zero@j)
        if abs(mass[-1]-TAU)>2e-10 or np.min(np.diff(mass))<=0:raise ArithmeticError('Angular density integral failed')
        i=np.clip(np.searchsorted(mass,v,side='right')-1,0,len(mass)-2);lo=self.h.x[i].copy();hi=self.h.x[i+1].copy()
        x=lo+(hi-lo)*(v-mass[i])/(mass[i+1]-mass[i])
        for _ in range(34):
            inc=(self.h.primitive(x)-self.h.zero)@j-v
            if max(abs(inc),default=0)<4e-13:break
            lo=np.where(inc<0,x,lo);hi=np.where(inc>=0,x,hi)
            test=x-inc/(self.h.f(x)@j)
            x=np.where(abs(inc)<2e-14,x,np.where((lo<test)&(test<hi),test,(lo+hi)/2))
        if np.max(abs((self.h.primitive(x)-self.h.zero)@j-v),initial=0)>8e-12:raise ArithmeticError('Unresolved inverse longitude')
        return x,turn
    def evaluate(self,y,u):
        y,u=np.broadcast_arrays(y,u);shape=y.shape;uf=u.ravel()
        yy,ii=np.unique(y.ravel(),return_inverse=True);out={}
        parts=np.split(np.argsort(ii,kind='stable'),np.cumsum(np.bincount(ii))[:-1])
        for co,ids in zip(self.coefficients(yy),parts,strict=True):
            P,t,K,H,jc,jyc,c,cp,psi,w,wy,dp=co
            x,turn=self.inverse(co,uf[ids]);z,zt,j,J,Jy,angle=self.per_angle(co,x,turn)
            if np.max(abs(z))>=1 or np.min(j)<=0:raise ArithmeticError('Degenerate spherical field')
            r=np.sqrt(1-z*z);N=np.column_stack((r*np.cos(x),r*np.sin(x),z))
            az=np.column_stack((-np.sin(x),np.cos(x),np.zeros_like(x)));b=np.cross(N,az)
            e=np.cos(angle)[:,None]*az+np.sin(angle)[:,None]*b;T=np.cross(N,e)
            Nu=(r[:,None]*az+(zt/r)[:,None]*b)/j[:,None]
            flow=cp+self.amplitude*wy+Jy;Ny=(K*P*P*j/r)[:,None]*b-flow[:,None]*Nu
            eu=t*T-dot(Nu,e)[:,None]*N;ey=-dot(Ny,e)[:,None]*N
            Tu=-t*e-dot(Nu,T)[:,None]*N;Ty=-dot(Ny,T)[:,None]*N
            Uuy=P*(ey-t*e);Uyu=P*Tu
            allv=dict(N=N,e=e,T=T,N_y=Ny,N_u=Nu,e_u=eu,e_y=ey,T_u=Tu,T_y=Ty,
                Uu=P*e,Uy=P*T,Uu_u=P*eu,Uu_y=Uuy,Uy_u=Uyu,Uy_y=P*(Ty-t*T),
                curl=Uuy-Uyu,div=P*(eu+Ty-t*T),gauss_area=dot(N,np.cross(Nu,Ny)),target_area=np.full(len(ids),K*P**2),
                longitude=x+turn*TAU,height=z,j=j,phi=angle,flow=flow)
            for k,val in allv.items():
                if k not in out:out[k]=np.empty((len(uf),*val.shape[1:]))
                out[k][ids]=val
        return {k:val.reshape((*shape,*val.shape[1:])) for k,val in out.items()}
    def radial(self,y):
        return self.F.radial(y)
    def archive(self,path,base_id):
        np.savez_compressed(path,base_sha256=base_id,widths=self.widths,phase_windows=self.windows,
            order=self.order,inner=self.inner,amplitude=self.amplitude,center_density=self.jC,phase_weights=self.phase_weights)
    @classmethod
    def load(cls,base,path):
        with np.load(path,allow_pickle=False) as f:
            with open(base,'rb') as fd:identifier=hashlib.file_digest(fd,'sha256').hexdigest()
            if identifier!=str(f['base_sha256']):raise ValueError('Different original registered frame')
            obj=cls(Frame.load(base),*f['widths'],f['phase_windows'],int(f['order']),float(f['inner']))
            if max(abs(obj.jC-f['center_density']))>3e-12 or max(abs(obj.phase_weights-f['phase_weights']))>1e-9:raise ValueError('Incomplete archiving')
            obj.amplitude=float(f['amplitude'])
        return obj
