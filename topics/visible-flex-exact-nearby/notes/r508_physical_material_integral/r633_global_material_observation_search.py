"""Select distributed physical observations on both original material endpoint chains."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path

import numpy as np
from scipy.linalg import lu_factor, lu_solve
from scipy.sparse.linalg import LinearOperator, eigsh, ArpackNoConvergence

from material_terminal_centered_scalar import n, nn, w
from r607_south_physical_dtn import digest
from r623_ordered_turn_material_reactions import only
from r633_two_face_material_gap import blocks, joint_matrix, face_name, GRAM_UP, DELTA
from r633_higher_material_shift import SCALE

OLD='09967bb619bdc6a4b6eb022a0361621a7388746b997b7585c11ed20e7a0a29c1'
TRACE='7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad'
PGRID=2**38
COUNT=6


def sym(x):
    return (x+x.T)/2


def signed_old(path):
    if digest(path)!=OLD:
        raise ValueError('different two-directed-face terminal')
    rows=json.loads(path.read_text())
    for name in ('lower','upper'):
        r=rows[name]
        r['port']=[F(float(x)) for x in r['ports']]
        r['matrix']=[[F(x) for x in row] for row in r['matrix']]
        r['gram']=np.array(r['gram'])
    return rows


class Chain:
    """Balanced block elimination. All outputs here only select the new covectors."""
    def __init__(self,root,side,prior):
        files,nodes,fee,parts=blocks(root,side)
        if parts!=prior['parts'] or fee!=F(prior['rieszFiniteRadius']):
            raise ValueError('different panel manifest')
        ix=np.array([r[0] for r in parts]+[parts[-1][1]])
        k=len(ix)
        if k!=98:
            raise ValueError('incomplete interface chain')
        p=14 if side<0 else 6
        diag=np.zeros((k,n,n));edges={};columns=np.zeros((k,n,p));end=np.zeros((p,p))
        for j,file in enumerate(files):
            with np.load(file,allow_pickle=False) as z:
                a=sym(z['high']+z['low'])
            if a.shape!=(2*n+p,2*n+p):
                raise ValueError('incorrect physical port count')
            diag[j]+=a[:n,:n];diag[j+1]+=a[n:2*n,n:2*n]
            edges[j,j+1]=np.ascontiguousarray(a[:n,n:2*n])
            columns[j]+=a[:n,2*n:];columns[j+1]+=a[n:2*n,2*n:]
            end+=a[2*n:,2*n:]
        modes=np.asarray(nn,dtype=float);mass=np.asarray(w,dtype=float)
        for i,ell,rad in ((0,.225620999,.00009),(k-1,.143429934,.000025)):
            diag[i].flat[::n+1]+=(ell*modes+side*(rad+1e-13)*np.sqrt(1+modes*modes))*mass
        columns[0,0,-2]+=1.;columns[-1,0,-2]-=1.
        self.ix=ix;self.nd=nodes;self.steps=[]
        keep=list(range(k))
        while len(keep)>1:
            nxt=keep[::2]
            for j in range(1,len(keep),2):
                left,i=keep[j-1],keep[j]
                right=keep[j+1] if j+1<len(keep) else None
                fac=lu_factor(sym(diag[i]),check_finite=True)
                child=[(left,edges.pop((left,i)).T)]
                if right is not None:child.append((right,edges.pop((i,right))))
                solved=[(a,lu_solve(fac,b,check_finite=False)) for a,b in child]
                if any(not np.isfinite(x).all() for _,x in solved):raise ValueError('nonfinite reference solve')
                for (a,b),(_,x) in zip(child,solved):diag[a]-=sym(b.T@x)
                if right is not None:edges[left,right]=-child[0][1].T@solved[1][1]
                self.steps.append((i,fac,solved))
            keep=nxt
        i=keep[0];self.steps.append((i,lu_factor(sym(diag[i])),[]))
        self.x=self.solve(columns)
        center=end-np.einsum('jia,jib->ab',columns,self.x)
        ref=np.array(prior['matrix'],float)
        self.regression=float(np.linalg.norm(center-ref,2))
        if not np.isfinite(self.regression):raise ValueError('nonfinite terminal check')

    def solve(self,b):
        value=np.array(b,dtype=float,copy=True,order='C')
        wasvector=value.ndim==2
        if wasvector:value=value[:,:,None]
        for i,_,child in self.steps:
            for a,t in child:value[a]-=t.T@value[i]
        for i,fac,child in reversed(self.steps):
            x=lu_solve(fac,value[i],check_finite=False)
            for a,t in child:x-=t@value[a]
            value[i]=x
        return value[:,:,0] if wasvector else value


def flat_factor(time):
    """Numerical whitening by the exact continuous, free-end nodal trace formula."""
    k=np.sqrt(1+np.asarray(nn,dtype=float)**2);m=np.asarray(w,dtype=float)
    x=np.diff(time)[:,None]*k
    d=m*k/np.tanh(x)
    off=-2*m*k*np.exp(-x)/(-np.expm1(-2*x))
    diagonal=np.zeros((len(time),n));diagonal[:-1]+=d;diagonal[1:]+=d
    a=np.zeros_like(diagonal);b=np.zeros_like(a)
    a[0]=np.sqrt(diagonal[0])
    for j in range(1,len(time)):
        b[j]=off[j-1]/a[j-1]
        a[j]=np.sqrt(diagonal[j]-b[j]*b[j])
    if not np.isfinite(a).all() or np.min(a)<=0:raise ValueError('flat trace factor')
    return a,b


def complete_trial_modes(op, converged, rng):
    """Complete a finite Ritz space; certified face tests validate every selected row."""
    locked=np.empty((op.shape[0],0)) if converged is None else np.asarray(converged)
    missing=COUNT-locked.shape[1]
    width=2*missing+2
    def extended(x):
        if locked.shape[1]:x=x-locked@(locked.T@x)
        return np.linalg.qr(x,mode='reduced')[0]
    def apply(x):
        return np.column_stack([op@v for v in x.T])
    x=extended(rng.standard_normal((op.shape[0],width)))
    ax=apply(x)
    for _ in range(8):
        r=ax-x@(x.T@ax)
        d=extended(r)
        d=extended(d-x@(x.T@d))
        space=np.column_stack((x,d))
        action=np.column_stack((ax,apply(d)))
        _,u=np.linalg.eigh(sym(space.T@action))
        u=u[:,-width:]
        x=space@u;ax=action@u
    space=np.linalg.qr(np.column_stack((locked,x)),mode='reduced')[0]
    eigen,u=np.linalg.eigh(sym(space.T@apply(space)))
    return eigen[-COUNT:],space@u[:,-COUNT:]


def select(root,out):
    data=signed_old(only(root,'two-directed-material-faces.json'))
    L=Chain(root,-1,data['lower']);U=Chain(root,1,data['upper'])
    if not np.array_equal(L.ix,U.ix) or not np.array_equal(L.nd,U.nd):raise ValueError('different complete endpoint nodes')
    qfile=only(root,'values.npy')
    if digest(qfile)!=TRACE:raise ValueError('different original test fields')
    q=np.take(np.load(qfile,mmap_mode='r',allow_pickle=False)[L.ix],(1,3),axis=2)
    nd=L.nd[L.ix];a,b=flat_factor(nd);dim=len(nd)*n
    def whiten(z):
        y=a*z;y[1:]+=b[1:]*z[:-1];return y
    def transpose(z):
        y=a*z;y[:-1]+=b[1:]*z[1:];return y
    lower=[0,1,12,13,3,5,10,11]
    upper=[0,1,4,5,None,None,2,3]
    c=F('1e-6');s=64*c;gain=s*(1-DELTA)/2;G=np.array(GRAM_UP,float)
    out.mkdir(parents=True,exist_ok=True)
    info=dict(original=OLD,trace=TRACE,interfaces=L.ix.tolist(),fieldRegression=[L.regression,U.regression],
              nominalShift=str(c),proposalPenalty=str(s),modes={},scope='numerical selection; the certified comparison is a separate directed merge')
    output=dict(nodes=L.ix,time=nd,q=q)
    for orient,key in ((-1,'domain'),(1,'range')):
        A=np.array(joint_matrix(data['lower'],data['upper'],c,orient),float)
        A[6:8,6:8]-=G/(float(gain)*SCALE**2)
        fac=lu_factor(sym(A))
        D=-L.x[:,:,lower].copy()
        sign=[1,1,-1,-1,0,0,orient,orient]
        for j,index in enumerate(upper):
            if index is not None:D[:,:,j]+=sign[j]*orient*U.x[:,:,index]
        D[:,:,6:8]-=q/(float(gain)*SCALE)
        D=D.reshape(dim,8)
        def action(v):
            x=whiten(v.reshape(a.shape));xf=x.reshape(-1)
            t=U.solve(x)-L.solve(x)-(D@lu_solve(fac,D.T@xf)).reshape(a.shape)
            return transpose(t).reshape(-1)
        op=LinearOperator((dim,dim),matvec=action,dtype=float)
        rng=np.random.default_rng(20261209)
        start=rng.standard_normal(dim)
        try:
            eigen,vectors=eigsh(op,k=COUNT,which='LA',v0=start,ncv=26,maxiter=120,tol=5e-10)
        except ArpackNoConvergence as err:
            eigen,vectors=err.eigenvalues,err.eigenvectors
            good=0 if eigen is None else len(eigen)
            print('GLOBAL_MATERIAL_PARTIAL_RITZ',key,good,'requested',COUNT,flush=True)
            if good<COUNT:eigen,vectors=complete_trial_modes(op,vectors,rng)
        ix=np.argsort(eigen)[::-1];eigen=eigen[ix];vectors=vectors[:,ix]
        residual=[];proposals=[]
        for j,ev in enumerate(eigen):
            z=vectors[:,j];residual.append(float(np.linalg.norm(action(z)-ev*z)))
            p=whiten(z.reshape(a.shape))
            if max(abs(p.ravel()))*PGRID>=2**52:raise ValueError('inexact proposal rounding')
            proposals.append(np.rint(p*PGRID).astype(np.int64))
        output[key]=np.stack(proposals,axis=-1)
        info['modes'][key]=dict(eigen=eigen.tolist(),centralResidual=residual,threshold=1/float(gain),
              support=[float(np.sum(np.sum(abs(p),axis=1)>1.e-6*PGRID)) for p in proposals])
        print('GLOBAL_MATERIAL_PROPOSALS',key,info['modes'][key],flush=True)
    np.savez_compressed(out/'global-node-proposals.npz',**output)
    info['member']=digest(out/'global-node-proposals.npz')
    (out/'global-node-proposals.json').write_text(json.dumps(info,sort_keys=True)+'\n')
    print('GLOBAL_NODES_ORIGINAL_TERMINAL_REGRESSION',L.regression,U.regression,info['member'],flush=True)

