"""Build an actual horizontal support by prescribing the normalized meridional slope and solving its complete support gap at every angle."""
import numpy as np
from scipy.special import roots_legendre
import r938_build_an_entire_wide_support_from_positive_horizontal_curvature_controls_and_the_original_donor_jets as green

def smooth(x):return x**3*(10-15*x+6*x*x)
def dsmooth(x):return 30*(x*(1-x))**2

def steps(x,y):
    h=np.diff(x)[:,None];dv=h*(y[:-1]+y[1:])/2
    p=np.vstack((0*y[:1],np.cumsum(dv,axis=0)))
    dr=h*p[:-1]+h*h*(2*y[:-1]+y[1:])/6
    return p,np.vstack((0*y[:1],np.cumsum(dr,axis=0)))

class Primitive:
    def __init__(self,packed,recipe,N,M,radial):
        self.lo=float(packed['z0']);self.hi=float(packed['z1']);D=self.hi-self.lo
        self.m=np.arange(M+1);u=2*np.pi*np.arange(N)/N
        self.n=0;self.freq=self.m;self.theta=u
        if M>=N//2:raise ValueError('The finite support includes the Nyquist term')
        xx=np.linspace(0,1,radial);knot=np.unique(np.r_[xx,(1-np.cos(np.linspace(0,np.pi,83)))/2,
                    recipe['widths'][0],1-recipe['widths'][1],.303,.689,recipe['jet']/D,1-recipe['jet']/D])
        self.z=self.lo+D*knot;W=green.waves(self.m,u)
        edge=[]
        for slot in ('lower','upper'):
            bank=packed[slot][:,:M+1];bank=np.pad(bank,((0,0),(0,M+1-bank.shape[1])))
            H=(bank@W).real;q=H[1]/np.hypot(1,H[1]);qz=H[2]/np.hypot(1,H[1])**3
            edge.append((bank,green.coeff(q,M),green.coeff(qz,M)))
        def data(x):
            x=np.asarray(x);v=np.ones(len(x));vp=np.zeros(len(x));s=np.zeros((len(x),len(u)));sp=s.copy()
            for side,((_,q,qz),width) in enumerate(zip(edge,recipe['widths'])):
                sg=1-2*side;d=(x-side)*sg*D;w=width*D
                t=np.clip(d/w,0,1);rel=1-smooth(t);rp=-sg*dsmooth(t)/w
                wave=recipe['heat']*self.m[None]*d[:,None];ex=np.exp(-wave**2)
                exz=(-2*sg*(recipe['heat']*self.m[None])**2*d[:,None])*ex
                y=1-np.clip(d/recipe['jet'],0,1);j=(sg*d)*y**3
                jp=y**3-3*d*y*y/recipe['jet']
                pol=q[None]+j[:,None]*qz[None]
                s+=rel[:,None]*((ex*pol)@W).real
                sp+=rp[:,None]*((ex*pol)@W).real+rel[:,None]*((exz*pol+ex*(jp[:,None]*qz))@W).real
                v-=rel;vp-=rp
            # The common shift keeps the integral equation scalar for every true normal direction.
            turn=recipe['pulse']*np.sin(2*np.pi*x)*np.sin(np.pi*x)**2
            turnp=recipe['pulse']*(2*np.pi*np.cos(2*np.pi*x)*np.sin(np.pi*x)**2+np.pi*np.sin(2*np.pi*x)**2)/D
            s+=v[:,None]*turn[:,None];sp+=(vp*turn+v*turnp)[:,None]
            return s,sp,v,vp
        z0,zw=roots_legendre(8)
        nodes=((knot[:-1]+knot[1:])[:,None]+np.diff(knot)[:,None]*z0)/2
        weights=(np.diff(knot)[:,None]*zw*D/2).ravel()
        # Parent FFT conventions use Re of the one-sided doubled positive frequencies.
        bs=[];ms=[]
        for block in np.array_split(nodes.ravel(),max(1,len(weights)//90)):
            h,_,v,_=data(block);bs.append(h);ms.append(v)
        b=np.vstack(bs);m=np.concatenate(ms);a,ap,v,vp=data(knot)
        work=np.vstack((b,a));mass=np.r_[m,v];sel=mass>1e-10;qmax=recipe['qmax']
        if abs(work[~sel]).max()>=qmax:raise ArithmeticError('A fixed normalized endpoint exceeds its slope interval')
        lower=np.max((-qmax-work[sel])/mass[sel,None],axis=0);upper=np.min((qmax-work[sel])/mass[sel,None],axis=0)
        gap=((edge[1][0][0]-edge[0][0][0])@W).real
        def integ(cc):
            qq=b+m[:,None]*cc[None]
            if np.max(abs(qq))>=1:raise ArithmeticError('The support primitive reached vertical slope')
            return weights@(qq/np.sqrt(1-qq*qq))
        low=integ(lower)-gap;high=integ(upper)-gap
        self.info=dict(lower_max=float(low.max()),upper_min=float(high.min()),recipe=recipe)
        if np.any(lower>upper) or low.max()>=0 or high.min()<=0:raise ValueError('The actual two-ended support gap is not bracketed: '+str(self.info))
        for _ in range(48):
            mid=(lower+upper)/2;y=integ(mid)-gap
            lower=np.where(y<0,mid,lower);upper=np.where(y>=0,mid,upper)
        cc=(lower+upper)/2;qq=a+v[:,None]*cc;dq=ap+vp[:,None]*cc
        acc=green.coeff(dq/(1-qq*qq)**1.5,M);acc[:,1::2]=0
        c0,c1=edge[0][0],edge[1][0];acc[0]=c0[2];acc[-1]=c1[2]
        v0=c0[1];h0=c0[0];p0,y0=steps(self.z,acc);d1=c1[1]-v0-p0[-1];d0=c1[0]-h0-D*v0-y0[-1]
        test=np.array([np.maximum(0.,1-abs(knot-k)/w) for k,w in ((.303,.211),(.689,.214))]).T
        vresp,yresp=steps(self.z,test);A=np.stack((vresp[-1],yresp[-1]))
        adjust=np.linalg.solve(A,np.stack((d1,d0)));acc+=test@adjust
        p0,y0=steps(self.z,acc);self.vel=v0+p0;self.pos=h0+(self.z-self.lo)[:,None]*v0+y0;self.acc=acc
        self.info.update(root_residual=float(abs(integ(cc)-gap).max()),max_station_q=float(abs(qq).max()),
            max_station_qz=float(abs(dq).max()),terminal_moment_corrections=[float(abs(d1).max()),float(abs(d0).max())],
            terminal_spectral_residual=[float(abs(self.vel[-1]-c1[1]).max()),float(abs(self.pos[-1]-c1[0]).max())])
    def coefficients_at(self,z):
        ix=np.clip(np.searchsorted(self.z,z,side='right')-1,0,len(self.z)-2);t=(z-self.z[ix])[:,None]
        A=self.acc[ix];J=(self.acc[ix+1]-A)/np.diff(self.z)[ix,None]
        return self.pos[ix]+t*(self.vel[ix]+t*(A/2+t*J/6)),self.vel[ix]+t*(A+t*J/2),A+t*J
    def table(self,z,u):
        q=self.coefficients_at(z)
        return np.array([(q[j]@green.waves(self.m,u,k)).real for j,k in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
