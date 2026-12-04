"""All four physical mirror meridians from one reciprocal radius and its quarter reversal."""
import numpy as np
from scipy.interpolate import BSpline, CubicSpline
from scipy.integrate import cumulative_simpson, simpson
from scipy.optimize import least_squares


def swap(X):
    return X[..., [1,0,2]]*np.array([1.,-1.,-1.])


def quarter(X):
    return X[..., [1,0,2]]*np.array([-1.,1.,1.])


def integral(f,x): return cumulative_simpson(f,x=x,initial=0.)


def positive(x,w=.04):return .5*(x+np.sqrt(x*x+w*w))


class Axes:
    def __init__(self,S,old,controls=10):
        self.S,self.old=S,old;self.r=S.rim
        knots=np.r_[np.zeros(5),np.linspace(0,1,controls+2),np.ones(5)]
        self.spline=BSpline(knots,np.eye(len(knots)-6)[:,3:-3],5)
        self.nb=self.spline.c.shape[1];self.n=self.nb+3
        so=self.r.source;u=so['u']; i=len(u)//4
        self.p0=float(so['P']); self.v0=float(so['v']); self.K0=float(so['K'])
        self.b0=self.p0*self.K0/(so['n'][0]*so['n'][i])
        self.bl=float(self.r.b(0.)); self.db=-self.bl-float(self.r.b(np.pi/2))
        self.hard=np.concatenate([so['cloud_X'],swap(so['cloud_X'])])
        self.hardN=np.concatenate([so['cloud_N'],swap(so['cloud_N'])])
        self.rho=.29
        # Include all native boundary labels for the internal-ball geometry.
        ids=np.arange(0,len(u),max(1,len(u)//256));X=so['X'][ids];N=so['F'][ids,:,2]
        self.hard=np.r_[self.hard,X,swap(X)]
        self.hardN=np.r_[self.hardN,N,swap(N)]
        self.cache={}

    def cards(self,x):
        key=(len(x),x.tobytes())
        if key not in self.cache:
            arr=[]
            for j in range(3):
                c=self.S.coeff(x,self.old,j)
                base=2*np.sum(c.real,axis=1)-c[:,0].real
                arr.append((base,self.spline(x,nu=j)))
            self.cache[key]=arr
        return self.cache[key]

    def raw(self,x,z):
        a,b,c=[base+B@z[:self.nb] for base,B in self.cards(x)]
        k=np.maximum(a,.21)
        beta=self.bl+x*self.db
        w=np.stack([np.cos(beta),np.sin(beta)],1);e=np.stack([-np.sin(beta),np.cos(beta)],1)
        X=w/k[:,None];Y=(self.db*e-b[:,None]*X)/k[:,None]
        A=(-self.db**2*w-2*b[:,None]*Y-c[:,None]*X)/k[:,None]
        speed=np.linalg.norm(Y,axis=1);T=Y/speed[:,None]
        N=np.stack([-T[:,1],T[:,0]],1)
        n=-np.sum(A*N,axis=1)/speed**2
        return a,X,T,N,n,speed

    def read(self,z,num):
        x=np.linspace(0,1,num); a,X,T,N,n,speed=self.raw(x,z)
        arc=integral(speed,x)
        if np.min(np.diff(arc))<=0:raise ValueError("arc integration lost positive mass")
        t=np.linspace(0,1,num);L=arc[-1];s=L*t
        xx=CubicSpline(arc,x)(s)
        _,G,T,NN,n,_=self.raw(xx,z)
        prod=n*n[::-1]
        h=np.minimum(t,1-t)
        v=np.clip(h/.025,0,1);cut=1-v**3*(10-15*v+6*v*v)
        w=(1-cut)*(.018+positive(prod)**2)*np.exp(z[-3]+z[-2]*np.cos(2*np.pi*t)+
                                                  z[-1]*np.cos(4*np.pi*t))
        # Two shape controls affect this scale after the exact linear
        # half-length moment. Keep the free constant independent by
        # using it also for the relative baseline where prod is small.
        w+=(1-cut)*.05
        mid=num//2
        den=simpson((w*prod)[:mid+1],x=s[:mid+1])
        mass=self.v0-simpson((cut*self.b0*prod)[:mid+1],x=s[:mid+1])
        scale=mass/np.copysign(max(abs(den),1e-5),den if den else 1.)
        b=cut*self.b0+scale*w
        mu=b*prod
        vv=self.v0-integral(mu,s);P=self.p0+integral(vv,s)
        # Use one half and reflect. The recorded unmatched v(mid) tests
        # the independent cumulative integration at the central point.
        rawmid=vv[mid]
        P[mid+1:]=P[:mid][::-1];vv[mid]=0.;vv[mid+1:]=-vv[:mid][::-1]
        safe=np.maximum(P,.2);K=mu/safe;ell=b*n[::-1]/safe
        world=lambda a:np.stack([a[:,0],a[:,0]*0,a[:,1]],axis=1)
        G,T,N=world(G),world(T),world(NN)
        turns=np.arctan2(T[:,0],-T[:,2]);states=[]; normals=[]
        for arcdata,nn in [(G,N),(swap(G[::-1]),swap(N[::-1]))]:
            # swap(x,0,z) lies on the negative y mirror; rotate by pi
            # to produce its registered positive y partner.
            if len(states):arcdata=arcdata*[-1,-1,1];nn=nn*[-1,-1,1]
            states.append(arcdata);normals.append(nn)
        states.extend([v*[-1,-1,1] for v in states[:2]])
        normals.extend([v*[-1,-1,1] for v in normals[:2]])
        return dict(t=t,s=s,x=xx,P=P,v=vv,K=K,ell=ell,n=n,b=b,scale=scale,
            G=G,T=T,N=N,curves=np.asarray(states),normals=np.asarray(normals),initial_min_k=np.min(a),
            raw_vmid=rawmid,L=L,den=den,theta=turns)

    def joint(self,d,stride,hard_step):
        # A hard cloud is immutable; all registered moving pairs, and
        # both orders of each moving/hard pair, enter the live maxima.
        X=d['curves'][:,::stride].reshape(-1,3);N=d['normals'][:,::stride].reshape(-1,3)
        H=self.hard[::hard_step];M=self.hardN[::hard_step]
        pos=np.r_[X,H];norm=np.r_[N,M];r=self.rho
        E=pos[None,:,:]-X[:,None,:];sq=np.einsum('ijk,ijk->ij',E,E)
        D=np.sqrt(np.max(sq,axis=1)); C=pos-r*norm;v=C[None,:,:]-(X-r*N)[:,None,:]
        Dc=np.sqrt(np.max(np.einsum('ijk,ijk->ij',v,v),axis=1))+2*r
        sn=np.einsum('ik,ijk->ij',N,E);tn=-np.einsum('jk,ijk->ij',norm,E)
        lim=np.minimum(np.sqrt(np.maximum(0,sq-2*r*abs(sn)+r*r)),
                       np.sqrt(np.maximum(0,sq-2*r*abs(tn)+r*r)))
        lim[sq<1e-10]=np.inf
        ball=r-np.min(lim,axis=1)
        # Quarter material shifts permute all four simultaneously.
        m=len(X)//4;sub=np.sqrt(sq[:,:len(X)]);ids=(np.arange(len(X))+m)%len(X)
        oth=sub[ids[:,None],ids[None,:]]
        ub=2*r*np.arcsin(np.minimum(1,sub/(2*r)))
        charge=np.max(np.where((sub>1e-5)&(sub<2*r),oth-ub,-1.),axis=1)
        return D,Dc,ball,charge

    def residual(self,z,num,stride,hard_step):
        d=self.read(z,num)
        n,l,P,v,K=d['n'],d['ell'],d['P'],d['v'],d['K']
        D,Dc,ball,ch=self.joint(d,stride,hard_step)
        B=1/.29
        a,b=d['curves'][:2];dist=np.linalg.norm(a-b,axis=1)
        dr=(b-a)/np.maximum(1e-8,dist)[:,None]
        C=np.sqrt(B*B+(v/np.maximum(P,.2))**2)
        qlen=np.pi*P/2
        t0=np.arccos(np.clip(dr[:,1],-1,1));t1=np.arccos(np.clip(-dr[:,0],-1,1))
        # Charge each endpoint on its half arc; disjoint and admissible
        # even when the two turn requirements overlap in the full arc.
        ac=np.maximum(C,1e-10);turn=lambda q:(q-np.sin(q)-np.maximum(q-ac*qlen/2,0)+np.sin(np.maximum(q-ac*qlen/2,0)))/ac
        cq=dist+turn(t0)+turn(t1)-qlen
        # Mark negative b with K>0: opposite-sign mirror normal
        # curvatures are impossible on a connected positive-K circle.
        sg=np.maximum(0,np.minimum(K,-n*n[::-1]))
        cap=lambda y:np.clip(y,0,30)
        return np.r_[1.5*cap(abs(n)-3.35),1.5*cap(abs(l)-3.35),2*cap(.55-P),
            1.5*cap(cq+.01),2*cap(sg),.25*abs(n),.10*abs(l),
            14*cap(D-2.87),18*cap(Dc-2.87),24*cap(ball+.0001),16*cap(ch),
            6*cap(.3-d['initial_min_k']),.05*cap(-d['den']),.035*z]
