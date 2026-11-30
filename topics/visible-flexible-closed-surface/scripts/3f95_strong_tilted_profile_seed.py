"""Cartesian six-jet and STL evaluation for the physical tilt/centerline BVP descendants."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import numpy as np


def load(name):
    p=Path(__file__).with_name(name+'.py')
    s=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    return m


S=load('3f95_strong_tilted_centers_seed')
T=load('3f95_strong_tilted_transverse_centers')
base=S.base
KEYS,L,END,jets=S.KEYS,S.L,S.END,S.jets


class Mark(S.Mark):
    def __init__(self,path):
        super().__init__(path)
        phys=json.loads(Path(path).read_text())['physical']
        self.par=[float(Q(phys.get(k,0))) for k in T.KEYS]

    def physical(self,r):
        x=r*r
        b,bx,bxx,a,ax,_,_,_=T.B.data_at(x,self.par[:8],np.pi,np.cos,np.sin)
        side,sx=T.lateral(x,self.par)
        bp=2*r*bx
        sb,cb=np.sin(b),np.cos(b)
        cy1,cz1=side*cb-a*sb,side*sb+a*cb
        cy2=(2*r*sx-bp*a)*cb-(2*r*ax+bp*side)*sb
        cz2=(2*r*sx-bp*a)*sb+(2*r*ax+bp*side)*cb
        return b,bp,2*bx+4*x*bxx,cy1,cz1,cy2,cz2

    def evaluate(self,s,u,phase=0.,cartesian=False,keys=KEYS):
        s=np.atleast_1d(s)[:,None];u=np.atleast_1d(u)[None,:]
        R,U,mapjets=self.coordinates(s,u,phase);r=np.minimum(R,1.)
        b,bp,bpp,cy1,cz1,cy2,cz2=self.physical(r)
        x=r[...,None]+(1-r[...,None])*(base.ga+1)/2
        _,_,_,yg,zg,_,_=self.physical(x)
        cy=-(1-r)*np.sum(yg*base.gw,axis=-1)/2
        cz=base.HEIGHT-(1-r)*np.sum(zg*base.gw,axis=-1)/2
        v=U-phase;cs,sn=np.cos(v),np.sin(v);zero=np.zeros_like(v)
        e=np.stack([cs,sn,zero],axis=-1);et=np.stack([-sn,cs,zero],axis=-1)
        def vec(a,c,d):return np.stack(np.broadcast_arrays(a,c,d),axis=-1)
        J=vec(zero,zero,sn);Jt=vec(zero,zero,cs);J2=vec(zero,-sn,zero)
        def one(x):return x[...,None]
        raw=[one(r)*e,e+one(r*bp)*J,one(r)*et,one(2*bp+r*bpp)*J+one(r*bp**2)*J2,
             et+one(r*bp)*Jt,-one(r)*e]
        center=[vec(zero,cy,cz),vec(zero,cy1,cz1),zero[...,None],vec(zero,cy2,cz2),zero[...,None],zero[...,None]]
        outer=base.paired(R,U,self.B,False,phase)
        native=[np.where((R<=1.)[...,None],base.rotate(base.rotate(val,b,'x')+add,phase,'z'),rim)
                for val,add,rim in zip(raw,center,outer)]
        P,V,W,A,B,D=native
        i,j,k,l,a,b,c,d,e,f=[val[...,None] for val in mapjets]
        out={(0,0):P,(1,0):i*V+j*W,(0,1):k*V+l*W,
             (2,0):i*i*A+2*i*j*B+j*j*D+a*V+d*W,
             (1,1):i*k*A+(i*l+j*k)*B+j*l*D+b*V+e*W,
             (0,2):k*k*A+2*k*l*B+l*l*D+c*V+f*W}
        return [out[key] if cartesian else base.rotate(out[key],-u,'z') for key in keys]


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('field',type=Path);ap.add_argument('--mesh',type=Path)
    o=ap.parse_args();mark=Mark(o.field)
    def ev(s,u):return mark.evaluate(s,u,phase=.41,cartesian=True)
    u=np.linspace(.07,4.93,21);s=np.array([.015,.375,.835,1.04]);h=1e-5
    P,V,W,A,B,D=ev(s,u)
    dr=[(a-b)/(2*h) for a,b in zip(ev(s+h,u),ev(s-h,u))]
    du=[(a-b)/(2*h) for a,b in zip(ev(s,u+h),ev(s,u-h))]
    err=max(float(np.max(abs(p-q))) for p,q in ((dr[0],V),(dr[1],A),(dr[2],B),(du[0],W),(du[1],B),(du[2],D)))
    assert err<1e-7
    report=dict(field=mark.sha,sixjet_difference=err,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    if o.mesh:
        mesh=S.load('3f95_strong_tilted_circle_meshes')
        mesh.load=lambda name:sys.modules[__name__]
        report['meshes']=mesh.main(o.field,o.mesh)
    print(json.dumps(report,sort_keys=True))
