"""Curvature on complete spacetime cells by a common control net for the five spatial jets."""
from itertools import groupby
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
import r939_inspect_and_enclose_only_the_remaining_deep_spindle_curvature_cells_in_an_adapted_tangent_basis as sub

ref=sub.ref;c=ref.c;a=c.atlas
add,minus,mul=c.add,c.sub,c.mul


def endpoints(n,k):
    result=[]
    for p in range(3):
        z=np.empty((k,2,n),dtype=np.int64)
        for i in range(k):
            for j in range(n):
                ang=arb.pi()*(arb(2*j*i)/n+arb(p)/2)
                for l,v in enumerate([ang.cos(),-ang.sin()]):
                    h=int(float(v)*c.T)
                    assert abs(v-arb(h)/c.T)<arb(2)/c.T
                    z[i,l,j]=h
        result.append(z.reshape(2*k,n))
    return result


def elevate(q,degree):
    # Each floor contributes at most one integer numerator unit.
    for n in range(q.shape[1]-1,degree):
        x=[q[:,0]]
        for j in range(1,n+1):x.append((j*q[:,j-1]+(n+1-j)*q[:,j])//(n+1))
        x.append(q[:,-1]);q=np.stack(x,axis=1)
    return q


def corner(q,er,p,tables,n,ids):
    k=q.shape[-3];deg=np.arange(k,dtype=np.int64)**p
    vec=q.reshape(-1,k,3,2).transpose(0,2,1,3)
    m=np.max(abs(vec),axis=0);ee=er.transpose(1,0,2)
    assert int((m*deg[None,:,None]).sum(axis=(1,2)).max())*(c.T+2)<1<<61
    taps=np.r_[ids,(ids+1)%n];s=(vec*deg[None,None,:,None]).reshape(-1,2*k)@tables[p][:,taps]
    y=s.reshape(len(vec),3,len(taps)).transpose(0,2,1)/(a.Q*c.T)
    # Linear interpolation in u applies with the same two weights to every jet.
    # A common additive box bounds its quadratic remainder at either endpoint.
    r=(ee*deg[None,:,None]).sum(axis=(1,2))/a.Q
    r+=2*((m+ee)*deg[None,:,None]).sum(axis=(1,2))/(a.Q*c.T)
    dd=((m+ee)*(np.arange(k,dtype=np.int64)**(p+2))[None,:,None]).sum(axis=(1,2))/a.Q
    assert np.max(dd)<1e8 and np.max(abs(y))<2000
    w=c.up(np.pi/n+2e-15)
    r=c.up((r+.5*w*w*dd)*1.0000000000001+2e-12)
    return c.down(y-r).reshape(-1,3),c.up(y+r).reshape(-1,3)


def dyad(x,d=1024):return np.rint(d*x)/d
def fixed(x):return x,x
def scaled(x,s):return mul(x,(s[:,None],s[:,None]))
def tot(*lst):
    v=lst[0]
    for q in lst[1:]:v=add(v,q)
    return v


def controls_positive(J,mid,axes,B,count):
    # An arbitrary fixed tangent change, connection and base tangent matrix suffice.
    # The dyadic choices need no enclosure of the eigensolver used to select them.
    A=dyad(axes)
    assert abs(A).max()<32
    if np.any(A[:,0,0]*A[:,1,1]==A[:,1,0]*A[:,0,1]):raise ValueError('singular chosen directions')
    def repeat(x):
        return np.tile(np.concatenate((x,x),axis=0),(count,)+(1,)*(x.ndim-1))
    mP=np.stack(mid[:2],axis=2)
    T=mP@A;C=dyad(T,4096)
    n=np.cross(mid[0],mid[1]);n=n/np.linalg.norm(n,axis=1)[:,None]
    n=np.trunc(n*4096)/4096
    assert (np.sum((n*4096)**2,axis=1)<=4096**2).all()
    nc=repeat(n);p,u,ss,su,uu=J
    diag=[];linear=[];resid=[]
    for i,j in [(0,0),(0,1),(1,1)]:
        x,y=A[:,0,i],A[:,1,i];z,w=A[:,0,j],A[:,1,j]
        aa,ab,bb=x*z,x*w+y*z,y*w
        P1=tot(scaled(p,repeat(x)),scaled(u,repeat(y)))
        P2=tot(scaled(p,repeat(z)),scaled(u,repeat(w)))
        c1,c2=fixed(repeat(C[:,:,i])),fixed(repeat(C[:,:,j]))
        L=minus(add(c.dot(c1,P2),c.dot(c2,P1)),c.dot(c1,c2))
        linear.append(mul(L,fixed(B)))
        jac=mid[2]*aa[:,None]+mid[3]*ab[:,None]+mid[4]*bb[:,None]
        gam=dyad((np.linalg.pinv(mP)@jac[:,:,None])[:,:,0],2048)
        H=tot(scaled(ss,repeat(aa)),scaled(su,repeat(ab)),scaled(uu,repeat(bb)),
              scaled(p,-repeat(gam[:,0])),scaled(u,-repeat(gam[:,1])))
        d=c.dot(fixed(nc),H);diag.append(d)
        e=minus(H,mul(fixed(nc),(d[0][:,None],d[1][:,None])))
        resid.append(c.up(np.sqrt(c.norm2(e)[1])))
    sr=c.up(np.maximum(resid[0],resid[2])+resid[1])
    allok=np.ones(len(sr),dtype=bool)
    for op in (add,minus):
        aa,bb,dd=[op(l,d) for l,d in zip(linear,diag)]
        aa=minus(aa,fixed(sr));dd=minus(dd,fixed(sr))
        det=minus(mul(aa,dd),c.square(bb))
        allok&=(aa[0]>0)&(dd[0]>0)&(det[0]>0)
    return allok.reshape(count,2,-1).all(axis=(0,1))


def run(cfg,out):
    ctx.prec=144;Z=np.load('atlas/time-radial-fourier-enclosures.npz')
    f=[Z[f'field_{j}'] for j in range(3)];err=[Z[f'error_{j}'] for j in range(3)]
    with np.load('previous/pending-pure-core-5.npz') as z:
        data=z['boxes'];lev=int(z['level']);n=int(z['n'])
    assert lev==5
    table=endpoints(n,f[0].shape[-3]);B=cfg['curvature_threshold']
    order=np.lexsort(tuple(data[:,j] for j in [4,3,2,1,0]));pending=[];total=0;cert=0;sample=[]
    for (ep,ti,i,ri),group in groupby(data[order],key=lambda q:tuple(q[:4])):
        ids=np.array([q[4] for q in group],int)
        val=[ref.subpieces(ref.subpieces(q[ep,:,i],ti,lev+1,0),ri,lev,1) for q in f]
        er=[v+(lev+1)*3+(5-j)*lev+j for j,v in enumerate(err)]
        q=[elevate(v,5) for v in val];pc=[sub.point_coeff(v) for v in val]
        for l in range(0,len(ids),36):
            use=ids[l:l+36];sel=[(1,0),(0,1),(2,0),(1,1),(0,2)]
            mid=[sub.at(pc[j],use,n,p) for j,p in sel];_,axes=sub.principal(mid)
            J=[corner(q[j],er[j],p,table,n,use) for j,p in sel]
            ok=controls_positive(J,mid,axes,B,24)
            cert+=int(ok.sum());total+=len(ok)
            pending.extend([ep,ti,i,ri,v] for v in use[~ok])
            if total//100000>len(sample):sample.append([total,cert]);print('CONVEX_COVER',sample[-1],flush=True)
    rem=np.asarray(pending,dtype=np.int32).reshape(-1,5)
    np.savez_compressed(out/'pending-pure-core-5.npz',boxes=rem,level=lev,n=n)
    data=dict(source=len(data),proved=cert,unresolved=len(rem),theta=n,threshold=B,progress=sample)
    (out/'summary.json').write_text(json.dumps(data,indent=2)+'\n');print('CONVEX_CURVATURE',json.dumps(data),flush=True)

if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
