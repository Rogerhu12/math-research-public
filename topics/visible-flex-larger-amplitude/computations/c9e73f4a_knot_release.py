"""C2 physical radial directions for the nonaxisymmetric archived Cartesian world."""
from math import comb
import numpy as np
from bbc97128_conformal_radial import Graph
from bbc97128_weak_cylindrical import SLOTS
from c9e73f4a_mobile_waist import prod


def positive_cubic(x,order):
    return (1,3,6)[order]*np.maximum(x,0.)**(3-order)


def radial_bump(x,h,H,a):
    # Centered second differences annihilate the smooth cubic trunk after compensation.
    # Assign zero outside the compact support directly, avoiding cancellation.
    d=lambda w:(positive_cubic(x+w,a)+positive_cubic(x-w,a))*.5-positive_cubic(x,a)
    return np.where(abs(x)<H,d(h)-(h/H)**2*d(H),0.)


class Knots:
    centers=(1/35,22/35,3/35)
    ratios=(4.,16.,6.)

    def __init__(self,old,h=.0009,waist=.006):
        self.old,self.h,self.waist=old,h,waist
        self.source_cuts=np.unique(np.r_[old.conformal_breaks,np.arange(old.j+1)/old.j])
        self.breaks=np.unique(np.r_[waist,*[c+h*np.array([-r,-1.,0.,1.,r])
                                            for c,r in zip(self.centers,self.ratios)]])
        self.cache=None;self.angle_cache={}

    def angular(self,u,i):
        key=(i,u.tobytes())
        if key not in self.angle_cache:
            c=(*self.centers,0.)[i]
            def jet(a,b):return self.old.at([c],u,a,b)[:,0]
            U=[jet(0,1+j) for j in range(3)]
            T=[jet(1,j) for j in range(3)]
            X=[jet(0,j) for j in range(3)]
            cross=lambda a,b:np.cross(a,b,axis=0)
            N=[sum(comb(j,k)*cross(U[k],T[j-k]) for k in range(j+1)) for j in range(3)]
            if c:
                i=np.argmin(abs(self.source_cuts-c))
                dl=(c-self.source_cuts[i-1])/8;dr=(self.source_cuts[i+1]-c)/8
                sites=c+np.r_[-dl*np.arange(1,5),dr*np.arange(1,5)]
                # Raw and scalar radial splines are cubic here; X_ttt is piecewise
                # cubic. Endpoint evaluation from four strictly interior sites is exact
                # for this polynomial, for every u and each angular derivative.
                weights=np.array([-4,6,-4,1,4,-6,4,-1])/6
                Y=[np.einsum('ctu,t->cu',self.old.at(sites,u,3,j),weights) for j in range(3)]
            else:
                # A unit amplitude cancels normal meridional acceleration of the
                # donor at its mirror waist: K=0 there, without division by k_u.
                Y=[-jet(2,j) for j in range(3)]
            def project(Z):
                return [sum(comb(j,k)*np.sum(Z[k]*N[j-k],axis=0) for k in range(j+1)) for j in range(3)]
            b=project(X);y=project(Y)
            if b[0].min()<=0:raise ArithmeticError('nonpositive sectional support')
            q=y[0]/b[0];dq=(y[1]-b[1]*q)/b[0]
            if len(self.angle_cache)>2048:self.angle_cache.clear()
            self.angle_cache[key]=(q,dq,(y[2]-b[2]*q-2*b[1]*dq)/b[0])
        return self.angle_cache[key]

    def values(self,t,u):
        t,u=np.asarray(t),np.asarray(u)
        if self.cache is not None and np.array_equal(t,self.cache[0]) and np.array_equal(u,self.cache[1]):
            return self.cache[2]
        B={s:np.zeros((len(t),len(u),4)) for s in SLOTS}
        for i,c in enumerate((*self.centers,0.)):
            H=self.h*self.ratios[i] if c else self.waist
            ix=abs(t-c)<H
            if not any(ix):continue
            x=t[ix]-c
            if c:rad=[radial_bump(x,self.h,H,a) for a in range(3)]
            else:
                # t²/2 (1-t²/H²)^3 at the waist and its even reflection.
                p=np.polynomial.Polynomial([0.,0.,.5])*np.polynomial.Polynomial([1.,0.,-1/H**2])**3
                rad=[p.deriv(a)(x) for a in range(3)]
            ang=self.angular(u,i)
            lam={(a,b):rad[a][:,None]*ang[b] for a,b in SLOTS}
            oldscale={s:self.old.design(t[ix],u,*s)@self.old.z for s in SLOTS}
            oldscale[0,0]+=1.
            for s in SLOTS:B[s][ix,:,i]=prod(oldscale,lam,s)
        self.cache=t.copy(),u.copy(),B
        return B


class KnotGraph(Graph):
    def __init__(self,donor,knots,z=None):
        super().__init__(donor.base,donor.modes,donor.z,donor.conformal_breaks,donor.free_cardinal)
        self.ordinary_dim=self.dim;self.dim+=4;self.knots=knots;self.nb=0
        self.conformal_breaks=np.unique(np.r_[donor.conformal_breaks,knots.breaks])
        v=donor.z if z is None else np.asarray(z)
        self.z=np.r_[v,np.zeros(4)] if len(v)==self.ordinary_dim else v.copy()
        if self.z.shape!=(self.dim,):raise ValueError('wrong archived world dimension')

    def design(self,t,u,a,b):
        return np.concatenate((Graph.design(self,t,u,a,b),self.knots.values(t,u)[a,b]),axis=2)
