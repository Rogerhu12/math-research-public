"""Directed Fourier/Bernstein enclosure of both signed curvature inequalities, cell by cell."""
import json,sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from flint import arb,ctx
import r939_enclose_every_time_control_and_all_three_meridional_jets_of_the_complete_fourier_spindle_body as atlas

T=1<<18
Q=atlas.Q


def down(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)
def constant(x):return (np.asarray(x),np.asarray(x))
def add(a,b):return down(a[0]+b[0]),up(a[1]+b[1])
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    c=np.stack([a[i]*b[j] for i,j in [(0,0),(0,1),(1,0),(1,1)]])
    return down(c.min(axis=0)),up(c.max(axis=0))
def square(a):
    lo=np.maximum(0.,np.maximum(a[0],-a[1]));hi=np.maximum(abs(a[0]),abs(a[1]))
    return np.maximum(0.,down(lo*lo)),up(hi*hi)
def comp(a,k):return a[0][:,k],a[1][:,k]
def dot(a,b):return add(add(mul(comp(a,0),comp(b,0)),mul(comp(a,1),comp(b,1))),mul(comp(a,2),comp(b,2)))
def norm2(a):return add(add(square(comp(a,0)),square(comp(a,1))),square(comp(a,2)))
def cross(a,b):
    out=[sub(mul(comp(a,(i+1)%3),comp(b,(i+2)%3)),mul(comp(a,(i+2)%3),comp(b,(i+1)%3))) for i in range(3)]
    return np.stack([q[0] for q in out],axis=1),np.stack([q[1] for q in out],axis=1)


def lookup(n,k):
    out=[];m=np.arange(k,dtype=np.int64)
    for p in range(4):
        rows=[]
        for h in range(k):
            rr=[]
            for j in range(n):
                a=arb.pi()*(arb((2*j+1)*h)/n+arb(p)/2)
                c,si=a.cos(),-a.sin()
                C=int(float(c)*T);S=int(float(si)*T)
                if not (abs(c-arb(C)/T)<arb(2)/T and abs(si-arb(S)/T)<arb(2)/T):raise ArithmeticError('trig quantization')
                rr.append([C,S])
            rows.append(rr)
        out.append(np.array(rows,dtype=np.int64).transpose(0,2,1).reshape(2*k,n))
    return out


def split(A):
    rows=[A]
    for i in range(1,len(A)):
        rows.append((rows[-1][1:]+rows[-1][:-1])//2)
    return np.stack([r[0] for r in rows]),np.stack([r[-1] for r in rows[::-1]])


def angular(q,err,p,table,n):
    k=q.shape[-3];order=np.arange(k,dtype=np.int64)**p
    a=q.reshape(-1,k,3,2).transpose(0,2,1,3)
    qmax=abs(a).max(axis=0)
    if int((qmax*order[None,:,None]).sum(axis=(1,2)).max())*(T+2)>=1<<61:raise OverflowError('angular dot product')
    dot_int=(a*order[None,None,:,None]).reshape(-1,2*k)@table[p]
    y=dot_int.reshape(len(a),3,n).transpose(0,2,1)/(Q*T)
    e=err.transpose(1,0,2)
    # Conversion of bounded integer dot products to binary64 and the remaining arithmetic have
    # at most ten operations on positive quantities. The relative allowance exceeds 100 ulps.
    er=(e*order[None,:,None]).sum(axis=(1,2))/Q
    er+=2*((qmax+e)*order[None,:,None]).sum(axis=(1,2))/(Q*T)
    er=up(er*1.0000000000001+2e-12)
    if np.max(abs(y))>=2000:raise OverflowError('absolute conversion allowance')
    return down(y.min(axis=0)-er),up(y.max(axis=0)+er)


def jets(q,err,orders,table,n):
    controls=[angular(q,err,p,table,n) for p in range(max(orders)+2)]
    magnitudes=(abs(q).reshape(-1,*q.shape[-3:]).max(axis=0)+err)
    h=up(np.pi/n+2e-15);k=np.arange(q.shape[-3],dtype=np.int64)
    results=[]
    for p in orders:
        dm=controls[p+1];m1=np.maximum(abs(dm[0]),abs(dm[1]))
        m2=(magnitudes*(k**(p+2))[:,None,None]).sum(axis=(0,2))/Q
        if np.max(m2)>=1e8:raise OverflowError('angular variation')
        tail=up((h*m1+.5*h*h*m2)*1.0000000000001+2e-12)
        results.append((down(controls[p][0]-tail),up(controls[p][1]+tail)))
    return results


def curv(P,U,SS,SU,UU,B):
    C=cross(P,U);v2=norm2(C);v=(down(np.sqrt(np.maximum(0.,v2[0]))),up(np.sqrt(v2[1])))
    vb=mul(v,constant(B));E=mul(vb,norm2(P));F0=mul(vb,dot(P,U));G=mul(vb,norm2(U))
    e=dot(C,SS);f=dot(C,SU);g=dot(C,UU)
    ok=v[0]>0.
    for op in [add,sub]:
        a,b,c=op(E,e),op(F0,f),op(G,g)
        det=sub(mul(a,c),square(b))
        ok&=(a[0]>0)&(c[0]>0)&(det[0]>0)
    return ok


def angle_may_hit(n,rows):
    arr=[]
    for row in rows:
        u=atlas.av(atlas.frac(row[1]));sw=atlas.av(atlas.frac(row[4]))
        hit=[]
        for j in range(n):
            mid=arb.pi()*(2*j+1)/n
            hit.append(not all(abs(mid+2*h*arb.pi()-u)>arb.pi()/n+arb.pi()*sw/2 for h in [-1,0,1]))
        arr.append(hit)
    return np.array(arr)


def run(cfg,out):
    ctx.prec=128
    with np.load('input/movie-0.npz') as z:
        limit=atlas.frac(z['pole'])-atlas.frac(z['outer'])*atlas.frac(z['S'])
    with np.load('repaired/normal-fields.npz') as z:rows=z['rows']
    with np.load('atlas/time-radial-fourier-enclosures.npz') as z:
        f=[z[f'field_{j}'] for j in range(3)];errs=[z[f'error_{j}'] for j in range(3)]
        s=list(map(atlas.frac,z['source_radial']));t=list(map(atlas.frac,z['source_times']))
        ix=z['radial_indices']
    n=cfg['angles'];table=lookup(n,f[0].shape[-3]);may=angle_may_hit(n,rows)
    B=float(cfg['curvature_threshold'])
    assert atlas.frac(B)<F(1,1)/F('.716')
    open_boxes=[];count=dict(checked=0,positive=0,correction_support=0,blend=0)
    # Use one exact dyadic time bisection. Each integer de Casteljau level costs at most one numerator.
    for ep in range(len(t)-1):
        halves=[split(a[ep]) for a in f]
        for side in (0,1):
            ta=t[ep]+(t[ep+1]-t[ep])*side/2;tb=ta+(t[ep+1]-t[ep])/2
            for i,si in enumerate(ix):
                if max(abs(s[si]),abs(s[si+1]))>limit:
                    count['blend']+=n;continue
                affected=np.zeros(n,dtype=bool)
                for j,r in enumerate(rows):
                    center,ws,tc,wt=map(atlas.frac,[r[0],r[3],r[2],r[5]])
                    if s[si]<center+ws and s[si+1]>center-ws and ta<tc+wt and tb>tc-wt:
                        affected|=may[j]
                jj=[halves[k][side][:,i] for k in range(3)]
                U,UU=jets(jj[0],errs[0]+3,[1,2],table,n)
                P,SU=jets(jj[1],errs[1]+3,[0,1],table,n)
                SS=jets(jj[2],errs[2]+3,[0],table,n)[0]
                ok=curv(P,U,SS,SU,UU,B)
                count['checked']+=int((~affected).sum());count['positive']+=int((ok&~affected).sum())
                count['correction_support']+=int(affected.sum())
                for a in np.flatnonzero(~ok|affected):open_boxes.append((ep,side,i,a,int(affected[a])))
        print('CURVE_BOX_EPOCH',ep,json.dumps(count),flush=True)
    np.savez_compressed(out/'remaining-pure-core-boxes.npz',boxes=np.asarray(open_boxes,dtype=np.int32),
                        source_radial=np.array([float(v) for v in s]),source_times=np.array([float(v) for v in t]),
                        radial_indices=ix,sectors=n)
    return dict(threshold_binary=B,angular_cells=n,time_cells=2*(len(t)-1),counts=count,
                unresolved_pure_core=len(open_boxes),certificate='strict on every unflagged box of the pure core')


if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2])
    result=run(cfg,out);(out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    print('CURVE_BOX_END',json.dumps(result),flush=True)
