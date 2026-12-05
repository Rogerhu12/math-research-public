"""Full material movie with two physical horizontal shears and positive physical height speed."""
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline

import r939_apply_two_global_triangular_horizontal_shears_to_the_actual_area_balanced_spindle_and_differentiate_its_full_principal_forms as shear
import r939_prescribe_strictly_positive_physical_height_speeds_on_each_curvature_budget_and_eliminate_one_true_area_constraint as speed


class Movie:
    def __init__(self,cfg,folder):
        self.parent=shear.balanced.BalancedMovie(cfg,folder)
        self.initial=self.parent.initial
        name=Path(folder)/'complete-two-shear-positive-speed-movie.npz'
        with np.load(name) as z:
            self.controls=z['controls']
            self.z_grid=z['z_grid']
            self.horizontal_grid=z['horizontal_grid']
            self.speed_grid=z['speed_grid']
            self.time=BSpline(z['natural_knots'],z['natural_controls'],int(z['degree']),extrapolate=False)
        self.shape=(2,len(self.z_grid)-2,len(self.horizontal_grid)-2)
        self.nphys=int(np.prod(self.shape))
        self.masses=speed.tables(np.array([self.speed_grid[0]]),self.speed_grid)[3]
        if self.controls.shape!=(2,self.nphys+len(self.masses)) or abs(self.time(0))>1e-12:
            raise ValueError('The saved positive-speed movie changes its initial geometry')

    def parameters(self,t):
        s=shear.balanced.stored.motion.ease(t)
        p=shear.schedule(s)@self.controls
        return p[:self.nphys].reshape(self.shape),np.exp(p[self.nphys:]+float(self.time(s)))

    def eval(self,t,x,u,second=True):
        F=self.parent.eval(t,x,u,True)
        if t:
            C,positive=self.parameters(t)
            B=shear.Shear(F,C,self.z_grid,self.horizontal_grid).Y
            F=speed.PositiveHeight(B['X'][:,2],self.speed_grid).apply(B,positive)
        F['frame']=F['T']
        if not second:F.pop('acc',None)
        return F

    def hard(self,t):
        X,N=self.parent.hard(t)
        _,positive=self.parameters(t)
        X=X.copy()
        X[X[:,2]>self.speed_grid[-1],2]+=self.masses@(positive-1)
        return X,N


def height_curvature_interval(T,N,II,g,B):
    """Admissible d(log f')/dz at a physical point for z_new=f(z), g=f'>0.

    Inputs have one leading sample index. Returned lo,hi may be infinite. A
    reversed interval is empty. Pole/horizontal-plane tangencies are handled
    directly by the original two symmetric matrices.
    """
    T,N,II=np.asarray(T),np.asarray(N),np.asarray(II)
    rate=np.broadcast_to(np.asarray(g),T.shape[:1])
    if B<=0 or np.any(rate<=0):
        raise ValueError('Both the curvature budget and the physical speed must be positive')
    G=T@T.transpose(0,2,1)
    J=np.linalg.inv(np.linalg.cholesky(G))
    b=J@II@J.transpose(0,2,1)
    v=np.einsum('nij,nj->ni',J,T[:,:,2]);r=np.linalg.norm(v,axis=1)
    regular=r>0.
    e=np.zeros_like(v);e[:,0]=1.;e[regular]=v[regular]/r[regular,None]
    h=np.column_stack((-e[:,1],e[:,0]))
    def quad(i,j):
        return np.einsum('ni,nij,nj->n',i,b,j)
    btt,btn,bnn=quad(e,e),quad(h,e),quad(h,h)
    n=np.sqrt(np.sum(N[:,:2]**2,axis=1)+(N[:,2]/rate)**2)
    scalar=B*n
    c=1+(rate**2-1)*r*r
    coefficient=N[:,2]*r*r
    lo=np.full(len(T),-np.inf);hi=np.full(len(T),np.inf)
    ok=np.ones(len(T),dtype=bool)
    for sign in (1,-1):
        # Test B*n*Gnew - sign*(II - Nz*qprime*tz^2) in the (level,uphill) frame.
        pivot=scalar-sign*bnn
        ok&=pivot>=0
        zero=pivot==0
        ok[zero]&=btn[zero]==0
        loss=np.zeros_like(scalar)
        np.divide(btn*btn,pivot,out=loss,where=pivot>0)
        rhs=loss-scalar*c+sign*btt
        a=sign*coefficient
        pos=a>0;neg=a<0
        lo[pos]=np.maximum(lo[pos],rhs[pos]/a[pos])
        hi[neg]=np.minimum(hi[neg],rhs[neg]/a[neg])
        ok[a==0]&=rhs[a==0]<=0
    lo[~ok]=np.inf;hi[~ok]=-np.inf
    return lo,hi
