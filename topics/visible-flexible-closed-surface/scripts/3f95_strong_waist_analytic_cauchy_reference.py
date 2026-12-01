"""Remove the incoming moving circle's analytic two-jet before angular truncation.

A three-point extrapolation into the actual unmarked annulus gives an analytic
reference in angle at every phase.  Its difference from the corresponding planar
extrapolation is added to the original smooth axisymmetric inner wall.  The
reference meets the exact six-jets on both protected seams and becomes the
original revolution two-jet at the inner equator.
"""
import argparse
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


A=load('3f95_strong_waist_safeguarded_inner_return')
D,R,C,S=A.D,A.R,A.C,A.S



def revolution(u,r,z,rp,zp,rpp,zpp):
    radial=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
    azimuth=np.column_stack((-np.sin(u),np.cos(u),np.zeros_like(u)))
    def point(a,b):
        y=a[:,None,None]*radial[None,:,:]
        y[...,2]+=b[:,None]
        return y
    return np.stack((point(r,z),point(rp,zp),r[:,None,None]*azimuth,
                     point(rpp,zpp),rp[:,None,None]*azimuth,-r[:,None,None]*radial))


class Reference:
    def __init__(self,old):
        self.old=old
        self.e=old.e
        self.original=old.original
    def six(self,j,x,u,h=0.):
        x,u=np.asarray(x),np.asarray(u)
        if j not in (2,3):
            return self.old.six(j,x,u,h)
        v=x if j==2 else 1-x
        r,z,_,_,rp,zp,_,_,rpp,zpp,*_=self.old.original.old._data(2,v)
        baseline=revolution(u,r,z,rp,zp,rpp,zpp)
        k=.0095
        t=np.tanh((1-r)/k)
        a=k*t
        ap=-(1-t*t)*rp
        app=-(1-t*t)*rpp-2*t*(1-t*t)*rp**2/k
        height=self.e.collar.height
        zero=np.zeros_like(v)
        # 3 f(1)-3 f(1+a)+f(1+2a) has first and second radial Taylor
        # coefficients -f' and f'' at a=0, exactly those of f(1-a).
        delta=-revolution(u,1-a,zero+height,-ap,zero,-app,zero)
        rot=R.rotation(h)
        for i,weight in ((0,3.),(1,-3.),(2,1.)):
            if i==0:
                z0=np.stack(R.B.state(h).six(np.array([1.]),u-h,0.,True,False))@rot.T
                z0=np.broadcast_to(z0,(6,len(v),len(u),3))
            else:
                z0=np.stack(R.B.state(h).six(1+i*a,u-h,0.,True,False))@rot.T
            delta+=weight*S.apply_radial(z0,i*ap,i*app)
        m=1-v**3
        weight=np.stack((m**3,-9*v*v*m*m,-18*v*m*m+54*v**4*m))
        result=baseline+S.multiply(delta,weight)
        if j==3:
            result*=A.sg
            result[[1,4]]*=-1
        return result


class Parent:
    def __init__(self,physical):
        self.old=physical
        self.base=Reference(physical.base)
        self.original=physical.original
        self.m=physical.m
        self.rb=physical.rb
        self.localpose=physical.localpose
        self.identity=dict(complete_parent=physical.identity,physical_parent=physical.physical,
                           g=self.original.metric_id,reference_source=C.sha(__file__),
                           extension='3,-3,1; a=.0095*tanh((1-r)/.0095); (1-v^3)^3')
        self.physical=S.identity(self.identity)
    def six(self,j,x,u,h=0.):
        # The parent alone changes only the numerical reference used in both
        # inner charts.  The complete finite family is assembled below.
        return self.old.six(j,x,u,h)


def build(parent,path,end,cells,mode,angles,nt):
    if mode*3>angles or not .045<end<1:
        raise ValueError('Cauchy resolution or radial extent')
    v=np.unique(np.r_[np.linspace(0,end,cells+1),.045])
    h=np.pi/6*(1-np.cos(np.arange(nt)*np.pi/(nt-1)))
    row=[D.codazzi_phase(parent,hh,v,angles,mode) for hh in h]
    np.savez_compressed(path,c=row,v=v,h=h,source=C.sha(__file__),ode=C.sha(D.__file__),
                        parent=parent.physical,g=parent.original.metric_id)


class Family(A.Family):
    def __init__(self,parent,path,cut,flip):
        self.base=parent
        self.original,self.m,self.rb=parent.original,parent.m,parent.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        with np.load(path,allow_pickle=False) as z:
            if (str(z['parent'])!=parent.physical or str(z['g'])!=self.original.metric_id
                  or str(z['source'])!=C.sha(__file__) or str(z['ode'])!=C.sha(D.__file__)):
                raise ValueError('analytic trace expansion has a different source, parent or metric')
            self.c,self.nodes,self.h=z['c'],z['v'],z['h']
        self.cut=float(cut)
        if not .045<self.cut<=self.nodes[-1]:
            raise ValueError('return seam beyond true position')
        self.freq=np.arange(self.c.shape[-2])
        self.flip=bool(flip)
        self.fade_width=.52
        self.H=parent.base.e.collar.height
        self.identity=dict(parent=parent.identity,g=self.original.metric_id,archive=C.sha(path),
                           source=C.sha(__file__),reflection=self.flip,cut=self.cut.hex())
        self.physical=S.identity(self.identity)

    @lru_cache(maxsize=8)
    def spl(self,t):
        j=np.argmin(abs(self.h-t))
        if abs(self.h[j]-t)<1e-14:
            row=self.c[j]
        else:
            w=(-1.)**np.arange(len(self.h));w[[0,-1]]*=.5
            w/=t-self.h
            row=np.tensordot(w/w.sum(),self.c,axes=(0,0))
        return BPoly.from_derivatives(self.nodes,row)


def load_family(exterior,opening,field,cut=.82,flip=True):
    return Family(Parent(R.load_family(exterior,opening)),field,float(cut),flip)


def inspect(fam,grid):
    nr,na,nt=grid
    u=2*np.pi*(np.arange(na)+.371)/na
    v=np.unique(np.r_[0.,.045,.15,fam.cut,fam.cut*(np.arange(nr)+.447)/nr])
    v=v[v<=fam.cut]
    bounds=np.zeros(4)
    where=[None]*4
    for h in np.linspace(0,np.pi/3,nt):
        for j in (2,3):
            x=v if j==2 else 1-v
            _,V,U,A0,B0,D0=fam.six(j,x,u,h)
            g=fam.original.geometry(j,x,u)[0]
            J=np.stack((V,U),axis=-2)
            metric=J@J.swapaxes(-1,-2)
            iv=np.linalg.inv(np.linalg.cholesky(g))
            residual=iv@metric@iv.swapaxes(-1,-2)-np.eye(2)
            n=np.cross(V,U)
            n/=np.linalg.norm(n,axis=-1)[...,None]
            II=np.stack([np.sum(q*n,axis=-1) for q in (A0,B0,B0,D0)],axis=-1).reshape(g.shape)
            iv=np.linalg.inv(np.linalg.cholesky(metric))
            k=np.max(abs(np.linalg.eigvalsh(iv@II@iv.swapaxes(-1,-2))),axis=-1)
            fields=(np.max(abs(np.linalg.eigvalsh(residual)),axis=-1),k,
                    abs(residual[...,0,0]), abs(residual[...,1,1]))
            for i,q in enumerate(fields):
                idx=np.unravel_index(q.argmax(),q.shape)
                if q[idx]>bounds[i]:
                    bounds[i]=q[idx]
                    where[i]=[j,float(v[idx[0]]),float(u[idx[1]]),float(h)]
    return dict(grid=grid,gram_K_E_G=bounds.tolist(),where=where)


def run(opts):
    p=Parent(R.load_family(opts.exterior,opts.opening))
    opts.out.mkdir(parents=True,exist_ok=True)
    for level in opts.levels.split(','):
        cells,m,n,nt=[int(k) for k in level.split('/')]
        path=opts.out/f'analytic-{cells}-{m}-{nt}.npz'
        build(p,path,opts.end,cells,m,n,nt)
        f=Family(p,path,opts.cut,opts.reflect)
        for grid in ((94,281,25),(111,349,29)):
            score=inspect(f,grid)
            print(json.dumps(dict(stage='analytic-reference-Cauchy-wings',physical=f.physical,
                  reference=p.physical,archive=C.sha(path),cut=f.cut,end=opts.end,
                  reflected=f.flip,level=level,**score)),flush=True)
        print(json.dumps(dict(stage='analytic-reference-exact-traces',physical=f.physical,
                              seams=C.H.H.checks(f))),flush=True)
        f.spl.cache_clear()


if __name__=='__main__':
    io=argparse.ArgumentParser()
    for arg in ('exterior','opening','out'):
        io.add_argument(arg,type=Path)
    io.add_argument('--end',type=float,default=.15)
    io.add_argument('--cut',type=float,default=.15)
    io.add_argument('--reflect',action='store_true')
    io.add_argument('--levels',default='36/48/256/5,72/96/384/7,144/192/768/9')
    run(io.parse_args())
