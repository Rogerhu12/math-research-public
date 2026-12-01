"""Exact elliptic arclength labels and spatial Cauchy two-jet of the three-wave geodesic."""
import argparse
import json
from importlib import import_module
from pathlib import Path

import numpy as np
from scipy.special import ellipe,ellipeinc

F=import_module('3f95_strong_waist_nonplanar_equator_front')
P=F.P
M=import_module('3f95_strong_waist_four_frenet_marked_positions')


class Curve:
    def __init__(self,base):
        self.base=base
        self.original,self.m,self.rb=base.original,base.m,base.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        r,_,_,b,*_=self.m.base(5,np.array([1.]))
        self.r,self.b=float(r[0]),float(b[0])*self.m.eps
        self.gamma={}
        for j in (0,5):
            x=np.array([float(j==5)])
            g,k,K=self.original.geometry(j,x,np.array([0.]))
            self.gamma[j]=float(k[0,0,0,0]);self.e=np.sqrt(g[0,0,0,0])
            self.f=np.sqrt(g[0,0,1,1]);self.K=float(K[0,0])
        self.identity=dict(target=self.original.metric_id,source=P.C.D.C.sha(__file__),
                           angle='elliptic integral anchored before full phase rotation',
                           height='(3h/pi)cos(3theta)/50',radius_root=self.m.bs[0].hex())
        self.physical=P.C.D.S.identity(self.identity)

    def data(self,j,u,h):
        r,b=self.r,self.b
        a=.02*(3*h/np.pi)
        d=(64*b*b+9*a*a)/r**2
        fmean=2*r*ellipe(-d)/np.pi
        scale=self.f/fmean
        w=np.asarray(u)-h
        t=w.copy()
        for _ in range(8):
            ss=np.sin(3*t);cc=np.cos(3*t)
            speed=r*np.sqrt(1+d*ss**2)
            err=r*ellipeinc(3*t,-d)/(3*fmean)-w
            if abs(err).max()<3.e-15:break
            t-=err*fmean/speed
        else:raise ArithmeticError('elliptic arclength inverse')
        tu=fmean/speed
        tuu=-3*d*ss*cc*tu**2/(1+d*ss**2)
        def order(k):
            xy=scale*np.exp(1j*h)*((1j)**k*r*np.exp(1j*t)
                    -(4j)**k*b*np.exp(4j*t)-2*(-2j)**k*b*np.exp(-2j*t))
            z=scale*a*((3j)**k*np.exp(3j*t)).real
            return np.stack((xy.real,xy.imag,z),axis=-1)
        m=np.stack([order(k) for k in range(6)])
        U,D,J=m[1:4],m[2:5],m[3:6]
        area=P.cross(U,D)
        B=P.normalized(area)
        N=P.cross(B,P.normalized(U))
        bu=P.C.product(P.dot(N,P.cross(U,J)),P.C.power(P.dot(area,area),-.5))
        ell=self.e**2*P.C.product(self.K*P.dot(U,U)+P.C.product(bu,bu),P.C.power(P.dot(N,D),-1))
        V=self.e*B
        A=self.gamma[j]*V+P.C.product(ell[...,None],N)
        def pull(v):
            return np.stack((v[0],v[1]*tu[:,None],v[2]*tu[:,None]**2+v[1]*tuu[:,None]))
        return pull(m[:3]),pull(V),pull(A)

    def six(self,j,x,u,h=0.):
        if j not in (0,5):raise ValueError('the polynomial continuation covers the two equatorial charts')
        x,u=np.atleast_1d(x),np.atleast_1d(u)
        s=(x-float(j==5))[:,None,None]
        a,b,c=self.data(j,u,h)
        s2=s*s/2
        return np.stack((a[0]+s*b[0]+s2*c[0], b[0]+s*c[0], a[1]+s*b[1]+s2*c[1],
                         np.broadcast_to(c[0],(len(x),*c[0].shape)), b[1]+s*c[1], a[2]+s*b[2]+s2*c[2]))


def produce(o):
    f=Curve(M.Family())
    o.output.mkdir(parents=True,exist_ok=True)
    for degree in o.degrees:
        count=int(np.ceil((degree*3+3)/24))*24
        for i in range(o.phases):
            h=i*np.pi/(3*(o.phases-1))
            for j in (0,5):
                path=o.output/f'position-{degree}-{j}-{i}-{o.phases}.npz'
                if path.exists():
                    with np.load(path,allow_pickle=False) as z:
                        if (str(z['parent'])!=f.physical or int(z['degree'])!=degree or int(z['side'])!=j
                            or float(z['h'])!=h or float(z['v'][0])!=o.end or len(z['v'])!=o.stations
                            or str(z['front_source'])!=P.C.D.C.sha(F.__file__)):
                            raise ValueError('different saved physical field')
                    continue
                try:
                    v,c,row=F.trajectory(f,h,j,count,degree,o.end,o.stations,o.step)
                except ArithmeticError as err:
                    print(json.dumps(dict(stopped=str(err),index=i,degree=degree,side=j)),flush=True)
                    continue
                temp=path.with_suffix('.partial')
                with temp.open('wb') as stream:
                    np.savez_compressed(stream,v=v,c=c,parent=f.physical,g=f.original.metric_id,
                        source=P.C.D.C.sha(__file__),front_source=P.C.D.C.sha(F.__file__),
                        h=h,side=j,degree=degree)
                temp.replace(path)
                row.update(stage='explicit-space-front',index=i,archive=P.C.D.C.sha(path),
                           parent=f.physical,g=f.original.metric_id)
                print(json.dumps(row),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('output',type=Path);p.add_argument('--degrees',type=int,nargs='+',default=[36,64])
    p.add_argument('--end',type=float,default=.85);p.add_argument('--stations',type=int,default=25)
    p.add_argument('--step',type=float,default=.003);p.add_argument('--phases',type=int,default=5)
    produce(p.parse_args())
