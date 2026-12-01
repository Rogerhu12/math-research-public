"""Two independently moving closed endpoint surfaces on one fixed material sphere."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import clock
from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import symmetric_pull,fixed_connection


def bernstein(t):
    z=clock(float(t))
    return np.array([comb(3,k)*z**k*(1.-z)**(3-k) for k in range(4)])


def rational_sites(level=3):
    """Rational Cartesian points on both stereographic hemispheres, with identical poles/seams merged."""
    result=set()
    for i in range(-level,level+1):
        for j in range(-level,level+1):
            u,v=Q(i,level),Q(j,level)
            if u*u+v*v>1:continue
            d=1+u*u+v*v
            for sign in (-1,1):
                result.add((2*u/d,2*v/d,sign*(1-u*u-v*v)/d))
    return sorted(result)


class TwoEnds:
    def __init__(self,centres,widths):
        self.centres=np.asarray(centres,float)
        self.widths=np.asarray(widths,float)
        if self.centres.ndim!=2 or self.centres.shape[1]!=3 or self.widths.shape!=(len(centres),):
            raise ValueError('one positive scale per whole-sphere centre is required')
        if not np.all(np.isfinite(self.centres)) or not np.all(self.widths>0.):
            raise ValueError('invalid rational partition data')
        self.count=len(self.centres)

    def spec(self):
        return dict(centres=self.centres,squared_radii=self.widths,power=3,
                    position='two complete independent rational endpoints and the actual interpolating donor')

    @classmethod
    def around(cls,extra=(),resolution=3):
        centres=[np.array(p,float) for p in rational_sites(resolution)]
        widths=[.135]*len(centres)
        for p in extra:
            p=np.asarray(p,float)
            if all(np.linalg.norm(p-v)>.055 for v in centres):
                centres.append(p);widths.append(.050)
        return cls(centres,widths)

    def field(self,S):
        # In the mathematical model each binary input denotes its exact real value.
        # The material S lies on the round unit sphere; the six rows are one native Cartesian jet.
        d=-2.*(S@self.centres.T)
        d[:,0]+=1.+self.widths+np.sum(self.centres**2,axis=1)
        v=d[:,0]
        k=v**-3;dk=-3.*v**-4;ddk=12.*v**-5
        raw=d*dk[:,None];raw[:,0]=k
        for n,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
            raw[:,n]+=ddk*d[:,i]*d[:,j]
        scale=raw.sum(axis=2)
        P=np.empty_like(raw);P[:,0]=raw[:,0]/scale[:,0,None]
        for i in (1,2):
            P[:,i]=(raw[:,i]-scale[:,i,None]*P[:,0])/scale[:,0,None]
        for n,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
            P[:,n]=(raw[:,n]-scale[:,n,None]*P[:,0]-scale[:,i,None]*P[:,j]
                    -scale[:,j,None]*P[:,i])/scale[:,0,None]
        return P

    def at(self,Y,F,t,p):
        b=bernstein(t)
        # The two inner controls are true Cartesian displacements. Both end controls
        # are absolute positions, so each endpoint admits its own global hull bound.
        if t==0.:return F@p[0]
        if t==1.:return F@p[3]
        return (b[1]+b[2])*Y+F@np.einsum('i,ijk->jk',b,p)

    def initial_controls(self,F,S,X,Y,h):
        # Whitened first and covariant second derivatives all belong to the same
        # physical position. The connection is the original frozen metric's.
        L=np.linalg.inv(np.linalg.cholesky(h))
        W=symmetric_pull(L);Gamma=fixed_connection(X,h)
        def stacks(A):
            return np.concatenate((A[:,:1],.42*(L@A[:,1:3]),
                .055*W@(A[:,3:]-Gamma@A[:,1:3])),axis=1).reshape(-1,A.shape[-1])
        mat=stacks(F);rhs=np.column_stack((stacks(X),stacks(Y)))
        closest=np.argmax(S[:,0]@self.centres.T,axis=0)
        targets=np.column_stack((X[closest,0],Y[closest,0]))
        prior=.055*np.sqrt(len(X)/self.count)
        A=np.vstack((mat,prior*np.eye(self.count)));B=np.vstack((rhs,prior*targets))
        P=np.linalg.lstsq(A,B,rcond=2.e-11)[0]
        out=np.zeros((4,self.count,3))
        out[0]=P[:,:3];out[3]=P[:,3:]
        # The middle donor is weighted by b1+b2; it already contains its absolute position.
        raw=np.zeros_like(out);raw[0]=targets[:,:3];raw[3]=targets[:,3:]
        return out,raw
