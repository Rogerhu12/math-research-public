"""A stationary all-angle noncharacteristic rolled rim and a two-sided C2 extension on six material charts."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np


def load(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    return m


M=load('3f95_strong_waist_rolled_normal_marker')
P=load('3f95_strong_waist_rich_projective_graph_family')
R0=1.02
sha=lambda path:hashlib.sha256(Path(path).read_bytes()).hexdigest()


def identity(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True).encode()).hexdigest()


def capped(s,L):
    v=np.clip(s/L-.5,0.,1.)
    step=v**3*(10-15*v+6*v*v)
    primitive=v**4*(2.5-3*v+v*v)
    a=np.where(s>=1.5*L,L,s-L*primitive)
    return np.stack([a,1-step,-30*v*v*(1-v)**2/L])


def times(a,b):
    return np.stack((a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]))


def ratio(b,a,near):
    x=np.where(near,1.,a[0])
    rec=np.stack((1/x,-a[1]/x**2,2*a[1]**2/x**3-a[2]/x**2))
    out=times(b,rec)
    out[:,near]=np.array([1.,0.,0.])[:,None]
    return out


def apply_radial(v,dr,ddr):
    p,vx,vu,vxx,vxu,vuu=v
    a=dr[:,None,None];aa=ddr[:,None,None]
    return np.stack([p,a*vx,vu,aa*vx+a*a*vxx,a*vxu,vuu])


def multiply(v,w):
    p,vx,vu,vxx,vxu,vuu=v
    a,b,c=(z[:,None,None] for z in w)
    return np.stack([a*p,b*p+a*vx,a*vu,c*p+2*b*vx+a*vxx,b*vu+a*vxu,a*vuu])


def bare_difference(r,u,collar,upper):
    rolled=np.stack(collar.six(r,u,0.,upper,False))
    xx,aa=np.meshgrid(r,u,indexing='ij')
    zero=np.zeros_like(xx)
    er=np.stack((np.cos(aa),np.sin(aa),zero),axis=-1)
    et=np.stack((-np.sin(aa),np.cos(aa),zero),axis=-1)
    p=xx[...,None]*er
    p[...,2]+=(1 if upper else -1)*collar.height
    return rolled-np.stack((p,er,xx[...,None]*et,0*er,et,-xx[...,None]*er))


def extend(r,u,collar,upper,outer,limits):
    small,linear,quadratic,hold,width=limits
    direction=1 if outer else -1
    edge=R0 if outer else 1.
    s=direction*(r-edge)
    a=capped(s,small)
    q=ratio(capped(s,quadratic),a,s<=small/2)
    ell=ratio(capped(s,linear),a,s<=small/2)
    q=times(q,q);one=np.zeros_like(q);one[0]=1.
    weights=(one+1.5*ell+.5*q,-2*ell-q,.5*(ell+q))
    z=np.clip((s-hold)/width,0.,1.)
    gate=np.stack([1-z**3*(10-15*z+6*z*z),-30*z**2*(1-z)**2/width,-60*z*(1-z)*(1-2*z)/width**2])
    result=0.
    for i,w in enumerate(weights):
        x=edge-direction*i*a[0]
        vals=bare_difference(np.clip(x,1.,R0),u,collar,upper)
        result+=multiply(apply_radial(vals,-direction*i*a[1],-direction*i*a[2]),times(gate,w))
    return apply_radial(result,np.full(len(s),direction),np.zeros(len(s)))


class Reference:
    def __init__(self,old,collar,metric):
        self.old=old;self.collar=collar;self.m=old.m;self.metric=metric
        self.metric_id=old.metric_id if metric=='original' else identity(dict(base=old.metric_id,mode=metric,
            collar=sha(M.__file__),seam=sha(M.R.__file__),mark=sha(M.J.__file__),angular_phase='frozen-zero'))
    def __getattr__(self,key):
        return getattr(self.old,key)
    def geometry(self,j,x,u):
        out=self.old.geometry(j,x,u)
        if self.metric=='original' or j not in (1,4):return out
        upper=j==1
        r=self.m.rf-self.m.flat*x if upper else 1+self.m.flat*x
        # Include the complete radial projection of every marker plus a floating guard.
        mask=(r>=1.00699)&(r<=1.01301)
        if not np.any(mask):return out
        rp=np.full(mask.sum(),self.m.flat*(-1 if upper else 1))
        p,v,w,a,b,c=apply_radial(np.stack(self.collar.six(r[mask],u,0.,upper,True)),rp,rp*0)
        jac=np.stack((v,w),axis=-2);second=np.stack((a,b,c),axis=-2)
        I=jac@jac.swapaxes(-1,-2)
        gamma=(second@jac.swapaxes(-1,-2))@np.linalg.inv(I)
        n=np.cross(v,w);n/=np.linalg.norm(n,axis=-1)[...,None]
        l,m,k=np.moveaxis(np.sum(second*n[...,None,:],axis=-1),-1,0)
        for target,val in zip(out,(I,gamma,(l*k-m*m)/np.linalg.det(I))):target[mask]=val
        return out


DEFAULT=(.008,.075,.028,.024,.155)


class Family:
    def __init__(self,base,metric,limits=DEFAULT):
        if metric not in ('original','fixed-normal-marks'):raise ValueError('an explicit prescribed metric is required')
        if len(limits)!=5 or not 0<limits[0]<.01 or min(limits[1:3])<=limits[0] or not 0<=limits[3]<limits[4]:
            raise ValueError('invalid radial continuation scales')
        self.base=base;self.m=base.m;self.collar=M.MarkedCollar();self.limits=tuple(limits)
        self.original=Reference(base.original,self.collar,metric);self.native=self.original
        self.identity=dict(parent=base.physical,metric=self.original.metric_id,metric_kind=metric,
            source=sha(__file__),collar=sha(M.__file__),seam=sha(M.R.__file__),limits=[float(v).hex() for v in limits])
        self.physical=identity({k:v for k,v in self.identity.items() if k not in ('metric','metric_kind')})
    def six(self,j,x,u,h=0.):
        x=np.asarray(x);u=np.asarray(u);out=self.base.six(j,x,u,h).copy()
        r,z,B,C,rx,zx,Bx,Cx,rxx,*_=self.original.old._data(j,x)
        upper=j<3
        if j in (1,4):
            mask=r<=R0+1e-15
            if np.any(mask):
                vals=np.stack(self.collar.six(np.clip(r[mask],1.,R0),u,0.,upper,True))
                out[:,mask]=apply_radial(vals,rx[mask],rxx[mask])
        if j in (0,1,4,5):
            outer=True;edge=R0;dr=r-edge
        else:
            outer=False;edge=1.;dr=edge-r
        take=(dr>=0)&(dr<sum(self.limits[3:]))
        if j in (1,4):take&=r>R0+1e-15
        if np.any(take):
            delta=extend(r[take],u,self.collar,upper,outer,self.limits)
            out[:,take]+=apply_radial(delta,rx[take],rxx[take])
        return out
    def jets(self,j,x,u,h=0.):
        return np.moveaxis(self.six(j,x,u,h),0,-2)


def load_family(position,reference,overlay,height,ray,archive):
    base=P.load_family(position,reference,overlay,height,ray)
    with np.load(archive,allow_pickle=False) as z:
        if str(z['parent'])!=base.physical or str(z['source'])!=sha(__file__):raise ValueError('rolled parent or evaluator differs')
        f=Family(base,str(z['metric']),tuple(z['limits']))
        if str(z['target'])!=f.original.metric_id or str(z['physical'])!=f.physical:raise ValueError('target or complete field differs')
    return f


class Basic:
    def __init__(self):
        self.original=M.J.Waist();self.m=self.original.m;self.physical='literal-original-R395-six-chart'
    def six(self,j,x,u,h):
        return np.moveaxis(self.original.jets(j,x,u,h),-2,0)


def diagnostics(f,full):
    u=np.linspace(0,2*np.pi,49,endpoint=False)+.0007
    seam=0.;fd=0.
    for upper in (True,False):
        for outer in (True,False):
            edge=R0 if outer else 1.
            at=extend(np.array([edge]),u,f.collar,upper,outer,f.limits)
            exact=bare_difference(np.array([edge]),u,f.collar,upper)
            seam=max(seam,float(np.max(abs(at-exact))))
            for s in (.000017,.00403,.0105,.025,.14):
                r=np.array([edge+(1 if outer else -1)*s]);eps=1e-6
                z=extend(r,u,f.collar,upper,outer,f.limits)
                xp=extend(r+eps,u,f.collar,upper,outer,f.limits);xm=extend(r-eps,u,f.collar,upper,outer,f.limits)
                yp=extend(r,u+eps,f.collar,upper,outer,f.limits);ym=extend(r,u-eps,f.collar,upper,outer,f.limits)
                for a,b,c in [(xp[0],xm[0],z[1]),(yp[0],ym[0],z[2]),(xp[1],xm[1],z[3]),(xp[2],xm[2],z[4]),(yp[2],ym[2],z[5])]:
                    fd=max(fd,float(np.max(abs((a-b)/(2*eps)-c))))
    if seam>1e-10 or fd>4e-5:raise ArithmeticError(('radial or azimuthal extension',seam,fd))
    roots=[];marks=0.
    for j in (1,4):
        upper=j==1
        ru=lambda r:(f.m.rf-r)/f.m.flat if upper else (r-1)/f.m.flat
        x=np.array([ru(R0)]);p=f.six(j,x,u,0.)[:,0]
        n=np.cross(p[1],p[2]);n/=np.linalg.norm(n,axis=-1)[:,None]
        c=np.sum(n*p[5],axis=-1)/np.sum(p[2]**2,axis=-1)
        rms=np.array([1.0075,1.00875,1.0103,1.0116,1.0125]);um=np.array([0,.0006,2*np.pi/3+.001,4*np.pi/3+.0003])
        z=f.six(j,ru(rms),um,np.pi/3)
        tg=np.stack((z[1],z[2]),axis=-2)
        marks=max(marks,float(np.max(abs(tg@tg.swapaxes(-1,-2)-f.original.geometry(j,ru(rms),um)[0]))))
        roots.append([float(c.min()),float(c.max())])
    if min(min(abs(a),abs(b)) for a,b in roots)<.03 or any(a*b<0 for a,b in roots):raise ArithmeticError(('noncharacteristic rim',roots))
    if f.original.metric=='fixed-normal-marks' and marks>3e-12:raise ArithmeticError(('static metric',marks))
    ans=dict(exact_extension_six_seam=seam,spatial_six_fd=fd,latitude_normal_curvature=roots,static_mark_gram=marks)
    if full:
        gs=[];ks=[]
        for h in np.linspace(0,np.pi/3,4):
            for j in range(6):
                x=np.unique(np.r_[np.linspace(0,1,29),.5/29])
                z=f.six(j,x,u,h);g=f.original.geometry(j,x,u)[0]
                a=np.stack((z[1],z[2]),axis=-2);I=a@a.swapaxes(-1,-2)
                L=np.linalg.inv(np.linalg.cholesky(g))
                gs.append(float(np.max(abs(np.linalg.eigvalsh(L@I@L.swapaxes(-1,-2)-np.eye(2))))))
                n=np.cross(z[1],z[2]);n/=np.linalg.norm(n,axis=-1)[...,None]
                l,m,k=[np.sum(n*v,axis=-1) for v in z[3:]]
                II=np.stack((l,m,m,k),axis=-1).reshape(I.shape)
                iv=np.linalg.inv(np.linalg.cholesky(I))
                ks.append(float(np.max(abs(np.linalg.eigvalsh(iv@II@iv.swapaxes(-1,-2))))))
        ans.update(sampled_gram=max(gs),sampled_curvature=max(ks),phases=4,charts=6)
    return ans


def main():
    p=argparse.ArgumentParser();p.add_argument('files',nargs='*',type=Path)
    p.add_argument('--base-R395-check',action='store_true');p.add_argument('--metric',required=True,choices=['original','fixed-normal-marks'])
    o=p.parse_args()
    if o.base_R395_check:
        f=Family(Basic(),o.metric)
    else:
        if len(o.files)!=6:p.error('POSITION REFERENCE OVERLAY HEIGHT RAY ARCHIVE')
        *fs,archive=o.files
        base=P.load_family(*fs);f=Family(base,o.metric)
        np.savez(archive,parent=base.physical,source=sha(__file__),target=f.original.metric_id,
                 physical=f.physical,metric=o.metric,limits=np.array(f.limits))
        f=load_family(*fs,archive)
    print(json.dumps(dict(physical=f.physical,identity=f.identity,observed=diagnostics(f,True))),flush=True)


if __name__=='__main__':main()
