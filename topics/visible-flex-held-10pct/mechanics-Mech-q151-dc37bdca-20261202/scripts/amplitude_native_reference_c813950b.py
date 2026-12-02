"""Natural-A original-span reference metric for a second stationarity test."""
import copy
import hashlib
import io

import numpy as np
import scipy.linalg as la
from scipy.sparse.linalg import splu

from amplitude_native_quadrature import NativeQuadrature
from amplitude_native_tangent import native_hessian_many
from amplitude_stability import _border, _equilibrate, _rows


def state_sha(x):
    data=io.BytesIO()
    np.save(data,x,allow_pickle=False)
    return hashlib.sha256(data.getbuffer()).hexdigest()


def sparse_sha(matrix):
    m=matrix.tocsc(copy=True)
    m.sum_duplicates()
    m.sort_indices()
    h=hashlib.sha256()
    h.update(np.asarray(m.shape,dtype="<i8").tobytes())
    for a,dt in ((m.indptr,"<i8"),(m.indices,"<i8"),(m.data,"<f8")):
        h.update(np.ascontiguousarray(a,dtype=dt).view("u1"))
    return h.hexdigest()


class NativeFixedMetric:
    """H_A(h) is the h- and h³-weighted sum of two streamed native tangents."""
    def __init__(self,base,order,n_angle,quadrature_config):
        if not quadrature_config or quadrature_config.get("angular_rule")!="cell_gauss":
            raise ValueError("a fixed original-span positive quadrature must be specified")
        self.base,self.h0=base,base.h_mm
        self.identity=NativeQuadrature(base.geometry,order,n_angle,quadrature_config).metadata()["integration_sha256"]
        self.B,_=_rows(base.constraints,base.n)
        self.Q=la.orth(self.B.T)
        self.parts=[]
        for membrane in (True,False):
            m=copy.copy(base)
            if membrane:
                m.cb=0.
            else:
                m.cm=0.
            self.parts.append(native_hessian_many(m,[np.zeros(base.n)],order=order,n_angle=n_angle,
                                                   quadrature_config=quadrature_config)[0])
        self.factors={}
        self.receipt=dict(definition="natural-A Hessian in the same constrained space; original-span positive weights",
                          basis_signature=base.basis_signature,control_signature=base.control_signature,
                          native_quadrature_identity=self.identity,h0_mm=self.h0,
                          membrane_matrix_sha256=sparse_sha(self.parts[0]),bending_matrix_sha256=sparse_sha(self.parts[1]))
        self.receipt["id"]=hashlib.sha256(("\n".join(str(self.receipt[k]) for k in sorted(self.receipt))).encode()).hexdigest()

    def factor(self,h):
        key=float(h)
        if not np.isfinite(key) or key<=0:
            raise ValueError("reference thickness must be positive")
        if key not in self.factors:
            ratio=key/self.h0
            mat=ratio*self.parts[0]+ratio**3*self.parts[1]
            k=_border(mat,self.B)
            ke,d=_equilibrate(k)
            if len(self.factors)>=2:
                self.factors.pop(next(iter(self.factors)))
            self.factors[key]=k,d,splu(ke,permc_spec="MMD_AT_PLUS_A")
        return self.factors[key]

    def audit(self,model,x,g,record):
        if (record["native_quadrature_identity"]!=self.identity or model.basis_signature!=self.base.basis_signature
                or model.control_signature!=self.base.control_signature or x.shape!=(self.base.n,)):
            raise ValueError("state, metric or original-span quadrature differs")
        k,d,fac=self.factor(model.h_mm)
        rhs=np.r_[g-self.Q@(self.Q.T@g),np.zeros(len(self.B))]
        z=d*fac.solve(d*rhs)
        relative=float(la.norm(k@z-rhs)/max(1e-30,la.norm(rhs)))
        energy=float(rhs@z)
        if relative>5e-5 or not np.isfinite(energy) or energy<0:
            raise ArithmeticError("original-span reference dual solve is unresolved")
        return dict(dual=float(np.sqrt(energy)),bordered_relative_residual=relative,
                    metric_id=self.receipt["id"],native_quadrature_identity=self.identity,
                    h_mm=float(model.h_mm),state_sha256=state_sha(x))
