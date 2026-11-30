"""Global D2 meridian bands with independent top and bottom rim poses.

One full two-end quintic XYZ field traverses each equator. The equatorial
positions and their meridian tangents are free. The material metric is R395.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse.linalg import LinearOperator, lsmr

spec=importlib.util.spec_from_file_location('normal_cuff',Path(__file__).with_name('3f95_strong_waist_twofold_closed_normal_marks.py'))
N=importlib.util.module_from_spec(spec)
spec.loader.exec_module(N)
B=N.B
M=B.M
ORD=B.ORD


def rotate(angle):
    c,s=np.cos(angle),np.sin(angle)
    return np.array([[c,s,0.],[-s,c,0.],[0.,0.,1.]])


def clock(v):
    a=(2/(2-.045))/(4-2/(2-.045))
    return v+a*v*v*(v-1),1+a*v*(3*v-2),a*(6*v-2)


def coords(q):
    upper=q<=.5
    w=np.where(upper,2*q,2*(1-q))
    v=w.copy()
    for _ in range(6):
        val,d,_=clock(v)
        v-=(val-w)/d
    _,d,dd=clock(v)
    first=np.where(upper,2.,-2.)/d
    return upper,v,first,-dd*first**2/d


class Basis(B.Basis):
    def __init__(self,n,m):
        self.n=n;self.m=m;self.na=1+2*m
        knots=np.r_[[0.]*5,np.linspace(0.,1.,n+1),[1.]*5]
        P=np.eye(len(knots)-6)[:,3:-3]
        self.B=[BSpline(knots,P,5)]*3
        self.ends=np.arange(4)*P.shape[1]*self.na

    def axes(self,q,u):
        _,angular=super().axes(q,u)
        radial=[(b(q),b(q,1),b(q,2)) for b in self.B]
        return radial,angular


def add_bump(out,model,j,t,u,h,yaw):
    rv=-model.flat if j==1 else model.flat
    r=model.rf+rv*t if j==1 else 1.+rv*t
    raw=M.scale(M.plane(r,u),rv,0.)
    jets=M.S.mark_jets(j,u,raw)[...,2]
    for i,k in zip(*np.nonzero(np.any(jets!=0,axis=0))):
        normals=N.normal_jets(model.phys.roll,float(r[i]),float(u[k]-h-yaw))
        normals[:,:2]*=model.flip*(1 if j==1 else -1)
        normals=normals@rotate(h+yaw)
        normals[[1,4]]*=rv;normals[3]*=rv*rv
        n,v,w,a,d,e=normals
        z,r1,u1,rr,ru,uu=jets[:,i,k]
        out[:,i,k]+=np.stack([z*n,r1*n+z*v,u1*n+z*w,rr*n+2*r1*v+z*a,
            ru*n+r1*w+u1*v+z*d,uu*n+2*u1*w+z*e])
    return out


class Field(N.Field):
    def __init__(self,shoulder,outer_field,inner_field,*,yaw=np.pi/2,overlays=()):
        super().__init__(shoulder,outer_field,inner_field)
        self.rim_yaw=yaw;self.overlays=[]
        old=self.physical_id
        self.descriptor=dict(underlying=self.descriptor,underlying_id=old,
              target='R395-original-angular-mean',lower_rim_yaw=yaw,band='full-upper-lower',
              exact_knots='i/n',source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
        self.bind()
        for group in overlays:self.append(*group)

    def bind(self):
        self.physical_id=hashlib.sha256(json.dumps(self.descriptor,sort_keys=True,separators=(',',':')).encode()).hexdigest()

    def append(self,outer_file,inner_file):
        pair={}
        for side,path in ((True,outer_file),(False,inner_file)):
            if path is None:continue
            with np.load(path,allow_pickle=False) as z:
                if str(z['reference'])!=self.physical_id or bool(z['outer'])!=side or str(z['metric'])!='R395-original-angular-mean':
                    raise ValueError('incorrect correction identity')
                b=Basis(int(z['spans']),int(z['modes']));c=z['c']
                if c.shape!=(b.ends[-1],) or not np.isfinite(c).all():raise ValueError('invalid correction')
                pair[side]=(b,c)
        if pair:
            self.overlays.append(pair)
            self.descriptor=dict(parent=self.descriptor,parent_id=self.physical_id,
                corrections={str(key):hashlib.sha256(z[1].tobytes()).hexdigest() for key,z in pair.items()})
            self.bind()

    def oriented(self,outer,q,u,yaw):
        upper,v,d,dd=coords(q)
        z=M.scale(B.Field.half(self,outer,v,u-yaw),d,dd)
        z[:,~upper,:,2]*=-1.
        return z@rotate(yaw)

    def wall(self,outer,q,u):
        base=self.oriented(outer,q,u,0.)
        w=q**3*(10+q*(-15+6*q))
        d=30*q*q*(1-q)**2;dd=60*q*(1-q)*(1-2*q)
        base+=M.multiply(self.oriented(outer,q,u,self.rim_yaw)-base,w,d,dd)
        for pair in self.overlays:
            if outer not in pair:continue
            basis,c=pair[outer]
            block=B.Grid.__new__(B.Grid);block.B=basis;block.r,block.a=basis.axes(q,u)
            z=block.apply(c,ORD);er,et=M.unit_xy(u)
            base+=z[...,0,None]*er+z[...,1,None]*et+z[...,2,None]*np.array([0.,0.,1.])
        return base

    def six(self,j,t,u,h=0.,mark=True):
        t=np.atleast_1d(np.asarray(t,float));u=np.atleast_1d(np.asarray(u,float))
        if j in (1,4):
            yaw=0. if j==1 else self.rim_yaw
            z=M.Outer.six(self,j,t,u-yaw,h,mark=False)@rotate(yaw)
            return add_bump(z,self,j,t,u,h,yaw) if mark else z
        sign=1 if j in (2,5) else -1
        v=t if sign==1 else 1-t
        w,d,dd=clock(v)
        side=1 if j<3 else -1
        q=w/2 if side==1 else 1-w/2
        return M.scale(self.wall(j in (0,5),q,u-h),side*sign*d/2,side*dd/2)@rotate(h)


class Grid(B.Grid):
    def __init__(self,p,b,outer,n,nu,offset):
        # Every price grid covers both halves, both endpoints and the equator.
        v=np.r_[(np.arange(n)+offset)/n,0.,1.,.045,np.linspace(0,.12,13),np.linspace(.9,1,9)]
        w,_,_=clock(v)
        q=np.unique(np.r_[w/2,1-w/2,(np.arange(b.n)+.5)/b.n])
        u=2*np.pi*(np.arange(nu)+offset)/nu
        self.v,self.u=q,u;self.B=b
        self.r,self.a=b.axes(q,u)
        self.base=B.local(p.wall(outer,q,u),u)
        _,v,d,_=coords(q)
        e,g=p.m.target(5 if outer else 2,v)
        self.e=(e*d*d)[:,None];self.g=g[:,None]


def regularizer(b):
    q=(np.arange(6*b.n)+.5)/(6*b.n)
    r,d,dd=(b.B[0](q,i) for i in range(3))
    ks=np.r_[0,2*np.arange(1,b.m+1),2*np.arange(1,b.m+1)]
    amps=np.array([np.mean((1+k*k)*r*r+d*d+.0003*((k**4)*r*r+2*k*k*d*d+dd*dd),axis=0) for k in ks]).T
    return np.tile(1/np.sqrt(amps.ravel()+.001),3)


def solve(p,outer,o,out):
    basis=Basis(o.spans,o.modes);c=np.zeros(basis.ends[-1])
    gs=[Grid(p,basis,outer,o.rad+a,o.angles+b,c) for a,b,c in ((0,0,.18),(7,12,.71),(11,18,.43))]
    def metric(vec):return [g.report(vec) for g in gs]
    def score(rows):return max(max(r['gram'][0],o.merit_weight*(r['curvature'][0]-o.curvature_target)) for r in rows)
    rows=metric(c);pre=regularizer(basis)
    print(json.dumps(dict(stage='free-equator-start',outer=outer,parent=p.physical_id,rows=rows)),flush=True)
    for step in range(o.steps):
        best=None
        for g in (gs[step%2],):
            for kw in o.curvature_weight:
                op,rhs,_=g.op(c,o,kw)
                pop=LinearOperator(op.shape,matvec=lambda y:op.matvec(pre*y),rmatvec=lambda y:pre*op.rmatvec(y))
                ls=lsmr(pop,rhs,damp=o.damp,atol=1e-9,btol=1e-9,maxiter=o.iterations)
                direction=pre*ls[0]
                for alpha in (1.,.7,.5,.3,.15,.07,.025,.008,.002):
                    t=c+alpha*direction;r=metric(t);v=score(r)
                    if v<score(rows)-1e-10 and (best is None or v<best[0]):
                        best=(v,t,r,kw,alpha,ls[1],ls[2],ls[6])
        if best is None:break
        _,c,rows,kw,alpha,stop,iters,cond=best
        np.savez_compressed(out,reference=p.physical_id,outer=outer,spans=basis.n,modes=basis.m,c=c,
                            metric='R395-original-angular-mean')
        print(json.dumps(dict(stage='free-equator-accepted',step=step+1,outer=outer,rows=rows,kw=kw,
              alpha=alpha,stop=int(stop),iters=int(iters),condition=float(cond),field=hashlib.sha256(c.tobytes()).hexdigest())),flush=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('shoulder',type=Path);p.add_argument('old',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--yaw',type=float,default=1.5707963267948966)
    p.add_argument('--spans',type=int,default=26);p.add_argument('--modes',type=int,default=9)
    p.add_argument('--rad',type=int,default=32);p.add_argument('--angles',type=int,default=65)
    p.add_argument('--steps',type=int,default=12);p.add_argument('--iterations',type=int,default=200)
    p.add_argument('--merit-weight',type=float,default=.14);p.add_argument('--curvature-target',type=float,default=2.63)
    p.add_argument('--curvature-weight',type=float,nargs='+',default=(.025,.12));p.add_argument('--damp',type=float,default=.0005)
    o=p.parse_args()
    o.out.mkdir(parents=True,exist_ok=True)
    f=Field(o.shoulder,o.old/'outer.npz',o.old/'inner.npz',yaw=o.yaw)
    original_seams=B.seams(f)
    if max(original_seams)>3e-11:raise ArithmeticError(('free-band seams',original_seams))
    fds=[]
    for j in (0,2,3,5):
        t=np.array([.16,.41,.73]);u=np.array([.16,1.22,2.4])
        x=f.six(j,t,u,.18)
        def central(h):
            rr=(f.six(j,t+h,u,.18)-f.six(j,t-h,u,.18))/(2*h)
            au=(f.six(j,t,u+h,.18)-f.six(j,t,u-h,.18))/(2*h)
            return np.stack([rr[:3],au[:3]])
        d1=central(.00064);d2=central(.00032);d3=central(.00016)
        first=(4*d2-d1)/3;second=(4*d3-d2)/3
        actual=np.stack([x[[1,3,4]],x[[2,4,5]]])
        err1=float(np.max(abs(first-actual)));err2=float(np.max(abs(second-actual)))
        print(json.dumps(dict(stage='two-rim-six-jet-convergence',chart=j,
                   first_error=err1,second_error=err2,between=float(np.max(abs(first-second))))),flush=True)
        fds.append(max(err1,err2))
    if max(fds)>2e-5:raise ArithmeticError(('composed six-jets',fds))
    print(json.dumps(dict(stage='real-two-rim-fixture',physical=f.physical_id,fd=fds,seams=original_seams)),flush=True)
    files=[o.out/s for s in ('outer.npz','inner.npz')]
    for side,file in zip((True,False),files):solve(f,side,o,file)
    f.append(*[name if name.exists() else None for name in files])
    sr=B.seams(f)
    if max(sr)>4e-11:raise ArithmeticError(('final seams',sr))
    u=np.pi/4
    four=[f.six(1,[(f.rf-1.01)/f.flat],np.array([0.,2*np.pi/3,4*np.pi/3]),h)[0,0] for h in (0.,np.pi/3)]
    chords=np.array([[np.linalg.norm(p[i]-p[(i+1)%3]) for i in range(3)] for p in four])
    print(json.dumps(dict(stage='complete-yawed-rim-free-equator-terminal',seams=sr,upper_mark_chords=chords.tolist(),
                **M.observe(f,51,105,5))),flush=True)


if __name__=='__main__':main()
