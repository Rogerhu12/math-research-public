"""Darboux-height and planar-gradient trials on a complete finite waist position."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve

spec = importlib.util.spec_from_file_location('projective',Path(__file__).with_name('3f95_strong_waist_rich_projective_graph_family.py'))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
G = R.P.G
dot = R.dot
ORDERS = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def modes(n):
    return np.array([0]+[s*k for k in n for s in (1,-1)],dtype=int)


def matrix_basis(b,ks,r,rx,rxx,u,h):
    bx = [b.basis(r,i) for i in range(3)]
    bx = [bx[0],rx[:,None]*bx[1],rx[:,None]**2*bx[2]+rxx[:,None]*bx[1]]
    bu = [G.harmonic(u-h,ks,i) for i in range(3)]
    return [np.einsum('ir,uk->iurk',bx[i],bu[j],optimize=True).reshape(len(r)*len(u),-1) for i,j in ORDERS]


class Family:
    def __init__(self,base,cz,ch,spans,degree,lo,hi):
        self.previous=base
        self.original=base.original
        self.m=base.m
        self.native=self.original
        self.b=G.Radial(lo,hi,spans)
        self.kz=modes(range(3,3*degree+1,3))
        self.kh=modes([k for k in range(1,3*degree+2) if k%3])
        if cz.shape!=(2,spans-1,len(self.kz)) or ch.shape!=(2,2,spans-1,len(self.kh)):
            raise ValueError('invalid physical coefficients')
        if not np.isfinite(cz).all() or not np.isfinite(ch).all():
            raise ValueError('nonfinite coefficients')
        self.cz,self.ch=cz,ch
        self.degree=degree
        self.spans=spans
        # The position is identically zero on a neighborhood of the outer equator;
        # the native radius need not remain monotone beyond the short return.
        if not max(1.02,base.previous.previous.base.cap)<lo<self.m.rf<hi<min(self.original._data(j,np.array([.5]))[0][0] for j in (0,5)):
            raise ValueError('support is not inside the common two-chart annulus')

    def support(self,j,x):
        r=self.original._data(j,x)[0]
        return (r>self.b.left)&(r<self.b.right)&(((1-x if j==0 else x)<.5) if j in (0,5) else True)

    def tables(self,j,x,u,h):
        dat=self.original._data(j,x)
        return [matrix_basis(self.b,k,dat[0],dat[4],dat[8],u,h) for k in (self.kz,self.kh)]

    def six(self,j,x,u,h=0.):
        x=np.asarray(x,dtype=float);u=np.asarray(u,dtype=float)
        y=self.previous.six(j,x,u,h).copy()
        if j not in (0,1,4,5):return y
        idx=np.flatnonzero(self.support(j,x))
        side=int(j>=3)
        c,s=np.cos(h),np.sin(h)
        for ids in np.array_split(idx,max(1,(len(idx)+9)//10)):
            if not len(ids):continue
            zz,hh=self.tables(j,x[ids],u,h)
            for a in range(6):
                ch=hh[a]@self.ch[side].reshape(2,-1).T
                f=np.column_stack([c*ch[:,0]-s*ch[:,1],s*ch[:,0]+c*ch[:,1],zz[a]@self.cz[side].ravel()])
                y[a,ids]+=f.reshape(len(ids),len(u),3)
        return y

    def jets(self,j,x,u,h=0.):return np.moveaxis(self.six(j,x,u,h),0,-2)


def load_family(position,reference,overlay,height,ray,correction):
    base=R.load_family(position,reference,overlay,height,ray)
    with np.load(correction,allow_pickle=False) as z:
        if str(z['parent'])!=base.physical or str(z['target'])!=base.original.metric_id or str(z['source'])!=R.C.F.sha(Path(__file__)):
            raise ValueError('different Darboux position operands')
        f=Family(base,z['cz'],z['ch'],int(z['spans']),int(z['degree']),float(z['lo']),float(z['hi']))
    f.identity=dict(parent=base.physical,target=f.original.metric_id,source=R.C.F.sha(Path(__file__)),archive=R.C.F.sha(correction))
    f.physical=hashlib.sha256(json.dumps(f.identity,sort_keys=True).encode()).hexdigest()
    return f


def residual(g,gamma,K,z):
    inv=np.linalg.inv(g);det=np.linalg.det(g)
    grad=z[1:3].T
    up=np.einsum('nij,nj->ni',inv,grad)
    H=z[3:].T-np.einsum('nij,nj->ni',gamma,grad)
    l,m,n=H.T
    return (l*n-m*m)/det-K*(1-np.sum(grad*up,axis=1)),H,up


def height_jac(g,gamma,K,z,B):
    val,H,up=residual(g,gamma,K,z)
    a,b,c=H.T
    cols=[B[k+3]-gamma[:,k,0,None]*B[1]-gamma[:,k,1,None]*B[2] for k in range(3)]
    j=(c[:,None]*cols[0]-2*b[:,None]*cols[1]+a[:,None]*cols[2])/np.linalg.det(g)[:,None]
    j+=2*K[:,None]*(up[:,0,None]*B[1]+up[:,1,None]*B[2])
    return val,j


def fixture():
    rng=np.random.default_rng(2231);nodes=27
    x,y=rng.uniform(-.7,.7,(2,nodes))
    zero=np.zeros(nodes);one=np.ones(nodes)
    z=np.stack((.2*x*x+.3*y*y+.07*x*y,.4*x+.07*y,.6*y+.07*x,.4*one,.07*one,.6*one))
    tang=np.stack((np.stack((one,.17*one,z[1]),1),np.stack((.11*one,one,z[2]),1)),1)
    acc=np.stack([np.stack((zero,zero,v),1) for v in z[3:]],1)
    g=tang@tang.swapaxes(1,2)
    gamma=(acc@tang.swapaxes(1,2))@np.linalg.inv(g)
    nn=np.cross(tang[:,0],tang[:,1]);nn/=np.linalg.norm(nn,axis=1)[:,None]
    a,b,c=np.einsum('nij,nj->in',acc,nn)
    K=(a*c-b*b)/np.linalg.det(g)
    B=rng.normal(size=(6,nodes,8))
    z[2]+=.016;x0,J=height_jac(g,gamma,K,z,B)
    v=rng.normal(size=8);h=1e-5;dv=B@v
    fd=(residual(g,gamma,K,z+h*dv)[0]-residual(g,gamma,K,z-h*dv)[0])/(2*h)
    z[2]-=.016;exact=residual(g,gamma,K,z)[0]
    err=float(np.max(abs(fd-J@v)))
    if err>1e-8 or max(abs(exact))>1e-13:raise ArithmeticError((err,exact))
    return dict(nonorthogonal_graph=float(max(abs(exact))),height_differential=err)


class Grid:
    def __init__(self,f,side,rad,ang,off):
        self.side=side;pieces=[]
        us=2*np.pi*(np.arange(ang)+off)/ang
        self.h=.39*off
        for j in ((0,1) if not side else (4,5)):
            x=np.unique(np.r_[np.linspace(0,1,rad+1),(np.arange(rad)+off)/rad,.025,.975])
            x=x[f.support(j,x)]
            if not len(x):continue
            z0=f.previous.six(j,x,us,self.h).reshape(6,-1,3)
            c,s=np.cos(self.h),np.sin(self.h)
            # Coordinates, all six jets and the finite two-component corrections
            # use the same fixed co-rotating Cartesian frame.
            z0=z0@np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])
            g,ga,k=f.original.geometry(j,x,us)
            bz,bh=f.tables(j,x,us,self.h)
            pieces.append((z0,g.reshape(-1,2,2),ga.reshape(-1,3,2),k.ravel(),bz,bh,np.full(k.size,1. if j in (0,5) else -1.)))
        self.seed=np.concatenate([p[0] for p in pieces],axis=1)
        self.g,self.ga,self.k=[np.concatenate([p[i] for p in pieces]) for i in (1,2,3)]
        self.bz,self.bh=[[np.concatenate([p[i][a] for p in pieces]) for a in range(6)] for i in (4,5)]
        self.sig=np.concatenate([p[6] for p in pieces])
        self.inv=np.linalg.inv(np.linalg.cholesky(self.g))

    def state(self,z,h):
        p=self.seed.copy();p[:,:,2]+=np.stack([A@z for A in self.bz])
        p[:,:,:2]+=np.stack([A@h for A in self.bh])
        V=p[1:3].transpose(1,0,2);white=self.inv@V
        defect=np.linalg.eigvalsh(white@white.swapaxes(1,2)-np.eye(2))
        contact=np.max(abs(defect),axis=1)
        n=np.cross(V[:,0],V[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
        a,b,c=np.einsum('anq,nq->an',p[3:],n)
        II=np.stack((np.stack((a,b),axis=1),np.stack((b,c),axis=1)),axis=1)
        I=V@V.swapaxes(1,2)
        U=np.linalg.inv(np.linalg.cholesky(I))
        peak_K=float(np.max(abs(np.linalg.eigvalsh(U@II@U.swapaxes(1,2)))))
        signed=np.linalg.eigvalsh(self.sig[:,None,None]*(self.inv@II@self.inv.swapaxes(1,2)))
        pos=self.k>1e-7
        mindef=float(np.min(signed[pos,0])) if np.any(pos) else 1e9
        ma,H,up=residual(self.g,self.ga,self.k,p[:,:,2])
        a,b,c=H.T
        HH=np.stack((np.stack((a,b),axis=1),np.stack((b,c),axis=1)),axis=1)
        sign=self.sig*np.sign(n[:,2])
        signed_H=np.linalg.eigvalsh(sign[:,None,None]*(self.inv@HH@self.inv.swapaxes(1,2)))
        derivative_gap=1-np.sum(up*p[1:3,:,2].T,axis=1)
        return p,contact,dict(peak=float(contact.max()),K=peak_K,elliptic_min=mindef,
            projected_metric_gap=float(derivative_gap.min()),elliptic_height_min=float(signed_H[pos,0].min()) if np.any(pos) else None,
            elliptic_height_sign_failures=int(np.count_nonzero(signed_H[pos,0]<=0)),
            darboux_max=float(max(abs(ma))),darboux_rms=float(np.sqrt(np.mean(ma**2))))

    def height_system(self,p):
        r,J=height_jac(self.g,self.ga,self.k,p[:,:,2],self.bz)
        weight=.25+.75*np.minimum(1.,abs(r)/max(1e-14,max(abs(r))))**2
        return J.T@(weight[:,None]*J),-J.T@(weight*r)

    def planar_system(self,p,contact,dz):
        grad=p[1:3,:,2].T+np.column_stack((self.bz[1]@dz,self.bz[2]@dz))
        w=np.einsum('nij,nj->ni',self.inv,grad)
        hh=np.eye(2)-w[:,:,None]*w[:,None,:]
        ev,q=np.linalg.eigh(hh)
        if ev.min()<=1e-7:raise ValueError('frozen height gradient makes planar target singular')
        root=(q*np.sqrt(ev)[:,None,:])@q.swapaxes(1,2)
        A=self.inv@p[1:3,:,:2].transpose(1,0,2)
        left,_,right=np.linalg.svd(root@A,full_matrices=False)
        target=root@(left@right)-A
        D=self.inv@np.stack(self.bh[1:3],axis=1)
        w=.035+.965*(contact/max(1e-15,contact.max()))**3
        X=D.reshape(-1,D.shape[-1]);ww=np.repeat(w,2)
        return X.T@(ww[:,None]*X),X.T@(ww[:,None]*target.reshape(-1,2))


def solve_linear(systems,damping):
    H=sum(a for a,b in systems);rhs=sum(b for a,b in systems)
    scales=1/np.sqrt(np.maximum(H.diagonal(),1e-14*max(1.,H.diagonal().max())))
    norm=scales[:,None]*H*scales[None,:]
    norm.flat[::len(norm)+1]+=damping
    fac=cho_factor(norm,lower=True,check_finite=False)
    if rhs.ndim==1:return scales*cho_solve(fac,scales*rhs)
    return scales[:,None]*cho_solve(fac,scales[:,None]*rhs)


def main():
    pa=argparse.ArgumentParser()
    for k in ('position','reference','overlay','height','ray','out'):
        pa.add_argument(k,type=Path,nargs='?')
    pa.add_argument('--fixture',action='store_true')
    pa.add_argument('--spans',type=int,default=12);pa.add_argument('--degree',type=int,default=3)
    pa.add_argument('--rad',type=int,default=79);pa.add_argument('--angles',type=int,default=43)
    pa.add_argument('--steps',type=int,default=5);pa.add_argument('--lo',type=float,default=1.071);pa.add_argument('--hi',type=float,default=1.50)
    o=pa.parse_args()
    if o.fixture:
        print(json.dumps(fixture()),flush=True)
        if o.position is None:return
    if None in (o.position,o.reference,o.overlay,o.height,o.ray,o.out):pa.error('all six physical paths required')
    base=R.load_family(o.position,o.reference,o.overlay,o.height,o.ray)
    z=np.zeros((2,o.spans-1,1+2*o.degree))
    h=np.zeros((2,2,o.spans-1,1+2*len([k for k in range(1,3*o.degree+2) if k%3])))
    f=Family(base,z,h,o.spans,o.degree,o.lo,o.hi)
    def save():
        tmp=o.out.with_suffix('.tmp.npz')
        np.savez(tmp,cz=f.cz,ch=f.ch,spans=o.spans,degree=o.degree,lo=o.lo,hi=o.hi,
            source=R.C.F.sha(Path(__file__)),parent=base.physical,target=f.original.metric_id)
        tmp.replace(o.out)
    save()
    for side in (0,1):
        grids=[Grid(f,side,o.rad+i*14,o.angles+i*10,v) for i,v in enumerate((.179,.633))]
        z=f.cz[side].ravel();h=f.ch[side].reshape(2,-1).T
        for step in range(o.steps):
            parents=[g.state(z,h) for g in grids];old=[r[2] for r in parents]
            dz=solve_linear([g.height_system(p) for g,(p,_,_) in zip(grids,parents)],3e-5)
            best=None
            for hs in (0.,.08,.3,.7,1.):
                change=hs*dz
                try:dh=solve_linear([g.planar_system(p,q,change) for g,(p,q,_) in zip(grids,parents)],2e-6)
                except ValueError:continue
                for a in (1.,.6,.3,.15,.065,.025):
                    rows=[g.state(z+a*change,h+a*dh)[2] for g in grids]
                    if not all(v['peak']<u['peak']*(1-1e-6) and v['K']<2.68 and v['elliptic_min']>min(.001,u['elliptic_min']*.5) and v['elliptic_min']>0 for u,v in zip(old,rows)):continue
                    score=max(v['peak'] for v in rows)
                    if best is None or score<best[0]:best=score,a,hs,change,dh,rows
            if best is None:
                print(json.dumps(dict(side=side,stopped=step+1,old=old)),flush=True);break
            _,a,hs,change,dh,rows=best
            z+=a*change;h+=a*dh;save()
            print(json.dumps(dict(side=side,accepted=step+1,scale=a,height_scale=hs,old=old,new=rows,archive=R.C.F.sha(o.out))),flush=True)
    field=load_family(o.position,o.reference,o.overlay,o.height,o.ray,o.out)
    print(json.dumps(dict(physical=field.physical,identity=field.identity,independent=R.C.observe(field,153,143,7))),flush=True)


if __name__=='__main__':main()
