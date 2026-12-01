"""R447 six material jets of four locally movable R446 marks in an R418/R420 closed field."""
import argparse
from functools import lru_cache
from pathlib import Path
import numpy as np
import json
import hashlib
import importlib.util


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod


S=load('3f95_strong_waist_rich_stationary_rolled_family')
P=load('3f95_short_waist_cooriented_priced')
M=S.M
a=.0031;b=.0099;w=b-a;rc=1.01
displacement=33/32000000
registered=('00e5b86fc47108b24e7d39a2f42523fa3624878a84387306b6f4fddc75c4575d',
            '8250ef669fa86c388b71af74f6d01733cd96e2e2878d47b0f460c53960c00b19')


def scalar_times(v,s):
    X,R,U,A,B,D=v
    f,fr,fu,frr,fru,fuu=s[...,None]
    return np.stack((f*X,f*R+fr*X,f*U+fu*X,
                     f*A+2*fr*R+frr*X,f*B+fr*U+fu*R+fru*X,f*D+2*fu*U+fuu*X))


def cut(r,u,angle,scale):
    rr=r[:,None];du=u[None,:]-angle
    q=(rr-rc)**2+4*rr*rc*np.sin(du/2)**2
    d=np.sqrt(q)
    t=np.clip((d-a)/w,0.,1.)
    t0=1-t**3*(10-15*t+6*t*t)
    first=-30*t*t*(1-t)**2/w
    second=-60*t*(1-t)*(1-2*t)/w**2
    denom=np.maximum(d,a)
    qr=2*(rr-rc*np.cos(du))*scale
    qu=2*rr*rc*np.sin(du)
    dr=qr/(2*denom);da=qu/(2*denom)
    drr=(scale**2-dr**2)/denom
    dra=(rc*np.sin(du)*scale-dr*da)/denom
    daa=(rr*rc*np.cos(du)-da**2)/denom
    return np.stack((t0,first*dr,first*da,first*drr+second*dr**2,
                     first*dra+second*dr*da,first*daa+second*da**2))


class Family:
    def __init__(self, archive=None):
        self.collar=M.MarkedCollar()
        self.reference=S.Basic().original
        self.original=S.Reference(self.reference,self.collar,'fixed-normal-marks')
        if self.original.metric_id!='b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db':
            raise ValueError('changed full four-mark metric')
        self.seed=P.X.C.Outer()
        self.m=self.original.m
        self.rf,self.bs,self.width,self.flat=self.m.rf,self.m.bs,self.m.width,self.m.flat
        self.rb=rc+b
        self.space=None
        coeff='13b7ec9a'
        if archive:
            with np.load(archive,allow_pickle=False) as z:
                if str(z['physical_parent'])!='13b7ec9a' or str(z['target'])!='R395-original-angular-mean' or int(z['equator_multiplicity'])!=3:
                    raise ValueError('different outer family or fixed exterior target')
                ks=z['ks'];nr=int(z['spans']);raw=z['c'].copy()
                if not np.array_equal(ks,np.arange(1,len(ks)+1)) or not np.array_equal(self.seed.bs,z['roots']):
                    raise ValueError('different Fourier frequencies or original radial roots')
            self.space=P.real_space(self.seed,nr,len(ks))
            self.coeff=raw.reshape(self.space.nr,self.space.nu,3)
            coeff=P.X.sha(raw)
        self.identity=dict(outer=coeff,outer_archive=S.sha(archive) if archive else None,
                           registered_exterior=coeff in registered or coeff=='13b7ec9a',
                           math_source=S.sha(__file__),metric=self.original.metric_id,
                           exterior_seed_source=S.sha(P.X.C.__file__),space_source=S.sha(P.__file__),
                           exterior_xyz_source=S.sha(P.X.__file__),basis_source=S.sha(P.X.A.__file__),
                           reference_source=S.sha(P.X.J.__file__),arc_source=S.sha(P.X.J.Eq.__file__),
                           roll_source=S.sha(M.R.__file__),geometry_source=S.sha(S.__file__),
                           original_rolled=S.sha(M.__file__),frenet_theorem='6f815d69d2da8a9e1668acd5075895902e820f77',
                           local_radius=['31/10000','99/10000'],total_vertical_chord_change='33/16000000')
        self.physical=S.identity(self.identity)

    @lru_cache(maxsize=8)
    def frame(self,j,idx):
        angle=idx*2*np.pi/3
        true=np.stack(self.collar.six(np.array([rc]),np.array([angle]),0.,j==1,False))[:,0,0]
        er=true[1];et=true[2]/rc
        source=np.column_stack((er,et,np.cross(er,et)))
        ca,sa=np.cos(angle),np.sin(angle)
        target=np.array([[ca,-sa,0.],[sa,ca,0.],[0.,0.,1.]])
        R=target@source.T
        if np.linalg.norm(R.T@R-np.eye(3))>8e-13 or abs(np.linalg.det(R)-1)>1e-12:
            raise ArithmeticError('material tangent alignment is not proper')
        center=np.array([rc*ca,rc*sa,(1 if j==1 else -1)*self.collar.height])
        return R,true[0],center

    def exterior(self,j,x,u,h):
        out=np.stack(self.seed.six(j,x,u,h))
        if self.space is None or j not in (0,1,4,5):return out
        rr=self.space.factors(j,x)
        delta=[]
        ch,sh=np.cos(h),np.sin(h)
        rot=np.array([[ch,sh,0.],[-sh,ch,0.],[0.,0.,1.]])
        for i,k in P.X.J.JET:
            row=(rr[i]@self.coeff.reshape(self.space.nr,-1)).reshape(len(x),self.space.nu,3)
            az=P.X.A.J.fs(u-h,self.space.ks,k)
            delta.append(np.einsum('rkc,uk->ruc',row,az)@rot)
        return out+np.stack(delta)

    def six(self,j,x,u,h=0.):
        x=np.atleast_1d(np.asarray(x,float));u=np.atleast_1d(np.asarray(u,float))
        out=self.exterior(j,x,u,h)
        if j not in (1,4):return out
        step=-self.flat if j==1 else self.flat
        r=(self.rf if j==1 else 1.)+step*x
        rr=np.flatnonzero(abs(r-rc)<b+3e-15)
        if not len(rr):return out
        for i in range(3 if j==1 else 1):
            angle=i*2*np.pi/3
            uu=np.flatnonzero(abs(np.angle(np.exp(1j*(u-angle))))<.01000000000003)
            if not len(uu):continue
            weight=cut(r[rr],u[uu],angle,step)
            if np.max(weight[0])<=0:continue
            true=np.stack(self.collar.six(r[rr],u[uu],0.,j==1,True))
            R,p0,center=self.frame(j,i)
            true[0]-=p0
            true=true@R.T
            true[0]+=center
            true[0,...,2]+=(1 if j==1 else -1)*displacement*h/(np.pi/3)
            actual=S.apply_radial(true,np.full(len(rr),step),np.zeros(len(rr)))
            ix=(slice(None),rr[:,None],uu[None,:],slice(None))
            out[ix]+=scalar_times(actual-out[ix],weight)
        return out


def load_family(*archives):
    if len(archives)>1:raise ValueError('at most one R418/R420 field archive')
    return Family(archives[0] if archives else None)


def fixture(f):
    grad=0.;gap=0.;gram=0.;seams=0.;marks=[]
    for j in (1,4):
        r=rc+np.array([-.0096,-.0058,-.0031,-.0012,0.,.0017,.0031,.0049,.0075,.0098])
        x=(f.rf-r)/f.flat if j==1 else (r-1)/f.flat
        u=np.array([-.0042,-.0022,-.00011,0.,.0013,.0031,.0052,.0082,1.1,2*np.pi/3])
        t=.476
        out=f.six(j,x,u,t)
        ex=2e-7;eu=2e-7
        xp=f.six(j,x+ex,u,t);xm=f.six(j,x-ex,u,t)
        up=f.six(j,x,u+eu,t);um=f.six(j,x,u-eu,t)
        # The marked centers have a Holder second derivative. Test their local
        # first derivatives everywhere and second derivatives away from center.
        for l,k,p,m,eps in ((0,1,xp,xm,ex),(0,2,up,um,eu),(1,3,xp,xm,ex),(1,4,up,um,eu),(2,5,up,um,eu)):
            e=np.linalg.norm((p[l]-m[l])/(2*eps)-out[k],axis=-1)
            if l:
                e=np.where((abs(r[:,None]-rc)<.00002)&(abs(np.sin(1.5*u[None,:]))<.00004),0.,e)
            grad=max(grad,float(e.max()))
        g=f.original.geometry(j,x,u)[0]
        jac=np.moveaxis(out[1:3],0,-2)
        inv=np.linalg.inv(np.linalg.cholesky(g))
        vals=np.linalg.eigvalsh(inv@(jac@jac.swapaxes(-1,-2))@inv.swapaxes(-1,-2)-np.eye(2))
        gram=max(gram,float(abs(vals).max()))
        step=-f.flat if j==1 else f.flat
        for xu in [rc-.0099,rc+.0099]:
            a=np.array([(xu-(f.rf if j==1 else 1.))/step])
            seams=max(seams,float(abs(f.six(j,a,np.array([0.]),t)-f.exterior(j,a,np.array([0.]),t)).max()))
        xx=np.array([(rc-(f.rf if j==1 else 1.))/step])
        marks.append(np.stack([f.six(j,xx,np.array([0.]),h)[0,0,0] for h in (0.,np.pi/3)]))
    chords=np.linalg.norm(marks[0]-marks[1],axis=-1)
    diff=float(chords[1]-chords[0])
    if abs(diff-2*displacement)>5e-13 or gram>5.80e-7 or grad>3e-5 or seams>6e-8:
        raise ArithmeticError(('four marked patch fixture',diff,gram,grad,seams))
    print(json.dumps(dict(stage='R447-moving-marked-patches',physical=f.physical,identity=f.identity,
                          six_fd=grad,actual_gram=gram,endpoint_chords=chords.tolist(),change=diff,boundary_jets=seams)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('archive',nargs='?',type=Path);p.add_argument('--whole',action='store_true');options=p.parse_args()
    f=Family(options.archive);fixture(f)
    if options.whole:
        H=load('3f95_strong_waist_rich_long_rolled_cauchy_family')
        print(json.dumps(dict(stage='complete-four-local-Frenet-marks',id=f.physical,joins=H.H.checks(f),observed=H.phase_score(f,61,151,13))),flush=True)
