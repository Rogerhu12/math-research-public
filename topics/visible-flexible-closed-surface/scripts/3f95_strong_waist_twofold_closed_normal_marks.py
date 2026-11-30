"""Normal graphs of the four fixed R395 material germs on the D2 developed collar."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq


spec=importlib.util.spec_from_file_location('twofold_boundary',Path(__file__).with_name('3f95_strong_waist_twofold_closed_boundary.py'))
B=importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)
M=B.M
D=M.D


def normal_jets(roll,r,u):
    """Return n,n_r,n_u,n_rr,n_ru,n_uu in the unreflected developed collar."""
    R=D.R
    def ruling(a):
        beta=roll.frame(a)[4]
        v=(r-R)*(r+R)/(R+np.sqrt(R*R+(1+beta*beta)*(r*r-R*R)))
        return v,np.arctan2(-v*beta,R+v)
    a=brentq(lambda a:a+ruling(a)[1]-u,u-.3,u+.3,xtol=1e-14)
    v=ruling(a)[0]
    Jet=D.base.field.Jet
    x=Jet(np.asarray(roll.xi(a)),1.,0.)
    ell,d,dd,_=D.angle(x,Jet.sin,Jet.cos)
    c,s=ell.cos(),ell.sin()
    w=(c*c+d*d).sqrt()
    cx,sx=x.cos(),x.sin()
    T=[-c*sx,c*cx,s]
    V=[(-c*cx+d*s*sx)/w,(-c*sx-d*s*cx)/w,d*c/w]
    e=[(-p+roll.lam*q)/roll.k for p,q in zip(V,D.base.field.cross(T,V))]
    normal=D.base.field.cross(e,T)
    beta=(-roll.k/roll.lam)*((c*c+2*d*d)*s+c*dd)/(w*w*w)
    rate=roll.k/w.x
    def arc(f):
        return np.array([f.x,rate*f.d,rate**2*(f.dd-w.d/w.x*f.d)])
    b,ba,baa=arc(beta)
    n,na,naa=np.stack([arc(f) for f in normal],axis=1)
    cd,sd=np.cos(u-a),np.sin(u-a)
    er=np.array([cd,sd]);et=np.array([-sd,cd])
    y=(er,r*et)
    qv=np.array([1.,-b]);qa=np.array([v*b,R+v*(1-ba)])
    qav=np.array([b,1-ba])
    qaa=np.array([-R+v*(2*ba-1),v*(b-baa)])
    def det(p,q):return p[0]*q[1]-p[1]*q[0]
    J=det(qv,qa)
    if J<=0:raise ValueError('ruling orientation')
    da=[det(qv,z)/J for z in y]
    dv=[det(z,qa)/J for z in y]
    result=[n,na*da[0],na*da[1]]
    for i,j,der in ((0,0,np.zeros(2)),(0,1,et),(1,1,-r*er)):
        second=det(qv,der-qaa*da[i]*da[j]-qav*(da[i]*dv[j]+da[j]*dv[i]))/J
        result.append(naa*da[i]*da[j]+na*second)
    return np.stack(result)


class Field(B.Field):
    """Complete closed D2 family with normal material marks and optional wall solutions."""
    def __init__(self,shoulder,outer_field=None,inner_field=None,**kwargs):
        super().__init__(shoulder,outer_field,inner_field,**kwargs)
        self.descriptor=dict(underlying=self.descriptor,underlying_id=self.physical_id,
            attachment='four-original-R395-germs-along-upward-unit-normal',
            source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
        self.physical_id=hashlib.sha256(json.dumps(self.descriptor,sort_keys=True,separators=(',',':')).encode()).hexdigest()

    def six(self,j,t,u,h=0.,mark=True):
        out=super().six(j,t,u,h,mark=False)
        if j not in (1,4) or not mark:return out
        t=np.atleast_1d(np.asarray(t,float));u=np.atleast_1d(np.asarray(u,float))
        rv=-self.flat if j==1 else self.flat
        r=self.rf+rv*t if j==1 else 1+rv*t
        raw=M.scale(M.plane(r,u),rv,0.)
        jet=M.S.mark_jets(j,u,raw)[...,2]
        rot=np.array([[np.cos(h),np.sin(h),0.],[-np.sin(h),np.cos(h),0.],[0.,0.,1.]])
        for i,k in zip(*np.nonzero(np.any(jet!=0,axis=0))):
            N=normal_jets(self.phys.roll,float(r[i]),float(u[k]-h))
            N[:,:2]*=self.flip*(1 if j==1 else -1)
            N=N@rot
            N[[1,4]]*=rv
            N[3]*=rv*rv
            n,nt,nu,ntt,ntu,nuu=N
            b,bt,bu,btt,btu,buu=jet[:,i,k]
            out[:,i,k]+=np.stack([b*n,bt*n+b*nt,bu*n+b*nu,
                btt*n+2*bt*nt+b*ntt,btu*n+bt*nu+bu*nt+b*ntu,buu*n+2*bu*nu+b*nuu])
        return out


def test(model):
    worst=0.;graph=0.;metric=0.;largest=0.
    for u in [-.79,.04,1.57,2.39,-.12]:
        r=1.0108;h=2e-6
        N=normal_jets(model.phys.roll,r,u)
        a=(normal_jets(model.phys.roll,r+h,u)-normal_jets(model.phys.roll,r-h,u))/(2*h)
        b=(normal_jets(model.phys.roll,r,u+h)-normal_jets(model.phys.roll,r,u-h))/(2*h)
        worst=max(worst,np.max(abs(a[:3]-N[[1,3,4]])),np.max(abs(b[:3]-N[[2,4,5]])))
        ref=model.phys.roll.jets(r,u)
        exact=np.cross(ref[1],ref[2])/r
        if np.max(abs(exact-N[0]))>1e-12:raise ArithmeticError('wrong normal orientation')
    for j,angle in ((1,0.),(1,2*np.pi/3),(1,4*np.pi/3),(4,0.)):
        for h in [0.,.493,np.pi/3]:
            r=np.array([1.0092,1.0105,1.011])
            t=(model.rf-r)/model.flat if j==1 else (r-1)/model.flat
            u=angle+np.array([-.0011,.0004,.0015])
            X=model.six(j,t,u,h);Y=model.six(j,t,u,h,mark=False)
            delta=X[0]-Y[0]
            for v in (Y[1],Y[2]):graph=max(graph,np.max(abs(np.sum(delta*v,axis=-1))))
            largest=max(largest,np.max(np.linalg.norm(delta,axis=-1)))
            ep,*_=M.grid(model,j,t,u,h);metric=max(metric,float(np.max(ep)))
    if worst>2e-6 or graph>3e-15 or not 1e-10<largest<5.67e-9 or metric>=2.7e-8:
        raise ArithmeticError((worst,graph,largest,metric))
    def point(j,u,h):
        t=(model.rf-1.01)/model.flat if j==1 else .01/model.flat
        return model.six(j,[t],[u],h)[0,0,0]
    chords=[np.linalg.norm(point(1,0.,h)-point(4,0.,h)) for h in (0.,np.pi/3)]
    print(json.dumps(dict(stage='actual-D2-normal-germ-check',physical=model.physical_id,
        normal_first_second_difference=worst,graph_tangent_dot=graph,sampled_mark_displacement=largest,
        sampled_gram=metric,vertical_pair=chords,chord_change=abs(chords[1]-chords[0]))),flush=True)
    if abs(chords[1]-chords[0])<.1684:raise ArithmeticError('distinct marked chord')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('shoulder',type=Path)
    p.add_argument('--outer-field',type=Path);p.add_argument('--inner-field',type=Path)
    o=p.parse_args()
    test(Field(o.shoulder,o.outer_field,o.inner_field))
