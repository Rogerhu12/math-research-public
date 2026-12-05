"""New tangent-basis curvature certificates and true midpoint evaluations on depth-five unresolved cells."""
import json,sys,math
from itertools import groupby
from pathlib import Path
import numpy as np
from flint import ctx
import r939_refine_only_the_unresolved_spindle_curvature_boxes_and_include_the_exact_compact_normal_fields as ref

c=ref.c
a=c.atlas

def tr(z):
    return z.swapaxes(-1,-2)

def point_coeff(q):
    weights=lambda n: np.array([math.comb(n,k) for k in range(n+1)],np.int64)/2**n
    return np.einsum('t,s,tskij->kij',weights(len(q)-1),weights(q.shape[1]-1),q)/a.Q

def at(q,ids,n,order):
    k=np.arange(len(q));phase=(2*ids[:,None]+1)*k[None,:]*np.pi/n
    z=(q[:,:,0]+1j*q[:,:,1])*(1j*k[:,None])**order
    return (np.exp(1j*phase)@z).real

def principal(jets):
    p,u,ss,su,uu=jets
    P=np.stack((p,u),axis=2);I=tr(P)@P;cross=np.cross(p,u)
    n=cross/np.linalg.norm(cross,axis=1)[:,None]
    b=np.stack([(v*n).sum(axis=1) for v in [ss,su,su,uu]],axis=1).reshape(-1,2,2)
    inv=np.linalg.inv(np.linalg.cholesky(I));eig,d=np.linalg.eigh(inv@b@tr(inv))
    return eig,tr(inv)@d

def scalar(x):return x[:,None],x[:,None]
def scaled(p,q):return c.mul(p,scalar(q))
def plus(*args):
    q=args[0]
    for v in args[1:]:q=c.add(q,v)
    return q
def choose_basis(J,A,B):
    p,u,ss,su,uu=J
    # All coefficients are exact 1/1024 dyadics. Precomputed quadratic products
    # are exact as long as each integer numerator fits in the checked range.
    A=np.rint(1024*A)/1024
    assert np.abs(A).max()<32
    x,y=A[:,0,0],A[:,1,0];z,w=A[:,0,1],A[:,1,1]
    ok=(x*w-y*z)!=0
    cross=c.cross(p,u)
    ns=c.norm2(cross)
    norm=c.down(np.sqrt(np.maximum(0.,ns[0]))),c.up(np.sqrt(ns[1]))
    p1=plus(scaled(p,x),scaled(u,y));p2=plus(scaled(p,z),scaled(u,w))
    F=[c.mul(norm,c.norm2(p1)),c.mul(norm,c.dot(p1,p2)),c.mul(norm,c.norm2(p2))]
    h11=plus(scaled(ss,x*x),scaled(su,2*x*y),scaled(uu,y*y))
    h12=plus(scaled(ss,x*z),scaled(su,x*w+y*z),scaled(uu,y*w))
    h22=plus(scaled(ss,z*z),scaled(su,2*z*w),scaled(uu,w*w))
    H=[c.dot(cross,v) for v in [h11,h12,h22]]
    for fn in (c.add,c.sub):
        aa,bb,dd=[fn(c.mul(f,c.constant(B)),h) for f,h in zip(F,H)]
        ok&=(aa[0]>0)&(dd[0]>0)&(c.sub(c.mul(aa,dd),c.square(bb))[0]>0)
    return ok

def run(cfg,out):
    ctx.prec=144
    z=np.load('atlas/time-radial-fourier-enclosures.npz')
    f=[z[f'field_{i}'] for i in range(3)];err=[z[f'error_{i}'] for i in range(3)]
    ts=list(map(a.frac,z['source_times']));ss=list(map(a.frac,z['source_radial']));ix=z['radial_indices']
    z=np.load('previous/pending-pure-core-5.npz');data=z['boxes'];level=int(z['level']);n=int(z['n'])
    table=c.lookup(n,f[0].shape[-3]);B=cfg['curvature_threshold']
    with np.load('repaired/normal-fields.npz') as z:rows=z['rows'];weights=z['coefficients']
    order=np.lexsort(tuple(data[:,j] for j in [4,3,2,1,0]))
    pending=[];peak=(0.,None);passed=0;num=0;above=0;sample=[]
    for (ep,ti,i,ri),group in groupby(data[order],key=lambda q:tuple(q[:4])):
        ids=np.array([q[4] for q in group],int)
        ta,tb=ref.restrict(ts,ep,ti,level+1);sa,sb=ref.restrict(ss,ix[i],ri,level)
        for row,w in zip(rows,weights):
            if not w:continue
            cs,ws,ct,wt=map(a.frac,[row[0],row[3],row[2],row[5]])
            assert sa>=cs+ws or sb<=cs-ws or ta>=ct+wt or tb<=ct-wt, 'nonzero compact correction possible'
        vals=[ref.subpieces(ref.subpieces(v[ep,:,i],ti,level+1,0),ri,level,1) for v in f]
        er=[q+3*(level+1)+(5-j)*level for j,q in enumerate(err)]
        U,UU=ref.jets(vals[0],er[0],[1,2],table,n,ids);P,SU=ref.jets(vals[1],er[1],[0,1],table,n,ids)
        SS=ref.jets(vals[2],er[2],[0],table,n,ids)[0];J=[P,U,SS,SU,UU]
        center=[point_coeff(v) for v in vals]
        mid=[at(center[j],ids,n,k) for j,k in [(1,0),(0,1),(2,0),(1,1),(0,2)]]
        eig,A=principal(mid);ev=np.max(abs(eig),axis=1);m=int(np.argmax(ev))
        if ev[m]>peak[0]:
            peak=(float(ev[m]),[int(ep),int(ti),int(i),int(ri),int(ids[m]),float((ta+tb)/2),float((sa+sb)/2),float((2*ids[m]+1)*np.pi/n)])
        ok=choose_basis(J,A,B);passed+=int(ok.sum());num+=len(ok);above+=int((ev>=B).sum())
        pending.extend([ep,ti,i,ri,v] for v in ids[~ok])
        if num//20000>len(sample):
            sample.append([num,passed,peak[0]])
    rem=np.array(pending,dtype=np.int32).reshape(-1,5)
    np.savez_compressed(out/'pending-pure-core-5.npz',boxes=rem,level=level,n=n)
    outdata=dict(parent_cells=len(data),certified_by_new_basis=passed,unresolved=len(rem),maximum_numerical_midpoint=peak,
                 numerical_centers_above_threshold=above,threshold=B,progress=sample)
    (out/'summary.json').write_text(json.dumps(outdata,indent=2)+'\n');print('SPINDLE_PRINCIPAL_BASIS',json.dumps(outdata),flush=True)

if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
