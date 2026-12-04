"""Join the two measured Gauss rims along the actual monotone intervals of the intrinsic scalar t."""
import hashlib
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import brentq
from r938_recover_the_complete_small_core_gauss_field_and_its_parallel_frame_in_the_original_material_chart import Frame
from r938_transport_the_registered_longitude_along_the_actual_meridian_without_repeating_a_hard_latitude import Transport,cutoff,pulse


class Segment:
    def __init__(self,H,tA,tB,first,last,wide,inner):
        self.H=H;self.ta=tA;self.tb=tB;self.d=tB-tA;self.first=first;self.last=last
        if abs(self.d)<1e-10:raise ValueError('Unresolved scalar turning interval')
        self.zA,jA,_=H.weights(tA);self.zB,jB,_=H.weights(tB)
        unit=np.eye(7)[0]
        self.jA=jA if first else unit;self.jB=jB if last else unit
        full=(self.zB-self.zA)/self.d
        self.gl,self.gw=np.polynomial.legendre.leggauss(9);BB=BPoly.from_power_basis(H.f).c
        self.mean_density_lower=float((BB@full).min())
        if self.mean_density_lower<=0:raise ArithmeticError('Strict angular mean density unavailable')
        for case in range(16):
            width=wide*2**-case;self.radius=width;self.inner=min(.05*width,inner)
            # Integral of the old end-rate correction is split at every active polynomial join.
            breaks=[0.,1.,width/8,width,1-width,1-width/8]
            if first:breaks.extend([self.inner,self.inner/8])
            if last:breaks.extend([1-self.inner,1-self.inner/8])
            zz=(H.stop-tA)/self.d
            active=((zz>0)&(zz<self.inner)&first)|((zz>1-self.inner)&(zz<1)&last)
            self.breaks=np.unique(np.r_[breaks,zz[active]])
            raw=self.integral(self.breaks[:-1],self.breaks[1:]);sumv=raw.sum(axis=0)
            ma,mb=sumv[:2]
            self.jC=(full-ma*self.jA-mb*self.jB-sumv[2:])/(1-ma-mb)
            self.central_lower=float((BB@self.jC).min())
            if self.central_lower>1e-8:break
        else:raise ArithmeticError('Central angular density stayed negative over all new widths')
        self.prefix=np.vstack((np.zeros(9),np.cumsum(raw,axis=0)))
    def factors(self,z):
        z=np.atleast_1d(z);a,ad=cutoff(z,self.radius);b,bd=cutoff(1-z,self.radius);bd=-bd
        e=np.zeros((len(z),7));ed=e.copy()
        for side,tag,j0 in ((self.first,0.,self.jA),(self.last,1.,self.jB)):
            if not side:continue
            arg=z if tag==0 else 1-z;w,wd=cutoff(arg,self.inner);wd*=1. if tag==0 else -1.
            for k in np.flatnonzero(w>0):
                _,j,jt=self.H.weights(self.ta+self.d*z[k])
                e[k]=w[k]*(j-j0);ed[k]=wd[k]*(j-j0)+self.d*w[k]*jt
        return a,ad,b,bd,e,ed
    def integral(self,a,b):
        h=(b-a)/2;x=((a+b)[:,None]/2+h[:,None]*self.gl).ravel();A,_,B,_,E,_=self.factors(x)
        val=np.column_stack((A,B,E)).reshape(len(a),len(self.gl),9)
        return h[:,None]*np.einsum('ijk,j->ik',val,self.gw)
    def at(self,t):
        z=(np.atleast_1d(t)-self.ta)/self.d
        if min(z)<-5e-8 or max(z)>1+5e-8:raise ValueError('The registered segment left its two scalar extrema')
        z=np.clip(z,0,1);i=np.clip(np.searchsorted(self.breaks,z,side='right')-1,0,len(self.breaks)-2)
        g=self.prefix[i]+self.integral(self.breaks[i],z)
        a,ad,b,bd,e,ed=self.factors(z)
        J=self.jC+a[:,None]*(self.jA-self.jC)+b[:,None]*(self.jB-self.jC)+e
        Jt=(ad[:,None]*(self.jA-self.jC)+bd[:,None]*(self.jB-self.jC)+ed)/self.d
        Z=self.zA+self.d*(z[:,None]*self.jC+g[:,0,None]*(self.jA-self.jC)+g[:,1,None]*(self.jB-self.jC)+g[:,2:])
        return Z,J,Jt


class BranchTransport(Transport):
    def __init__(self,F,left,right,phase_windows,order=24,inner=.000001):
        self.F=F;self.C=F.C;self.g=F.g;self.T=F.T;self.h=F.height
        self.widths=(left,right);self.windows=np.array(phase_windows);self.order=order;self.inner=inner;self.amplitude=0.;self._rad={}
        self.z,self.w=np.polynomial.legendre.leggauss(order)
        rmesh=np.unique(np.concatenate([np.linspace(a,b,65) for a,b in zip(self.C.knots[:-1],self.C.knots[1:])]))
        values=self.g.geometry(rmesh)[2];rroots=[]
        for j in np.flatnonzero(values[:-1]*values[1:]<0):
            rroots.append(brentq(lambda r:self.g.geometry(np.array([r]))[2][0],rmesh[j],rmesh[j+1],xtol=5e-15))
        for j in range(1,len(values)-1):
            if values[j]==0 and values[j-1]*values[j+1]<0:rroots.append(rmesh[j])
        rad=np.sort(np.unique(np.r_[1.,rroots,self.C.r0]))[::-1]
        self.turn=self.C.coordinate(rad);ts=self.g.geometry(rad)[1];self.segments=[]
        extra=[]
        for i,(a,b) in enumerate(zip(ts[:-1],ts[1:])):
            # The two width parameters select transition width on end and interior segments separately.
            first=i==0;last=i==len(ts)-2
            seg=Segment(self.h,a,b,first,last,left if first or last else right,inner)
            self.segments.append(seg)
            for f in seg.breaks[1:-1]:
                target=a+(b-a)*f
                r=brentq(lambda r:self.g.geometry(np.array([r]))[1][0]-target,rad[i+1],rad[i],xtol=5e-15)
                extra.append(r)
        self.jC=np.array([q.jC for q in self.segments]);self.center_min=min(q.central_lower for q in self.segments)
        self.phase_breaks=np.unique(np.r_[self.T*np.linspace(0,1,49),self.turn,self.C.coordinate(self.C.knots),self.T*self.windows.ravel()])
        self.breaks=np.unique(np.r_[self.phase_breaks,self.C.coordinate(np.array(extra))])
        ph=self.phase_integrals(self.phase_breaks[:-1],self.phase_breaks[1:])
        self.prefix=np.vstack((np.zeros(2),np.cumsum(ph,axis=0)));self.phase_moments=self.prefix[-1]
        if min(abs(self.phase_moments))<1e-7:raise ValueError('Degenerate phase exchange')
        self.phase_weights=np.array([-1/self.phase_moments[0],1/self.phase_moments[1]])
    def phase_shapes(self,y):
        a=[];b=[]
        for lo,hi in self.windows:
            f,df=pulse(y/self.T,lo,hi);a.append(f);b.append(df/self.T)
        return np.stack(a,axis=-1),np.stack(b,axis=-1)
    def phase_integrals(self,aa,bb):
        m=(bb-aa)/2;y=((aa+bb)[:,None]/2+m[:,None]*self.z).ravel()
        _,_,_,_,ty=self._clock(y);p,_=self.phase_shapes(y)
        return m[:,None]*np.einsum('ijk,j->ik',(ty[:,None]*p).reshape(len(m),len(self.z),2),self.w)
    def coefficients(self,y):
        y=np.atleast_1d(y);missing=np.array([q for q in np.unique(y) if float(q) not in self._rad])
        if len(missing):
            _,P,t,K,c,cp,ph=self.F.radial(missing);ty=K*P**2
            j=np.clip(np.searchsorted(self.phase_breaks,missing,side='right')-1,0,len(self.phase_breaks)-2)
            integ=(self.prefix[j]+self.phase_integrals(self.phase_breaks[j],missing))@self.phase_weights
            w,wy=[q@self.phase_weights for q in self.phase_shapes(missing)];phase=t*w-integ
            idx=np.clip(np.searchsorted(self.turn,missing,side='right')-1,0,len(self.segments)-1)
            for k,s in enumerate(self.segments):
                sel=np.flatnonzero(idx==k)
                if not len(sel):continue
                H,J,Jt=s.at(t[sel])
                for n,i in enumerate(sel):
                    self._rad[float(missing[i])]=(P[i],t[i],K[i],H[n],J[n],ty[i]*Jt[n],c[i],cp[i],ph[i],w[i],wy[i],phase[i])
        return [self._rad[float(v)] for v in y]
    @classmethod
    def load(cls,base,path):
        with np.load(path,allow_pickle=False) as f:
            with open(base,'rb') as fd:identifier=hashlib.file_digest(fd,'sha256').hexdigest()
            if identifier!=str(f['base_sha256']):raise ValueError('Different archived frame')
            obj=cls(Frame.load(base),*f['widths'],f['phase_windows'],int(f['order']),float(f['inner']))
            if np.max(abs(obj.jC-f['center_density']))>3e-12 or np.max(abs(obj.phase_weights-f['phase_weights']))>1e-9:
                raise ValueError('Different angular segment moments')
            obj.amplitude=float(f['amplitude'])
        return obj
