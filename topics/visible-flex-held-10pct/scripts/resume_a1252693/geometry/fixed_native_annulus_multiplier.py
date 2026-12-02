"""Certify the real-angle radial derivative multiplier throughout the four saved piecewise-Hermite annuli."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import numpy as np
from affine_macro_model import metric_key,specification,install_background
from annulus_lobatto import Annulus,Q,R,W,fl,interpolated,physical,restrict_or_lift

N=128
UNIT=1<<24
def sha(p):
    with p.open('rb') as file:return hashlib.file_digest(file,'sha256').hexdigest()
def encode(f):return dict(numerator=str(f.numerator),denominator=str(f.denominator),display=float(f))
def exact(z):return F(float(z))
def floor(z):return z.numerator//z.denominator
def ceil(z):return -floor(-z)


def cosine_table(m):
    # phi=2 atan(l/N) on [0,pi/2], then reflect. All table endpoints are rational.
    rows=[]
    for l in range(N+1):
        x=F(N*N-l*l,N*N+l*l)
        t=[F(1),x]
        for k in range(2,m+1):t.append(2*x*t[-1]-t[-2])
        rows.extend([[floor(UNIT*z) for z in t],[floor(UNIT*((-1)**k)*z) for k,z in enumerate(t)]])
    return np.asarray(rows,dtype=np.int64).T.copy()


def exp_upper(x):
    # Repeated upward rational rounding. exp(x/n) <= 1/(1-x/n).
    n=1<<20;u=1<<160;a=F(ceil(u/(1-x/n)),u)
    for _ in range(20):a=F(ceil(u*a*a),u)
    return a


def metric_bounds(g,x,inner):
    cells=g['log_bernstein'];end=F(cells[-1][1]);a=max(F(q) for _,_,c in cells for q in c)
    # Include both the binary64 chart origin and the exact analytic RO*exp(-end).
    inner=max(inner,fl.RO*exp_upper(-end))
    maxr=inner*exp_upper(exact(x[-1]));micro=inner*exp_upper(end)
    assert maxr < F(3,10) and micro<F(11,10**6)
    parts=g['macro_affine']['windows'];add=sum(abs(F(z[3])) for z in parts if z[0]=='absolute')
    rat=sum(abs(F(z[3])) for z in parts if z[0]=='relative')
    assert min(F(z[1]) for z in parts)>micro
    # On all active macro supports r<R, the base regular factor is >=8/15.
    endpoints=sorted({F(z[i]) for z in parts for i in (1,2)})
    active=max(sum(abs(F(q))/l for kind,x,y,q in parts if kind=='absolute' and F(x)<=l and h<=F(y))
               for l,h in zip(endpoints[:-1],endpoints[1:],strict=True))
    assert endpoints[-1]<exact(R) and rat<F(19,1000) and active<F(141,1000)
    assert fl.K*F(8,15)*(1-rat)-active>0
    # The regular shape k*(1-2s/3+s^2/5) lies in [0,k] for 0<=s<2.
    assert (maxr/exact(R))**2<2 and all(F(q)>=0 for _,_,c in cells for q in c)
    microW=F(1,40000);regularW=F(17,100);crossW=F(4,5)
    assert micro*a<microW and maxr*fl.K*(1+rat)+add<regularW and maxr*max(a,fl.K)*(1+rat)+add<crossW
    return [microW if exact(r)<=end else regularW if exact(l)>=end else crossW for l,r in zip(x[:-1],x[1:],strict=True)]


def certify(y,v,t,wb,table):
    n,k=y.shape;m=(k-1)//2
    # Common integer denominator Q^2 for sampled polynomial lower/upper bounds.
    # Between samples |S''| times max angular gap squared /8; phi gaps <=2/N.
    assert UNIT%(2*N*N)==0
    angular_scale=UNIT//(2*N*N)
    D_lower=F(1);slo=None;shi=None;counts=0;saved=[]
    for i in range(n-1):
        h=(exact(t[i+1])-exact(t[i]))/3
        l=[exact(a) for a in y[i]];r=[exact(a) for a in y[i+1]]
        dl=[a+h*exact(b) for a,b in zip(l,v[i],strict=True)]
        dr=[a-h*exact(b) for a,b in zip(r,v[i+1],strict=True)]
        emax=1+wb[i]**2;table_rows=[];budgets=[]
        for b in (l,dl,dr,r):
            p=list(b[m:]);p[0]+=1
            ut=sum(abs(2*j*u) for j,u in enumerate(b[:m],1))
            D_lower=min(D_lower,1-wb[i]**2*(ut*ut+sum(abs(q) for q in p)**2))
            for e in (F(1),emax):
                s=[p[0]]+[p[j]-4*j*j*e*b[j-1] for j in range(1,m+1)]
                a=[floor(UNIT*v) for v in s]
                # |s_k-a_k/Q|<1/Q, ||cos-b/Q||<=1/Q, |cos|<=1.
                # The derivative bound uses |s_k| <= (|a_k|+1)/Q.
                err=(m+1)*UNIT+sum(abs(z) for z in a)+angular_scale*sum(j*j*(abs(z)+1) for j,z in enumerate(a))
                assert sum(abs(z) for z in a)*UNIT+err<2**62
                table_rows.append(a);budgets.append(err)
        vals=np.asarray(table_rows,np.int64)@table
        lo=int(np.min(np.min(vals,axis=1)-budgets));hi=int(np.max(np.max(vals,axis=1)+budgets))
        if slo is None or lo<slo:slo=lo;imin=i
        if shi is None or hi>shi:shi=hi;imax=i
        counts+=len(table_rows);saved.append([lo,hi])
    low=F(slo,UNIT**2);high=F(shi,UNIT**2)
    assert low>F(1,16) and high<2 and D_lower>F(1,16)
    return dict(all_radial_bernstein_times_metric_endpoints=counts,all_S_lower=encode(low),all_S_upper=encode(high),
                all_D_lower=encode(D_lower),weakest_lower_cell=imin,largest_upper_cell=imax,
                cell_intervals_sha256=hashlib.sha256(np.asarray(saved,dtype='<i8').tobytes()).hexdigest())


def diagnosis(md,t,y,v):
    # These are actual sampled-model reads at every node and original midpoint.
    # The finite original binary64 matrices and reported spectral data are diagnostics.
    m=md.M;k=2*m+1;h=np.diff(t);ym,vm=interpolated(y,v,h,.5)
    tt=np.r_[t,(t[:-1]+t[1:])/2];zz=np.vstack((y,ym));vz=np.vstack((v,vm));gw=np.r_[1.,np.full(m,2**-.5)]
    hsh=hashlib.sha256();emin=(float('inf'),);cmax=0.;skew=0.
    for j in range(0,len(tt),8):
        sel=slice(j,j+8);_,_,_,fv=physical(md,tt[sel],zz[sel],vz[sel],True)
        block=fv[:,m:,m:];hsh.update(np.ascontiguousarray(block,dtype='<f8').tobytes())
        A=gw[None,:,None]*block/gw[None,None,:];skew=max(skew,float(np.max(abs(A-A.swapaxes(1,2)))))
        ev,vec=np.linalg.eigh(.5*(A+A.swapaxes(1,2)));idx=int(np.argmin(ev[:,0]))
        cmax=max(cmax,float(max(ev[:,-1]/ev[:,0])));value=float(ev[idx,0])
        if value<emin[0]:emin=(value,j+idx,int(np.argmax(abs(vec[idx,:,0])))*2)
    re=float(md.background(np.array([tt[emin[1]]]))[0][0])
    return dict(original_binary64_blocks_sha256=hsh.hexdigest(),rows=len(tt),minimum_weighted_symmetric_eigenvalue=emin[0],
                argmin_kind='node' if emin[1]<len(t) else 'midpoint',argmin_index=emin[1]%len(t),
                radius=re,dominant_weighted_frequency=emin[2],maximum_symmetric_condition_ratio=cmax,maximum_weighted_skew=skew)


def run(a):
    read=lambda p:json.loads(p.read_bytes())
    rec=read(a.replay);g=read(a.geometry);assert sha(a.field)==rec['field']
    with np.load(a.field) as z:t=z['x'];H=z['Hphysical'];coef=z['coefficients'];base=z['y'].T;der=z['dy'].T
    assert len(t)==977 and metric_key(g)==rec['metric'] and g==specification(g['log_bernstein'],coef)
    fl.RO=Q(1,100000);grid=fl.numerical([(Q(l),Q(h),list(map(Q,c))) for l,h,c in g['log_bernstein']])
    wb=metric_bounds(g,t,exact(grid[0]));levels={}
    for m in (40,48):
        note=rec['levels'][str(m)];pp=a.partials/str(m)/'angular-ring/latest-homotopy.npz';assert sha(pp)==note['checkpoint']
        with np.load(pp) as z:
            assert np.array_equal(t,z['x']) and z['metric'].item()==rec['metric'] and float(z['fraction'])==note['actual_fraction']
            cases=[('seed',restrict_or_lift(base,m),restrict_or_lift(der,m)),('partial',z['y'].T,z['dy'].T)]
        md=Annulus(grid,np.r_[H,np.zeros(m-32)],np.zeros(m),512);install_background(md,coef)
        tab=cosine_table(m);rows={}
        for name,y,v in cases:
            rows[name]=dict(certificate=certify(y,v,t,wb,tab),sampled_original_blocks=diagnosis(md,t,y,v))
            print(m,name,rows[name]['certificate']['all_S_lower']['display'],flush=True)
        levels[m]=rows
    a.out.write_text(json.dumps(dict(source=sha(Path(__file__)),replay=sha(a.replay),field=sha(a.field),geometry=sha(a.geometry),
           angular_subdivisions_per_quadrant=N,fixed_point_scale=UNIT,levels=levels),indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('field','geometry','partials','replay','out'):p.add_argument('--'+name,type=Path,required=True)
    run(p.parse_args())
