"""Compute one physical polar radius from fixed signed meridians using exact polynomial integration on each span."""
from math import comb
import numpy as np
from scipy.interpolate import BSpline, PPoly
from scipy.optimize import linprog
from r938_construct_both_signed_mirror_meridians_and_their_common_signed_gauss_radius_for_the_larger_marked_waist import quarter


def product(a,b):
    a=np.asarray(a);b=np.asarray(b);m=len(a)-1;n=len(b)-1
    return np.stack([sum(comb(m,i)*comb(n,k-i)*a[i]*b[k-i] for i in range(max(0,k-n),min(m,k)+1))/comb(m+n,k)
                     for k in range(m+n+1)])


def elevate(a,n):
    return product(a,np.ones((n-len(a)+2,)+(1,)*(a.ndim-1)))


def basis(n,x):
    return np.array([comb(n,k)*x**k*(1-x)**(n-k) for k in range(n+1)])


class Radius:
    def __init__(self,raw,count,refine,negative_band):
        self.L=float(raw['R']);self.r=float(raw['r']);self.H=float(raw['H'])
        self.Pj,self.vj,_,self.Kj=raw['hard_metric'];self.nend=raw['hard_n']
        co=raw['turn_controls'];n=co.shape[1];cuts=np.linspace(0,1,n-2)
        t=np.r_[np.zeros(3),cuts,np.ones(3)]
        self.turn=[BSpline(t,c,3) for c in co]
        self.theta=[f.antiderivative() for f in self.turn];root=[]
        for f in self.turn:
            z=PPoly.from_spline(f).roots(extrapolate=False)
            root.extend(float(x) for x in z if np.isfinite(x) and 0<x<1)
        pre=np.unique(np.r_[0.,1.,np.linspace(0,1,count),cuts,root,negative_band,.002,.998])
        guards=[]
        for q in root:
            left=pre[pre<q-2e-10];right=pre[pre>q+2e-10]
            if len(left) and len(right):
                hl=q-left[-1];hr=right[0]-q
                guards.extend([q-.03*hl,q-.35*hl,q+.03*hr,q+.35*hr])
        knots=np.sort(np.r_[pre,guards]);self.turn_roots=root
        # Near-duplicate numerical roots only affect the optional mesh. All original polynomial breaks are retained.
        mesh=[0.]
        for t0 in knots[1:]:
            if t0-mesh[-1]>2e-10:mesh.append(t0)
        mesh[-1]=1.;self.knots=np.unique(np.r_[mesh,cuts]);self.count=len(self.knots)
        self.micro=np.unique(np.concatenate([np.linspace(a,b,refine+1) for a,b in zip(self.knots[:-1],self.knots[1:])]))
        m=self.count;self.m=m;unit=np.eye(m+1);one=unit[-1]
        V=one.copy();P=0*one;self.pieces=[];self.inequalities=[];self.domains=[]
        self.negative_band=negative_band;self.sign_cells=[]
        lower=np.full(m,-np.inf);upper=np.full(m,np.inf)
        independent_meridian=[]
        def w_at(x):
            i=np.clip(np.searchsorted(self.knots,x,side='right')-1,0,m-2)
            z=(x-self.knots[i])/(self.knots[i+1]-self.knots[i])
            return (1-z)*unit[i]+z*unit[i+1]
        for a,b in zip(self.micro[:-1],self.micro[1:]):
            h=b-a;rates=[]
            for f in self.turn:
                fa,fb=f(a),f(b)
                rates.append(np.array([fa,fa+h*f(a,1)/3,fb-h*f(b,1)/3,fb]))
            rates=np.stack(rates);prod=product(rates[0],rates[1]);wb=np.stack((w_at(a),w_at(b)))
            mu=product(prod[:,None],wb)
            vc=np.vstack((V,V-h*np.cumsum(mu,axis=0)/len(mu)))
            pc=np.vstack((P,P+self.L*h*np.cumsum(vc,axis=0)/len(vc)))
            P=pc[-1];V=vc[-1]
            definitely_same=all(np.min(z)>2e-10 for z in rates) or all(np.max(z)<-2e-10 for z in rates)
            definitely_opposite=(np.min(rates[0])>2e-10 and np.max(rates[1])< -2e-10) or (np.max(rates[0])< -2e-10 and np.min(rates[1])>2e-10)
            # Mixed/uncertain intervals may take nonnegative omega. At an unresolved flip inside a
            # forced nonpositive-K band, zero omega handles either sign of the product.
            inband=(len(negative_band)==2 and negative_band[0]+1e-10<(a+b)/2<negative_band[1]-1e-10)
            coarse=np.clip(np.searchsorted(self.knots,(a+b)/2,side="right")-1,0,m-2)
            if not definitely_same:lower[coarse:coarse+2]=0
            if inband and not definitely_opposite:upper[coarse:coarse+2]=0
            self.sign_cells.append((bool(definitely_same),bool(definitely_opposite),bool(inband)))
            for nu in rates:
                ellnum=product(nu[:,None],wb)
                LHS=self.r*elevate(ellnum,9)
                self.inequalities.extend(LHS-pc);self.inequalities.extend(-LHS-pc)
                independent_meridian.append(self.r*np.max(abs(nu))/self.L-1)
            self.domains.extend(.015*self.L*np.linspace(a,b,10)[:,None]*one-pc)
            self.pieces.append((pc,vc,wb,mu,rates))
        self.meridian_bernstein_excess=max(independent_meridian)
        self.E=np.stack((P,V))[:,:-1];self.e=np.array([self.Pj,-self.vj])-np.array([P[-1],V[-1]])
        self.shape=np.array(self.inequalities);self.domain=np.array(self.domains)
        ew=self.Pj*self.Kj/(self.L*np.prod(self.nend))
        self.bounds=[(l if np.isfinite(l) else None,h if np.isfinite(h) else None) for l,h in zip(lower,upper)]
        self.admissible=True;self.bound_conflicts=[];self.fit_status={}
        for j,value in [(0,0.),(1,self.knots[1]),(m-1,ew)]:
            if value<lower[j] or value>upper[j]:
                self.admissible=False;self.bound_conflicts.append(dict(node=int(j),x=float(self.knots[j]),required=float(value),finite_lower=None if not np.isfinite(lower[j]) else float(lower[j]),finite_upper=None if not np.isfinite(upper[j]) else float(upper[j])))
            self.bounds[j]=(value,value)

    def raw(self,x):
        loc=np.clip(np.searchsorted(self.micro,x,side='right')-1,0,len(self.micro)-2)
        z=(x-self.micro[loc])/(self.micro[loc+1]-self.micro[loc]);m=self.m
        P=np.empty((len(x),m+1));v=P.copy();w=P.copy();mu=P.copy();nu=np.empty((len(x),2))
        for i in np.unique(loc):
            sl=loc==i;p0,v0,w0,f0,r0=self.pieces[i]
            P[sl]=basis(9,z[sl]).T@p0;v[sl]=basis(8,z[sl]).T@v0;w[sl]=basis(1,z[sl]).T@w0
            mu[sl]=basis(7,z[sl]).T@f0;nu[sl]=basis(3,z[sl]).T@r0.T
        return P,v,w,mu,nu

    def fit(self,target):
        if not self.admissible:
            self.fit_status=dict(stage='prescribed_endpoint',conflicts=self.bound_conflicts);return None
        m=self.m
        # The first stage minimizes a constant additive error in r|omega*nu|-P, in physical length units.
        U=np.column_stack((self.shape[:,:-1],-np.ones(len(self.shape))))
        V=np.column_stack((self.domain[:,:-1],np.zeros(len(self.domain))))
        eq=np.column_stack((self.E,np.zeros(2)));rhs=-np.r_[self.shape[:,-1],self.domain[:,-1]]
        res=linprog(np.r_[np.zeros(m),1.],A_ub=np.vstack((U,V)),b_ub=rhs,A_eq=eq,b_eq=self.e,bounds=self.bounds+[(0,None)])
        self.fit_status=dict(stage='radius_and_shape',status=int(res.status),message=res.message)
        if not res.success:return None
        slack=float(res.x[-1])
        # Retain the old signed geometry and favor a nearby clock only after optimizing the physical shape allowance.
        A=np.vstack((self.shape[:,:-1],self.domain[:,:-1]));off=-np.r_[self.shape[:,-1]-slack-2e-9,self.domain[:,-1]]
        Ai=np.vstack((np.column_stack((A,np.zeros_like(A))),np.column_stack((np.eye(m),-np.eye(m))),np.column_stack((-np.eye(m),-np.eye(m)))))
        b=np.r_[off,target,-target];E=np.column_stack((self.E,np.zeros_like(self.E)))
        sec=linprog(np.r_[np.zeros(m),np.ones(m)],A_ub=Ai,b_ub=b,A_eq=E,b_eq=self.e,bounds=self.bounds+[(0,None)]*m)
        self.fit_status.update(secondary_status=int(sec.status),secondary_message=sec.message)
        return (sec.x[:m] if sec.success else res.x[:m]),slack

    def physical(self,x,omega,geometry):
        P,v,W,M,nu=self.raw(x);u=np.r_[omega,1.];p=P@u;v=v@u;w=W@u;mu=M@u;n=nu/self.L
        el=np.empty_like(n);el[0]=n[0,::-1];el[1:]=w[1:,None]*nu[1:,::-1]/p[1:,None]
        K=np.empty_like(p);K[0]=np.prod(n[0]);K[1:]=mu[1:]/(self.L*p[1:])
        A=dict(x=x,rho=self.L*x,P=p,v=v,K=K,n=n,ell=el,pos=geometry['pos'],theta=geometry['theta'])
        return A,quarter(A,self.r)

    def quarter_step(self,x,geometry,w,slack,trust,guard):
        P,V,W,M,nu=self.raw(x);aug=np.r_[w,1.];p=P@aug;v=V@aug;mu=M@aug
        K=np.ones_like(p)*np.prod(nu[0])/self.L**2;K[1:]=mu[1:]/(self.L*p[1:])
        coeff=(M[:,:-1]-self.L*K[:,None]*P[:,:-1])/(self.L*np.maximum(p,.001))[:,None]
        A=dict(x=x,rho=self.L*x,n=nu/self.L,theta=geometry['theta'],pos=geometry['pos'],P=p,v=v,K=K)
        actual=quarter(A,self.r);weights=np.array([1,self.r,1,self.r])
        aux=np.zeros(len(x)-1,bool)
        for g,row in enumerate(weights[:,None]*actual):
            aux[np.argsort(row)[-12:]]=True
            for part in np.array_split(np.arange(len(row)),12):
                aux[part[np.argmax(row[part])]]=True
        ix=np.r_[0,1+np.flatnonzero(aux)];a={k:val[ix] for k,val in A.items()}
        # Differentiate a fixed curvature branch for the proposal. Exact zero plateaus use the full K=0 budget.
        base=quarter(a,self.r);step=2e-6
        def perturbed(j,eps):
            z=dict(a);z['P']=p[ix]+eps*P[ix,j];z['v']=v[ix]+eps*V[ix,j]
            kk=K[ix]+eps*coeff[ix,j];active=K[ix]>0
            z['K']=np.where(active,np.maximum(kk,1e-14),np.minimum(kk,0))
            return quarter(z,self.r)
        C=np.stack([((perturbed(j,step)-perturbed(j,-step))/(2*step)*weights[:,None]).flatten() for j in range(self.m)],axis=1)
        F=(base*weights[:,None]).flatten()
        B=np.vstack((self.shape[:,:-1],self.domain[:,:-1]));u=-np.r_[self.shape[:,-1]-slack-guard,self.domain[:,-1]]-B@w
        M0=np.vstack((np.column_stack((B,np.zeros(len(B)))),np.column_stack((C,-np.ones(len(C))))))
        bounds=[]
        for i,(l,h) in enumerate(self.bounds):
            lim=trust*max(1,abs(w[i]))
            bounds.append((max(-lim,l-w[i]) if l is not None else -lim,min(lim,h-w[i]) if h is not None else lim))
        res=linprog(np.r_[np.zeros(self.m),1.],A_ub=M0,b_ub=np.r_[u,-F],A_eq=np.column_stack((self.E,np.zeros(2))),
                    b_eq=self.e-self.E@w,bounds=bounds+[(0,None)])
        return (res.x[:-1],float(res.x[-1])) if res.success else (np.zeros(self.m),None)
