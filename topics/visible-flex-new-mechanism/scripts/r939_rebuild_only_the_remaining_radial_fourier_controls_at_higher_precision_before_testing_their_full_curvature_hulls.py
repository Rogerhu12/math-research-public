"""Use high-precision sparse Bernstein controls and angular dot products on the last undecided cells."""
from fractions import Fraction as F
from itertools import groupby
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
import r939_certify_the_remaining_physical_spindle_curvature_cells_with_common_bernstein_weights_and_convex_acceleration_bounds as hull

ref=hull.ref;sub=hull.sub;a=hull.a;c=hull.c
frac=a.frac
fractions=a.fractions
Q=1<<42
TW=1<<42
T=1<<30
SPLIT=1<<16


def bigquant(z):
    v=np.array([int(k*Q) for k in z.flat],dtype=np.int64).reshape(z.shape)
    if abs(v).max()>=1<<54:raise OverflowError('spatial control')
    return v


def radial(z,it,wanted):
    sb=z['s'];s=list(map(frac,sb));weights=z['weights'].astype(int)
    lim=frac(z['pole'])-frac(z['inner'])*frac(z['S'])
    group=[0];width=float(z['width'])
    for i in range(1,len(s)-1):
        if sb[i]-sb[group[-1]]>=width and sb[-1]-sb[i]>=.6*width:group.append(i)
    group.append(len(s)-1)
    a=z['cartesian_trace'][it]
    X,V,K=fractions(np.stack([a.real,a.imag],axis=-1))*weights[None,None,:,None,None]
    fields=[[],[],[]];cells=[]
    for first,last in zip(group[:-1],group[1:]):
        if not any(first<=i<last for i in wanted):continue
        span=s[last]-s[first];y,d=X[first],V[first];ys=[y];vs=[d]
        for i in range(first,last):
            h=s[i+1]-s[i]
            y=y+h*d+h*h*(2*K[i]+K[i+1])/6
            d=d+h*(K[i]+K[i+1])/2
            ys.append(y);vs.append(d)
        dp=X[last]-y;dv=span*(V[last]-d)
        ends=[]
        for i in range(first,last+1):
            u=(s[i]-s[first])/span
            y=ys[i-first]+u**3*(10-15*u+6*u*u)*dp+u**3*(-4+7*u-3*u*u)*dv
            v=vs[i-first]+(30*u*u*(1-u)**2*dp+u*u*(-12+28*u-15*u*u)*dv)/span
            a=K[i]+(60*u*(1-u)*(1-2*u)*dp+u*(-24+84*u-60*u*u)*dv)/span**2
            ends.append((y,v,a))
        for i in range(first,last):
            if i not in wanted:continue
            h=s[i+1]-s[i]
            a,v,b=ends[i-first];y,w,e=ends[i+1-first]
            row=[a,a+h*v/5,a+2*h*v/5+h*h*b/20,y-2*h*w/5+h*h*e/20,y-h*w/5,y]
            for j in range(3):
                fields[j].append(bigquant(np.stack(row)))
                if j<2:row=[(5-j)*(q-p)/h for p,q in zip(row,row[1:])]
            cells.append(i)
    return np.array(cells),[np.stack(q) for q in fields]



def temporal(raw,weights):
    A=np.asarray([int(w*TW) for w in weights.flat],dtype=np.int64).reshape(-1,len(raw))
    v=raw.reshape(len(raw),-1).astype(object)
    q=np.asarray((A.astype(object)@v)//TW,dtype=np.int64)
    m=abs(raw).max(axis=(1,2))
    er=1+(int(abs(A).sum(axis=1).max())+TW-1)//TW+(np.sum(m+1,axis=0)+TW-1)//TW
    return q.reshape(*weights.shape[:2],*raw.shape[1:]),er


def endpoint_table(n,k):
    tables=[]
    for p in range(3):
        tab=np.empty((k,2,n),dtype=np.int64)
        for freq in range(k):
            for j in range(n):
                ang=arb.pi()*(arb(2*j*freq)/n+arb(p)/2)
                for axis,v in enumerate([ang.cos(),-ang.sin()]):
                    q=int(float(v)*T)
                    assert abs(v-arb(q)/T)<arb(2)/T
                    tab[freq,axis,j]=q
        tables.append(tab.reshape(2*k,n))
    return tables


def corner(q,er,p,tables,n,ids):
    k=q.shape[-3];deg=np.arange(k,dtype=np.int64)**p
    vec=q.reshape(-1,k,3,2).transpose(0,2,1,3)
    high,low=vec//SPLIT,vec%SPLIT
    meds=[]
    taps=np.r_[ids,(ids+1)%n]
    for part in (high,low):
        m=abs(part).max(axis=0)
        if int((m*deg[None,:,None]).sum(axis=(1,2)).max())*(T+2)>=1<<62:raise OverflowError('split Fourier dot')
        med=(part*deg[None,None,:,None]).reshape(-1,2*k)@tables[p][:,taps]
        meds.append(med.reshape(len(vec),3,len(taps)).transpose(0,2,1)/float(Q*T))
    y=meds[0]*SPLIT+meds[1]
    m=abs(vec).max(axis=0);ee=er.transpose(1,0,2)
    # No frequency-weighted integer sum is evaluated before checking its range.
    dc=np.arange(k,dtype=np.int64)**(p+2)
    if np.max(m+ee)*float(dc.max())*2*k>=2**62:
        m=m.astype(float);ee=ee.astype(float)
    error=(ee*deg[None,:,None]).sum(axis=(1,2))/Q
    error+=2*((m+ee)*deg[None,:,None]).sum(axis=(1,2))/float(Q*T)
    deriv=((m+ee)*dc[None,:,None]).sum(axis=(1,2))/Q
    assert np.max(deriv)<1e8 and max(abs(meds[0]*SPLIT).max(),abs(meds[1]).max())<2000
    w=c.up(np.pi/n+2e-15);error=c.up((error+.5*w*w*deriv)*1.0000000000001+5e-12)
    return c.down(y-error).reshape(-1,3),c.up(y+error).reshape(-1,3)


def run(cfg,out):
    ctx.prec=144
    with np.load('previous/pending-pure-core-5.npz') as z:data=z['boxes'];lev=int(z['level']);n=int(z['n'])
    with np.load('atlas/time-radial-fourier-enclosures.npz') as z:ix=z['radial_indices']
    use_source=sorted(set(int(ix[i]) for i in np.unique(data[:,2])))
    with np.load('input/movie-0.npz') as z:
        times=z['times'].copy();fields=[[],[],[]]
        for it in range(len(times)):
            keys,jets=radial(z,it,set(use_source))
            assert np.array_equal(keys,use_source)
            for j,q in enumerate(jets):fields[j].append(q)
    w=a.spline_controls(times);f=[];err=[]
    for lst in fields:
        q,r=temporal(np.stack(lst),w)
        f.append(q);err.append(r)
    np.savez_compressed(out/'precise-remaining-controls.npz',keys=use_source,Q=Q,
        **{f'field_{i}':v for i,v in enumerate(f)},**{f'error_{i}':v for i,v in enumerate(err)})
    table=endpoint_table(n,f[0].shape[-3]);B=cfg['curvature_threshold'];pending=[];total=0;passed=0;peak=[]
    order=np.lexsort(tuple(data[:,j] for j in [4,3,2,1,0]))
    for (ep,ti,i,ri),group in groupby(data[order],key=lambda q:tuple(q[:4])):
        j0=np.searchsorted(use_source,ix[i])
        ids=np.array([q[4] for q in group],int)
        val=[ref.subpieces(ref.subpieces(q[ep,:,j0],ti,lev+1,0),ri,lev,1) for q in f]
        er=[x+(lev+1)*3+(5-j)*lev+j for j,x in enumerate(err)]
        q=[hull.elevate(v,5) for v in val]
        # point_coeff normally uses the older control scale; rescale its numerical selector.
        pc=[sub.point_coeff(v)*(a.Q/Q) for v in val]
        for l in range(0,len(ids),36):
            use=ids[l:l+36];seq=[(1,0),(0,1),(2,0),(1,1),(0,2)]
            mid=[sub.at(pc[j],use,n,p) for j,p in seq];_,axes=sub.principal(mid)
            J=[corner(q[j],er[j],p,table,n,use) for j,p in seq]
            ok=hull.controls_positive(J,mid,axes,B,24);total+=len(ok);passed+=int(ok.sum())
            pending.extend([ep,ti,i,ri,v] for v in use[~ok])
    rem=np.asarray(pending,dtype=np.int32).reshape(-1,5)
    np.savez_compressed(out/'pending-pure-core-5.npz',boxes=rem,level=lev,n=n)
    report=dict(input_cells=len(data),source_radial_cells=use_source,proved=passed,
        unresolved=len(rem),Q=Q,T=T,time_weight_scale=TW,threshold=B)
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n');print('HIGH_PRECISION_SPINDLE_HULL',json.dumps(report),flush=True)

if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
