"""A continuous lower distance to the complete true spherical-metric polar disk from its four-corner cells."""
from fractions import Fraction
from itertools import product
import numpy as np
from scipy.spatial import cKDTree


class Cover:
    def __init__(self,hard,S=1.49,cut=.723,nr=29,na=192):
        pts=np.asarray(hard[0][na*nr:])
        if pts.shape!=(na*nr+1,3):raise ValueError('The original complete polar sampling layout changed')
        rim_to_pole=pts[:-1].reshape(nr,na,3)
        row=np.concatenate((rim_to_pole,np.broadcast_to(pts[-1],(1,na,3))),axis=0)
        angular=np.roll(row,-1,axis=1)
        if np.max(np.linalg.norm(row[1:]-row[:-1],axis=2))>S*cut/nr+2e-8 or np.max(np.linalg.norm(angular-row,axis=2))>S*cut*2*np.pi/na+2e-8:
            raise ValueError('The physical polar rows do not have the registered intrinsic spacing')
        self.vertices=np.stack((row[:-1],angular[:-1],row[1:],angular[1:]),axis=2).reshape(-1,4,3)
        self.low=self.vertices.min(axis=1);self.high=self.vertices.max(axis=1);self.middle=self.vertices.mean(axis=1)
        self.envelope=np.linalg.norm(self.vertices-self.middle[:,None,:],axis=2).max(axis=1)
        self.tree=cKDTree(self.middle);self.nodes=cKDTree(pts)
        self.old=S*cut/(2*nr)+S*np.sin(cut)*np.pi/na
        # The true anchored spherical spindle has the two reciprocal meridian/parallel radii.
        # S>=1.48, .85<=h<=.945, |eta|<=.724 give both |k_i|<2.
        size=Fraction(float(S));end=Fraction(float(cut));K=Fraction(2)
        Mtheta=K*size**2;Mu=size/2+K*size**2*end**2
        self.interpolation=(Mtheta*(end/nr)**2+Mu*(Fraction(44,7)/na)**2)/8
        self.remainder=float(self.interpolation)+1e-8
        self.bary=np.array([v for v in product(range(5),repeat=4) if sum(v)==4],float)/4

    def lower(self,point,limit):
        # Outside the search tree every convex hull is farther than limit+remainder.
        # The cap distance lower bound after clipping to limit therefore varies continuously.
        radius=limit+self.remainder+max(self.envelope)+2e-8
        ids=self.tree.query_ball_point(point,radius)
        if not ids:return limit
        ids=np.asarray(ids);r=self.remainder;lo=self.low[ids];hi=self.high[ids]
        lower=np.linalg.norm(np.maximum(np.maximum(lo-point,point-hi),0),axis=1)
        close=ids[lower<limit+r+1e-8]
        if not len(close):return limit
        pts=self.vertices[close];best=np.linalg.norm(np.maximum(np.maximum(self.low[close]-point,point-self.high[close]),0),axis=1)
        for w in self.bary:
            x=np.einsum('c,ncd->nd',w,pts);d=point-x
            unit=d/np.sqrt(np.sum(d*d,axis=1)+1e-20)[:,None]
            support=np.einsum('ncd,nd->nc',point-pts,unit).min(axis=1)
            best=np.maximum(best,support)
        # All center directions used above have norm at most one, so each projection
        # is a lower hull distance. The independent nearest-node covering also remains valid.
        nearest=float(self.nodes.query(point)[0]-self.old)
        return min(limit,max(nearest,float(best.min())-r)-1e-8)
