"""Run146: the unchanged R1152 zero metric and Fourier space on the R1155 carrier.

All original material meshes, grip functions, target jets and Fourier features
are unchanged. Only the current Cartesian base is the complete R1155 field.
Its analytic geometry bounds are not inherited by fitted corrections.
"""
import hashlib
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import r1152_moving_parallel_thick_sphere as shape
import r1155_unit_speed_neutral_axis as carrier
from r1148_curvature_reserve_capped_mount import Jet

JET = ('p','a','u','aa','au','uu')
TAU = 2*np.pi
FAMILIES = ('joint-cartesian','signed-sheets','cap-and-rim')
BASELINE = dict(name='R1155 complete unit-speed neutral-axis carrier',
    path='topics/visible-flex-larger-amplitude/scripts/resume_20261130/r1155_unit_speed_neutral_axis.py',
    git_blob_sha='79c3ab8a3652c6fcaccb58833c9d1dbbe1d76194',
    sha256='37c64f9c2e50a41934abee7f2666c2d063c1b46ac01c2aadf18944ae2561fca1')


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
        field_head=json.dumps([BASELINE,self.family,self.order,self.degree,self.keys],separators=(',',':')).encode()
        return dict(family=self.family,order=self.order,time_degree=self.degree,coefficients=int(self.z.size),
            sha256=digest(field_head+self.z.astype('<f8').tobytes()),keys_sha256=digest(head),
            current_carrier=dict(BASELINE))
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
        return shape.shared_material_table_init(Jet, base, np, shape, self, world, labels, a, u)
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
