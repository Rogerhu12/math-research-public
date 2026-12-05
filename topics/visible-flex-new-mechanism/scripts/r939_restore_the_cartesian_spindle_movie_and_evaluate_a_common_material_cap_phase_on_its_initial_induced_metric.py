"""Restore the previous physical and registration controls and transport a genuine isometric boundary phase."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import eigh
import r939_control_a_true_three_component_ambient_deformation_on_the_spindle_by_a_compact_height_and_bearing_spline_and_its_global_differential as shape
import r939_restore_the_whole_curvature_redistributed_spindle_bridge_at_arbitrary_material_points_through_the_true_cap_height_change as restored
from r939_close_one_area_equation_while_varying_the_complete_spindle_cap_and_measure_the_actual_capacity_derivative_on_the_same_area_level import Lift

root=restored.root


class World:
    def __init__(self,folder,body,i):
        self.body=body
        with np.load(folder/f'joint-definition-{i}.npz') as saved:
            t=saved['knots'];lo,hi=t[5],t[-6]
            self.space=shape.Ambient(lo,hi,(t[6:-6]-lo)/(hi-lo),int(saved['angular']),saved['radial_cutoff'])
            self.space.knots=t;self.space.rad=BSpline(t,np.eye(len(t)-6),5,extrapolate=False)
            self.c=saved['controls']
            self.layer=root.Layer(np.unique(saved['label_knots']),int(saved['label_angular']),float(saved['label_entry']))
            if not np.array_equal(self.layer.k,saved['label_knots']):raise ArithmeticError('The registered map knots changed')
            self.layer.c[:]=saved['label']
        self.hard=body.hard
        self.cap=body.body.s.w.p.raw.right
        self.pole=self.cap.H+float(body.profile.table(np.array([body.profile.hi]))[0,0]@body.cap['controls'])
        self.yaw=body.phase
        self.tag=i

    def eval(self,x,u,second=True):
        native=self.body.eval(x,u,True)
        Y=self.space.make(native).read(self.c)
        Y['frame']=Y['T']
        if not second:del Y['acc']
        return Y

    def hard_normals(self,replacement,h,l,lift):
        X,N=self.hard
        axis=np.zeros_like(N);small=np.argmin(abs(N),axis=1);axis[np.arange(len(N)),small]=1
        e=np.cross(N,axis);e/=np.linalg.norm(e,axis=1)[:,None]
        T=np.stack((e,np.cross(N,e)),axis=1)
        base=dict(X=X,N=N,T=T,acc=np.zeros((len(N),2,2,3)))
        out=replacement.bind(base).read(h)
        p=lift.table(out['X'][:,2]);Y=out['X'].copy();Y[:,2]+=l*p[0,:,0]
        n=out['N'].copy();n[:,2]/=1+l*p[1,:,0];n/=np.linalg.norm(n,axis=1)[:,None]
        return Y,n


def target_metric(initial,world,x,u,phase,phase_window):
    q,a,J,_=world.layer.jet(x,u)
    if phase:
        W=Lift(*phase_window).table(q)
        # Forward registration on the reference is (q,a)->(q,a+phase*W(q)).
        a=a+phase*W[0,:,0]
        J=J.copy();J[:,:,1]+=phase*W[1,:,0,None]*J[:,:,0]
    F=initial.eval(q,a,True);T=J@F['T']
    return T@T.transpose(0,2,1)


def trace_rotation(P,shift,native=64):
    na=len(P)//2
    if na%native:raise ValueError('Independent hard trace refinement is not a native multiple')
    moved=P.copy()
    moved[na:]=np.roll(P[na:],-(na//native)*shift,axis=0)
    C=np.linalg.lstsq(P,moved,rcond=1e-13)[0]
    error=float(np.max(abs(P@C-moved)))
    if error>5e-12:raise ArithmeticError('Native circular trace shift does not preserve the entire measured subspace')
    return C


def ratios(R,initial,C):
    U=C.T@R['upper']@C;L=C.T@R['lower']@C
    a=eigh(L,initial['upper'],eigvals_only=True)[-1]
    b=eigh(initial['lower'],U,eigvals_only=True)[-1]
    return float(a),float(b)
