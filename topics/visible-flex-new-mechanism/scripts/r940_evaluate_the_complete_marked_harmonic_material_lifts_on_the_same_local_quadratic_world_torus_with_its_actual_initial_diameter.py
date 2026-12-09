"""Use the saved physical quadratic patches in every material query, including the inverses at all registered marked sites."""
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from period_return_before_conformal_area import ReturnedWorld
from moving_quadratic_world_recovery import mobjet,bowl
from period_focal_repair import mix,CAP
from registered_period_return import main as price


class LocalWorld:
    def __init__(self,p):
        self.parent=ReturnedWorld(p)
        z=np.load(p/'initial_diameter_preserving_period_return_with_focal_recovery_and_new_feet.npz')
        self.parent.saved.update({float(t):c.copy() for t,c in zip(z['tref'],z['affine'])})
        self.glob=z['mob'];self.gt=z['knots']
        s=np.load(p/'localized_quadratic_world_patches_after_the_full_period_and_area_return.npz')
        self.atom=s['centers'];self.control=s['coefficients'];self.times=s['times'];self.frames={}
        self.base=self.parent.base;self.shape=self.parent.shape
    def chart(self,z):
        return self.parent.chart(z)
    def basis(self,t):
        if t not in self.frames:
            b=mix(t,self.gt,self.glob);P=mobjet(self.parent.physical(t,self.atom),b)
            N=np.cross(P[:,1],P[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
            E=P[:,1].copy();E/=np.linalg.norm(E,axis=1)[:,None];G=np.cross(N,E)
            v=mix(t,self.times,self.control).reshape(-1,5)
            self.frames[t]=[(p[0],n,w,e,h) for p,n,f,g,row in zip(P,N,E,G,v)
                for w,e,h in zip(row,(f,g,(f+g)/np.sqrt(2),f,g),(.135,.135,.135,.255,.255)) if w]
        return self.frames[t]
    def physical(self,t,x,cache=None):
        b=mix(t,self.gt,self.glob);W=mobjet(self.parent.physical(t,x,cache),b);Y=W.copy();kd=cKDTree(W[:,0])
        for a,n,v,e,h in self.basis(t):
            i=np.asarray(kd.query_ball_point(a,h),int)
            if len(i):Y[i]+=v*bowl(W[i],a,e,h)[:,:,None]*n
        return Y

def factory(p):
    return LocalWorld(p),lambda t:np.zeros(3),CAP,'moving local quadratic world patches with a last physical area normalization'

if __name__=='__main__':price(factory)
