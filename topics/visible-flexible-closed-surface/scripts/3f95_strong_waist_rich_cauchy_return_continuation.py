"""Newton updates of all three physical coordinates in the four return bands of a fitted waist.

Every band is a clamped quintic in native meridian arclength and a complete real
Cartesian Fourier series in the rotating angular coordinate. The full metric and
both principal curvatures are reevaluated from the actual updated positions.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor,cho_solve

sp=importlib.util.spec_from_file_location('parent',Path(__file__).with_name('3f95_strong_waist_rich_complete_cauchy_parent.py'))
P=importlib.util.module_from_spec(sp);sp.loader.exec_module(P)
C=P.C
dot=C.F.dot


class Basis:
    def __init__(self,spans,modes):
        self.spans=spans;self.modes=modes;self.nr=spans-1;self.na=1+2*modes
        knots=np.r_[np.zeros(5),np.arange(spans+1)/spans,np.ones(5)]
        self.spline=BSpline(knots,np.eye(spans+5)[:,3:-3],5)
        self.shape=(self.nr,self.na,3)
    def angular(self,u,d):
        k=np.arange(1,self.modes+1)
        p=u[:,None]*k+d*np.pi/2
        return np.c_[np.full(len(u),float(d==0)),np.cos(p)*k**d,np.sin(p)*k**d]


class Field:
    def __init__(self,parent,basis,coef):
        self.parent=parent;self.basis=basis;self.coef=coef
        self.original=parent.original;self.native=parent.original;self.m=parent.m
        self.ids=(0,1,4,5)
    def factors(self,j,x):
        p=self.parent;bj={0:0,1:1,2:1,3:4,4:4,5:5}[j]
        sig=np.sign(p.bands[bj].g.dx)
        L=p.width[bj];eta=sig*(p.arc.length(j,x)-p.edge[bj]);s=eta/L
        speed,acc=p.native_derivatives(j,x);q=np.clip(s,0,1)
        b,b1,b2=(self.basis.spline(q,d) for d in range(3))
        act=((s>0)&(s<1))[:,None]
        return bj,(act*b,act*b1*(sig*speed/L)[:,None],act*(b2*(speed/L)[:,None]**2+b1*(sig*acc/L)[:,None]))
    def six(self,j,x,u,h=0.):
        x=np.atleast_1d(x);u=np.atleast_1d(u);val=self.parent.six(j,x,u,h)
        bj,rb=self.factors(j,x)
        ac=[self.basis.angular(u-h,d) for d in range(3)]
        c=self.coef[self.ids.index(bj)]
        ch,sh=np.cos(h),np.sin(h);rot=np.array([[ch,sh,0],[-sh,ch,0],[0,0,1]])
        for i,(a,b) in enumerate(C.RULES):
            val[i]+=np.einsum('ir,rkc,uk->iuc',rb[a],c,ac[b],optimize=True)@rot
        return val
    def jets(self,j,x,u,h=0.):return np.moveaxis(self.six(j,x,u,h),0,-2)


def strain(y,g):
    _,v,u,a,b,c=y
    L=np.sqrt(g[...,0,0]);ratio=g[...,0,1]/g[...,0,0]
    T=np.sqrt(g[...,1,1]-g[...,0,1]*ratio)
    w=v/L[...,None];z=(u-v*ratio[...,None])/T[...,None]
    r=np.stack((dot(w,w)-1,np.sqrt(2)*dot(w,z),dot(z,z)-1),axis=-1)
    er=(abs(r[...,0]+r[...,2])+np.hypot(r[...,0]-r[...,2],np.sqrt(2)*r[...,1]))/2
    n=np.cross(v,u);n/=np.linalg.norm(n,axis=-1)[...,None]
    E,F,G=dot(v,v),dot(v,u),dot(u,u);H=np.sqrt(G-F**2/E)
    p=1/np.sqrt(E);q=-F/E/H;s=1/H
    l,m,t=dot(a,n),dot(b,n),dot(c,n)
    xx=l*p*p;xy=p*(l*q+m*s);yy=l*q*q+2*m*q*s+t*s*s
    angle=.5*np.arctan2(2*xy,xx-yy)
    dirs=[]
    for co,si in ((np.cos(angle),np.sin(angle)),(-np.sin(angle),np.cos(angle))):
        tx,tu=p*co+q*si,s*si
        k=tx*tx*l+2*tx*tu*m+tu*tu*t
        dirs.append((k,tx,tu))
    kabs=np.maximum(abs(dirs[0][0]),abs(dirs[1][0]))
    return r,er,dirs,kabs,(w,z,L,ratio,T,n)


class Sector:
    def __init__(self,field,bj,nr,nu,shift,h):
        p=field.parent;L=p.width[bj]
        # Uniform in the literal correction coordinate, with the exact interchart point included.
        sig=np.sign(p.bands[bj].g.dx);edges=p.arc.edges
        q0=p.edge[bj];s=np.unique(np.r_[0.,1.,(np.arange(nr)+shift)/nr,
               [q for q in sig*(edges-q0)/L if 0<q<1]])
        q=q0+sig*L*s;charts=np.searchsorted(edges,q,side='right').clip(1,6)-1
        self.rows=[]
        ang=2*np.pi*(np.arange(nu)+.137+shift*.37)/nu;self.angular=[field.basis.angular(ang-h,d) for d in range(3)]
        ch,sh=np.cos(h),np.sin(h);self.rot=np.array([[ch,sh,0],[-sh,ch,0],[0,0,1]])
        for j in np.unique(charts):
            target=q[charts==j]
            x=np.interp(target,np.linspace(edges[j],edges[j+1],49),np.linspace(0,1,49))
            for _ in range(10):
                v,_=p.native_derivatives(j,x)
                x=np.clip(x-(p.arc.length(j,x)-target)/v,0,1)
            if np.max(abs(p.arc.length(j,x)-target))>1e-11:raise ArithmeticError('inverse material arc')
            base=p.six(j,x,ang,h)
            _,rb=field.factors(j,x)
            g=p.original.geometry(j,x,ang)[0]
            for i in range(len(x)):self.rows.append((base[:,i],g[i],tuple(rr[i] for rr in rb)))

    def evalrow(self,record,c):
        y,g,rb=record
        val=y.copy()
        for i,(a,b) in enumerate(C.RULES):
            val[i]+=(self.angular[b]@np.einsum('r,rkd->kd',rb[a],c))@self.rot
        return val,strain(val,g)

    def score(self,c):
        ep=kp=0.
        for rec in self.rows:
            _,(_,err,_,k,_)=self.evalrow(rec,c)
            ep=max(ep,float(err.max()));kp=max(kp,float(k.max()))
        return np.array((ep,kp))

    def build(self,c,H,rhs,scale,peak,curv_weight,smooth):
        for rec in self.rows:
            y,(r,err,dirs,_,extra)=self.evalrow(rec,c)
            rb=rec[2];a0,a1,a2=self.angular
            use=np.flatnonzero(np.any(np.asarray(rb)!=0,axis=0))
            if not len(use):continue
            index=((use[:,None,None]*c.shape[1]+np.arange(c.shape[1])[None,:,None])*3+np.arange(3)).ravel()
            phi={}
            for i,(a,b) in enumerate(C.RULES):
                phi[i]=(rb[a][use][None,:,None]*self.angular[b][:,None,:]).reshape(len(a0),-1)
            w,z,L,ratio,T,n=extra
            def sec(t):return t[:,None]
            va=np.stack([2*w/sec(L),np.sqrt(2)*(z/sec(L)-w*sec(ratio/T)),-2*z*sec(ratio/T)],axis=1)@self.rot.T
            ua=np.stack([np.zeros_like(w),np.sqrt(2)*w/sec(T),2*z/sec(T)],axis=1)@self.rot.T
            J=(phi[1][:,None,:,None]*va[:,:,None,:]+phi[2][:,None,:,None]*ua[:,:,None,:])
            wt=1+15*(err/max(peak,1e-12))**4
            J=(J*wt[:,None,None,None]).reshape(-1,len(index));zrhs=(-r*wt[:,None]).ravel()
            block=J.T@J;br=J.T@zrhs
            _,v,u,a,b,d=y
            E,F,G=dot(v,v),dot(v,u),dot(u,u);det=E*G-F*F
            for k,tx,tu in dirs:
                on=abs(k)>2.55
                if not np.any(on):continue
                U=v*sec(tx)+u*sec(tu)
                acc=a*sec(tx**2)+b*sec(2*tx*tu)+d*sec(tu**2)
                h1,h2=dot(acc,v),dot(acc,u)
                cx,cu=(G*h1-F*h2)/det,(E*h2-F*h1)/det
                normal=((tx**2)[:,None]*phi[3]+(2*tx*tu)[:,None]*phi[4]+(tu**2)[:,None]*phi[5]
                        -cx[:,None]*phi[1]-cu[:,None]*phi[2])
                tang=tx[:,None]*phi[1]+tu[:,None]*phi[2]
                D=normal[:,:,None]*(n@self.rot.T)[:,None,:]-2*k[:,None,None]*tang[:,:,None]*(U@self.rot.T)[:,None,:]
                D=D[on].reshape(-1,len(index))*curv_weight
                kgoal=np.sign(k[on])*np.maximum(0,abs(k[on])-2.63)
                block+=D.T@D;br-=D.T@(curv_weight*kgoal)
            local=np.zeros((len(index)//3,len(index)//3))
            for key,mult in ((3,1.),(4,2.),(5,1.)):local+=mult*(phi[key].T@phi[key])
            block+=smooth**2*np.kron(local,np.eye(3))
            H[np.ix_(index,index)]+=scale*block;rhs[index]+=scale*br


def main():
    p=argparse.ArgumentParser()
    for n in ('position','reference','folder','out'):p.add_argument(n,type=Path)
    p.add_argument('--overlay',type=Path);p.add_argument('--band-modes',type=int,default=36)
    p.add_argument('--inward',type=float,default=.03);p.add_argument('--outward',type=float,default=.025)
    p.add_argument('--widths',type=float,nargs=2,default=[.15,.36])
    p.add_argument('--spans',type=int,default=12);p.add_argument('--modes',type=int,default=9);p.add_argument('--steps',type=int,default=8)
    p.add_argument('--rad',type=int,default=32);p.add_argument('--angles',type=int,default=67)
    p.add_argument('--smooth',type=float,default=.0004);p.add_argument('--curvature-weight',type=float,default=.024)
    p.add_argument('--warm',type=Path)
    o=p.parse_args();o.out.mkdir(exist_ok=True,parents=True)
    parent=P.Family(o.position,o.reference,o.folder,o.band_modes,o.inward,o.outward,*o.widths,o.overlay)
    basis=Basis(o.spans,o.modes);coef=np.zeros((4,)+basis.shape)
    if o.warm:
        with np.load(o.warm,allow_pickle=False) as f:
            if str(f['parent'])!=parent.physical:raise ValueError('wrong parent')
            old=f['c']
            ns,nm=int(f['spans']),int(f['modes'])
            if o.spans%ns or o.modes<nm:raise ValueError('the new return space does not contain the old one')
            old_basis=Basis(ns,nm)
            controls=np.pad(old,((0,0),(3,3),(0,0),(0,0)))
            spline=BSpline(old_basis.spline.t,np.moveaxis(controls,1,0),5)
            for j in range(1,o.spans):
                if j*ns%o.spans:spline=spline.insert_knot(j/o.spans)
            a=np.moveaxis(spline.c[3:-3],0,1)
            coef[:,:,:nm+1]=a[:,:,:nm+1]
            coef[:,:,1+o.modes:1+o.modes+nm]=a[:,:,1+nm:]
            t=np.linspace(0,1,193)+2e-8
            old_pos=np.einsum('xr,brfc->bxfc',old_basis.spline(t),old)
            new_pos=np.einsum('xr,brfc->bxfc',basis.spline(t),coef)
            gap=max(np.max(abs(old_pos[:,:,:nm+1]-new_pos[:,:,:nm+1])),np.max(abs(old_pos[:,:,nm+1:]-new_pos[:,:,1+o.modes:1+o.modes+nm])))
            print(json.dumps(dict(stage='actual nested position transfer',parent_archive=C.F.sha(o.warm),sample_transfer_error=float(gap))),flush=True)
    field=Field(parent,basis,coef)
    obs=[];count=0
    for i,bj in enumerate(field.ids):
        trains=[Sector(field,bj,o.rad,o.angles,.223,0.),Sector(field,bj,o.rad+6,o.angles+10,.783,.373)]
        checks=trains+[Sector(field,bj,o.rad+13,o.angles+24,.473,np.pi/3)]
        c=coef[i]
        for step in range(o.steps):
            before=np.stack([g.score(c) for g in checks]);peak=max(before[:,0])
            H=np.zeros((c.size,c.size));rhs=np.zeros(c.size)
            for grid in trains:grid.build(c,H,rhs,1.,peak,o.curvature_weight,o.smooth)
            d=np.sqrt(np.maximum(H.diagonal(),1e-20))
            H/=d[:,None]*d[None,:];H.flat[::len(d)+1]+=1e-10
            delta=(cho_solve(cho_factor(H,check_finite=False),rhs/d,check_finite=False)/d).reshape(c.shape)
            accepted=False
            for alpha in (1,.7,.5,.32,.20,.12,.07,.04,.02,.01):
                candidate=c+alpha*delta
                after=np.stack([g.score(candidate) for g in checks])
                if np.max(after[:,0])<peak-1e-11 and np.max(after[:,1])<max(2.69,np.max(before[:,1])+1e-10):
                    c[:]=candidate;accepted=True;count+=1
                    path=o.out/'field.npz'
                    np.savez(path,c=coef,parent=parent.physical,spans=o.spans,modes=o.modes,
                             input_sources=np.array([C.F.sha(Path(__file__)),C.F.sha(Path(C.__file__)),C.F.sha(Path(P.__file__))]))
                    print(json.dumps(dict(ring=bj,step=step,alpha=alpha,before=before.tolist(),after=after.tolist(),
                          coefficient=hashlib.sha256(coef.tobytes()).hexdigest(),archive=C.F.sha(path))),flush=True);break
            if not accepted:break
    rows=C.observe(field,o.rad+34,o.angles+77,7)
    print(json.dumps(dict(terminal=True,parent=parent.physical,accepted=count,coefficient=hashlib.sha256(coef.tobytes()).hexdigest(),rows=rows)),flush=True)


if __name__=='__main__':main()
