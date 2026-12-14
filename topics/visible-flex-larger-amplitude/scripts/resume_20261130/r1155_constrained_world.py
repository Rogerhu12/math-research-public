"""Run147: broad smooth grip extension on the same original R1152 fixed metric.

The current carrier, material nodes, all Fourier frequencies and all temporal
words remain those of Run146. The hard zero grip set is unchanged; its exterior
transition is wider. Every Cartesian derivative below differentiates that
actual mask, including its first and second derivatives.
"""
import hashlib
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import r1152_moving_parallel_thick_sphere as shape
import r1155_unit_speed_neutral_axis as carrier
from r1148_curvature_reserve_capped_mount import Jet
import r1148_curvature_reserve_capped_mount as elementary

JET = ('p','a','u','aa','au','uu')
TAU = 2*np.pi
FAMILIES = ('joint-cartesian','signed-sheets','cap-and-rim')
BASELINE = dict(name='R1155 complete unit-speed neutral-axis carrier',
    path='topics/visible-flex-larger-amplitude/scripts/resume_20261130/r1155_unit_speed_neutral_axis.py',
    git_blob_sha='79c3ab8a3652c6fcaccb58833c9d1dbbe1d76194',
    sha256='37c64f9c2e50a41934abee7f2666c2d063c1b46ac01c2aadf18944ae2561fca1')

GRIP_TRANSITION = dict(
    original_zero_plateau_x=[-1.,1.], original_zero_plateau_y=[-.03,.03],
    original_zero_plateau_z_half=.003,
    exterior_widths_xyz=[.50,.50,.75],
    original_zero_face_height=-(shape.SIDE+shape.LIP/2.+shape.OFFSET),
    definition='one minus the product of the three original C2 band functions; same zero plateau, broader exterior transitions')


def grip_mask(original):
    x,y,z=original;g=elementary;c=GRIP_TRANSITION
    h=c['original_zero_face_height'];wx,wy,wz=c['exterior_widths_xyz']
    return 1.-g.band(x,-1.,1.,wx)*g.band(y,-.03,.03,wy)*g.band(z,h-.003,h+.003,wz)


def digest(b):
    return hashlib.sha256(b).hexdigest()


def angles(n):
    return shape.shared_material_angles(TAU, np, n)


def support_lip_mark():
    # Preserve the original R1152 marked lip address and every original mesh node.
    # It is a valid material witness, not an asserted support maximizer of the
    # new carrier or of any fitted corrected surface.
    right = 1.
    left = 0.
    s = shape.MAX_SINE
    wanted = s / (np.sqrt(1. - s*s) + s)
    for _ in range(53):
        mid = (left+right)/2.
        if mid**3*(10.+mid*(-15.+6.*mid)) < wanted:
            left = mid
        else:
            right = mid
    return shape.LIP*(left+right)/2.


class Mesh:
    def __init__(self,nr,nq):
        return shape.shared_material_mesh_init(angles, connected_components, coo_matrix, digest, np, shape, support_lip_mark, self, nr, nq)
    def address(self,i):
        i=int(i)
        return dict(vertex=i,chart=str(self.labels[i]),a=float(self.a[i]),u=float(self.u[i]))


def base(labels,a,u,t):
    return shape.shared_material_base(JET, carrier, np, labels, a, u, t)


def wave_keys(fam,order):
    return shape.shared_material_wave_keys(fam, order)


def timeword(degree,t):
    return t*t*np.polynomial.chebyshev.chebvander(np.asarray([2*t-1]),degree)[0]


class World:
    def __init__(self,family,order,degree,coefficients=None):
        return shape.shared_material_world_init(np, wave_keys, self, family, order, degree, coefficients)
    def identity(self):
        head=json.dumps([self.family,self.order,self.degree,self.keys],separators=(',',':')).encode()
        field_head=json.dumps([BASELINE,GRIP_TRANSITION,self.family,self.order,self.degree,self.keys],separators=(',',':')).encode()
        return dict(family=self.family,order=self.order,time_degree=self.degree,coefficients=int(self.z.size),
            sha256=digest(field_head+self.z.astype('<f8').tobytes()),keys_sha256=digest(head),
            current_carrier=dict(BASELINE),grip_transition=dict(GRIP_TRANSITION),
            feature_definition_sha256=digest(json.dumps(GRIP_TRANSITION,sort_keys=True,separators=(',',':')).encode()))
    def lift(self,old):
        return shape.shared_material_world_lift(self, old)
    def at(self,t):
        return np.einsum('t,tkj->kj',timeword(self.degree,t),self.z)
    def direct(self,chart,a,u,t):
        av,uv=np.broadcast_arrays(np.asarray(a,float),np.asarray(u,float));sh=av.shape
        tab=Table(self,np.full(av.size,chart,dtype=object),av.ravel(),uv.ravel())
        return tab.field(t,self.at(t)).reshape(sh+(6,3))


class Table:
    def __init__(self,world,labels,a,u):
        self.labels,self.a,self.u=np.asarray(labels),np.asarray(a),np.asarray(u)
        self.ref=base(self.labels,self.a,self.u,0.)
        key=np.asarray(world.keys);wave=np.pi*key[:,:3]*np.array([.5,1.,.25])
        x=self.ref@wave.T
        phase=x[:,0];co=np.cos(phase);si=np.sin(phase)
        val=np.where(key[:,3]==0,co,si);prime=np.where(key[:,3]==0,-si,co)
        rays=[Jet(*self.ref[:,:,i].T) for i in range(3)]
        mask=grip_mask(rays)
        mv,ma,mu,maa,mau,muu=[np.broadcast_to(q,(len(self.a),))[:,None] for q in mask.parts()]
        fx=prime*x[:,1];fy=prime*x[:,2]
        feature=np.stack((mv*val,ma*val+mv*fx,mu*val+mv*fy,
            maa*val+2*ma*fx+mv*(prime*x[:,3]-val*x[:,1]**2),
            mau*val+ma*fy+mu*fx+mv*(prime*x[:,4]-val*x[:,1]*x[:,2]),
            muu*val+2*mu*fy+mv*(prime*x[:,5]-val*x[:,2]**2)),axis=1)
        self.b=feature.reshape(-1,len(key))
    def field(self,t,coeff):
        old=self.ref if t==0 else base(self.labels,self.a,self.u,t)
        return old+(self.b@coeff).reshape(-1,6,3)
    def adj(self,values):
        return self.b.T@values.reshape(-1,3)


class Tiled:
    def __init__(self,w,mesh):
        return shape.shared_material_tiled_init(Table, base, np, self, w, mesh)
    def field(self,t):
        if t==0.:return self.ref
        m=self.mesh
        return base(m.labels,m.a,m.u,t)+np.einsum('d,njdc->njc',timeword(self.w.degree,t),self.arr)


def joins(world,q,t):
    """At four true complete rims compare all jets in the same local coordinates."""
    return shape.shared_material_joins(JET, np, shape, world, q, t)
