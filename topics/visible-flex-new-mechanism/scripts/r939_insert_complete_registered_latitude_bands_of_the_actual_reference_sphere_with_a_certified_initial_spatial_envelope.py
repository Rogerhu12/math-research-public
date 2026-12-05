"""Actual reference bands with a spatial diameter gate at the initial endpoint."""
from pathlib import Path

import numpy as np
from scipy.spatial.transform import Rotation

import r939_transfer_the_eleven_layout_spindle_to_complete_meridian_speed_fields_and_test_the_real_transverse_metric as md


mer=md.mer
patch=md.prev.patch
core=md.core
tr=md.tr


class World:
    def __init__(self,cfg):
        self.base=mer.Current(cfg['meridian'])
        self.model=self.base.model
        with np.load('meridian/meridian-position-controls.npz') as a:
            self.knots=a['knots'];self.times=a['times'];self.control=a['controls']
        with np.load('meridian/selected-physical-meridian-fields.npz') as a:
            self.x=a['x'];self.bumps=a['bumps']

    def update(self,t,s,u,y,h,p,n):
        ip=mer.Interpolator(s,u,self.knots,self.control.shape[3])
        f=md.Frame(t,s,u,y,h,p,n,ip,self.times,self.control)
        f.add_bumps(self.bumps)
        return f.change(self.x)

    def read(self,t,s,u):
        y,h,p,n=self.base.read(t,s,u)
        return self.update(t,s,u,y,h,p,n),h,p,n

    def ref(self,t,s,u):
        a,_=self.base.movie.base.chart(t,s,u)
        z=self.model.read(.5,a[0,:,0],a[0,:,1])
        return patch.compose(z,a)


def proper(x,y):
    xc=x.mean(axis=0);yc=y.mean(axis=0)
    u,_,v=np.linalg.svd((y-yc).T@(x-xc))
    sig=np.linalg.det(u@v)
    R=(u*np.array([1.,1.,1. if sig>=0 else -1.]))@v
    if np.linalg.norm(R.T@R-np.eye(3))>2e-12 or np.linalg.det(R)<.99999999999:
        raise ArithmeticError('nonorthogonal reference fit')
    return R,yc-R@xc


def fits(world,cfg,out):
    times=np.array(cfg['times']);bands=np.array(cfg['bands']);angles=np.arange(39)*2*np.pi/39
    centers=[];targets=[]
    for sc,plat,width in bands:
        s,u=np.meshgrid(sc+width*np.array([-.48,-.20,0,.20,.48]),angles,indexing='ij')
        centers.append(s.ravel());targets.append(u.ravel())
    s=np.concatenate(centers);u=np.concatenate(targets);rs=[];bs=[];matches=[]
    for t in times:
        actual=[];reference=[]
        for ids in np.array_split(np.arange(len(s)),int(np.ceil(len(s)/425))):
            actual.append(world.read(t,s[ids],u[ids])[0][0])
            reference.append(world.ref(t,s[ids],u[ids])[0])
        y=np.concatenate(actual).reshape(len(bands),5,-1,3)
        z=np.concatenate(reference).reshape(y.shape)
        R=[];B=[];err=[]
        for yi,zi in zip(y,z):
            for a,b in ((1,4),(0,5)):
                v,w=proper(zi[a:b].reshape(-1,3),yi[a:b].reshape(-1,3))
                if t==.5:v,w=np.eye(3),np.zeros(3)
                R.append(v);B.append(w)
                err.append(float(np.linalg.norm(zi@v.T+w-yi,axis=-1).max()))
        rs.append(R);bs.append(B);matches.append(err)
        np.savez_compressed(out/'fitted-whole-latitude-poses.npz',t=times[:len(rs)],R=rs,b=bs,dist=matches,bands=bands)
    return times,np.array(rs),np.array(bs)


def interpolate(t,poses):
    ts,rs,bs=poses;i=np.clip(np.searchsorted(ts,t,side='right')-1,0,len(ts)-2)
    x=patch.smooth(float((t-ts[i])/(ts[i+1]-ts[i])))
    rel=Rotation.from_matrix(tr(rs[i])@rs[i+1]).as_rotvec()
    R=rs[i]@Rotation.from_rotvec(x*rel).as_matrix()
    return R,(1-x)*bs[i]+x*bs[i+1]


class BandFrame(md.Frame):
    def __init__(self,t,s,u,y,h,p,n,z,cfg,poses):
        self.t=float(t);self.s=s;self.u=u;self.Y=y;self.H=h;self.p=p;self.n=n
        self.P=core.cap.tangent(y);self.C=tr(np.linalg.inv(np.linalg.cholesky(h)))
        R,b=interpolate(t,poses);self.comp=[];self.diagnostics=[]
        center=np.array([2433437,-159725,-75724])/1048576.
        relax=patch.smooth(min(1.,self.t/.30))
        smooth=patch.pose.product
        for k,(sc,plateau,width) in enumerate(cfg['bands']):
            ids=np.flatnonzero(abs(s-sc)<width)
            for j in (2*k,2*k+1):
                if not len(ids) or t==.5:
                    self.comp.append((np.array([],dtype=int),np.zeros((6,0,3))))
                    self.diagnostics.append([len(ids),0,0,0])
                    continue
                Y=y[:,ids];target=z[:,ids]@R[j].T;target[0]+=b[j];delta=target-Y
                x=s[ids]-sc;r=np.zeros((6,len(ids)));r[0]=x*x;r[1]=2*x;r[3]=2.
                loc=patch.taper(r,plateau**2,width**2)
                if relax<1:
                    cy=Y.copy();ct=target.copy();cy[0]-=center;ct[0]-=center
                    g=smooth(patch.taper(patch.square(cy),cfg['ball_flat']**2,cfg['ball_stop']**2),
                             patch.taper(patch.square(ct),cfg['ball_flat']**2,cfg['ball_stop']**2))
                    g*=(1-relax);g[0]+=relax;loc=smooth(loc,g)
                if self.t>0:
                    # A terminal displacement bound follows from this gate, independently of the fitted motions.
                    ramp=patch.smooth(min(1.,self.t/.50))
                    mm=patch.taper(patch.square(delta),cfg['terminal_flat']**2,cfg['terminal_stop']**2)
                    mm*=ramp;mm[0]+=1-ramp;loc=smooth(loc,mm)
                self.comp.append((ids,patch.vector_product(loc,delta)))
                plateau_mask=abs(x)<=plateau
                self.diagnostics.append([int(plateau_mask.sum()),int(np.sum(loc[0]>=1-1e-12)),
                    float(loc[0][plateau_mask].min(initial=1.)),float(np.linalg.norm(delta[0],axis=1).max(initial=0))])
        self.dim=2*len(self.comp)
        # md.Frame.geometry obtains the row width from 12+len(bump).
        self.bump=[None]*(self.dim-12)

    def weights(self):
        return np.array([1-self.t,self.t])

    def directions(self,ids):
        D=np.zeros((self.dim,6,len(ids),3))
        for j,(rows,y) in enumerate(self.comp):
            if not len(rows):continue
            p=np.searchsorted(rows,ids);at=np.flatnonzero((p<len(rows)) & (rows[np.minimum(p,len(rows)-1)]==ids))
            if len(at):
                for k,w in enumerate(self.weights()):
                    D[2*j+k][:,at]=w*y[:,p[at]]
        return D

    def change(self,x):
        y=self.Y.copy();c=x.reshape(-1,2)@self.weights()
        for v,(ids,d) in zip(c,self.comp):
            if v and len(ids):y[:,ids]+=v*d
        return y


def frame(world,cfg,poses,t,s,u,y,H,p,n):
    z=np.zeros_like(y)
    active=np.flatnonzero(np.any(np.stack([abs(s-c)<w for c,_,w in cfg['bands']]),axis=0))
    if t!=.5 and len(active):
        for a in np.array_split(active,int(np.ceil(len(active)/600))):
            z[:,a]=world.ref(t,s[a],u[a])
        if np.max(abs(core.cap.metric(z[:,active])-H[active]))>3e-8:
            raise ValueError('the entire rigid reference patch is not registered in the saved metric')
    return BandFrame(t,s,u,y,H,p,n,z,cfg,poses)
