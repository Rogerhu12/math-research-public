"""Simultaneous variation of the reference immersion and all compared immersions on their original coordinates."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
import r939_change_the_full_arm_pose_at_fixed_pole_distance_and_fit_the_true_metric_after_two_material_coordinate_changes as joint


old=joint.old
mod=joint.mod
MATS=np.stack([np.diag(v) for v in np.eye(3)]+[(np.outer(np.eye(3)[i],np.eye(3)[j])+
                      np.outer(np.eye(3)[j],np.eye(3)[i]))/np.sqrt(2) for i,j in [(0,1),(0,2),(1,2)]])


def time(t):
    return np.array([(1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3])


def multiply(a,b):
    return np.stack([sum(m*a[k,:,None]*b[l] for k,l,m in row) for row in old.TERMS])


def hotspots(block,tref,count,radii):
    ref=block.reference(tref)
    peaks=np.zeros(len(block.s))
    for j in block.j:
        e=mod.read(j[None],ref)[1][0]
        peaks=np.maximum(peaks,abs(e-1).max(axis=-1))
    order=np.argsort(peaks)[::-1]
    loc=[]
    x=block.j[:,0]
    # Physical centers follow a single prescribed spline from this one initial grid.
    # Reusing them unchanged on all other layouts keeps the actual trial shape identical.
    for i in order:
        if abs(block.s[i])>block.bound-.17:continue
        if any(np.mean(np.linalg.norm(x[:,i]-x[:,k],axis=1))<.73 for k in loc):continue
        loc.append(i)
        if len(loc)==count:break
    if len(loc)<count:raise ValueError('too few distinct support centers')
    widths=np.array([radii[i%len(radii)] for i in range(count)])
    return dict(times=block.ts.copy(),centers=x[:,loc].copy(),widths=widths,
                native_labels=np.column_stack([block.s[loc],block.u[loc]]),old_peaks=peaks[loc])


class Moves(joint.ChordMoves):
    def __init__(self,S,s,u,nrad,degree,data):
        super().__init__(S,s,u,nrad,degree)
        self.origin_m=self.m;self.time=time;self.width=data['widths']
        self.spl=CubicSpline(data['times'],data['centers'],axis=0,bc_type='natural')
        self.m+=9*len(self.width)
        phase=(self.bound-abs(s))/.39
        v=np.clip(phase,0,1);d=-np.sign(s)/.39
        self.hard=np.stack([v**3*(10-15*v+6*v*v),30*v*v*(1-v)**2*d,0*s,
                            60*v*(1-v)*(1-2*v)*d*d,0*s,0*s])
        self.tau=0.

    def pieces(self,j,poles):
        super().pieces(j,poles)
        self.j=j
        self.centers=self.spl(self.tau)

    def part(self,ids,k):
        rad=self.width[k]
        y=self.j[:,ids].copy()
        y[0]-=self.centers[k]
        take=np.flatnonzero((np.sum(y[0]*y[0],axis=-1)<rad*rad)&(self.hard[0,ids]>0))
        if not len(take):
            return take,None,None
        y=y[:,take]
        x,ds,du,dss,dsu,duu=y
        D=lambda a,b:np.einsum('ij,ij->i',a,b)
        z=D(x,x)/rad**2
        zs,zu=2*D(x,ds)/rad**2,2*D(x,du)/rad**2
        zss=2*(D(ds,ds)+D(x,dss))/rad**2
        zsu=2*(D(ds,du)+D(x,dsu))/rad**2
        zuu=2*(D(du,du)+D(x,duu))/rad**2
        a=1-z;d=-4*a**3;dd=12*a*a
        chi=np.stack([a**4,d*zs,d*zu,dd*zs*zs+d*zss,dd*zs*zu+d*zsu,dd*zu*zu+d*zuu])
        w=multiply(self.hard[:,ids[take]],chi[:,:,None])[:,:,0]
        return take,w,multiply(w,y)

    def columns(self,ids):
        full=self.m;self.m=self.origin_m
        try:P=super().columns(ids)
        finally:self.m=full
        A=np.zeros((6,len(ids),self.m,3))
        A[:,:,:self.origin_m]=P
        for k,rad in enumerate(self.width):
            idx,w,y=self.part(ids,k)
            if not len(idx):continue
            l=self.origin_m+9*k
            A[:,idx,l:l+6,:]=np.einsum('pni,kji->pnkj',y,MATS)
            A[:,idx,l+6:l+9,:]=rad*w[:,:,None,None]*np.eye(3)[None,None]
        return A

    def move(self,j,p,n,t,controls):
        self.tau=t
        Y,p1,n1=super().move(j,p,n,t,controls[:,:self.origin_m])
        # The new local fields and the whole-arm fields are added at the identical parent world.
        self.pieces(j,p)
        c=(time(t)@controls[:,self.origin_m:]).reshape(-1,9)
        ids=np.arange(len(self.params))
        for k,rad in enumerate(self.width):
            idx,w,wy=self.part(ids,k)
            if not len(idx):continue
            A=np.einsum('k,kji->ji',c[k,:6],MATS)
            Y[:,idx]+=wy@A.T+rad*w[:,:,None]*c[k,6:]
        return Y,p1,n1


class Block:
    def __init__(self,z,cfg,skip):
        self.s=z['s'];self.u=z['u'];self.ts=z['times'][::skip];self.j=z['world'][::skip].copy()
        self.p=z['poles'][::skip].copy();self.n=z['pole_normals'][::skip].copy()
        self.S=mod.native.b.A/mod.native.b.el.CAP_RAD
        self.bound=mod.native.b.POLE-.70*self.S
        self.cfg=cfg

    def reference(self,tref):
        hits=np.flatnonzero(np.isclose(self.ts,tref,atol=1e-12,rtol=0))
        if len(hits)!=1:raise ValueError(('reference time not in grid',tref,self.ts))
        return mod.metrics(self.j[hits[0]:hits[0]+1])[0]

    def init_moves(self,data):
        args=(self.cfg['radial_pieces'],self.cfg['angular_degree'],data)
        self.body=Moves(self.S,self.s,self.u,*args)
        pc=mod.native.b.POLE
        self.aug=Moves(self.S,np.r_[self.s,-pc,pc],np.r_[self.u,0.,0.],*args)
        self.anc=Moves(self.S,np.r_[self.s,-pc,pc],np.r_[self.u,0.,0.],*args)

    def rows(self,tref):
        cfg=self.cfg;cuts=cfg['cuts'];r=cfg['target_reach'];g=self.reference(tref)
        root=np.argmin(abs(self.ts-tref));j0=self.j[root];p0=self.p[root]
        jext=old.augment(j0,p0,self.n[root])
        self.anc.tau=tref;self.anc.pieces(jext,p0)
        rows=[];vals=[];codes=[]
        for j,p,n,t in zip(self.j,self.p,self.n,self.ts):
            self.aug.tau=t
            A,b,k,_=old.frame_rows(j,g,self.aug,p,n,t,r,cuts)
            _,e,Q=mod.read(j[None],g);e=e[0];Q=Q[0]
            sub=[]
            for a in [0,1]:
                sg=2*a-1
                idx=old.top(sg*(e[:,a]-1),cuts[0])
                v=Q[idx,:,a];lam=e[idx,a]
                Z=self.anc.columns(idx)
                dP=v[:,0,None,None]*Z[1]+v[:,1,None,None]*Z[2]
                direction=v[:,0,None]*j0[1,idx]+v[:,1,None]*j0[2,idx]
                dg=-2*sg*lam[:,None]*np.einsum('nma,na->nm',dP,direction)
                moving=self.aug.columns(idx)
                dV=v[:,0,None,None]*moving[1]+v[:,1,None,None]*moving[2]
                V=v[:,0,None]*j[1,idx]+v[:,1,None]*j[2,idx]
                current=2*sg*np.einsum('nma,na->nm',dV,V)
                sub.append((time(t)[None,:,None]*current[:,None,:]+time(tref)[None,:,None]*dg[:,None,:]).reshape(len(idx),-1))
            A[k==0]=np.vstack(sub)
            if abs(t-tref)<1e-12:
                # Here H_t is exactly G at every finite step in every tangent direction.
                A[k==0]=0.;b[k==0]=0.
            q,f=joint.remote(j,p,n,self.aug,t,r,cuts[2]//2)
            A=np.vstack([A,q]);b=np.r_[b,f];k=np.r_[k,np.full(len(f),3)]
            if t==0:
                y,d=joint.diameter_rows(j,p,n,self.aug,t,25)
                A=np.vstack([A,y]);b=np.r_[b,d];k=np.r_[k,np.full(len(d),4)]
            rows.append(A);vals.append(b);codes.append(k)
        return np.vstack(rows),np.concatenate(vals),np.concatenate(codes)

    def trial(self,c):
        y=[self.body.move(j,p,n,t,c) for j,p,n,t in zip(self.j,self.p,self.n,self.ts)]
        return tuple(np.stack([x[k] for x in y]) for k in range(3))

    def evaluate(self,state,tref):
        J,p,n=state;i=np.argmin(abs(self.ts-tref));g=mod.metrics(J[i:i+1])[0]
        h,e,_=mod.read(J,g)
        return dict(metric=h,actual_reference_time=float(self.ts[i]),geometry=mod.geometry(J,list(zip(p,n))),
                    balls=joint.sphere_fixed_radius(J,p,n,self.cfg['target_reach']),
                    hard=float(abs(mod.metrics(J)[:,abs(self.s)>self.bound+.08]-g[abs(self.s)>self.bound+.08]).max()))

    def accept(self,x):self.j,self.p,self.n=x
