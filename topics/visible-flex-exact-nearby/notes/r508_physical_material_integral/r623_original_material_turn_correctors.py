"""Select material singular correctors on the two original elements that contain the true turns."""
import argparse
import json
import math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy import linalg
from r607_south_physical_dtn import CollarBank,digest
from r607_negative_wave_reference_residual import gauss
from r623_adaptive_cap_wave import BANK_SHA
from r623_two_material_responses import N,G,PORT,TURN,MASS,UP,checked
from r623_negative_material_loads import original_shapes,MESH_SHA

def plus(a,b):
    z=[Q(0)]*max(len(a),len(b))
    for i,c in enumerate(a):z[i]+=c
    for i,c in enumerate(b):z[i]+=c
    return z

def scaled(a,k):return [k*c for c in a]
def prod(a,b):
    z=[Q(0)]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):z[i+j]+=u*v
    return z

def int1(a):return sum(c/(i+1) for i,c in enumerate(a))
def legs(y,d):
    A=[[Q(1)],list(y)]
    for j in range(1,d):
        A.append(plus(scaled(prod(y,A[-1]),Q(2*j+1,j+1)),scaled(A[-2],Q(-j,j+1))))
    return A

def pads(p,n):return p+[Q(0)]*(n-len(p))
def affine_basis(a,t,b,parts=2,degree=5):
    # Derivatives of the exact trials are projected onto the orthogonal
    # complement of every original global polynomial through degree five.
    h=b-a;mid=(t-a)/h
    xi=[mid*i/parts for i in range(parts)]+[mid+(1-mid)*i/parts for i in range(parts+1)]
    ref=legs([Q(-1),Q(2)],degree);segments=len(xi)-1
    global_polys=[legs([2*l-1,2*(r-l)],5) for l,r in zip(xi,xi[1:])]
    count=(segments-1)*(degree+1)
    slopes=np.zeros((segments,count,6));height=np.zeros((segments,count,7));turn=np.zeros(count)
    for k in range(count):
        cell,m=divmod(k,degree+1);length=xi[cell+1]-xi[cell]
        C=[(2*j+1)*length*int1(prod(ref[m],P)) for j,P in enumerate(global_polys[cell])]
        current=Q(0)
        for i,(l,r) in enumerate(zip(xi,xi[1:])):
            L=ref[m].copy() if i==cell else [Q(0)]
            for cj,p in zip(C,global_polys[i]):L=plus(L,scaled(p,-cj))
            S=[current]+[h*(r-l)*v/(j+1) for j,v in enumerate(L)]
            slopes[i,k]=list(map(float,pads(L,6)));height[i,k]=list(map(float,pads(S,7)))
            current=sum(S)
            if r==mid:turn[k]=float(current)
        if current!=0:raise ArithmeticError('nonzero original-node trial')
    return [a+x*h for x in xi],slopes,height,turn

def sample(X,L,S,segment,l,r,x):
    a,b=X[segment:segment+2]
    # Use each local dyadic offset and width, then apply the verified Gauss rule.
    v=float((l-a)/(b-a))+float((r-l)/(b-a))*x
    return (np.polynomial.polynomial.polyvander(v,5)@L[segment].T,
            np.polynomial.polynomial.polyvander(v,6)@S[segment].T)

def pieces(bank,X):
    cuts=sorted(set(X)|{Q(float(v)) for v in bank.starts if float(X[0])<v<float(X[-1])})
    import bisect
    for l,r in zip(cuts,cuts[1:]):
        s=bisect.bisect_right(X,l)-1;i=np.searchsorted(bank.starts,float(l),'right')-1
        if i>=0 and Q(bank.rows[i][0][0])>l:i-=1
        if i<0 or Q(bank.rows[i][0][0])>l or Q(bank.rows[i][0][1])<r:raise ValueError('native clock gap')
        yield l,r,s,i

def row_time(bank,i,l,r,x):
    a,b=map(Q,bank.rows[i][0][:2])
    y=float((2*l-a-b)/(b-a))+float(2*(r-l)/(b-a))*x
    T=np.polynomial.polynomial.polyvander(y,3)
    return np.einsum('qt,ctj->qcj',T,bank.coeff(i)[:,:,:709],optimize=True)

def solve(models,side,nodes,ports,out):
    north=side=='north';at=TURN[north][not north];ie=nodes.searchsorted(at,'right')-1
    a,t,b=map(Q,[nodes[ie],at,nodes[ie+1]]);bank=CollarBank(models,float(a),float(b))
    if set(bank.files.values())!=set(BANK_SHA) or len(bank.files)!=24:raise ValueError('changed reference')
    X,L,S,T=affine_basis(a,t,b);k=len(T);x,w=gauss(9)
    moms=np.zeros((4,k,k,709))
    for l,r,seg,i in pieces(bank,X):
        P,H=sample(X,L,S,seg,l,r,x);C=row_time(bank,i,l,r,x);dw=float(r-l)*w
        for channel,(A,B) in enumerate(((P,P),(P,H),(H,H),(H,H))):
            moms[channel]+=np.einsum('qi,qj,q,qm->ijm',A,B,dw,C[:,channel],optimize=True)
    js=np.arange(N);dif=js[None,:]-js[:,None];total=js[None,:]+js[:,None]
    mz=np.sqrt(np.where(js,2.,1.));s=mz[:,None]*mz[None,:]/2;hz=3*js
    def even(g,sign=1):return s*(g[abs(dif)]+sign*g[total])
    def odd(g):return s*(g[total]+np.sign(dif)*g[abs(dif)])*hz[None,:]
    A=np.empty((k*N,k*N),order='F')
    for i in range(k):
        for j in range(k):
            D,Sc,Gc,V=moms[:,i,j];A[i*N:(i+1)*N,j*N:(j+1)*N]=(
                -even(D)+odd(Sc)+odd(moms[1,j,i]).T
                -even(Gc,-1)*hz[:,None]*hz[None,:]-even(V))
    B=(T[:,None,None]*ports[None,:,:]).reshape(k*N,2)
    # Diagonal scaling keeps the six exact moment constraints usable when
    # one subinterval is short. A direct numerical selection is sufficient.
    diag=np.sqrt(np.maximum(abs(A.diagonal()),1e-100));sc=1/diag
    A*=sc[:,None];A*=sc[None,:]
    w0,U=linalg.eigh(A,driver='evd',lower=True,overwrite_a=True,check_finite=False)
    keep=w0>max(1e-12,w0[-1]*1e-11)
    Xc=(sc[:,None]*(U[:,keep]@((U[:,keep].T@(sc[:,None]*B))/w0[keep,None]))).reshape(k,N,2)
    if not np.isfinite(Xc).all():raise ValueError('nonfinite material trial')
    dest=out/(side+'-singular-material-correctors.npz')
    np.savez_compressed(dest,side=side,element=ie,nodes=nodes[ie:ie+2],turn=float(t),parameters=Xc,
        signedPorts=ports,first=np.array([str(y) for y in X]),slopes=L,heights=S,rootTrace=T,
        regularEigenvalue=w0[keep][0],discarded=np.sum(~keep))
    print('SINGULAR_MATERIAL_TRIAL',side,ie,float(t),list(B.shape),int(np.sum(~keep)),digest(dest),flush=True)

def load_ports(root):
    from r623_two_material_responses import BEFORE,VOLUME
    old=checked(root,'two-negative-material-loads.npz',VOLUME)
    prev=checked(root,'two-full-scalar-material-columns.npz',BEFORE)
    with np.load(old,allow_pickle=False) as o:nodes=o['nodes']
    ports={}
    with np.load(prev,allow_pickle=False) as z:
        if not np.array_equal(nodes,z['nodes']):raise ValueError('different original radial mesh')
        for side in ('south','north'):
            chk=checked(root,side+'-corrected-physical-row.npz',PORT[side])
            with np.load(chk,allow_pickle=False) as q:p=q['signedWeakPort']
            prior=tuple(z[di+'_'+side[0]] for di in ('sn','ns'))
            ports[side]=np.column_stack((p,prior[1]) if side=='north' else (prior[0],p))
            if ports[side].shape!=(355,2):raise ValueError('wrong physical weak trace')
    return nodes,ports

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('side',choices=('south','north'))
    for name in ('models','sources','out'):p.add_argument(name,type=Path)
    a=p.parse_args();nodes,ports=load_ports(a.sources);a.out.mkdir(parents=True,exist_ok=True)
    solve(a.models,a.side,nodes,ports[a.side],a.out)
