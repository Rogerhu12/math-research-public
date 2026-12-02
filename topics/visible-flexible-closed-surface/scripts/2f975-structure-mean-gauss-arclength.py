"""Compute Gauss curvature of the actual rotational mean using only six physical jets.

Integrating by parts in the material longitude gives G'' without evaluating a
third spatial derivative. Midpoint sector means resolve all Fourier products.
The reported extrema and meridional quadratures are finite diagnostics.
"""
import argparse
import importlib
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid

C=importlib.import_module('2f975-structure-free-angular-curvature')
P=C.P
A=P.A


def angular_mean(x):
    return P.midpoint_mean(x)[:,0]


def inspect_field(g,c):
    panels={j:[] for j in (4,5,0,1)}
    wrong=[None,None]
    maximum=None
    for rec in g.records:
        j,v,*_=rec
        Y=C.jets(g,c,rec)
        _,V,U,VV,VU,UU=np.moveaxis(Y,-2,0)
        E=angular_mean(A.dd(V,V));G=angular_mean(A.dd(U,U))
        Ep=2*angular_mean(A.dd(V,VV));Gp=2*angular_mean(A.dd(U,VU))
        Gpp=2*angular_mean(A.dd(VU,VU)-A.dd(VV,UU))
        kg=-Gpp/(2*E*G)+Gp*Gp/(4*E*G*G)+Gp*Ep/(4*E*E*G)
        cross=np.cross(V,U);sq=A.dd(cross,cross)
        n=-cross/np.sqrt(sq)[...,None]
        ell=A.dd(VV,n);mm=A.dd(VU,n);nn=A.dd(UU,n)
        phys=(ell*nn-mm**2)/sq
        panels[j].append(np.c_[v,np.sqrt(E),np.sqrt(G),np.sqrt(rec[-2][:,0]),np.sqrt(rec[-1][:,0])])
        for side in (0,1):
            measure=np.minimum(kg[:,None],-phys) if side==0 else np.minimum(-kg[:,None],phys)
            ix=np.unravel_index(measure.argmax(),measure.shape)
            val=float(measure[ix])
            if val>0 and (wrong[side] is None or val>wrong[side]['margin']):
                wrong[side]=dict(margin=val,chart=j,v=float(v[ix[0]]),u=float(g.u[ix[1]]),
                                 mean=float(kg[ix[0]]),physical=float(phys[ix]),ell=float(ell[ix]),
                                 cross_II=float(mm[ix]),normal_u=float(nn[ix]))
        ix=np.unravel_index(abs(phys-kg[:,None]).argmax(),phys.shape)
        err=float(abs(phys[ix]-kg[ix[0]]))
        if maximum is None or err>maximum['error']:
            maximum=dict(error=err,chart=j,v=float(v[ix[0]]),u=float(g.u[ix[1]]),
                         mean=float(kg[ix[0]]),physical=float(phys[ix]))
    return align_halves(panels),wrong,maximum


def align_halves(panels):
    result={}
    for half,(j,k) in [('lower',(4,5)),('upper',(0,1))]:
        lengths=[];radii=[]
        for i in (j,k):
            d=np.concatenate(panels[i])
            if np.min(np.diff(d[:,0])) < -1e-12:raise ValueError('meridian order')
            lengths.append(np.column_stack([cumulative_trapezoid(d[:,x],d[:,0],initial=0) for x in (1,3)]))
            radii.append(d[:,(2,4)])
        total=np.concatenate([lengths[0],lengths[1]+lengths[0][-1]])
        radius=np.concatenate(radii)
        normalized=total/total[-1]
        rx=np.interp(normalized[:,0],normalized[:,1],radius[:,1])
        result[half]=dict(active_length=total[-1].tolist(),relative_length=float(total[-1,0]/total[-1,1]-1),
                          radial_gauge_max_relative_radius=float(abs(radius[:,0]/rx-1).max()),
                          native_label_max_relative_radius=float(abs(radius[:,0]/radius[:,1]-1).max()))
    return result


def main():
    a=argparse.ArgumentParser();a.add_argument('parent',type=Path);a.add_argument('reference',type=Path)
    a.add_argument('fields',type=Path,nargs='+');a.add_argument('--grid',type=int,nargs=2,default=[731,123])
    o=a.parse_args();F=A.W.Waist(o.parent,o.reference)
    if F.field_id!=P.EXPECTED:raise ValueError('unexpected 707d')
    s=A.N.Eq.space(A.N.A,F.m,256,np.arange(1,92),3);phy=A.N.Physical(s)
    g=A.Grid(F,s,phy,*o.grid,.5)
    for path in o.fields:
        c=A.unpack(phy,A.N.Eq.load(path,s))
        L,sign,peak=inspect_field(g,c)
        P.emit(field=P.digest(phy.pack(c)),grid=o.grid,lengths=L,sign_witnesses=sign,largest_error=peak)


if __name__=='__main__':main()
