"""Continue the true marked ruled rim into the fixed annular metric by radial Gauss--Codazzi."""
from fractions import Fraction as F
import numpy as np
from flint import arb
from scipy.interpolate import BPoly
import r938_enclose_the_six_true_spindle_traces_at_every_returned_material_label as ruled
import r938_move_the_registered_spindle_cap_in_space_and_change_both_material_coordinates_of_its_complete_annulus as joint


def initial(P,H,pose,N,offset):
    """Evaluate the Euler taper proxy on new labels. Its previously proved error is separate."""
    donor=ruled.RuledSpindle(P,H)
    O=joint.rotation(np.array(pose[:3]),np.ones(1))[0][0];center=np.array([0,0,float(H)])
    angles=offset+np.arange(N)*2*np.pi/N
    Y=np.empty((N,14));six=np.empty((6,N,3))
    for i,u in enumerate(angles):
        jet,frame,(n,m,ell)=donor.proxy(ruled.number(float(u))-ruled.number(float(pose[6])))
        E,T,normal=[[float(z.mid()) for z in v] for v in frame]
        six[:,i]=np.array([[float(z.mid()) for z in v] for v in jet])@O.T
        six[0,i]+=center+pose[3:6]-O@center
        # The stored proxy returns the outward normal, but its positive ell is the dN convention.
        # With incoming T the Cartesian form has signs (-ell,+m,-n).
        Y[i,:2]=[-float(ell.mid()),float(m.mid())]
        for k,v in enumerate((T,E,normal)):Y[i,2+3*k:5+3*k]=O@np.array(v)
        Y[i,11:]=six[0,i]
    return angles,Y,six


class Evolution:
    def __init__(self,M,knobs,count,cut,ell_floor):
        self.M=M;self.knobs=knobs;self.count=count;self.cut=cut;self.floor=ell_floor
        self.wave=np.arange(count//2+1);self.keep=self.wave<=cut
    def angular(self,v,order):
        f=np.fft.rfft(v,axis=0);weight=self.keep*(1j*self.wave)**order
        return np.fft.irfft(f*weight.reshape((-1,)+(1,)*(v.ndim-1)),n=self.count,axis=0)
    def metric(self,t):
        p,pt,ptt=(v[0] for v in self.M.values(np.array([t])))
        lam,lp=(v[0] for v in self.M.speed(np.array([t]),self.knobs))
        return p,pt,lam,lp,(pt*lp-ptt*lam)/(lam**3*p)
    def fields(self,t,Y):
        ell,m=Y[:,:2].T;p,pt,lam,lp,K=self.metric(t)
        if not np.isfinite(Y).all() or max(ell)>=-self.floor:
            raise ValueError('The integrated negative longitudinal curvature lost its working separation from zero')
        n=(K+m*m)/ell;T,E,N=Y[:,2:5],Y[:,5:8],Y[:,8:11]
        return p,pt,lam,lp,K,ell,m,n,T,E,N
    def rhs(self,t,Y):
        p,pt,lam,lp,K,ell,m,n,T,E,N=self.fields(t,Y);v=pt/lam
        Yp=np.empty_like(Y)
        Yp[:,0]=(lam*self.angular(m,1)+pt*(n-ell))/p
        Yp[:,1]=(lam*self.angular(n,1)-2*pt*m)/p
        Yp[:,2:5]=lam*n[:,None]*N;Yp[:,5:8]=lam*m[:,None]*N
        Yp[:,8:11]=-lam*(n[:,None]*T+m[:,None]*E);Yp[:,11:]=lam*T
        return self.angular(Yp,0)
    def stored(self,t,Y):
        p,pt,lam,lp,K,ell,m,n,T,E,N=self.fields(t,Y)
        frame=np.stack((E,T,N),axis=2)
        angular_derivative=self.angular(Y[:,11:],1)
        scale=np.sqrt((ell-n)**2+4*m*m)
        diag=dict(t=float(t),K=float(K),abs_ell_lower=float(min(-ell)),shape_eigenvalue_abs_max=float(max((abs(ell+n)+scale)/2)),
            frame_gram=float(np.max(np.abs(frame.transpose(0,2,1)@frame-np.eye(3)))),
            frame_determinant_min=float(min(np.linalg.det(frame))),
            longitude_identity=float(np.max(np.linalg.norm(angular_derivative-p*E,axis=1))),
            normal_velocity_identity=float(np.max(np.linalg.norm(self.angular(N,1)+p*(ell[:,None]*E+m[:,None]*T),axis=1))))
        # Raw geometry is recovered from a single position. These physical t-traces define its quintic Hermite interpolation.
        primary=np.stack((Y[:,11:],lam*T,lp*T+lam**2*n[:,None]*N))
        return primary,diag


def evolve(M,knobs,P,H,pose,op,level):
    count,cut,maxstep=op['levels'][level];angle0=op['grid_origin']
    u,Y,expected=initial(P,H,pose,count,angle0)
    E=Evolution(M,knobs,count,cut,op['ell_floor'])
    lower=M.L-op['width']
    x=np.unique(np.r_[M.t,M.L*M.shape,M.width,M.L-M.width,np.linspace(lower,M.L,op['stations']),lower,M.L])
    x=x[(x>=lower)&(x<=M.L)][::-1]
    p,diag=E.stored(x[0],Y);P0=[p];D=[diag];S=[x[0]];state=[Y.copy()]
    stopped=None;steps=0
    for b in x[1:]:
        a=S[-1];nstep=max(1,int(np.ceil((a-b)/maxstep)));dt=(b-a)/nstep;Z=Y.copy()
        try:
            for k in range(nstep):
                t=a+k*dt
                d1=E.rhs(t,Z);d2=E.rhs(t+dt/2,Z+dt*d1/2)
                d3=E.rhs(t+dt/2,Z+dt*d2/2);d4=E.rhs(t+dt,Z+dt*d3)
                Z+=dt*(d1+2*d2+2*d3+d4)/6;steps+=1
            p,diag=E.stored(b,Z)
            if diag['frame_gram']>op['frame_stop'] or diag['shape_eigenvalue_abs_max']>op['shape_stop']:
                raise ValueError('The finite developed field exceeded the preset frame or shape cutoff')
        except (ValueError,FloatingPointError) as err:
            stopped=dict(t=float(b),reason=str(err));break
        Y=Z;S.append(b);P0.append(p);D.append(diag);state.append(Y.copy())
    if len(S)<2:raise RuntimeError('No complete reverse Cauchy cell')
    return dict(t=np.array(S[::-1]),nodes=np.stack(P0[::-1]),frame=np.stack(state[::-1]),u=u,expected=expected,
        diagnostics=D,stopped=stopped,steps=steps,cut=cut)


class Position:
    def __init__(self,res):
        t=res['t'];samples=res['nodes']
        cf=np.fft.rfft(samples,axis=2)/samples.shape[2]
        cf[:,:,1:-1]*=2
        self.spline=BPoly.from_derivatives(t,cf,extrapolate=False)
        self.t=t;self.u0=res['u'][0];self.k=np.arange(cf.shape[2])
    def six(self,t,u):
        t,u=np.broadcast_arrays(t,u)
        if min(t.ravel())<self.t[0]-1e-14 or max(t.ravel())>self.t[-1]+1e-14:
            raise ValueError('Position queried outside the completed continuation')
        t=np.clip(t,self.t[0],self.t[-1]);n=t.size
        val=np.empty((6,n,3))
        for start in range(0,n,512):
            block=slice(start,min(n,start+512));wave=np.exp(1j*(u.ravel()[block,None]-self.u0)*self.k)
            y=[self.spline(t.ravel()[block],nu=i) for i in range(3)]
            for k,(i,j) in enumerate(joint.ij):
                val[k,block]=np.einsum('imc,im->ic',y[i],wave*(1j*self.k)**j,optimize=True).real
        return val.reshape((6,*t.shape,3))
