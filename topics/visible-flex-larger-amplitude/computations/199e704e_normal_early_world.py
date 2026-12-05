"""Evaluate the complete R1328 early-developed native six-jet and its fixed 8bb whitening."""
import argparse
import importlib
from pathlib import Path

import numpy as np

flat = importlib.import_module('199e704e_normal_flat_target')
v = flat.v
ext = flat.extended
START, END = 199/200, 9971/10000
FIRST_DUAL = 'da28d692e102e939ff0e6f91b24a28fd03e4912e4b338ebd67e063b7ecb189ab'


def physical_gate(lat):
    x = np.clip((lat-START)/(END-START),0.,1.)
    y = np.minimum(x,1.-x)
    value = y**5*(126+y*(-420+y*(540+y*(-315+70*y))))
    return np.where(x>.5,1.-value,value), 630*(x*(1.-x))**4/(END-START), 2520*(x*(1.-x))**3*(1.-2*x)/(END-START)**2


class EarlyWorld:
    def __init__(self,inputs,seed,state,opposite=False):
        if v.digest(seed)!=flat.FIRST or v.digest(state)!=FIRST_DUAL:
            raise ValueError('wrong R1328 physical state')
        constructor=importlib.import_module('199e704e_construction_counterroll').CounterRoll if opposite else ext.Collar
        self.model = constructor(inputs)
        _,_,quarter = v.restored_quarter(inputs)
        self.core = flat.rim.append_state(quarter,seed)
        with np.load(state,allow_pickle=False) as z:
            if tuple(str(z[k]) for k in ('metric','transfer','transfer_recipe','normal','material')) != (
                    flat.TARGET,flat.FIRST,'blend_complete_5a0b',v.NORMAL,v.AXIAL):
                raise ValueError('wrong R1328 target or physical parent')
            self.basis = flat.ShoulderBasis(z['harmonics'])
            self.coords = z['coordinates'].copy()
            if not np.array_equal(z['knots'],self.basis.spline.t):
                raise ValueError('unknown R1328 coordinate basis')

    def physical(self,t,u):
        t=np.atleast_1d(t);u=np.atleast_1d(u)
        X,W=self.core(t,u)
        X+=self.basis.jets(t,u,self.coords)
        selected=t>=.992
        if not np.any(selected):
            return X,W
        lat,phase=self.model.endpoint_chart(t[selected],u)
        A,r,Av,_=self.model.newprofiles(lat[0])
        M=np.stack((A*lat[1],A*lat[2],r*phase[1],r*phase[2]),axis=-1)
        W[selected]=np.linalg.inv(M.reshape(*A.shape,2,2))
        Y=self.model.developed(ext.compose(lat,self.model.radius(lat[0]),-A,-Av),phase)
        weight=ext.compose(lat,*physical_gate(lat[0]))
        original=X[:,selected]
        blend=original+ext.multiply(weight[...,None],Y-original)
        blend=np.where((lat[0]>=END)[None,...,None],Y,blend)
        X[:,selected]=np.where((lat[0]<=START)[None,...,None],original,blend)
        return X,W


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('inputs','seed','state'):p.add_argument(name,type=Path)
    a=p.parse_args();world=EarlyWorld(a.inputs,a.seed,a.state)
    for shift in (0.,.371):
        t=.99+.01*(np.arange(166)+shift)/(165+shift)
        u=(np.arange(227)+shift)*np.pi/2/(226+shift)
        rows=[0.,0.,0.]
        for j in range(0,len(t),5):
            X,W=world.physical(t[j:j+5],u)
            ev,cur,r=v.Frame.values(X,W)
            rows=np.maximum(rows,[np.max(abs(ev)),cur.max(),r.max()]).tolist()
        v.report('early_world_local_audit',grid=[len(t),len(u)],shift=shift,peak=rows[0],curvature=rows[1],radius=rows[2])


if __name__=='__main__':
    main()
