"""Carry the outer shoulder's reflected displacement along a measured meridian normal direction."""
import argparse
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly,CubicSpline


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m


M=load('3f95_strong_waist_continuous_phase_mean_velocity')
T,A,R,C,S,Q,W=M.T,M.A,M.R,M.C,M.S,M.Q,M.W


class Family(M.Exterior):
    def __init__(self,rings,profile,turn):
        super().__init__(rings,profile)
        self.turn=float(turn)
        v=np.unique(np.r_[np.linspace(0,1,49),.045])
        r,z,_,_,rx,zx,_,_,rxx,zxx,*_=self.original.old._data(0,1-v)
        rp,zp=-rx,-zx
        beta=np.unwrap(np.arctan2(-zp,rp))
        prime=(-rp*zxx+zp*rxx)/(rp**2+zp**2)
        second=CubicSpline(v,prime)(v,1)
        beta[0]=prime[0]=second[0]=0.
        self.meridian=BPoly.from_derivatives(v,np.column_stack((beta,prime,second)))
        self.identity.update(normal_turn=self.turn.hex(),normal_source=C.sha(__file__),
                             meridian_knots=[float(a).hex() for a in v])
        self.physical=S.identity(self.identity)

    def six(self,j,x,u,h=0.):
        x,u,h=np.asarray(x),np.asarray(u),float(h)
        z=super().six(j,x,u,h)
        if self.turn==0. or j not in (0,5):return z
        r,_,_,_,rx,_,_,_,rxx,*_=self.original.old._data(j,x)
        v=1-x if j==0 else x
        active=(r>self.rb)&(r<self.rb+sum(self.profile[-2:]))&(v<.92)
        if not np.any(active):return z
        vv=v[active]
        sign=-1 if j==0 else 1
        side=1 if j==0 else -1
        corr=self.reflected_trace(r[active],u,h,j==0)
        corr=S.apply_radial(corr,rx[active],rxx[active])
        gate=A.smoothstep(vv-.58,.34)
        gate[1]*=sign
        scalar=S.multiply(corr,gate)[...,2]
        beta,db,ddb=[self.turn*self.meridian(vv,d) for d in range(3)]
        db*=sign
        er=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
        et=np.column_stack((-np.sin(u),np.cos(u),np.zeros_like(u)))
        def frame(horizontal,vertical,basis):
            result=horizontal[:,None,None]*basis[None,:,:]
            result[...,2]+=vertical[:,None]
            return result
        si,co=np.sin(beta),np.cos(beta)
        n=frame(side*si,co,er)
        tang=frame(side*co,-si,er)
        extra=n.copy()
        extra[...,2]-=1
        zero=np.zeros_like(vv)
        du=frame(side*si,zero,et)
        d2=frame(-side*si,zero,er)
        jets=np.stack((extra,db[:,None,None]*tang,du,
                      ddb[:,None,None]*tang-db[:,None,None]**2*n,
                      frame(side*co*db,zero,et),d2))
        z[:,active]+=R.E.scalar_times(jets,scalar)
        return z


def load_family(exterior,opening,donor,profile=1,turn=1.,horizontal=0.,analytic=False,outer=None):
    raw=M.load_family(exterior,opening,donor,int(profile),None,analytic,float(horizontal))
    f=Family(raw.rings,T.PROFILES[int(profile)],float(turn))
    return f if outer is None else Q.Band(f,outer,'outer')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('exterior','opening','donor','out'):p.add_argument(k,type=Path)
    p.add_argument('--analytic',action='store_true')
    p.add_argument('--horizontal',type=float,default=0.)
    p.add_argument('--steps',type=int,default=8)
    o=p.parse_args()
    fields=[]
    raw=M.load_family(o.exterior,o.opening,o.donor,1,None,o.analytic,o.horizontal)
    for profile,turn in ((1,0.),(1,.65),(1,1.),(4,.8),(5,.8)):
        f=Family(raw.rings,T.PROFILES[profile],turn)
        g,k=T.observe(f,(57,113),9,[0,1,4,5])[2]
        seams=C.H.H.checks(f)
        print(json.dumps(dict(stage='physical-normal-directed-outer-return',profile=profile,
                             turn=turn,physical=f.physical,gram=g,K=k,seams=seams)),flush=True)
        if seams['arclength_first_and_all_seconds']<5.e-8 and seams['adjacent_position']<2.e-9:
            fields.append((g+max(0.,k-2.71),profile,turn,f))
    _,profile,turn,f=min(fields,key=lambda a:a[0])
    C.complete(f,73,151,17)
    Q.solve(f,o.out,40,16,9,o.steps,'outer')
    child=Q.Band(f,o.out,'outer')
    C.complete(child,89,181,23)
    print(json.dumps(dict(stage='physical-normal-continued-terminal',profile=profile,
                         turn=turn,physical=child.physical,archive=C.sha(o.out),identity=child.identity,
                         material=W.material(*W.witnesses(child)))),flush=True)
