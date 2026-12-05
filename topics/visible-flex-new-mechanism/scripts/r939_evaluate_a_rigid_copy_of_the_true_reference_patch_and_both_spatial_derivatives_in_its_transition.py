"""Evaluate one actual uniform-metric spindle patch, its finite rigid transport, and the full two-jet of its transition."""
import numpy as np
from scipy.spatial.transform import Rotation

import r939_move_a_true_cartesian_spindle_field_and_two_forward_labels_against_the_frozen_induced_metric_of_the_six_layout_middle_surface as field
import r939_rigidly_transport_both_complete_material_spindle_caps_and_deform_the_adjoining_surface_against_one_frozen_middle_metric as pose
import r939_correct_newly_detected_spindle_focal_peaks_by_compact_normal_quadratic_fields_on_the_actual_source_surface as focal

portable=field.portable
tr=field.tr


def taper(j,lo,hi):
    return pose.cutoff(j,lo,hi)


def vector_product(scalar,vector):
    return np.stack([sum(k*scalar[i,:,None]*vector[j] for i,j,k in row) for row in pose.PRODUCT])


def square(j):
    dot=lambda v,w:np.einsum('ni,ni->n',v,w)
    return np.stack([sum(k*dot(j[i],j[l]) for i,l,k in row) for row in pose.PRODUCT])


def compose(Z,y,a):
    xs,vs=a[1].T;xu,vu=a[2].T
    ds=Z[1]*xs[:,None]+Z[2]*vs[:,None]
    du=Z[1]*xu[:,None]+Z[2]*vu[:,None]
    def h(i,j,k):
        xr,vr=a[i].T;xc,vc=a[j].T
        return (Z[3]*(xr*xc)[:,None]+Z[4]*(xr*vc+vr*xc)[:,None]+Z[5]*(vr*vc)[:,None]
                +Z[1]*a[k,:,0,None]+Z[2]*a[k,:,1,None])
    return np.stack((Z[0],ds,du,h(1,1,3),h(1,2,4),h(2,2,5)))


class Movie:
    def __init__(self,plans,extent=3.75):
        self.model=portable.Spindle('spindle');self.plans=plans;self.extent=extent
        with np.load('old/accepted-field-and-forward-labels.npz') as f:c0=f['controls']
        with np.load('world/accepted-integrable-fields.npz') as f:c1=f['controls']
        self.co=[c0,c1]
        self.focal_rows=np.empty((0,12));self.motion=np.empty((0,*pose.SHAPE))

    def restore_motion(self,directory):
        with np.load(directory+'/accepted-physical-focal-corrections.npz') as f:self.focal_rows=f['rows']
        with np.load(directory+'/accepted-rigid-cap-and-sleeve-steps.npz') as f:self.motion=f['coefficients']

    def chart(self,t,s,u):
        phi=np.zeros((6,len(s),2));phi[0,:,0]=s;phi[0,:,1]=u;phi[1,:,0]=1;phi[2,:,1]=1
        delta=np.zeros((6,len(s),3))
        w,b,c=field.weights(t)
        for plan,control in zip(self.plans,self.co):
            basis=field.engine.five.outer_basis(self.model.base,s,u,plan)
            F=field.field_values(basis,control)
            phi+=b*F[:,:,3:5]+c*F[:,:,5:7];delta+=w*F[:,:,:3]
        return phi,delta

    def read(self,t,s,u,both=True):
        s,u=np.broadcast_arrays(s,u);s=s.ravel();u=u.ravel()
        a,delta=self.chart(t,s,u);Y=self.model.read(t,s,u)+delta
        p,n=self.model.poles(t)
        for row in self.focal_rows:Y+=focal.patch(row,t,s,u)
        for coeff in self.motion:
            frame=pose.Frame.__new__(pose.Frame)
            frame.t=t;frame.j=Y;frame.po=p;frame.no=n
            frame.side,frame.arm,frame.basis=pose.support(s,u,Y,p,self.model.pole,self.model.S,self.extent)
            Y,p,n=frame.evaluate(coeff)
        if not both:return Y,p,n,a
        Z=self.model.read(.5,a[0,:,0],a[0,:,1])
        return Y,compose(Z,a[0].T,a),p,n,a


def orthonormal_frame(j):
    p=j[1,0];v=j[2,0]
    e=p/np.linalg.norm(p);n=np.cross(p,v);n/=np.linalg.norm(n)
    return np.column_stack((e,np.cross(n,e),n))


def material_window(s,u,c):
    s0,u0,ws,wu=c
    x=(s-s0)/ws;v=u-u0
    h=np.zeros((6,len(s)));h[0]=x*x+4*np.sin(v/2)**2/wu**2
    h[1]=2*x/ws;h[2]=2*np.sin(v)/wu**2;h[3]=2/ws**2;h[5]=2*np.cos(v)/wu**2
    return taper(h,.11,1.)


def smooth(t):return t**3*(10+t*(-15+6*t))


class Patch:
    def __init__(self,movie,c,rotations=None):
        self.movie=movie;self.c=np.array(c,dtype=float);self.cache={}
        self.times=np.arange(9)/8
        r=[]
        if rotations is None:
            for t in self.times:
                y,z,_,_,_=movie.read(float(t),[c[0]],[c[1]])
                r.append(np.eye(3) if t==.5 else orthonormal_frame(y)@orthonormal_frame(z).T)
        else:r=rotations
        self.rotation=np.asarray(r)
        if np.max(abs(self.rotation@tr(self.rotation)-np.eye(3)))>2e-10 or np.linalg.det(self.rotation).min()<.9999999:
            raise ValueError('invalid nodal rigid fit')

    def center(self,t):
        key=float(t)
        if key in self.cache:return self.cache[key]
        i=min(int(8*t),7);x=8*t-i;R=self.rotation[i]
        if x>0:
            v=Rotation.from_matrix(R.T@self.rotation[i+1]).as_rotvec();R=R@Rotation.from_rotvec(smooth(x)*v).as_matrix()
        y,z,_,_,_=self.movie.read(key,[self.c[0]],[self.c[1]])
        self.cache[key]=(R,y[0,0]-R@z[0,0]);return self.cache[key]

    def delta(self,t,s,u,Y,Z,loc,scale):
        R,b=self.center(t);D=Z@R.T-Y;D[0]+=b
        d2=.0025+(.05-.0025)*smooth(float(t))
        eta=taper(square(D),(.42*d2)**2,d2*d2)
        a=pose.product(loc,eta)*scale
        return vector_product(a,D),a,D
