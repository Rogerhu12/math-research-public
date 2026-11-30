"""Solve the two physical annuli adjacent to both retained rolled shoulders, on the fixed R395 metric."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator,lsmr


def module(name,path=None):
    spec=importlib.util.spec_from_file_location(name,path or Path(__file__).with_name(name+'.py'))
    val=importlib.util.module_from_spec(spec);spec.loader.exec_module(val);return val


R=module('3f95_short_waist_cooriented_priced');X=R.X;P=R.P
TARGET='R395-original-angular-mean-and-original-inner-marks'
dot=lambda a,b:np.einsum('ij,ij->i',a,b)


class Bands:
    def __init__(self,m,n,k):
        self.m=m;self.n=n;self.ks=np.arange(1,k+1);self.one=X.J.Eq.space(X.A,m,n,self.ks,3)
        self.arc=self.one.arc;self.ref=X.J.Waist();self.modes=self.one.nu
        self.nr=2*self.one.nr;self.nu=self.one.nu;self.spans=n
        a=self.arc
        s=lambda j,r:a.length(j,np.array([(m.rf-r)/m.flat if j==1 else (r-1)/m.flat]))[0]
        self.u0=s(1,m.rb);self.u1=s(1,m.ra);self.l0=s(4,m.ra);self.l1=s(4,m.rb)
        self.total=a.edges[-1];self.outer=self.total-self.l1+self.u0;self.inner=self.l0-self.u1
        assert abs(self.u0-self.outer/2)<1e-10
    def factors(self,j,t):
        x=self.arc.length(j,np.asarray(t))
        _,_,_,_,rt,zt,_,_,rtt,ztt,_,_=self.ref._data(j,np.asarray(t))
        speed=np.hypot(rt,zt);der=(rt*rtt+zt*ztt)/speed
        po=x-self.l1+(x<=self.u0)*self.total
        pi=x-self.u1;out=[[],[],[]]
        for length,xx in ((self.outer,po),(self.inner,pi)):
            inside=(xx>=0)&(xx<=length);q=np.clip(xx/length,0,1)
            b0,b1,b2=[self.one.bs(q,k) for k in range(3)]
            rows=(b0,b1*(speed/length)[:,None],b2*(speed/length)[:,None]**2+b1*(der/length)[:,None])
            for target,z in zip(out,rows):target.append(inside[:,None]*z)
        return [csr_matrix(np.concatenate(d,axis=1)) for d in out]


class Grid(X.Grid):
    def __init__(self,s,n,nu,off,h):
        m=s.m;self.S=s;self.labels=[];self.block=[];self.B=[];self.init=[]
        us=2*np.pi*(np.arange(nu)+off)/nu;self.u=np.unique(np.r_[us,0,2*np.pi/3,4*np.pi/3]);E=[];F=[];G=[]
        rot=np.array([[np.cos(h),-np.sin(h),0],[np.sin(h),np.cos(h),0],[0,0,1.]])
        ug=[csr_matrix(X.A.J.fs(self.u-h,s.ks,k)) for k in range(3)]
        self.h=h
        for j in range(6):
            t=(np.arange(n if j not in (1,4) else max(16,n//2))+off)/(n if j not in (1,4) else max(16,n//2))
            if j in (1,4):
                rs=np.array([1.007,1.009,1.010,1.011,1.013,m.ra,m.rb])
                t=np.unique(np.r_[0.,1.,t,(m.rf-rs)/m.flat if j==1 else (rs-1)/m.flat])
            else:t=np.unique(np.r_[0.,.044,.045,.18,.21,.5,.79,.82,.955,.956,1.,t])
            jets=m.six(j,t,self.u,h);self.init.append([q.reshape(-1,3)@rot for q in jets]);rf=s.factors(j,t)
            self.B.append([(rf[a],ug[b]) for a,b in X.J.JET])
            e,g=m.target(j,t);ee=np.broadcast_to(e[:,None],jets[0].shape[:2]).copy();gg=np.broadcast_to(g[:,None],ee.shape).copy();ff=np.zeros_like(ee)
            if j in (1,4):
                old=X.C.Outer.six(m,j,t,self.u,0.,True);bare=X.C.Outer.six(m,j,t,self.u,0.,False)
                for row,i,k in ((ee,1,1),(ff,1,2),(gg,2,2)):
                    row+=np.sum(old[i]*old[k]-bare[i]*bare[k],axis=-1)
            E.extend(ee.ravel());F.extend(ff.ravel());G.extend(gg.ravel())
            xx,uu=np.meshgrid(t,self.u,indexing='ij');self.labels.extend(zip(np.repeat(j,xx.size).tolist(),xx.ravel().tolist(),uu.ravel().tolist()))
            self.block.append((j,t))
        self.init=[np.concatenate(v) for v in zip(*self.init)]
        self.B=[X.A.tensor.Maps(x) for x in zip(*self.B)]
        E,F,G=map(np.asarray,(E,F,G));self.l=1/np.sqrt(E);self.m=1/np.sqrt(G-F*F/E);self.b=-F*self.m/E

    def system(self,v,u,wt,reg,curvature=None):
        s,t=self.B[1:3];sw=np.sqrt(wt/wt.mean());d=s.width;n=len(v);rt=np.sqrt(2.)
        scale=1/np.sqrt(np.maximum(1e-16,s.squared(self.l**2+self.b**2)+t.squared(self.m**2)+reg**2))
        def fwd(xx):
            x=xx.reshape(d,3)*scale[:,None];ds=s@x;dt=t@x
            a=self.l[:,None]*ds;b=self.b[:,None]*ds+self.m[:,None]*dt
            y=np.stack([dot(v,a),(dot(u,a)+dot(v,b))/rt,dot(u,b)],axis=1)
            return np.r_[(sw[:,None]*y).ravel(),(reg*x).ravel(),curvature@x.ravel() if curvature is not None else []]
        def back(y):
            j,k,l=(y[:3*n].reshape(n,3)*sw[:,None]).T
            vs=j[:,None]*v+k[:,None]*u/rt;us=l[:,None]*u+k[:,None]*v/rt
            x=s.adj(self.l[:,None]*vs+self.b[:,None]*us)+t.adj(self.m[:,None]*us)
            if curvature is not None:x+=(curvature.T@y[3*(n+d):]).reshape(d,3)
            return ((x+reg*y[3*n:3*(n+d)].reshape(d,3))*scale[:,None]).ravel()
        return LinearOperator((3*(n+d)+(0 if curvature is None else len(curvature)),d*3),matvec=fwd,rmatvec=back,dtype=float),sw,scale

def material(s,c):
    from itertools import combinations
    u=np.arange(6)*np.pi/3;t=[0.];A=[]
    for h in (0.,np.pi/3):
        rotation=np.array([[np.cos(h),np.sin(h),0],[-np.sin(h),np.cos(h),0],[0,0,1.]])
        b=s.factors(0,t)[0]@c.reshape(s.nr,-1)
        v=s.m.six(0,t,u,h)[0][0]+X.A.J.fs(u-h,s.ks,0)@b.reshape(s.nu,3)@rotation
        A.append(v)
    def rms(q):return np.sqrt(np.mean(np.sum((q-q.mean(axis=0))**2,axis=1)))
    return max(abs(rms(A[0][list(i)])-rms(A[1][list(i)])) for i in combinations(range(6),3))


def main():
    p=argparse.ArgumentParser();p.add_argument('archive',type=Path);p.add_argument('out',type=Path);p.add_argument('--parent-source',type=Path)
    p.add_argument('--spans',type=int,default=16);p.add_argument('--degree',type=int,default=9);p.add_argument('--rad',type=int,default=29);p.add_argument('--angles',type=int,default=66)
    p.add_argument('--curvature-aware',action='store_true');p.add_argument('--single-scale',action='store_true');p.add_argument('--warm',type=Path);p.add_argument('--steps',type=int,default=5);p.add_argument('--iterations',type=int,default=100);o=p.parse_args()
    ro=module('3f95_strong_waist_complete_rolled_shoulder',o.parent_source);m=ro.Outer(o.archive);s=Bands(m,o.spans,o.degree)
    c=np.zeros((s.nr*s.nu,3))
    if o.warm:
        from scipy.interpolate import BSpline
        with np.load(o.warm,allow_pickle=False) as f:
            assert str(f['physics'])==ro.EXPECTED and str(f['target'])==TARGET and str(f['radial'])=='clamped-two-bands'
            oldn=int(f['spans']);oldks=f['ks'];old= X.J.Eq.knots(oldn,3);new=s.one.bs.t
            assert o.spans%oldn==0 and np.array_equal(oldks,s.ks[:len(oldks)])
            raw=f['c'].reshape(2,len(old)-12,1+2*len(oldks),3)
            dest=c.reshape(2,s.one.nr,s.nu,3)
            inds=np.r_[0,np.arange(1,len(oldks)+1),1+len(s.ks)+np.arange(len(oldks))]
            for band in range(2):
                b=BSpline(old,np.pad(raw[band],((3,3),(0,0),(0,0))),5)
                for knot,num in zip(*np.unique(new,return_counts=True)):
                    add=num-np.count_nonzero(old==knot)
                    if add:b=b.insert_knot(knot,int(add))
                assert np.array_equal(b.t,new)
                dest[band][:,inds,:]=b.c[3:-3]
    gs=[Grid(s,o.rad+n,o.angles+nu,off,h*np.pi/3) for n,nu,off,h in [(0,0,.531,0),(9,15,.293,1),(17,29,.732,.41)]]
    def obs(c):return [g.evaluate(c) for g in gs]
    print('initial',json.dumps(dict(rows=obs(c),material=material(s,c),parent=ro.EXPECTED,coefficient=X.sha(c),target=TARGET,source=hashlib.sha256(Path(ro.__file__).read_bytes()).hexdigest())),flush=True)
    count=0
    for it in range(o.steps):
        old=obs(c);train=gs[it%2];row,res,v,u,h=train.evaluate(c,True);best=None;rays=[]
        for weight,reg in [(24,.08),(3,.45),(50,1.5)]:
            curvature=None;contacts=[]
            if o.curvature_aware:
                walls=[]
                for i in (0,1,2):
                    dd=P.Data(gs[i],c)
                    for jac,z in dd.walls(12,2.67,0.,scale=1.):
                        ids=z>-.035
                        if not np.any(ids):continue
                        walls.append(jac[ids].reshape(ids.sum(),-1));contacts.extend(np.minimum(-z[ids],0.))
                if walls:
                    factor=max(1.,np.sqrt(len(v))*row['peak']*3)
                    curvature=np.concatenate(walls)*factor
                    contacts=factor*np.asarray(contacts)
            op,sw,scale=train.system(v,u,1+weight*(h/row['peak'])**3,reg,curvature)
            if it==0 and not rays:
                rng=np.random.default_rng(417);x=rng.normal(size=op.shape[1]);y=rng.normal(size=op.shape[0])
                err=abs(op.matvec(x)@y-x@op.rmatvec(y));assert err<2e-9*(1+np.linalg.norm(x));print('adjoint',err,flush=True)
            sol=lsmr(op,np.r_[-(res*sw[:,None]).ravel(),np.zeros(c.size),contacts],atol=3e-9,btol=3e-9,maxiter=o.iterations)
            dc=sol[0].reshape(c.shape)*scale[:,None];trial=obs(c+dc);rays.append([sol[1],sol[2],max(q['peak'] for q in trial),max(q['K'] for q in trial)])
            for outer,inner in (((1.,1.),) if o.single_scale else ((1.,1.),(1.,0.),(0.,1.),(1.,.1),(.1,1.))):
                direction=dc.copy().reshape(2,-1,3);direction[0]*=outer;direction[1]*=inner
                direction=direction.reshape(c.shape)
                for a in (1.,.6,.3,.15,.075,.035,.015,.006,.002,.00075):
                    z=c+a*direction
                    rr=trial if a==1 and outer==inner==1 else obs(z);worst=max(q['peak'] for q in rr)
                    if any(q['peak']>=r['peak'] for q,r in zip(rr,old)) or max(q['K'] for q in rr)>1/.3688 or max(q['rmax'] for q in rr)>=1.848:continue
                    mt=material(s,z)
                    if mt<=.185:continue
                    if best is None or worst<best[0]:best=worst,z,rr,mt,(a*outer,a*inner)
            if best is not None:break
        if best is None:print('stop',json.dumps(rays),flush=True);break
        _,c,rr,mt,a=best;count+=1
        np.savez(o.out,c=c,spans=o.spans,ks=s.ks,equator_multiplicity=3,physics=ro.EXPECTED,target=TARGET,upper_anchor=s.u0,lower_anchor=s.l0,radial='clamped-two-bands')
        print('accepted',json.dumps(dict(n=count,coefficient=X.sha(c),alpha=a,rows=rr,material=mt,rays=rays)),flush=True)
    print('final',json.dumps(dict(accepted=count,coefficient=X.sha(c),rows=obs(c),material=material(s,c))),flush=True)
if __name__=='__main__':main()
