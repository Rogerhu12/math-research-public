"""Use one smooth material chart across the outer equator, fixing each equatorial particle."""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    result=importlib.util.module_from_spec(spec);spec.loader.exec_module(result);return result


E=module('3f95_short_waist_rolled_equatorial_chart')
C=module('3f95_short_waist_rolled_chart_contacts')
D=E.D
HEIGHT=1.25
DECAY=.045


def height(j,t):
    v,sgn=(1-t,1) if j==0 else (t,-1)
    return sgn*HEIGHT*(1-v)*(1+v-DECAY), HEIGHT*(2*v-DECAY), -sgn*2*HEIGHT


def target(parent,j,z):
    ay=z if j==0 else -z
    assert ay.min()>-2e-13
    v=(DECAY+np.sqrt((2-DECAY)**2-4*ay/HEIGHT))/2
    t=1-v if j==0 else v
    e,g,et,gt=E.reference(parent,j,t)
    _,a,b=height(j,t)
    return e/a**2,g,et/a**3-2*e*b/a**4,gt/a


class SharedChart(E.Chart):
    def __init__(self,n,m,cut,old_bound,old_c):
        super().__init__(n,m,cut)
        self.limit=HEIGHT*(1-cut)*(1+cut-DECAY)
        low=HEIGHT*(2*cut-DECAY)
        high=HEIGHT*(2-DECAY)
        amp=np.max(np.sum(abs(old_c[...,0]),axis=2))
        self.base_bound=max((2*HEIGHT*amp+high*old_bound)/low+high*old_bound,
                            old_bound/low+old_bound)

    def tables(self,z,u,h):
        q=(z+self.limit)/(2*self.limit)
        assert q.min()>-1e-12 and q.max()<1+1e-12
        g=self.bs(q.clip(0.,1.))[:,3:-3]
        gz=self.bs(q.clip(0.,1.),1)[:,3:-3]/(2*self.limit)
        return [z[:,None]*g,g+z[:,None]*gz],[D.X.A.J.fs(u-h,self.k,d) for d in (0,1)]

    def derivative_bound(self,c):
        assert np.array_equal(c[0],c[1])
        controls=np.pad(c[0],((3,3),(0,0),(0,0)))
        denom=self.knots[6:-1]-self.knots[1:-6]
        zq=5*np.diff(controls,axis=0)/denom[:,None,None]
        ords=np.r_[0,self.k,self.k]
        M=np.max(np.sum(abs(controls),axis=1),axis=0)
        Mq=np.max(np.sum(abs(zq),axis=1),axis=0)
        Mu=np.max(np.sum(abs(controls)*ords[None,:,None],axis=1),axis=0)
        return self.base_bound+float(np.max(M+.5*Mq+self.limit*Mu))


class Block:
    maps=E.Block.maps
    def __init__(self,chart,physical,old,h):
        self.j=physical.j
        self.t,self.u,self.parent=physical.t,physical.u,physical.parent
        z,a,_=height(self.j,self.t)
        self.z=z
        self.e,self.f,self.g=physical.e/a[:,None]**2,physical.f/a[:,None],physical.g
        d,dt,du=physical.maps(old)
        z1,a1,_=height(self.j,self.t[:,None]+d[...,0])
        self.base=[np.stack((z1-z[:,None],d[...,1]),axis=-1),
                   np.stack((a1*(1+dt[...,0])/a[:,None]-1,dt[...,1]/a[:,None]),axis=-1),
                   np.stack((a1*du[...,0],du[...,1]),axis=-1)]
        self.r,self.a=chart.tables(z,self.u,h)

    def state(self,c,derivative=False):
        delta,ds,du=[u+v for u,v in zip(self.base,self.maps(c))]
        a,b=1+ds[...,0],du[...,0];p,d=ds[...,1],1+du[...,1]
        det=a*d-b*p
        if np.any(det<=0):raise ArithmeticError('nonpositive coordinate Jacobian')
        J,K,L,M=d/det,-b/det,-p/det,a/det
        V=self.e*J*J+2*self.f*J*L+self.g*L*L
        W=self.e*J*K+self.f*(J*M+K*L)+self.g*L*M
        U=self.e*K*K+2*self.f*K*M+self.g*M*M
        e,g,ez,gz=target(self.parent,self.j,self.z[:,None]+delta[...,0])
        eg=np.sqrt(2/(e*g));r=np.stack((V/e-1,eg*W,U/g-1),axis=-1)
        if not derivative:return r
        cov=np.zeros((*r.shape,3,2))
        cov[...,0,0]=np.stack((-V*ez/e**2,-.5*r[...,1]*(ez/e+gz/g),-U*gz/g**2),axis=-1)
        for k,(l,m) in enumerate(((V,W),(W,U))):
            for i,(v,w) in enumerate(((J,K),(L,M)),1):
                cov[...,i,k]=np.stack((-2*l*v/e,-eg*(m*v+l*w),-2*m*w/g),axis=-1)
        return r,cov


class JointGreen(C.Green):
    def inverse(self,x):
        z=super().inverse(x)
        q=(z[:,0]+z[:,1])*.5
        return np.stack((q,q),axis=1)


class Mesh:
    error=E.Mesh.error
    def __init__(self,s,coeff,reference,old,chart,n,nu,off,h):
        source=E.Mesh(s,coeff,reference,n,nu,off,h)
        self.fixed=source.fixed
        self.blocks=[Block(chart,b,p,h) for b,p in zip(source.blocks,old)]
        zero=np.zeros(chart.shape)
        assert abs(self.error(zero)-source.error(old))<2e-11
        for b,p,o in zip(self.blocks,zero,source.blocks):
            assert np.max(abs(b.state(p)-o.state(old[0 if b.j==0 else 1])))<2e-11


def main(o):
    parent=D.module('3f95_strong_waist_complete_rolled_shoulder').Outer(o.seed)
    with np.load(o.field,allow_pickle=False) as f:
        coeff=f['c']
        assert D.X.sha(coeff)==o.expected and str(f['target'])==D.TARGET
        space=D.Bands(parent,int(f['spans']),len(f['ks']))
    with np.load(o.chart,allow_pickle=False) as f:
        old=f['map'];cut=float(f['cut'])
        assert D.X.sha(old)==o.parent_chart and str(f['field'])==o.expected and str(f['target'])==D.TARGET
    reference=E.Chart(old.shape[1]+1,(old.shape[2]-1)//2,cut)
    chart=SharedChart(o.spans,o.modes,cut,reference.derivative_bound(old),old)
    assert chart.base_bound<.5
    c=np.zeros(chart.shape)
    grids=[Mesh(space,coeff,reference,old,chart,o.rad+dr,o.angles+da,off,h*np.pi/3)
           for dr,da,off,h in ((0,0,.317,0),(9,17,.627,1),(14,25,.415,.36),(21,31,.733,.83))]
    rng=np.random.default_rng(3110517)
    probe=rng.uniform(-1,1,c.shape[1:])
    for block in grids[0].blocks:
        zero=c[0]
        res,cov=block.state(zero,True)
        vals=np.stack(block.maps(probe),axis=-2)
        guess=np.einsum('trijk,trjk->tri',cov,vals)
        h=1e-8/max(1,np.max(abs(guess)))
        fd=(block.state(h*probe)-block.state(-h*probe))/(2*h)
        e=np.max(abs(fd-guess))/max(1,np.max(abs(guess)))
        assert e<1e-6,e
        print('full nonlinear FD, chart',block.j,e,flush=True)
    green=JointGreen(chart)
    before=[g.error(c) for g in grids];print('parent',o.expected,o.parent_chart,before,flush=True)
    for i in range(o.steps):
        opt=C.propose(chart,green,grids,c)
        if opt is None:break
        _,c,scores,info=opt
        assert np.array_equal(c[0],c[1]) and all(x<y for x,y in zip(scores,before))
        before=scores
        np.savez(o.out,common=c[0],field=o.expected,chart=o.parent_chart,target=D.TARGET,cut=cut,
                 coordinates='signed-R395-reference-height')
        print('accepted',i+1,D.X.sha(c[0]),scores,info,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('seed','field','chart','out'):p.add_argument(name,type=Path)
    p.add_argument('--expected',required=True);p.add_argument('--parent-chart',required=True)
    p.add_argument('--rad',type=int,default=47);p.add_argument('--angles',type=int,default=83)
    p.add_argument('--spans',type=int,default=18);p.add_argument('--modes',type=int,default=11);p.add_argument('--steps',type=int,default=9)
    main(p.parse_args())
