"""Combine the metric distance, oriented rolling-ball, and two endpoint-turn conditions on real failed material sites."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
import r939_refit_the_eleven_actual_screw_cap_parameters_against_every_saved_tapered_shoulder_front_and_both_normal_ball_orders_at_four_times as pose
import r939_taper_the_positive_spectral_factors_of_the_moving_equal_perimeter_waist_before_propagating_the_complete_repaired_shoulder_metric as spec

r=.29627
initial_reach=.29788
ratio=(1.000001/.999999)**.5
S=np.array([1,1,-1])
TAU=2*np.pi
dot=lambda a,b:np.sum(a*b,axis=-1)
unit=lambda a:a/np.maximum(1.e-15,np.linalg.norm(a,axis=-1))[...,None]


def actual_data(a,c):
    with np.load(a.input/'saved_reference'/'clean-reference-1.npz') as ar:
        x=ar['x'];u=ar['u'][::4];W=spec.warp(ar['W'][:,:,::4])
    X=W[0];N=unit(np.cross(W[2],W[1]))
    X=np.r_[X.reshape(-1,3),(X*S).reshape(-1,3)]
    N=np.r_[N.reshape(-1,3),(N*S).reshape(-1,3)]
    tree=cKDTree(X);d,j=tree.query(X,k=60);i=np.broadcast_to(np.arange(len(X))[:,None],j.shape)
    ok=(i!=j)&(d+2.e-7<2*initial_reach)
    # Every edge supplies a feasible intrinsic path on the same certified initial sphere.
    edge=2*initial_reach*np.arcsin((d[ok]+2.e-7)/(2*initial_reach))
    lo=np.minimum(i[ok],j[ok]);hi=np.maximum(i[ok],j[ok])
    code=lo*len(X)+hi;ix=np.unique(code,return_index=True)[1]
    graph=sparse.csr_matrix((np.r_[edge[ix],edge[ix]],(np.r_[lo[ix],hi[ix]],np.r_[hi[ix],lo[ix]])),shape=(len(X),len(X)))
    native=spec.cv.v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    wide=spec.cv.v.yaw.receiver.old.ports.world.Wide(native,2);ref=spec.Reference(wide)
    curve=spec.fit_factor(wide,[1,2,3,4,3,2,1])[0];fields={}
    XX,UU=np.meshgrid(x,u,indexing='ij')
    for meta in c['shoulder_refinement']['controls']:
        with np.load(a.input/'spectral_parent'/meta['name']) as z:ss,grid,C,t=z['s'],z['u'],z['controls'],float(z['t'])
        gr=spec.gc.evaluate(ref,curve,t,spec.integ.Harmonic(grid),ss,C,np.clip(ss[-1]+1.24*x,0.,ss[-1]),u)[1]
        Y=gr[0];M=unit(np.cross(gr[2],gr[1]))
        q=np.array(c['gram']['pose']);top=x>=1.-1.e-13;ar=.83+(1.-XX[top])*1.24/pose.S
        h=pose.prior.cap.sphere(ar.ravel(),UU[top].ravel());nodes,w=np.polynomial.legendre.leggauss(40)
        cap,n=pose.cap_points(h,q,t,((nodes+1)/2,w/2))
        Y[top]=cap.reshape(Y[top].shape);M[top]=n.reshape(M[top].shape)
        fields[t]=(np.r_[Y.reshape(-1,3),(Y*S).reshape(-1,3)],np.r_[M.reshape(-1,3),(M*S).reshape(-1,3)])
    return x,u,X,N,graph,fields


def loss(p,c):
    q=np.minimum(abs(p),1-1.e-9);a=np.arcsin(q);root=np.sqrt(1-q*q)
    small=a<=c;c=np.minimum(np.pi/2,c)
    L=np.where(small,a-q,c-q*(1-np.cos(c))-root*np.sin(c))
    slope=np.where(small,1/root-1.,q*np.sin(c)/root-(1-np.cos(c)))*np.sign(p)
    return L,slope


class Necessary:
    def __init__(self,xf,nf,U,Y,H,nfree):
        self.nfree=nfree;self.dim=3+2*nfree;self.ix,self.jx=np.triu_indices(self.dim)
        num=len(xf);fr=np.arange(nfree);I,J=np.triu_indices(num,1);keep=I<nfree
        self.i=I[keep];self.j=J[keep];i,j=self.i,self.j
        pos=np.zeros((num,self.dim));normal=np.zeros_like(pos)
        origin=np.mean(Y,axis=0)
        pos[nfree:,:3]=Y-origin;normal[nfree:,:3]=H
        pos[fr,3+2*fr]=1.;normal[fr,4+2*fr]=1.
        self.pos=pos;self.normal=normal
        self.D=pos[j]-pos[i];self.Ni=normal[i];self.Nj=normal[j]
        self.U=ratio*U[i,j]
        if not np.all(np.isfinite(self.U)):raise ArithmeticError('Initial path graph disconnected')
        # A true initial chord, including safe sampled padding. Both ends of
        # the initial shortest path lie in their known tangent planes.
        initial=xf[j]-xf[i];w=unit(initial);d0=np.maximum(0.,np.linalg.norm(initial,axis=1)-4.e-7)
        ai=loss(dot(w,nf[i]),d0/(2*initial_reach))[0];aj=loss(dot(w,nf[j]),d0/(2*initial_reach))[0]
        Dmin=d0+initial_reach*(ai+aj)-4.e-7
        l=2*r*np.sin(np.minimum(np.pi/2,np.maximum(0.,Dmin)/(2*r*ratio)))
        d2=self.product(self.D,self.D)
        self.blocks=[];self.right=[]
        self.add(d2,l*l);self.add(-d2,-self.U**2)
        for n in (self.Ni,self.Nj):
            a=2*r*self.product(self.D,n)
            self.add(d2-a,0.);self.add(d2+a,0.)
        for s in (-1,1):
            v=self.D+s*r*(self.Ni+self.Nj)
            self.add(self.product(v,v),4*r*r)
        n=self.Ni-self.Nj
        self.add(-self.product(n,n),-4*np.sin(np.minimum(np.pi/2,self.U/(2*r)))**2)
        # Entrywise bounds follow from positive semidefiniteness and the
        # upper distance from every free point to every fixed anchor.
        Xmax=np.min(U[:nfree,nfree:]*ratio+np.linalg.norm(Y-origin,axis=1),axis=1)+1.e-5
        M=np.ones(self.dim);M[3::2]=Xmax
        bound=M[self.ix]*M[self.jx];self.bounds=list(zip(-bound,bound))
        for m,(a,b) in enumerate(zip(self.ix,self.jx)):
            if b<3:self.bounds[m]=(float(a==b),float(a==b))
            elif a==b and a>=3 and a%2==0:self.bounds[m]=(1.,1.)
            elif a==b:self.bounds[m]=(0.,bound[m])
        self.bounds.append((0.,None))
        self.origin=origin

    def product(self,a,b):
        v=a[:,self.ix]*b[:,self.jx];w=a[:,self.jx]*b[:,self.ix]
        return v+w*(self.ix!=self.jx)

    def add(self,A,b):
        self.blocks.append(sparse.csr_matrix(A));self.right.append(np.broadcast_to(b,(len(A),)).copy())

    def separate(self,G,limit=48):
        # Each saved direction is a fixed Euclidean unit vector for its new cut.
        D=(self.D@G)[:,:3];N=(self.Ni@G)[:,:3];M=(self.Nj@G)[:,:3]
        e=unit(D);c=self.U/(2*r)
        best=np.full(len(c),-np.inf);bw=e.copy()
        for w in (e,unit(e+.35*np.sign(dot(e,N))[:,None]*N),unit(e+.35*np.sign(dot(e,M))[:,None]*M)):
            for it in range(3):
                f,fp=loss(dot(w,N),c);g,gp=loss(dot(w,M),c)
                gap=dot(w,D)+r*(f+g)-self.U
                update=gap>best;best=np.where(update,gap,best);bw=np.where(update[:,None],w,bw)
                v=D+r*(fp[:,None]*N+gp[:,None]*M);w=unit(w+.17*(v-dot(w,v)[:,None]*w))
        ids=np.argsort(-best)[:limit];ids=ids[best[ids]>1.e-7]
        if len(ids):
            w=bw[ids];v=np.zeros((len(ids),self.dim));v[:,:3]=w
            p=np.clip(dot(w,N[ids]),-1+1.e-9,1-1.e-9);q=np.clip(dot(w,M[ids]),-1+1.e-9,1-1.e-9)
            f,fp=loss(p,c[ids]);g,gp=loss(q,c[ids])
            V=-self.D[ids]-r*(fp[:,None]*self.Ni[ids]+gp[:,None]*self.Nj[ids])
            self.add(self.product(v,V),-self.U[ids]+r*(f-fp*p+g-gp*q))
        return float(best.max()),len(ids)

    def solve(self,max_rounds):
        n=len(self.ix);c=np.zeros(n+1);c[-1]=1.;history=[]
        for k in range(max_rounds):
            A=sparse.vstack(self.blocks,format='csr');b=np.concatenate(self.right)
            # Positive slack relaxes each inequality. Valid rank-three data have slack zero.
            J=sparse.hstack((-A,-np.ones((len(b),1))),format='csr')
            fit=linprog(c,A_ub=J,b_ub=-b,bounds=self.bounds,method='highs')
            if not fit.success:raise ArithmeticError(('joint Gram LP',fit.message))
            v=fit.x[:n];G=np.zeros((self.dim,self.dim));G[self.ix,self.jx]=v;G[self.jx,self.ix]=v
            eig,V=np.linalg.eigh(G)
            arcs,nc=self.separate(G)
            bad=np.flatnonzero(eig<-1.e-6)
            if len(bad):
                z=V[:,bad].T;self.add(self.product(z,z),0.)
            history.append(dict(round=k,slack=float(fit.x[-1]),min_eigen=float(eig[0]),worst_turn=arcs,
                                psd_cuts=len(bad),angle_cuts=nc,rows=len(b)))
            if fit.x[-1]>5.e-5 or (not len(bad) and not nc):break
        dynamic=float(max(0.,np.max(b-A@v)))
        return G,history,dict(numeric_slack=float(fit.x[-1]),rechecked_linear=dynamic,min_eigen=float(eig[0]),
                              initial_point=3,dimension=self.dim,free_points=self.nfree,hard_points=len(self.pos)-self.nfree)


def select(x,u,W,t,record):
    # Search patches are centered at the two measured free contacts, or at
    # the most strongly bent free point of the actual four-time physical fit.
    nx=len(x);nu=len(u);n=nx*nu
    lo=np.flatnonzero(x<=1.e-13);hi=np.flatnonzero(x>=1-1.e-13)
    def site(a,b):
        return int(np.argmin(abs(x-a))*nu+np.argmin(abs(np.exp(1j*u)-np.exp(1j*b))))
    T=W[1:3].transpose(1,2,0,3);C=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
    N=unit(np.cross(W[2],W[1]));H=np.einsum('knmj,nmj->nmk',W[3:],N)[:,:,[0,1,1,2]].reshape(nx,-1,2,2)
    curv=np.max(abs(np.linalg.eigvalsh(C@H@C.swapaxes(-1,-2))),axis=-1)
    curv[(x<=0)|(x>=1)]=0.
    r0,a0=np.unravel_index(curv.argmax(),curv.shape)
    sites=[record[0],record[1],[x[r0],u[a0],x[r0],u[a0]+.21]]
    for d in sites:
        left=site(d[0],d[1]);right=site(d[2],d[3])
        i0,j0=divmod(left,nu);i1,j1=divmod(right,nu)
        fi=set()
        for i,j in ((i0,j0),(i1,j1)):
            if not(0<x[i]<1):continue
            for di,dj in ((0,0),(0,2),(-2,0),(2,-1)):
                a=min(hi[0]-1,max(lo[-1]+1,i+di));fi.add(a*nu+(j+dj)%nu)
        if not fi:continue
        ph=set()
        for j in (j0,j1):
            for h in (-5,-3,-1,0,1,3,5,nu//2):ph.add((j+h)%nu)
        for j in range(0,nu,nu//8):ph.add(j)
        hard=[]
        for j in sorted(ph):
            for i in (lo[-1],np.argmin(abs(x+.043)),hi[0],np.argmin(abs(x-1.065))):
                hard.append(int(i*nu+j))
        hard=np.array(sorted(set(hard)));hard=np.r_[hard,hard+n]
        yield np.array(sorted(fi)),hard,[float(x[r0]),float(u[a0]),float(curv[r0,a0])]


def main(a,c):
    start=time.perf_counter();x,u,X,N,graph,world=actual_data(a,c);out=dict(rows=[],status='in progress')
    def save():out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    for t,(Y,H) in world.items():
        rec=c['gram']['stages'][str(t)]
        with np.load(a.input/'finite_parent'/rec['field']) as z:
            assert np.array_equal(x,z['x']) and np.array_equal(u,z['u'][::4])
            F=z['W'][:,:,::4]
        for stage,(free,hard,peak) in enumerate(select(x,u,F,t,rec['contacts'])):
            ids=np.r_[free,hard]
            U=dijkstra(graph,directed=False,indices=free)[:,ids]
            upper=np.zeros((len(ids),len(ids)));upper[:len(free)]=U
            model=Necessary(X[ids],N[ids],upper,Y[hard],H[hard],len(free))
            G,h,summary=model.solve(c['gram']['rounds'])
            fn=f'joint-point-normal-gram-{t}-{stage}.npz'
            saved=spec.save_npz(a.out/fn,G=G,free=free,hard=hard,initial=X[ids],old_normal=N[ids],
                               target=Y[hard],target_normal=H[hard],U=U,axis_origin=model.origin)
            out['rows'].append(dict(t=t,patch=stage,peak=peak,controls=saved,history=h,**summary));save()
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('input','out','config'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
