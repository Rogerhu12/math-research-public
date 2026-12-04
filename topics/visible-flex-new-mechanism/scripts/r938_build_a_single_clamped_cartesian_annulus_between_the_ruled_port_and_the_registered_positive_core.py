"""Build one material Cartesian annulus from both hard rims and project the selected whole tangent field onto it."""
import numpy as np
from scipy.interpolate import BPoly,BSpline
from scipy.linalg import solve
from scipy.spatial import cKDTree
from r938_fit_positive_inverse_longitude_densities_to_both_registered_small_core_gauss_rims import TAU,periodic,norm,dot


def phase(n,u,k):
    return np.exp(1j*np.outer(u,np.arange(k+1)))*(1j*np.arange(k+1))**n


def spectrum(x,k):
    c=np.fft.rfft(x,axis=0)[:k+1]/len(x)
    c[1:]*=2
    if len(x)%2==0 and k==len(x)//2:c[-1]/=2
    return c


class Boundary:
    def __init__(self,u,W,maximum):
        n=len(u);xx=np.r_[u,TAU];c=[]
        if np.max(abs(u-TAU*np.arange(n)/n))>1e-12:raise ValueError('Uniform original material boundary required')
        for j in range(n+1):
            i=j%n;c.append([W[q,i] for q in (0,2,5)])
        X=BPoly.from_derivatives(xx,c,extrapolate='periodic')
        tuu=periodic(u,W[4])(u,1)
        radial=[[W[1,j%n],W[4,j%n],tuu[j%n]] for j in range(n+1)]
        T=BPoly.from_derivatives(xx,radial,extrapolate='periodic')
        self.primary=[X,T,periodic(u,W[3])]
        self.co=np.array([spectrum(W[i],maximum) for i in (0,1,3)])
        self.k=maximum
    def residual(self,u):
        return {(i,j):self.primary[i](u,j)-(phase(j,u,self.k)@self.co[i]).real for i in range(3) for j in range(3-i)}


def card(x,h,i,l):
    # H0, H1 and H2 equal their own Taylor data through degree two at x=0.
    poly=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5]][i]
    z=np.minimum(x/h,1.);q=np.polynomial.polynomial.polyder(poly,l)
    return np.where(x<h,np.polynomial.polynomial.polyval(z,q)*h**(i-l),0.)


class SpatialAnnulus:
    def __init__(self,C,raw,pole_height,old_pole,kmax,support,radial,modes):
        self.C=C;self.a=C.start;self.b=C.length;self.L=self.b-self.a;self.H=pole_height
        self.K=kmax;self.m=modes;self.nr=radial;self.mu=np.arange(modes+1)
        ends=[raw['left'].copy(),raw['right'].copy()]
        ends[1][0]+=np.array([0.,0.,pole_height])-np.array(old_pole)
        self.rims=[Boundary(raw['u'],q,kmax) for q in ends]
        self.wid=[np.minimum(self.L,support*p/np.maximum(np.arange(kmax+1),1)) for p in [C.pf,C.ends[1,0]]]
        for w in self.wid:w[:3]=self.L
        self.knots=np.r_[[self.a]*5,np.linspace(self.a,self.b,self.nr+2),[self.b]*5]
        total=len(self.knots)-6
        self.B=BSpline(self.knots,np.eye(total)[:,3:-3],5)
        self.coef=np.zeros((total-6,modes+1,3),dtype=complex)
    def components(self,s,u):
        s=np.asarray(s);u=np.asarray(u);A=len(s);F=[phase(j,u,self.K) for j in range(3)]
        out=np.zeros((6,A,len(u),3))
        orders=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        for side,rim in enumerate(self.rims):
            sg=1-2*side;x=(s-self.a if not side else self.b-s)[:,None]
            w=self.wid[side][None,:];res=rim.residual(u)
            for k,(l,j) in enumerate(orders):
                modes=np.zeros((A,self.K+1,3),complex)
                for i in range(3):
                    modes+=(sg**(l+i)*card(x,w,i,l))[:,:,None]*rim.co[i][None,:,:]
                    # Each primary is differentiated angularly the requested number of times, even when total i+j>2.
                    if (i,j) not in res:res[i,j]=rim.primary[i](u,j)-(F[j]@rim.co[i]).real
                    tail=sg**(l+i)*card(x[:,0],w[0,-1],i,l)
                    out[k]+=tail[:,None,None]*res[i,j][None,:,:]
                out[k]+=(np.einsum('uk,skd->sud',F[j],modes,optimize=True)).real
        return out
    def correction(self,s,u):
        s=np.asarray(s);u=np.asarray(u);out=[]
        for l,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
            modes=np.einsum('sr,rkd->skd',self.B(s,l),self.coef)
            out.append(np.einsum('uk,skd->sud',phase(j,u,self.m),modes,optimize=True).real)
        return np.asarray(out)
    def fit(self,env,nr,nu,ridge=2e-5):
        nodes,wt=np.polynomial.legendre.leggauss(4)
        cuts=np.unique(np.r_[env.nodes,self.knots,np.linspace(self.a,self.b,nr)])
        s=np.concatenate([(l+r)/2+(r-l)*nodes/2 for l,r in zip(cuts[:-1],cuts[1:],strict=True)])
        w=np.concatenate([(r-l)*wt/2 for l,r in zip(cuts[:-1],cuts[1:],strict=True)])
        u=np.arange(nu)*TAU/nu;target=np.array([[v[k] for k in ('T','e')] for v in [env.reading(t,u) for t in s]])
        P=self.C.field(s)[0];X=self.components(s,u)
        rhs0=np.stack([spectrum(q,self.m) for q in target[:,0]-X[1]])
        rhs1=np.stack([spectrum(q,self.m) for q in P[:,None,None]*target[:,1]-X[2]])
        A=self.B(s);dA=self.B(s,1);ddA=self.B(s,2)
        for k in self.mu:
            G=dA.T@((w*P)[:,None]*dA)+k*k*A.T@((w/P)[:,None]*A)
            if ridge:G+=ridge*ddA.T@((w*P)[:,None]*ddA)
            q=dA.T@((w*P)[:,None]*rhs0[:,k])-1j*k*A.T@((w/P)[:,None]*rhs1[:,k])
            self.coef[:,k]=solve(G,q,assume_a='pos')
        return dict(sites=len(s),angles=nu,systems=len(self.mu),cartesian_rhs=3*len(self.mu),
                    coefficient_max=float(np.max(abs(self.coef))),hessian_regularization=ridge)
    def stations(self,n,shift=0.):
        t=self.a+self.L*(np.arange(n-1)+.5+shift)/(n-1);r=np.geomspace(1e-6,.17*self.L,24)
        return np.unique(np.r_[self.a,self.a+r,self.C.stop,t,self.b-r,self.b,self.knots])
    def measure(self,s,u,X,ball):
        p=self.C.field(s)[0, :,None];T=X[1];U=X[2]/p[:,:,None];tt=dot(T,T);uu=dot(U,U);tu=dot(T,U)
        det=tt*uu-tu**2;N=np.cross(U,T);area=norm(N)
        if min(area.ravel())<=1e-13:raise ValueError('Singular actual Cartesian station')
        N/=area[:,:,None];aa=dot(N,X[3]);ab=dot(N,X[4])/p;bb=dot(N,X[5])/p**2
        H=(uu*aa+tt*bb-2*tu*ab)/(2*det);K=(aa*bb-ab**2)/det
        peak=abs(H)+np.sqrt(np.maximum(0.,H*H-K));gram=abs((tt+uu)/2-1)+np.hypot((tt-uu)/2,tu)
        def worst(q):
            i,j=np.unravel_index(np.argmax(q),q.shape)
            return dict(value=float(q[i,j]),s=float(s[i]),u=float(u[j]))
        # Reflect the attained half in the true waist plane. Positive contacts are finite witnesses.
        B=X[0].reshape(-1,3);F=N.reshape(-1,3)
        pole=np.array([[0.,0.,self.H]])
        B=np.vstack((B,pole));F=np.vstack((F,[0.,0.,1.]))
        unique=np.unique(B,axis=0,return_index=True)[1];B=B[unique];F=F[unique]
        P=np.vstack((B,B*[1,1,-1]));n=np.vstack((F,F*[1,1,-1]))
        tree=cKDTree(P);gaps=[]
        for sign in (-1,1):
            dist,ix=tree.query(P+sign*ball*n,k=4)
            dist=np.where(norm(P[ix]-P[:,None,:])>1e-8,dist,np.inf)
            gaps.append(float(ball-np.min(dist)))
        far=0
        for x in (P[:,i].argmax() for i in range(3)):far=max(far,np.max(norm(P-P[x])))
        return dict(gram=worst(gram),curvature=worst(peak),minimum_area=float(area.min()),normal_ball_penetration=gaps,
                    radius=float(np.max(norm(P))),diameter_lower=float(max(2*self.H,far)),sample_points=len(P))
