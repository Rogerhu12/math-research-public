"""Resolve four even-height half-line eigenvalues on refinements of analytic octic perturbations."""
import itertools
from fractions import Fraction as Q

import numpy as np
from numpy.polynomial import Chebyshev, Polynomial
from scipy.linalg import eigh_tridiagonal

from r935_missing_regular_harmonics_at_the_certified_double_octic import inputs,product


class Grid:
    def __init__(self,old,cfg,count,length):
        inputs(old,cfg)
        self.n=count;self.dx=length/count
        self.x=(np.arange(count)+.5)*self.dx
        z=np.tanh(self.x);self.z=z;self.u=1/np.cosh(self.x);S=self.u**2;t=z*z
        a=Q(old['profile_a'])
        b,d=(sum(map(Q,r))/2 for r in old['static_proof']['rectangle'])
        U=Polynomial([float(b),float(1-b+a-d),float(3*d-a),float(-2*d)])
        tx=2*z*S;txx=2*S*(1-3*t)
        val=U(t);v1=U.deriv()(t)*tx
        self.log0=np.log(val)/2
        self.log1=v1/(2*val)
        self.log2=(U.deriv(2)(t)*tx*tx+U.deriv()(t)*txx)/(2*val)-2*self.log1**2
        basis=[];d1=[];d2=[]
        for i in range(cfg['search']['coordinates']):
            T=Chebyshev.basis(i);w=2*t-1
            f=T(w);ft=2*T.deriv()(w);ftt=4*T.deriv(2)(w)
            h=S*f;ht=-f+S*ft;htt=-2*ft+S*ftt
            scale=1/(1+i)**2
            basis.append(h*scale);d1.append(ht*tx*scale);d2.append((htt*tx*tx+ht*txx)*scale)
        self.basis,self.d1,self.d2=map(np.array,(basis,d1,d2))
        q=1/self.dx**2
        self.kinetic=np.full(count,2*q);self.kinetic[0]-=q;self.kinetic[-1]+=q
        self.off=np.full(count-1,-q)
        self.set(np.zeros(len(basis)))

    def set(self,c):
        g=self.log0+c@self.basis
        if np.max(np.abs(g))>2:raise ArithmeticError('inadmissible trial logarithmic radius')
        self.V=np.exp(g);self.l=self.log1+c@self.d1
        self.potential=self.log2+c@self.d2+self.l*self.l
        self.dp=self.d2+2*self.l*self.d1
        self.rho=self.u*self.V;self.rhox=self.rho*(self.l-self.z)

    def diagonal(self,j):
        return self.kinetic+j*j-(j*j-1)*self.potential

    def closest(self,j):
        vals=eigh_tridiagonal(self.diagonal(j),self.off,select='i',select_range=(0,min(j+12,self.n-2)),
                              lapack_driver='stebz',eigvals_only=True,check_finite=False)
        return int(np.argmin(np.abs(vals)))

    def mode(self,j,index):
        vals,vecs=eigh_tridiagonal(self.diagonal(j),self.off,select='i',select_range=(index,index),
                                   lapack_driver='stebz',check_finite=False)
        y=vecs[:,0];grad=-(self.dp@(y*y))
        if y[0]<0:y=-y
        return float(vals[0]),y/np.sqrt(self.dx),grad

    def equations(self,modes,indices):
        m=[self.mode(j,i) for j,i in zip(modes,indices,strict=True)]
        return np.array([v/(j*j-1) for (v,_,_),j in zip(m,modes,strict=True)]),np.array([r[2] for r in m])

    def candidates(self):
        first={-13,-3,3,13};second=product(first,first)
        forced=sorted(k for k in product(first,second) if k>=5 and k!=13)
        lr=[3,13,*forced]
        ids={j:self.closest(j) for j in lr}
        if ids[3]!=0:raise ArithmeticError('the original threefold ground failed the half-line check')
        items={j:self.mode(j,ids[j]) for j in lr}
        choices=[]
        for k,l in itertools.combinations(forced,2):
            jj=[3,13,k,l];F=np.array([items[j][0]/(j*j-1) for j in jj])
            A=np.array([items[j][2] for j in jj])
            s=np.linalg.svd(A,compute_uv=False)
            p=np.linalg.lstsq(A,-F,rcond=1.e-10)[0]
            if s[-1]>1.e-8*s[0]:
                choices.append((np.linalg.norm(p)*(1+.002*np.log1p(s[0]/s[-1])),jj,[ids[j] for j in jj]))
        return sorted(choices,key=lambda a:a[0])

    def fit(self,modes,indices,c,opts):
        self.set(c);f,A=self.equations(modes,indices)
        hist=[]
        for _ in range(opts['iterations']):
            norm=float(np.linalg.norm(f));sing=np.linalg.svd(A,compute_uv=False)
            hist.append([norm,float(sing[-1]),float(sing[0])])
            if norm<opts['tolerance']:break
            d=np.linalg.lstsq(A,-f,rcond=1.e-9)[0]
            d*=min(1.,opts['step']/(1.e-25+np.linalg.norm(d)))
            accepted=False
            for h in (1,.5,.25,.125,.0625,.03125,.015625,.0078125):
                cc=c+h*d
                if np.max(np.abs(cc))>opts['bound']:continue
                try:self.set(cc)
                except ArithmeticError:continue
                g,B=self.equations(modes,indices)
                if np.linalg.norm(g)<norm*(1-1.e-4*h):
                    c,f,A=cc,g,B;accepted=True;break
            if not accepted:break
        self.set(c);f,A=self.equations(modes,indices)
        return c,dict(norm=float(np.linalg.norm(f)),normalized=f.tolist(),
                      eigenvalues=(f*(np.square(modes)-1)).tolist(),history=hist,
                      max_log_perturbation=float(np.max(np.abs(c@self.basis))))
