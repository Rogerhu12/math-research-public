"""Same-space half-period time whitening and a physical trigonometric bound.

The basis is still (1, cos(kt), sin(kt)) on [0,pi]. All matrices and bounds
are computed from formulas, never loaded as stored generated arrays.
Floating diagnostic and fitting guards remain distinct from a directed
continuous certificate.
"""
import math
import numpy as np

class HalfPeriod:
    def __init__(self,m):
        self.m=m;self.n=2*m+1
        definitions=[(0,0)]+[(a,k) for k in range(1,m+1) for a in (1,2)]
        def sint(k):return 0. if not k else (1.-(-1.)**k)/k
        G=np.zeros((self.n,self.n))
        for i,(a,k) in enumerate(definitions):
            for j,(b,l) in enumerate(definitions):
                if not a and not b:v=np.pi
                elif not a:v=sint(l) if b==2 else 0.
                elif not b:v=sint(k) if a==2 else 0.
                elif a==b:v=np.pi/2 if k==l else 0.
                elif a==1:v=(sint(l+k)+sint(l-k))/2
                else:v=(sint(k+l)+sint(k-l))/2
                G[i,j]=v/np.pi
        values,Q=np.linalg.eigh(G)
        if values.min()<=0:raise ArithmeticError('nonpositive full time Gram')
        self.G=G;self.eigenvalues=values
        # A floor is explicit and reported; it changes only the numerical
        # regularizer, never the physical time space or the metric target.
        floor=max(values.max()*1e-13,1e-15)
        self.floored=int(np.count_nonzero(values<floor))
        self.S=Q/np.sqrt(np.maximum(values,floor))
        self.whitening_error=float(np.max(abs(self.S.T@G@self.S-np.eye(self.n))))
        self.condition=float(values.max()/values.min())
        nt=48;self.h=np.pi/(2*nt);t=(np.arange(nt)+.5)*np.pi/nt
        self.derivatives=[]
        for d in range(12):
            cols=[np.ones_like(t) if d==0 else np.zeros_like(t)]
            for k in range(1,m+1):
                cols.extend((k**d*np.cos(k*t+d*np.pi/2),k**d*np.sin(k*t+d*np.pi/2)))
            self.derivatives.append(np.stack(cols,axis=1))
        self.remainder=np.array([0.]+[k**12 for k in range(1,m+1) for j in (0,1)])
        rng=np.random.default_rng(608)
        u=rng.normal(size=(3,self.n,3));v=rng.normal(size=u.shape)
        aa=float(np.sum(self.forward(u)*v));bb=float(np.sum(u*self.adjoint(v)))
        self.adjoint_error=abs(aa-bb)/max(abs(aa),abs(bb),1e-30)
        if self.adjoint_error>2e-10:raise ArithmeticError('actual time transform adjoint')

    def forward(self,q):
        return np.einsum('kl,...lc->...kc',self.S,q,optimize=True)

    def adjoint(self,q):
        return np.einsum('lk,...lc->...kc',self.S,q,optimize=True)

    def bound(self,q):
        """Taylor on every time interval; vector norms and convex B-splines."""
        q=np.asarray(q).reshape(-1,self.n,3)
        coefficient=np.linalg.norm(q,axis=-1)
        old=float(np.max(np.sum(coefficient,axis=-1)))
        if old<5e-4:return old
        # For each material coefficient and interval, the degree-11 Taylor
        # polynomial and a degree-12 Lagrange bound cover the complete time.
        total=np.zeros((len(q),len(self.derivatives[0])))
        for d,T in enumerate(self.derivatives):
            values=np.einsum('tk,ikc->itc',T,q,optimize=True)
            total+=self.h**d/math.factorial(d)*np.linalg.norm(values,axis=-1)
        rem=self.h**12/math.factorial(12)*(coefficient@self.remainder)
        rough=float(np.max(total+rem[:,None]))
        rounding=256*np.finfo(float).eps*old*(1+self.m*self.h)**12
        return min(old,rough+rounding)

    def report(self):
        return dict(modes=self.m,minimum=float(self.eigenvalues.min()),
                    maximum=float(self.eigenvalues.max()),condition=self.condition,
                    floored=self.floored,whitening_error=self.whitening_error,
                    adjoint_error=self.adjoint_error)
