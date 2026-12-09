"""Transport one saved periodic physical Cauchy front onto the old material; differentiate one position."""
import numpy as np
from scipy.interpolate import BSpline, BPoly
from r940_move_the_true_elliptic_sphere_in_its_frozen_intrinsic_coordinates_with_an_independent_second_material_chart import J, jvars, step, spline_of, unpack, pack
from r940_align_two_different_complete_meridian_lengths_at_both_real_arclength_ends import arclength

class SavedPosition:
    def __init__(self,archive,L):
        h=archive['checkpoints'];states=archive['periodic_states']
        self.depth=h[:,0]*L;self.count=states.shape[1]
        X=states[:,:,11:14];V=states[:,:,5:8];N=states[:,:,8:11]
        vv=(h[:,2,None]+states[:,:,1]**2)/states[:,:,0]
        coeff=np.fft.rfft(np.stack((X,V,vv[:,:,None]*N),axis=1),axis=2)/self.count
        # Keep every Fourier mode. The Nyquist mode is the real cosine mode.
        coeff[:,:,1:-1]*=2
        real=BPoly.from_derivatives(self.depth,coeff.real)
        imag=BPoly.from_derivatives(self.depth,coeff.imag)
        self.field=BPoly(real.c+1j*imag.c,real.x,extrapolate=False)
        self.modes=np.arange(coeff.shape[2])
        self.lower=float(self.depth[0])
        self.upper=float(self.depth[-1])
        if self.upper-self.lower<.18:raise ValueError('insufficient saved physical entrance length')

    def derivatives(self,ell,angle):
        points=len(ell);out=np.zeros((points,6,3))
        for i in range(0,points,128):
            sl=slice(i,min(points,i+128));th=angle[sl]
            z=np.exp(1j*th[:,None]*self.modes)
            val=[self.field(ell[sl],nu=j) for j in range(3)]
            for j,(dr,da) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                out[sl,j]=np.real(np.einsum('nk,nkd->nd',z*(1j*self.modes)**da,val[dr]))
        return out

    def local_columns(self,s,u,base,k,p,L0,L1):
        S,U=jvars(s,u);th=U;x=L0*S
        R,T=[np.pad(a.reshape(len(k)-10,-1),((3,3),(0,0))) for a in np.split(p,2)]
        for j in range(T.shape[1]):
            th=th+spline_of(S,BSpline(k,T[:,j],3))*((2*j+2)*U).sin()
        for j in range(R.shape[1]):
            x=x+spline_of(S,BSpline(k,R[:,j],3))*(2*j*th).cos()
        val,gr,he=arclength(x.v,L0,L1);y=x.lift(val,gr,he)
        inside=(y.v>self.lower)&(y.v<self.upper)
        ids=np.flatnonzero(inside)
        if not len(ids):
            return [(i,np.zeros((len(s),6))) for _ in range(2) for i in range(3)]
        z=J.raw(tuple(v[ids] for v in y.q));t=J.raw(tuple(v[ids] for v in th.q))
        F=self.derivatives(z.v,t.v)
        pull=unpack(base[ids])
        span=self.upper-self.lower
        edges=step(z,self.lower,self.lower+.19*span)*(1-step(z,self.lower+.65*span,self.upper))
        ans=[]
        for mask in (edges,edges*(2*(z-self.lower)/span-1)):
            for a in range(3):
                value,fy,ft,fyy,fyt,ftt=F[:,:,a].T
                zs,zu=z.q[1:3];ts,tu=t.q[1:3]
                lifted=J.raw((value,fy*zs+ft*ts,fy*zu+ft*tu,
                              fyy*zs**2+2*fyt*zs*ts+ftt*ts**2+fy*z.q[3]+ft*t.q[3],
                              fyy*zs*zu+fyt*(zs*tu+zu*ts)+ftt*ts*tu+fy*z.q[4]+ft*t.q[4],
                              fyy*zu**2+2*fyt*zu*tu+ftt*tu**2+fy*z.q[5]+ft*t.q[5]))
                col=np.zeros((len(s),6));col[ids]=np.stack(((lifted-pull[a])*mask).q,1)
                ans.append((a,col))
        return ans
