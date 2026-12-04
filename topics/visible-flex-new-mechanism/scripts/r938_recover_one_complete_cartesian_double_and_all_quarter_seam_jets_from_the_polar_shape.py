"""Read one frozen Cartesian double, retaining the whole donor and both seam jets."""
import numpy as np
from scipy.interpolate import make_interp_spline, BPoly
from r938_solve_the_complete_codazzi_moments_and_the_quarter_shifted_smyth_seam import grid,trig,rotated,project_seam,seam


def fourier(arr,order,n,phase):
    # Held grids divide the stored grid. Shift on the complete native
    # interpolant before subsampling, so above-grid modes remain present.
    base=arr.shape[1]
    if base%n: raise ValueError("held angular grid must divide the world grid")
    f=np.fft.rfft(arr,axis=1); k=np.arange(f.shape[1])
    mul=np.exp(2j*np.pi*k*phase/n)*(1j*k)**order
    f[:,-1]=f[:,-1].real*mul[-1].real
    f[:,:-1]*=mul[None,:-1,None]
    return np.fft.irfft(f,n=base,axis=1)[:,::base//n]


class World:
    def __init__(self,B,z,nr,nu):
        self.z=z; self.B=B; self.L=z[0]
        self.x=grid(nr); self.u=np.arange(nu)*2*np.pi/nu
        d=B.d
        F=d.sample(d.F,self.u); X=d.sample(d.X,self.u)
        self.X0=X;self.T0=F[:,:,0]
        a=B.read(z,self.x);c,s=trig(self.u,B.k)
        frames,ray=B.rays(F,X,self.x,z,a,c,s,True)
        acc=-(a["n"]@c)[:,:,None]*frames[:,:,:,2]*self.L**2
        # At the physical hard rim use its entire finite scalar shape,
        # including modes past the GC trial cutoff; report this correction.
        correct=-d.sample(d.n,self.u)[:,None]*F[:,:,2]*self.L**2-acc[0]
        self.left_fix=float(np.max(np.linalg.norm(correct,axis=-1)))/self.L**2
        cut=np.minimum(1.,self.x/.045)[:,None,None]
        acc+=correct[None,:,:]*(1-cut)**3
        self.A=make_interp_spline(self.x,acc,k=1,axis=0)
        self.V=self.A.antiderivative()
        self.Y=self.V.antiderivative()
        self.V0=self.V(0.); self.Y0=self.Y(0.)
        self.transition=.5
        end=[self.raw(np.array([1.]),j)[0] for j in range(3)]
        diff=[project_seam(f,(-1)**j)-f for j,f in enumerate(end)]
        self.preseam=[float(np.max(np.linalg.norm(t,axis=-1)))/self.L**j for j,t in enumerate(diff)]
        zero=np.zeros_like(diff[0])
        self.fix=BPoly.from_derivatives([self.transition,1.],[[zero,zero,zero],diff])
        self.raw_ray_diff=float(np.max(np.linalg.norm(self.raw(self.x,0)-ray,axis=-1)))
        self.coeff=a["coef"]
        self.development_end=ray[-1]
        self.profile=dict(P=a["P"],v=a["v"],K=a["K"],x=self.x)
        self.frame_end=frames[-1]
        self.input_correction=correct
        self.acc=acc

    def raw(self,x,j):
        x=np.asarray(x)
        if j==2: return self.A(x)
        if j==1: return self.V(x)-self.V0+self.L*self.T0
        return self.Y(x)-self.Y0+self.X0+x[:,None,None]*(self.L*self.T0-self.V0)

    def jets(self,x,n,phase=0.):
        r=[]
        for j in range(3):
            f=self.raw(x,j)
            a=x>self.transition
            if np.any(a): f[a]+=self.fix(x[a],nu=j)
            r.append(f/self.L**j)
        return [fourier(r[j],k,n,phase) for j,k in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]

    def read(self,x,n,phase):
        a=self.B.read(self.z,x); c,s=trig(2*np.pi*(np.arange(n)+phase)/n,self.B.k)
        formal=(a["n"]@c)*(a["ell"]@c)-(a["m"]@s)**2-a["K"][:,None]
        X,T,E,TT,TE,EE=self.jets(x,n,phase)
        P=a["P"][:,None]; eu=E/P[:,:,None]
        cross=np.cross(T,eu); area=np.linalg.norm(cross,axis=-1)
        N=cross/np.maximum(area,1e-18)[:,:,None]
        dot=lambda v,w:np.einsum("...i,...i->...",v,w)
        A,C,F=dot(T,T),dot(eu,eu),dot(T,eu)
        gplus=(A+C+np.sqrt((A-C)**2+4*F**2))/2
        gminus=(A+C-np.sqrt((A-C)**2+4*F**2))/2
        gram=np.maximum(abs(gplus-1),abs(gminus-1))
        aa=-dot(TT,N);cc=-dot(EE,N)/P**2; mm=-dot(TE,N)/P
        detg=area**2
        trn=aa*C+cc*A-2*mm*F; den=np.maximum(detg,1e-30)
        cur=(abs(trn)+np.sqrt(np.maximum(0,trn**2-4*detg*(aa*cc-mm**2))))/(2*den)
        kin=(aa*cc-mm**2)/den
        def peak(f,mode="absmax"):
            i,j=np.unravel_index(np.argmin(f) if mode=="min" else np.argmax(abs(f)),f.shape)
            return dict(value=float(f[i,j]),x=float(x[i]),u=float(2*np.pi*(j+phase)/n))
        ret=dict(gram=peak(gram),kappa=peak(cur),physical_gauss_defect=peak(kin-a["K"][:,None]),
                 formal_gauss=peak(formal),min_area=peak(area,"min"),max_norm=peak(np.linalg.norm(X,axis=-1)),
                 min_p=float(np.min(P)),clock_K=[float(np.min(a["K"])),float(np.max(a["K"]))],
                 raw_terminal_shape=[float(np.max(abs(a["ell"][-1,1::2]))),
                      float(np.max(abs(a["m"][-1,2::2]))),float(np.max(abs(a["n"][-1,1::2])))])
        return ret,X,N

    def seams(self):
        left=self.jets(np.array([0.]),len(self.u))
        d=self.B.d
        wanted=[d.sample(d.X,self.u),d.sample(d.F[:,:,0],self.u),d.sample(d.X,self.u,1),
                -d.sample(d.n,self.u)[:,None]*d.sample(d.F[:,:,2],self.u),
                d.sample(d.F[:,:,0],self.u,1),d.sample(d.X,self.u,2)]
        right=self.jets(np.array([1.]),len(self.u))
        return dict(hard=[float(np.max(np.linalg.norm(v[0]-w,axis=-1))) for v,w in zip(left,wanted)],
                    quarter=[float(np.max(np.linalg.norm(seam(v[0],sign),axis=-1))) for v,sign in
                             zip(right,[1,-1,1,1,-1,1])])


def ordered(X,N,r):
    ns=len(X); rad=np.inf; maxd=0; high=np.full(2,-np.inf)
    hit=[None,None]; rad_hit=None; close=0
    for i in range(0,ns,64):
        D=X[None,:,:]-X[i:i+64,None,:]
        sq=np.einsum("...i,...i->...",D,D)
        nD=np.einsum("bi,bji->bj",N[i:i+64],D)
        J=np.arange(len(sq)); selfcols=i+J
        good=sq>1e-20
        good[J,selfcols]=False
        close+=int(np.count_nonzero(~good)-len(sq))
        maxd=max(maxd,float(np.max(sq)))
        val=np.divide(sq,2*abs(nD),where=(good & (abs(nD)>1e-30)),out=np.full_like(sq,np.inf))
        a,b=np.unravel_index(np.argmin(val),val.shape)
        if val[a,b]<rad: rad=float(val[a,b]);rad_hit=[int(i+a),int(b)]
        for side,sign in enumerate([1,-1]):
            h=r-np.sqrt(np.maximum(0,sq-2*sign*r*nD+r*r));h[~good]=-np.inf
            a,b=np.unravel_index(np.argmax(h),h.shape)
            if h[a,b]>high[side]: high[side]=h[a,b];hit[side]=[int(i+a),int(b)]
    return dict(count=ns,ordered_nonself=ns*(ns-1),unresolved_close=close,
                Dlower=float(np.sqrt(maxd)),rho_upper=float(rad),rho_labels=rad_hit,
                signed_violations=high.tolist(),violating_labels=hit)
