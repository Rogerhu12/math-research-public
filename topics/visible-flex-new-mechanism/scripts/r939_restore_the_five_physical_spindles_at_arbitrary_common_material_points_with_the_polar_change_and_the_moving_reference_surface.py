"""Callable five-surface family in the common material coordinates used by its actual initial induced metric.

restore(cfg,folder,stage) accepts 'cartesian', 'distinct-cap', or 'moving-reference'.
The last two require the archived nonround terminal cap, and 'moving-reference' requires both saved endpoint controls.
eval(x,u,second) returns Cartesian position, tangent frame, normal, principal curvatures, and full material Hessian.
"""
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
import r939_couple_the_true_diameter_bounded_initial_world_to_the_accepted_nonround_terminal_spindle_and_measure_all_five_marked_tensors as coupled

movie=coupled.movie;core=coupled.core


def material_forward(layer,x,u,angle,window):
    q,b,J,H=layer.jet(x,u)
    if not angle:return q,b,J,H
    A=coupled.level.Lift(*window).table(q)[:,:,0]
    value=b+angle*A[0]
    # J columns are output coordinates; H slots 1 and 2 are input tangents.
    H=H.copy()
    H[:,:,:,1]+=angle*(A[1,:,None,None]*H[:,:,:,0]+A[2,:,None,None]*J[:,:,0,None]*J[:,None,:,0])
    J=J.copy();J[:,:,1]+=angle*A[1,:,None]*J[:,:,0]
    return q,value,J,H


def material_inverse(layer,x,u,angle,window):
    x,u=np.broadcast_arrays(np.asarray(x,dtype=float),np.asarray(u,dtype=float))
    if x.ndim!=1 or not len(x):raise ValueError('Supply a nonempty vector of common material coordinates')
    b=u-angle*coupled.level.Lift(*window).table(x)[0,:,0] if angle else u.copy()
    q=x.copy();a=b.copy()
    for _ in range(28):
        y,c,J,_=layer.jet(q,a)
        error=np.stack((y-x,c-b),axis=1)
        if abs(error).max()<8e-14:break
        # Input rows act on the left of J. Newton solves J-transpose times step = residual.
        step=np.linalg.solve(J.transpose(0,2,1),error[:,:,None])[:,:,0]
        q-=step[:,0];a-=step[:,1]
    y,c,J,H=material_forward(layer,q,a,angle,window)
    if max(abs(y-x).max(),abs(c-u).max())>3e-12:raise ArithmeticError('Forward-check failed for common material inversion')
    if min(np.linalg.det(J))<=0:raise ArithmeticError('Registered forward map has nonpositive determinant')
    return q,a,J,H


class Registered:
    def __init__(self,world,cap_change=None,field=None,controls=None):
        self.world,self.cap_change,self.field,self.controls=world,cap_change,field,controls
        self.angle=cap_change.angle if cap_change is not None else 0.
        self.window=cap_change.phase_window if cap_change is not None else (0.,1.)
        self.hard=cap_change.hard if cap_change is not None else world.hard

    def native(self,x,u,second=True):
        W=self.world.eval(x,u,True)
        if self.cap_change is not None:W=self.cap_change.transform(W)
        if self.field is not None:W=self.field.make(W).read(self.controls)
        W['frame']=W['T']
        if not second:W.pop('acc',None)
        return W

    def eval(self,x,u,second=True):
        q,a,J,H=material_inverse(self.world.layer,x,u,self.angle,self.window)
        W=self.native(q,a,second)
        inv=np.linalg.inv(J)
        T=inv@W['T']
        out=dict(X=W['X'],T=T,frame=T,I=T@T.transpose(0,2,1),N=W['N'],K=W['K'],
                 native_x=q,native_u=a,forward_J=J)
        if second:
            rem=W['acc']-np.einsum('nabk,nkd->nabd',H,T)
            out['acc']=np.einsum('nia,njb,nabd->nijd',inv,inv,rem)
        return out


def restore(cfg,folder,stage='moving-reference',emit=lambda *args:None):
    folder=Path(folder)
    if stage not in ('cartesian','distinct-cap','moving-reference'):raise ValueError('Unknown physical stage')
    old=movie.restored.restore(cfg,folder,emit)
    worlds=[movie.World(folder,o,j) for j,o in enumerate(old)]
    end=None
    if stage!='cartesian':
        with np.load(folder/'distinct-physical-terminal-cap-definition.npz') as d:end=coupled.End(worlds[4],d)
    wrapped=[]
    for i,W in enumerate(worlds):
        field=None;c=None
        if stage=='moving-reference' and i in (0,4):
            with np.load(folder/f'bounded-reference-endpoint-{i}.npz') as d:
                t=d['knots'];lo,hi=t[5],t[-6];na=int(d['angular']);rad=d['radial'];c=d['coeff']
                args=(lo,hi,(t[6:-6]-lo)/(hi-lo),na,rad)
                field=core.BallField(*args,float(d['initial_radius']),float(d['initial_cut_width'])) if not i else core.ambient.Ambient(*args)
                field.knots=t;field.rad=BSpline(t,np.eye(len(t)-6),5,extrapolate=False)
                if c.shape!=field.shape:raise ArithmeticError('Stored spatial control dimensions changed')
                if field.bound(c)[0]>=1:raise ArithmeticError('Stored finite ambient displacement left its global derivative budget')
        wrapped.append(Registered(W,end if i==4 else None,field,c))
    return wrapped
