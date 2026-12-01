"""Fit the complete exterior walls of the moving positive-curvature R449 collar at fixed b11c."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


P=load('3f95_strong_waist_positive_collar_positions')
O=load('3f95_strong_waist_frenet_native_equator_contact')
O.F=P
C=P.C
rho0=1.02


class PreservedExterior(P.Family):
    def __init__(self,path,width=.065):
        super().__init__(path)
        self.width_return=width
        self.identity.update(exterior_return_width=float(width).hex(),complete_source=C.sha(__file__))
        self.physical=C.H.S.identity(self.identity)

    def six(self,j,x,u,h=0.):
        x=np.asarray(x);u=np.asarray(u);state=self.state(float(h))
        z=state.six(j,x,u,h)
        if j not in (0,1,4,5):
            return z
        old=state.base.six(j,x,u,h)
        r,zz,_,_,dr,dz,_,_,dd,ddz,*_=self.original.old._data(j,x)
        axis=C.H.axis((r,dr,dd),(zz,dz,ddz),u)
        def weight(width):
            q=np.clip((r-self.rb)/width,0.,1.)
            prime=30*q*q*(1-q)**2/width
            second=60*q*(1-q)*(1-2*q)/width**2
            return np.stack((q**3*(10-15*q+6*q*q),prime*dr,second*dr**2+prime*dd))
        return z+C.H.S.multiply(old-axis,weight(self.width_return)-weight(state.outside-self.rb))


def empty(path):
    # Exact shoulder position on this very short strip is the second-order radial
    # polynomial prescribed by the true R449 boundary position and derivatives.
    np.savez_compressed(path,coeff=np.zeros((2,2,3,2,3),dtype=complex),radii=np.array([rho0,rho0+.00025]),duration=1.,
                        source=C.sha(P.__file__),collar=C.sha(C.W.__file__),ode=C.sha(C.C.__file__),
                        raw_nodes=np.array(['explicit-radial-Taylor']*2),metric='original-R395-outside-four-initial-normal-marks')


def load_parent(archive):
    return PreservedExterior(archive)


def load_family(archive,overlay=None):
    if overlay is None:
        return load_parent(archive)
    return O.Family(archive,overlay)


P.load_family=load_parent


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('base',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--empty',action='store_true')
    p.add_argument('--spans',type=int,default=20)
    p.add_argument('--modes',type=int,default=10)
    p.add_argument('--phases',type=int,default=3)
    p.add_argument('--steps',type=int,default=12)
    a=p.parse_args()
    if a.empty:empty(a.base)
    parent=load_parent(a.base)
    C.complete(parent,53,113,9)
    O.fields(a,parent)
    f=load_family(a.base,a.output)
    print(json.dumps(dict(stage='full-R449-fitted-outer-walls',physical=f.physical,identity=f.identity,
                          joins=C.H.H.checks(f),score=C.H.phase_score(f,67,137,13))),flush=True)
