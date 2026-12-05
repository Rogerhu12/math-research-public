"""Resolve which actual rim harmonic measures conflict with angular invariance, including exact dyadic matrix checks."""
import hashlib,json,sys,time
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import numpy as np
from scipy.linalg import cholesky,eigh,solve_triangular
from scipy.optimize import brentq


def strongest_partner(a,ids,L,U):
    """Maximize the directed two-space correlation lower bound with the first vector fixed."""
    D=U-L;block=U[np.ix_(ids,ids)]
    S=solve_triangular(cholesky(block,lower=False),np.eye(len(ids)))
    m=S.T@((L+U)@a)[ids];d=max(0.,a@D@a)
    eig,V=eigh(S.T@D[np.ix_(ids,ids)]@S)
    axes=d*np.maximum(0.,eig);z=V.T@m
    nz=axes>1e-22
    if not np.any(nz):res=z
    elif np.sum(z[nz]**2/axes[nz])<=1:
        res=np.where(nz,0.,z)
    else:
        def phi(t):return np.sum(axes[nz]*(z[nz]/(axes[nz]+t))**2)-1
        top=max(1.,np.linalg.norm(z)*np.sqrt(max(axes)))
        while phi(top)>0:top*=2
        q=brentq(phi,0.,top,xtol=1e-15)
        res=z.copy();res[nz]=q*z[nz]/(axes[nz]+q)
    n=np.linalg.norm(res)
    if n<1e-16:
        v=m/max(1e-16,np.linalg.norm(m))
    else:v=V@(res/n)
    b=np.zeros(len(a));b[ids]=S@v
    return b,float(n/(2*np.sqrt(a@U@a)))


def upper_sqrt(x,digits=86):
    if x<0:raise ValueError('Negative squared interval radius')
    scale=1<<digits
    q=isqrt((x.numerator*scale**2)//x.denominator)
    return F(q+(q*q*x.denominator<x.numerator*scale**2),scale)


def exact(a,b,Lo,Up):
    # A common integer scale preserves a,b directions. Input binary64 matrices are interpreted exactly.
    af=[F(int(x),1<<37) for x in np.rint(a/max(abs(a))*(1<<37))]
    bf=[F(int(x),1<<37) for x in np.rint(b/max(abs(b))*(1<<37))]
    bil=lambda x,M,y:sum(x[i]*M[i][j]*y[j] for i in range(len(x)) if x[i] for j in range(len(y)) if y[j])
    ua=bil(af,Up,af);ub=bil(bf,Up,bf)
    da=ua-bil(af,Lo,af);db=ub-bil(bf,Lo,bf)
    m=abs(bil(af,Up,bf)+bil(af,Lo,bf))
    if ua<=0 or ub<=0 or da<0 or db<0:raise ValueError('The frozen form pair has invalid directional energies')
    value=(m-upper_sqrt(da*db))/(2*upper_sqrt(ua*ub))
    n=value.numerator*(1<<48)//value.denominator
    return dict(certified_integer=n,denominator=1<<48,lower=float(F(n,1<<48)),
                first=[int(x*(1<<37)) for x in af],second=[int(x*(1<<37)) for x in bf],vector_denominator=1<<37)


def separated(L,U):
    n=len(L);m=(n-1)//4
    if n!=1+4*m or m<1:raise ValueError('The two rim traces require paired cosine and sine orders')
    sides=[[np.arange(1+2*m*j+2*i,1+2*m*j+2*i+2) for i in range(m)] for j in (0,1)]
    bands=[np.array([0])]+[np.r_[sides[0][i],sides[1][i]] for i in range(m)]
    Lo=[[F(float(x)) for x in row] for row in L];Up=[[F(float(x)) for x in row] for row in U]
    if not (np.array_equal(L,L.T) and np.array_equal(U,U.T)):raise ValueError('The two saved forms must be symmetric')
    pairs=[]
    for side in (0,1):
        for i in range(m):pairs.append((f'capacity_to_rim_{side}_frequency_{i+1}',bands[0],sides[side][i]))
        pairs.append((f'capacity_to_all_frequencies_on_rim_{side}',bands[0],np.concatenate(sides[side])))
    pairs.append(('capacity_to_all_nonconstant_traces',bands[0],np.concatenate(bands[1:])))
    for mask in range(1,1<<(m+1)):
        if not mask&1 or mask==(1<<(m+1))-1:continue
        x=np.concatenate([c for i,c in enumerate(bands) if mask&(1<<i)])
        y=np.concatenate([c for i,c in enumerate(bands) if not mask&(1<<i)])
        pairs.append((f'cross_frequency_partition_{mask}',x,y))
    results=[]
    for name,ei,fi in pairs:
        bu=U[np.ix_(ei,ei)]
        ev,V=eigh(bu)
        candidates=[np.eye(len(ei))[j] for j in range(len(ei))]+[V[:,j] for j in range(len(ei))]
        best=None
        for v in candidates:
            a=np.zeros(n);a[ei]=v
            prev=-np.inf
            for j in range(18):
                b,value=strongest_partner(a,fi,L,U)
                if max(abs(b))==0:break
                if best is None or value>best[0]:best=(value,a.copy(),b.copy())
                if len(ei)==1 or value<=prev+1e-10:break
                prev=value;a,_=strongest_partner(b,ei,L,U)
                if max(abs(a))==0:break
        if best is not None:
            val,a,b=best
            cert=exact(a,b,Lo,Up)
            results.append(dict(component=name,proposal=val,**cert))
    return results


def main():
    cfg,folder,out=map(Path,sys.argv[1:]);c=json.loads(cfg.read_text());start=time.perf_counter_ns()
    report={'layouts':[]}
    for obj in c['operator']['physical_capacity_profiles']:
        p=folder/obj['name']
        with p.open('rb') as file:
            if p.stat().st_size!=obj['bytes'] or hashlib.file_digest(file,'sha256').hexdigest()!=obj['sha256']:raise ValueError(p)
        with np.load(p) as z:
            rows=separated(z['lower'],z['upper'])
        item=dict(input=obj,certificate_count=len(rows),selected=max(rows,key=lambda r:r['lower']),all=rows)
        report['layouts'].append(item)
        concise=[(r['component'],r['lower']) for r in rows]
        print('POLAR_CROSS_FREQUENCY',json.dumps(dict(input=obj,rows=concise,selected=item['selected'])),flush=True)
    report['inner_ns']=time.perf_counter_ns()-start
    (out/'summary.json').write_text(json.dumps(report)+'\n')

if __name__=='__main__':main()
