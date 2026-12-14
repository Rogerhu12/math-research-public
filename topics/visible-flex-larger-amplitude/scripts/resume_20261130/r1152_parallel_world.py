"""Whole R1152 material mesh and analytic, three-component time-dependent Fourier word."""
from pathlib import Path as _material_path_v2
import importlib.util as _material_loader_v2
_material_spec_v2 = _material_loader_v2.spec_from_file_location("_resume_20261130_material_formulas", _material_path_v2(__file__).with_name("shared_material_formulas.py"))
_material_formulas_v2 = _material_loader_v2.module_from_spec(_material_spec_v2)
_material_spec_v2.loader.exec_module(_material_formulas_v2)
import hashlib
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import r1152_moving_parallel_thick_sphere as shape
from r1148_curvature_reserve_capped_mount import Jet

JET = ('p','a','u','aa','au','uu')
TAU = 2*np.pi
FAMILIES = ('joint-cartesian','signed-sheets','cap-and-rim')


def digest(b):
    return hashlib.sha256(b).hexdigest()


def angles(n):
    return shape.shared_material_angles(TAU, np, n)


def support_lip_mark():
    # Terminal outward normal of this true upper core lip points in world +y.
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
    out=np.empty((len(a),6,3))
    for chart in np.unique(labels):
        ix=np.flatnonzero(labels==chart)
        val=shape.evaluate(str(chart),a[ix],u[ix],float(t))
        out[ix]=np.stack([val[k] for k in JET],axis=1)
    return out


def wave_keys(fam,order):
    return shape.shared_material_wave_keys(fam, order)


def timeword(degree,t):
    return t*t*np.polynomial.chebyshev.chebvander(np.asarray([2*t-1]),degree)[0]


class World:
    def __init__(self,family,order,degree,coefficients=None):
        return shape.shared_material_world_init(np, wave_keys, self, family, order, degree, coefficients)
    def identity(self):
        head=json.dumps([self.family,self.order,self.degree,self.keys],separators=(',',':')).encode()
        return dict(family=self.family,order=self.order,time_degree=self.degree,coefficients=int(self.z.size),
            sha256=digest(head+self.z.astype('<f8').tobytes()),keys_sha256=digest(head))
    def lift(self,old):
        return shape.shared_material_world_lift(self, old)
    def at(self,t):
        return np.einsum('t,tkj->kj',timeword(self.degree,t),self.z)
    def direct(self,chart,a,u,t):
        return _material_formulas_v2.direct(Table, np, self, chart, a, u, t)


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
