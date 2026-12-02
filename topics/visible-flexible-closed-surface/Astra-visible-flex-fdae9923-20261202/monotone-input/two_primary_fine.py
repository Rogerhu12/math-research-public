"""Nested true time-space positions with physical two-jet constraints, retaining the complete g0."""
import argparse
import hashlib
import math
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import LinearOperator,lsmr
from two_primary_cuffs import Family
from two_primary_time import Nodes,dot

def knots(n,k):
    return np.r_[np.zeros(k+1),np.arange(1,n)/n,np.ones(k+1)]

def nested(x,old,new,k,axis,left,right):
    x=np.moveaxis(x,axis,0)
    z=np.pad(x,[(left,right)]+[(0,0)]*(x.ndim-1))
    sp=BSpline(knots(old,k),z,k)
    assert new%old==0
    for j in range(1,new):
        if j%(new//old):sp=sp.insert_knot(j/new)
    assert np.array_equal(sp.t,knots(new,k)) and np.all(sp.c[:left]==0)
    if right:assert np.all(sp.c[-right:]==0)
    return np.moveaxis(sp.c[left:-right if right else None],0,axis)

def curved(nodes,c,level,top):
    j=[v+nodes.change(c,dy,du) for v,(dy,du) in zip(nodes.env,[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)])]
    _,a,b,aa,ab,bb=j
    E,F,G=dot(a,a),dot(a,b),dot(b,b)
    det=E*G-F*F
    N=np.cross(a,b)/np.sqrt(det)[...,None]
    l,m,n=dot(N,aa),dot(N,ab),dot(N,bb)
    st=F/E;ev=np.sqrt(E);eu=np.sqrt(G-F*st)
    A=l/E;B=(m-st*l)/(ev*eu);D=(n-2*st*m+st*st*l)/(eu*eu)
    den=np.hypot(A-D,2*B);tr=(A+D)/2
    absolute=abs(tr)+den/2
    maxcur=float(absolute.max())
    # Pick distinct radial/phase blocks; include the actual overall peak.
    idx=[]
    for t in range(len(nodes.t)):
        for i in range(0,len(nodes.y),5):
            part=absolute[t,i:i+5]
            k,u=np.unravel_index(part.argmax(),part.shape)
            if part[k,u]>level:idx.append((t,i+k,u))
    idx=sorted(idx,key=lambda x:-absolute[x])[:top]
    shape=nodes.shape
    if not idx:return coo_matrix((0,c.size)).tocsr(),np.zeros(0),maxcur
    rr=[];cc=[];vv=[];rhs=[]
    for row,id in enumerate(idx):
        t,i,u=id
        mat=np.array([[A[id],B[id]],[B[id],D[id]]])
        vals,vec=np.linalg.eigh(mat);ix=np.argmax(abs(vals));k=vals[ix]
        v=vec[:,ix]
        q1=v[1]/eu[id];q0=v[0]/ev[id]-st[id]*q1
        Xq=q0*a[id]+q1*b[id]
        Xqq=q0*q0*aa[id]+2*q0*q1*ab[id]+q1*q1*bb[id]
        da=np.dot(G[id]*a[id]-F[id]*b[id],Xqq)/det[id]
        db=np.dot(E[id]*b[id]-F[id]*a[id],Xqq)/det[id]
        coeff=(-da*N[id]-2*k*q0*Xq,-db*N[id]-2*k*q1*Xq,q0*q0*N[id],2*q0*q1*N[id],q1*q1*N[id])
        active_y=np.flatnonzero(abs(nodes.B[0][i])+abs(nodes.B[1][i])+abs(nodes.B[2][i]))
        active_t=np.flatnonzero(nodes.T[t])
        if not len(active_y) or not len(active_t):continue
        block=np.zeros((len(active_y),shape[2]))
        for vector,(dy,du) in zip(coeff,((1,0),(0,1),(2,0),(1,1),(0,2))):
            au=nodes.A[du][3*u:3*u+3]
            block+=nodes.B[dy][i,active_y,None]*(vector@au)[None,:]
        rowid=len(rhs)
        index=((active_t[:,None,None]*shape[1]+active_y[None,:,None])*shape[2]+np.arange(shape[2])[None,None,:]).ravel()
        data=(np.sign(k)*nodes.T[t,active_t,None,None]*block[None,:,:]).ravel()
        rr.extend(np.full(len(index),rowid));cc.extend(index);vv.extend(data)
        rhs.append(abs(k)-level)
    return coo_matrix((vv,(rr,cc)),shape=(len(rhs),c.size)).tocsr(),np.asarray(rhs),maxcur

def digest(c):
    return hashlib.sha256(c.astype('<f8').tobytes()).hexdigest()

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--start',required=True);p.add_argument('--output',required=True)
    p.add_argument('--spans',type=int,default=48);p.add_argument('--modes',type=int,default=8)
    p.add_argument('--time',type=int,default=12);p.add_argument('--steps',type=int,default=12)
    p.add_argument('--lsmr',type=int,default=140)
    opt=p.parse_args();fam=Family()
    raw=np.load(opt.start);parent=raw['coeff']
    c=nested(parent,int(raw['time']),opt.time,3,0,1,0)
    c=nested(c,int(raw['spans']),opt.spans,5,1,3,3)
    c=np.pad(c,[(0,0),(0,0),(0,6*(opt.modes-int(raw['modes'])))])
    def grid(t,ny,nu,sy,su):
        y=np.unique(np.r_[0.,(np.arange(ny)+sy)/ny,.35,.5,.70,1.])
        u=2*np.pi/3*(np.arange(nu)+su)/nu
        return Nodes(fam,np.asarray(t),y,u,opt.spans,opt.modes,opt.time)
    triplets=[(np.unique(np.r_[(np.arange(13)+.37)/13,.25,.5,.75,1.]),53,23,.37,.13),
        (np.unique(np.r_[(np.arange(11)+.81)/11,0,.125,.25,.5,.75,1.]),79,31,.61,.417),
        (np.unique(np.r_[(np.arange(9)+.19)/9,.25,.5,.75,1.]),101,37,.223,.711),
        ([0,.125,.25,.5,.75,1.],167,47,.719,.223),
        (np.unique(np.r_[(np.arange(23)+.36)/23,.5,1.]),111,39,.171,.587)]
    nodes=[grid(*z) for z in triplets]
    assert c.shape==nodes[0].shape
    def assess(x):
        rows=[];fc=0.
        for n in nodes:
            val=n.state(x)[3];ii=np.unravel_index(val.argmax(),val.shape)
            k,D,ar=n.geometry(x);fc=max(fc,k)
            rows.append((float(val[ii]),k,D,ar,float(n.t[ii[0]]),float(n.y[ii[1]]),float(n.u[ii[2]])))
        return rows,max(x[0] for x in rows),fc
    rows,gram,kmax=assess(c)
    print('nested parent',digest(parent),'embedded',digest(c),'dimensions',c.shape,flush=True)
    for step in range(opt.steps+1):
        print('nested physical step',step,digest(c),'five checks',rows,flush=True)
        if step==opt.steps:break
        # Two staggered complete training grids. Other observations only enter physical cap rows.
        use=[nodes[0],nodes[2 if step%2 else 1]]
        ops=[]
        for n in use:
            A,r=n.jac(c);scale=1/math.sqrt(len(r))
            ops.append((A,r,scale))
        for n in nodes:
            A,r,_=curved(n,c,7.37,75)
            if len(r):ops.append((A,r,.030/math.sqrt(len(r))))
        size=[len(r) for A,r,s in ops];splits=np.cumsum(size)[:-1]
        def mv(dx):return np.concatenate([s*(A@dx) for A,_,s in ops])
        def rm(v):
            out=np.zeros(c.size)
            for vj,(A,_,s) in zip(np.split(v,splits),ops):
                out+=s*(A.rmatvec(vj) if isinstance(A,LinearOperator) else A.T@vj)
            return out
        J=LinearOperator((sum(size),c.size),matvec=mv,rmatvec=rm,dtype=float)
        rhs=np.concatenate([s*r for _,r,s in ops])
        if step==0:
            rng=np.random.default_rng(2103101);v=rng.normal(size=c.size);z=rng.normal(size=J.shape[0])
            l=(J@v)@z;b=v@J.rmatvec(z)
            assert abs(l-b)<1e-10*max(1,abs(l),abs(b))
        done=False
        for damp in (.0015,.009,.035):
            dx=lsmr(J,-rhs,damp=damp,atol=2e-7,btol=2e-7,maxiter=opt.lsmr)[0].reshape(c.shape)
            for h in (1.,.5,.25,.125,.0625,.03125,.015625):
                obs,ng,nk=assess(c+h*dx)
                if ng<gram*(1-2e-7) and nk<=max(7.49,kmax+1e-8):
                    c+=h*dx;rows,gram,kmax=obs,ng,nk;done=True
                    print('nested accepted',h,damp,flush=True);break
            if done:break
        if not done:
            print('no tested signed-two-jet step',flush=True);break
    np.savez(opt.output,coeff=c,spans=opt.spans,modes=opt.modes,time=opt.time)
    print('terminal nested material time peaks',nodes[3].state(c)[3].max(axis=(1,2)),flush=True)

if __name__=='__main__':
    main()
