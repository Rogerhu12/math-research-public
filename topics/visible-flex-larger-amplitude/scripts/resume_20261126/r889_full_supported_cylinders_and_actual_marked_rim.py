#!/usr/bin/env python3
"""R889 capped center-first family, a real physical seed in every run-94 word space.

Matrices act on the same original x,z material disk as the run-94 Disk class.
Both cap moment functions use only the second Fourier frequency and their
independent SE(3) words. Full two-dimensional shoulder coefficients stay free.
"""
from functools import lru_cache
import numpy as np
import r885_consistent_finite_geometry_and_cartesian_jets as ref


NU=np.pi/3.
AMPLITUDE=.24


def amplitude(phase):
    return AMPLITUDE*ref.step(np.asarray(phase)/.9)


def words(space,phase,order):
    if space.k<2:
        raise ValueError("the actual R889 cap word uses the second cosine")
    x=space.seed(phase,order)
    cap,roll=space.parts(x)
    for row,signed in zip(cap,(1,-1)):
        row[space.k+2]=-signed*amplitude(phase)*NU
    return x


@lru_cache(maxsize=256)
def primitive(phase):
    a=amplitude(phase)
    def tangent(x):
        ang=a*np.sin(NU*x)
        return np.stack((np.cos(ang),np.sin(ang)),axis=-1)
    def acceleration(x):
        ang=a*np.sin(NU*x);k=a*NU*np.cos(NU*x)
        return np.stack((-k*np.sin(ang),k*np.cos(ang)),axis=-1)
    return ref.Primitive([0.,3.1],tangent,acceleration)


def cap_jet(x,z,sg,phase):
    """Actual six derivatives of one common finite XY primitive on the whole material disk."""
    x,z=np.broadcast_arrays(np.asarray(x,dtype=float),np.asarray(z,dtype=float))
    old=ref.direct(ref.LONG,0.)
    cur=ref.direct(ref.LONG,phase)
    m=old/2;mt=old-cur/2
    X=x-m[0];Z=z-m[1]
    if np.any(abs(X)>3.1):
        raise ValueError("point outside this reconstruction's longitudinal interval")
    p,v,acc=primitive(float(phase)).jet(abs(X))
    # A is odd and J is even. At zero the analytic limiting derivatives apply.
    sx=np.sign(X)
    A=sx*p[...,0];J=p[...,1]
    A1=v[...,0];J1=sx*v[...,1]
    A2=sx*acc[...,0];J2=acc[...,1]
    ang=np.arctan2(cur[1],cur[0])-np.arctan2(old[1],old[0])
    e=np.array([np.cos(ang),0.,np.sin(ang)])
    b=np.array([-np.sin(ang),0.,np.cos(ang)])
    y=ref.EY;zero=np.zeros(X.shape+(3,))
    H=ref.B+ref.profile(ref.ROLL)[1]
    pos=ref.xyz(mt,0.)+A[...,None]*e+Z[...,None]*b+sg*(H-J)[...,None]*y
    return np.stack((pos,A1[...,None]*e-sg*J1[...,None]*y,zero+b,
                     A2[...,None]*e-sg*J2[...,None]*y,zero,zero),axis=-2)


def marked_rim(s,sg,phase):
    q,qs,qss,j,js,jss,k,kp=ref.section_jet(s,0.)
    d=ref.profile(ref.ROLL)[0]
    P=q+d*j
    cap=cap_jet(P[...,0],P[...,1],sg,phase)
    center=ref.xyz(ref.section_jet(s,phase)[0],sg*ref.B)
    return dict(material_xz=P,cap_six_cartesian=cap,center=center,chord=cap[...,0,:]-center)
