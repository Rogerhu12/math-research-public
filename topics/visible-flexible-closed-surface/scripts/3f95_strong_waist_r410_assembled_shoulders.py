"""Attach two actual fitted-metric Cauchy shoulders to a literal complete waist."""
import argparse
import functools
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


C=module('3f95_strong_waist_r410_rolled_cauchy')
R=module('3f95_strong_waist_complete_rolled_shoulder')


class Family:
    def __init__(self, native, reference, upper, lower, inside=.48, outside=1.44):
        self.original=C.W.Waist(native,reference)
        self.m=self.original.m
        self.h,self.flat,self.rf,self.width,self.bs=self.m.h,self.m.flat,self.m.rf,self.m.width,self.m.bs
        self.shoulders={1:C.Shoulder(upper,reference,1),4:C.Shoulder(lower,reference,4)}
        self.inside,self.outside=inside,outside
        for s in self.shoulders.values():
            if not inside<1<s.radii[0]<s.radii[-1]<=self.rf<outside:
                raise ValueError('band endpoints')
        self.identity=dict(metric=self.original.metric_id,native_sha=C.sha(native),reference_sha=C.sha(reference),
                           shoulders=[C.sha(upper),C.sha(lower)],windows=[inside.hex(),outside.hex()],
                           source=[C.sha(__file__),C.sha(C.__file__),C.sha(R.__file__)])
        self.physical=hashlib.sha256(json.dumps(self.identity,sort_keys=True).encode()).hexdigest()

    def old_table(self,s,r,u):
        spec=np.asarray(s.metric.spectrum(r,self.original.field),float)
        ks=self.original.field[0].ks
        return np.stack([np.einsum('ikc,uk->iuc',spec,C.W.A.J.fs(u,ks,j)) for j in range(3)],axis=1)

    @functools.lru_cache(maxsize=26)
    def edges(self,j,key):
        s=self.shoulders[j]
        u=np.frombuffer(key,dtype='<f8')
        angles=s.angles(u)
        (g,e,a),b=angles
        sign=1 if j==1 else -1
        tilt=np.array([1.,1.,-sign])
        tables=[]
        for idx in (0,-1):
            r=s.radii[idx]
            d=r-s.radii[0]
            tab=self.old_table(s,r,u)
            for k in range(3):
                raw=[g[k]+d*e[k]+.5*d*d*a[k],e[k]+d*a[k],a[k]]
                for i in range(3):
                    tab[i,k]=tilt*(raw[i]+(b[k]@s.co[idx,i]).real)-tab[i,k]
            tab[0,0,:,2]+=sign*self.h
            tables.append(tab)
        return angles,tables

    def six(self,j,x,u,h=0.):
        x,u=np.atleast_1d(x).astype(float),np.atleast_1d(u).astype(float)
        out=np.moveaxis(self.original.jets(j,x,u,h),-2,0)
        side=1 if j<3 else 4
        s=self.shoulders[side]
        r,_,_,_,v,_,_,_,a,*_=self.original._data(j,x)
        inc=np.zeros_like(out)
        az=u-h
        angles,tables=self.edges(side,np.ascontiguousarray(az,dtype='<f8').tobytes())
        for anchor,dead,tab in zip(s.radii[[0,-1]],[self.inside,self.outside],tables):
            idx=(r>min(dead,anchor))&(r<max(dead,anchor))
            if not np.any(idx):continue
            width=dead-anchor
            xx=(r[idx]-anchor)/width
            ww=[R.hermite(xx,width,i) for i in range(3)]
            for k,(a0,b0) in enumerate(R.ORDERS):
                inc[k,idx]=np.einsum('lt,luc->tuc',ww[a0],tab[:,b0])
        sign=1 if side==1 else -1
        for i in np.flatnonzero((r>=s.radii[0])&(r<=s.radii[-1])):
            target=s.jets(float(r[i]),angles)*[1.,1.,-sign]
            target[0,:,2]+=sign*self.h
            old=self.old_table(s,r[i],az)
            inc[:,i]=target-np.array([old[a0,b0] for a0,b0 in R.ORDERS])
        v=v[:,None,None]
        a=a[:,None,None]
        pp,pr,pu,prr,pru,puu=inc
        co,si=np.cos(h),np.sin(h)
        rotation=np.array([[co,si,0.],[-si,co,0.],[0.,0.,1.]])
        for dest,src in zip(out,[pp,pr*v,pu,prr*v*v+pr*a,pru*v,puu]):
            dest+=src@rotation
        return out


def observe(f,n,m,nt):
    u=(np.arange(m)+.179)*2*np.pi/m
    x=np.unique(np.r_[np.linspace(0.,1.,n),(.241+np.arange(n))/n])
    peak=curv=0.
    p_at=k_at=None
    for j in range(6):
        g=f.original.geometry(j,x,u)[0]
        for t in np.linspace(0.,np.pi/3,nt):
            _,v,w,a,b,d=f.six(j,x,u,t)
            dot=lambda u,v:np.einsum('...c,...c->...',u,v)
            av,bv,dv=dot(v,v),dot(v,w),dot(w,w)
            detg=np.linalg.det(g)
            tr=(av*g[...,1,1]-2*bv*g[...,0,1]+dv*g[...,0,0])/(2*detg)
            h=abs(tr-1)+np.sqrt(np.maximum(0,tr*tr-(av*dv-bv*bv)/detg))
            normal=np.cross(v,w)
            area=np.linalg.norm(normal,axis=-1)
            normal/=area[...,None]
            l,h12,n2=dot(a,normal),dot(b,normal),dot(d,normal)
            mean=(l*dv-2*h12*bv+n2*av)/(2*area**2)
            k=abs(mean)+np.sqrt(np.maximum(0,mean*mean-(l*n2-h12*h12)/area**2))
            if h.max()>peak:
                i,z=np.unravel_index(h.argmax(),h.shape);peak=float(h[i,z]);p_at=[j,float(x[i]),float(u[z]),float(t)]
            if k.max()>curv:
                i,z=np.unravel_index(k.argmax(),k.shape);curv=float(k[i,z]);k_at=[j,float(x[i]),float(u[z]),float(t)]
    return dict(metric_peak=peak,metric_at=p_at,principal_peak=curv,principal_at=k_at,
                radial=len(x),angles=m,phases=nt)


def main():
    p=argparse.ArgumentParser()
    for k in ('native','reference','upper','lower'):p.add_argument(k,type=Path)
    p.add_argument('--inside',type=float,default=.48);p.add_argument('--outside',type=float,default=1.44)
    p.add_argument('--grid',type=int,nargs=3,default=(43,97,7))
    a=p.parse_args()
    f=Family(a.native,a.reference,a.upper,a.lower,a.inside,a.outside)
    print(json.dumps(dict(stage='actual-complete-rich-shoulder-jets',**f.identity,physical=f.physical,fixture=R.checks(f))),flush=True)
    print(json.dumps(dict(stage='complete-fitted-shoulder-observation',physical=f.physical,
                          **observe(f,*a.grid),continuous=False)),flush=True)


if __name__=='__main__':main()
