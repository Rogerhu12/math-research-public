"""Six chart Cartesian jets for a compatible rotational parent and its actual native correction."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

spec=importlib.util.spec_from_file_location('cap_positions',Path(__file__).with_name('3f95_strong_waist_rich_revolution_positions.py'))
P=importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)
F,A=P.F,P.A

class Family:
    """six(j,x,u,h) returns [P,P_x,P_u,P_xx,P_xu,P_uu] on (len(x),len(u),3)."""
    def __init__(self,parent,reference,field):
        with np.load(field,allow_pickle=False) as z:
            identity=json.loads(str(z['identity']))
            self.base=F.Family(parent,reference,float.fromhex(identity['cap_hex']),
                               float.fromhex(identity['outside_hex']),identity['height_signs'])
            self.original=self.base.original
            if (self.base.identity!=identity or self.base.physical!=str(z['physical']) or
                    str(z['remap'])!='(L*q-(cap-1.02))/(L-2*(cap-1.02))'):
                raise ValueError('foreign physical position or wrong meridian coordinates')
            self.s,self.c,co=A.W.tensor(self.base.m,field)
            self.m=self.base.m
            self.identity=dict(base=self.base.physical,metric=self.original.metric_id,correction=co,
                               archive=F.C.sha(field),source=F.C.sha(__file__))
        self.physical=hashlib.sha256(json.dumps(self.identity,sort_keys=True).encode()).hexdigest()

    def six(self,j,x,u,h=0.):
        x=np.atleast_1d(np.asarray(x,float));u=np.atleast_1d(np.asarray(u,float))
        y=self.base.six(j,x,u,h)
        if j not in (1,4,5,0):return y
        s=self.s
        r0=(self.base.cap-1.02)/s.L
        q=(A.qpos(s,j,x)-r0)/(1-2*r0)
        use=(q>0)&(q<1)
        if not np.any(use):return y
        xx=x[use];q=q[use]
        data=self.original._data(j,xx)
        p,z,pp,zz=data[4],data[5],data[8],data[9]
        speed=np.hypot(p,z)
        scale=s.L*(1-2*r0)
        r1=speed/scale
        r2=(p*pp+z*zz)/(speed*scale)
        rb=[s.bs(q),s.bs(q,1)*r1[:,None],
            s.bs(q,2)*r1[:,None]**2+s.bs(q,1)*r2[:,None]]
        az=[A.W.A.J.fs(u-h,s.ks,b) for b in range(3)]
        co,si=np.cos(h),np.sin(h)
        rot=np.array([[co,si,0.],[-si,co,0.],[0.,0.,1.]])
        for k,(a,b) in enumerate(A.W.JET):
            y[k,use]+=np.einsum('rn,nmd,um->rud',rb[a],self.c,az[b],optimize=True)@rot
        return y

    def jets(self,j,x,u,h=0.):
        return np.moveaxis(self.six(j,x,u,h),0,-2)

def main():
    p=argparse.ArgumentParser()
    for k in ('parent','reference','field'):p.add_argument(k,type=Path)
    p.add_argument('--grid',type=int,nargs=3,default=[75,167,5])
    o=p.parse_args();f=Family(o.parent,o.reference,o.field)
    print(json.dumps(dict(stage='physical-rotational-correction',physical=f.physical,**f.identity)),flush=True)
    s=f.s;phys=A.N.Physical(s)
    c=A.unpack(phys,f.c)
    grid=P.Grid(f.base,s,phys,37,59,.33)
    error=np.zeros(6)
    for j,x,rb,base,E,G in grid.records:
        check=f.six(j,x,grid.u,0)
        for k,(a,b) in enumerate(A.W.JET):
            estimate=base[...,k,:]+np.einsum('rk,ukd->rud',rb[a]@c,grid.harm[b],optimize=True)
            error[k]=max(error[k],np.max(np.abs(estimate-check[k])))
    if max(error)>1e-11:raise ArithmeticError(('original production six-jet mismatch',error))
    print(json.dumps(dict(own_grid_agreement=error.tolist(),**F.B.observe(f,*o.grid))),flush=True)

if __name__=='__main__':main()
