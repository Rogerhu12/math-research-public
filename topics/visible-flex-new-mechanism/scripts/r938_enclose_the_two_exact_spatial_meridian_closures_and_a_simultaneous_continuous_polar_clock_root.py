"""Certify the two exact meridian endpoint corrections and the continuous two-parameter common clock."""
from fractions import Fraction as F
from itertools import combinations
from math import comb,ceil
import hashlib
import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np
from flint import arb,arb_mat,ctx
from numpy.polynomial.legendre import leggauss

ctx.prec=160
def fr(x):return F.from_float(float(x))
def ar(x):
    if isinstance(x,F):return arb(x.numerator)/arb(x.denominator)
    return arb(x)
def low(x):return np.nextafter(float(ar(x).lower()),-np.inf)
def high(x):return np.nextafter(float(ar(x).upper()),np.inf)
def poly(P,x):
    s=P[-1]
    for y in P[-2::-1]:s=s*x+y
    return s

def basis_parts(br):
    # Exact power coefficients in the local variable t=(y-a)/(b-a).
    T=[br[0]]*3+br+[br[-1]]*3;n=len(T)-4
    out=[]
    for j,(a,b) in enumerate(zip(br,br[1:])):
        k=j+3;old={k:[F(1)]}
        for degree in range(1,4):
            cur={}
            for i in range(k-degree,k+1):
                arr=[F(0)]*(degree+1)
                if i in old and T[i+degree]>T[i]:
                    den=T[i+degree]-T[i]
                    for p,c in enumerate(old[i]):arr[p]+=c*(a-T[i])/den;arr[p+1]+=c*(b-a)/den
                if i+1 in old and T[i+degree+1]>T[i+1]:
                    den=T[i+degree+1]-T[i+1]
                    for p,c in enumerate(old[i+1]):arr[p]+=c*(T[i+degree+1]-a)/den;arr[p+1]-=c*(b-a)/den
                cur[i]=arr
            old=cur
        out.append(old)
    return n,out

def leg_poly(n,x):
    a,b=1,x
    for k in range(1,n):a,b=b,((2*k+1)*x*b-k*a)/(k+1)
    return b,a

def quad():
    g,_=leggauss(10);z=[]
    for f in g:
        mid=fr(f);lo=mid-F(1,2**42);hi=mid+F(1,2**42)
        p0=leg_poly(10,lo)[0];p1=leg_poly(10,hi)[0]
        assert p0*p1<0
        for _ in range(72):
            m=(lo+hi)/2;p=leg_poly(10,m)[0]
            if p*p0<=0:hi=m
            else:lo=m
        x=arb(ar((lo+hi)/2),ar((hi-lo)/2).upper());P,P9=leg_poly(10,x)
        d=10*(P9-x*P)/(1-x*x);w=2/((1-x*x)*d*d)
        z.append(((1+x)/2,w/2))
    return z

def restore_axis(o,axis,g):
    br=list(map(fr,o['breaks']));n,parts=basis_parts(br)
    cs=list(map(lambda q:ar(fr(q)),o['axes'][axis]))
    original=cs.copy()
    for j,c0 in enumerate(cs):
        if c0<0:
            if not c0>ar(F(-1,10**8)):raise ArithmeticError('Substantial negative density')
            cs[j]=ar(0)
    cs[1]=cs[0]
    if axis==1:
        cs[-1]=ar(fr(o['axes'][0,-1]))*(ar(fr(o['theta'][1]))*ar(fr(o['ell'][1]))/(ar(fr(o['theta'][0]))*ar(fr(o['ell'][0])))).sqrt()
    theta=ar(fr(o['theta'][axis]));delta=ar(fr(o['delta']));Lambda=ar(fr(o['normalized_length']))
    h,zeta=[ar(fr(v)) for v in o['parameters'][:2]]
    M=[[ar(0) for _ in range(n)] for j in range(3)]
    for j,(a,b) in enumerate(zip(br,br[1:])):
        coeff=parts[j];width=b-a;div=max(1,ceil(float(width)*340))
        for i,P in coeff.items():M[0][i]+=ar(width*sum(v/F(k+1) for k,v in enumerate(P)))
        # Gaussian quadrature integrates the cubic basis times each fifth-order
        # Taylor polynomial in the cubic phase exactly (degree at most 18).
        # Both the exact integral and the positive quadrature incur the phase remainder.
        err=2*ar(width)*(ar(F(3,4))*theta*ar(width/F(div)))**6/720
        for i in coeff:
            for q in (1,2):M[q][i]+=arb(0,err.upper())
        for j0 in range(div):
            for node,w in g:
                t=(j0+node)/div;y=ar(a)+ar(width)*t
                ph=theta*y*(3-y*y)/2;cc=ph.cos();ss=ph.sin()
                for i,P in coeff.items():
                    W=ar(width)*w/div*poly([ar(z) for z in P],t)
                    M[1][i]+=W*cc;M[2][i]+=W*ss
    v=o['positions'][axis];desired=[Lambda-(1+delta)*theta,zeta*ar(fr(v[0]))-(1+delta)*theta.sin(),
                    h-zeta*ar(fr(v[1]))-(1+delta)*(1-theta.cos())]
    rhs=arb_mat([[d-sum(a*b for a,b in zip(row,cs))] for d,row in zip(desired,M)])
    # The first two original controls are equal and must move as one.
    groups=[[0,1]]+[[i] for i in range(2,n-1)]
    available=[j for j,G in enumerate(groups) if all(cs[i]>ar(F(1,10**9)) for i in G)]
    mm=np.array([[sum(float(row[i].mid()) for i in G) for G in groups] for row in M])
    candidates=[]
    qrhs=np.array([float(rhs[k,0].mid()) for k in range(3)])
    for jj in combinations(range(len(groups)),3):
        AA=mm[:,jj];det=abs(np.linalg.det(AA))
        if det<1e-18:continue
        prem=np.linalg.solve(AA,qrhs)
        if any(float(cs[groups[p][0]].mid())+d < -1e-16 for p,d in zip(jj,prem)):continue
        candidates.append((sum(p in available for p in jj),det,jj))
    for _,_,idx in sorted(candidates,reverse=True):
        D=arb_mat([[sum(row[i] for i in groups[p]) for p in idx] for row in M])
        if D.det().contains(0):continue
        correction=D.solve(rhs)
        if all(cs[i]+correction[j,0]>=0 for j,p in enumerate(idx) for i in groups[p]):break
    else:raise ValueError('No positive endpoint correction for actual mirror '+str(axis))
    selected=[]
    for j,p in enumerate(idx):
        for i in groups[p]:cs[i]+=correction[j,0]
        selected.append(dict(indices=groups[p],change=str(correction[j,0])))
    # HiGHS variables with a negative signed floating zero or a genuine negative small coefficient
    # have different meanings. An unresolved negative coefficient is reported, never clipped here.
    if not all(z>=0 for z in cs):raise ArithmeticError('A registered density coefficient is negative')
    pol=[];arc=[];cum=ar(0);slope=[]
    for j,(a,b) in enumerate(zip(br,br[1:])):
        H=[sum(cs[i]*ar(P[k]) for i,P in parts[j].items()) for k in range(4)]
        pol.append(H);w=ar(b-a);A=ar(a)
        ph=[theta*(3*A-A**3)/2,theta*(3-3*A*A)*w/2,-theta*3*A*w*w/2,-theta*w**3/2]
        primitive=[cum+(1+delta)*ph[0],*(w*H[k-1]/k+(1+delta)*(ph[k] if k<4 else 0) for k in range(1,5))]
        arc.append(primitive);cum+=sum(w*H[k]/(k+1) for k in range(4))
        slope.append(high(max(abs(H[1]),abs(H[1]+H[2]),abs(H[1]+2*H[2]+3*H[3]))/w))
    return Band(br,pol,slope),Band(br,arc,None),dict(maximum_coefficient_change=str(max(abs(c-d) for c,d in zip(cs,original))),pole_density=str(cs[0]),terminal_density=str(cs[-1]),pivots=selected,determinant=str(D.det()),residual_before=[str(rhs[j,0]) for j in range(3)])

def dn(a):return np.nextafter(a,-np.inf)
def up(a):return np.nextafter(a,np.inf)
def add(A,B):return dn(A[0]+B[0]),up(A[1]+B[1])
def neg(A):return -A[1],-A[0]
def sub(A,B):return add(A,neg(B))
def mul(A,B):
    L=np.minimum(np.minimum(A[0]*B[0],A[0]*B[1]),np.minimum(A[1]*B[0],A[1]*B[1]))
    U=np.maximum(np.maximum(A[0]*B[0],A[0]*B[1]),np.maximum(A[1]*B[0],A[1]*B[1]))
    return dn(L),up(U)
def C(x):return x,x
def posdiv(A,B):
    assert np.all(B[0]>0)
    return mul(A,(dn(1/B[1]),up(1/B[0])))
def positive(A):return np.maximum(A[0],0),np.maximum(A[1],0)
def sq(A):
    a,b=A
    return np.maximum(0,dn(np.where(a*b<=0,0,np.minimum(a*a,b*b)))),up(np.maximum(a*a,b*b))
def sqrt(A):return np.maximum(0,dn(np.sqrt(np.maximum(0,A[0])))),up(np.sqrt(np.maximum(0,A[1])))

class Band:
    def __init__(self,br,rows,slopes):
        self.b=np.array([float(x) for x in br])
        self.lo=np.array([[low(z) for z in row] for row in rows])
        self.hi=np.array([[high(z) for z in row] for row in rows])
        self.c=(self.lo+self.hi)/2
        self.slope=slopes
    def idx(self,y):return np.clip(np.searchsorted(self.b,y,side='right')-1,0,len(self.b)-2)
    def at(self,y):
        j=self.idx(y)
        t=posdiv(sub(C(y),C(self.b[j])),sub(C(self.b[j+1]),C(self.b[j])))
        v=self.lo[j,-1],self.hi[j,-1]
        for p in range(self.c.shape[1]-2,-1,-1):
            v=add(mul(v,t),(self.lo[j,p],self.hi[j,p]))
        return v
    def range(self,yl,yh):
        mid=(yl+yh)/2;v=self.at(mid)
        i,j=self.idx(yl),self.idx(yh);m=np.asarray(self.slope)
        e=m[i].copy()
        for k in range(1,int(max(j-i))+1):e=np.maximum(e,m[np.minimum(i+k,j)])
        d=up(e*up(np.maximum(mid-yl,yh-mid)))
        return dn(v[0]-d),up(v[1]+d)
    def inverse(self,x,L):
        goals=mul(C(x),C(L));g=L*x
        vals=self.at(self.b);grid=(vals[0]+vals[1])/2
        j=np.clip(np.searchsorted(grid,g)-1,0,len(self.b)-2)
        a=self.b[j];b=self.b[j+1];v=np.clip((g-grid[j])/(grid[j+1]-grid[j]),0,1);c=self.c[j]
        for _ in range(9):
            resid=(((c[:,4]*v+c[:,3])*v+c[:,2])*v+c[:,1])*v+c[:,0]-g
            slope=((4*c[:,4]*v+3*c[:,3])*v+2*c[:,2])*v+c[:,1]
            v=np.clip(v-resid/slope,0,1)
        y=a+(b-a)*v;pad=2e-12*np.ones(len(x))
        for it in range(15):
            lo=np.maximum(0.,dn(y-pad));hi=np.minimum(1.,up(y+pad))
            ok=((lo==0)|(self.at(lo)[1]<=goals[0])) & ((hi==1)|(self.at(hi)[0]>=goals[1]))
            if np.all(ok):return lo,hi
            pad=np.where(ok,pad,pad*4)
        raise ArithmeticError('The directed monotone density inverse did not bracket its physical target')

def bs_field(br,cs):
    _,p=basis_parts(br);H=[];slopes=[]
    for j,P in enumerate(p):
        h=[sum(cs[i]*ar(q[m]) for i,q in P.items()) for m in range(4)]
        H.append(h);slopes.append(high(max(abs(h[1]),abs(h[1]+h[2]),abs(h[1]+2*h[2]+3*h[3]))/ar(br[j+1]-br[j])))
    return Band(br,H,slopes)


def physical_bounds(density,arc,x,L,theta,delta):
    ly,hy=arc.inverse(x,L)
    b=positive(density.range(ly[:-1],hy[1:]))
    # Each true cell has theta'_min at the larger true y and theta'_max at the smaller.
    g=positive(mul(mul(C(1.5),C(theta)),sub(C(1.),sq((ly[:-1],hy[1:])))))
    c=add(C(1.),C(delta))
    D1=add(mul(c,C(g[0])),C(b[1]));D2=add(mul(c,C(g[1])),C(b[0]))
    nl=np.where(g[0]==0,0,dn(g[0]/np.maximum(D1[1],1e-280)))
    nu=np.minimum(up(1/c[0]),np.where(D2[0]>0,up(g[1]/np.maximum(D2[0],1e-280)),np.inf))
    return np.maximum(0,nl),nu

def minor(a,b,t):
    # 2/(1/a+1/b+hypot(1/a-1/b,t)) increases in both rates.
    d=add(add(C(a),C(b)),sqrt(add(sq(sub(C(a),C(b))),sq(mul(mul(C(t),C(a)),C(b))))))
    p=mul(C(2.),mul(C(a),C(b)))
    return np.maximum(0,dn(p[0]/np.maximum(d[1],1e-280))),np.where(d[0]>0,up(p[1]/np.maximum(d[0],1e-280)),up(np.minimum(a,b)))

def bump(xl,xh,a,b):
    width=sub(C(b),C(a));t=posdiv(sub((xl,xh),C(a)),width)
    t=(np.clip(t[0],0,1),np.clip(t[1],0,1))
    h=positive(mul(t,sub(C(1.),t)))
    h=(h[0],np.minimum(.25,h[1]))
    return positive(mul(C(64.),mul(sq(h),h)))

def transfer(k,dt):
    # dt is positive and tiny. The complete sine and cosine remainder is
    # bounded by the first omitted term of the alternating series.
    z=mul(sq(dt),C(k))
    assert max(z[1])<.01
    c=add(sub(C(1.),mul(z,C(.5))),posdiv(sq(z),C(24.)))
    c=add(c,(dn(-z[1]**3/719.),0.))
    a=add(sub(C(1.),posdiv(z,C(6.))),posdiv(sq(z),C(120.)))
    a=mul(dt,add(a,(dn(-z[1]**3/5039.),0.)))
    b=neg(mul(C(k),a))
    lo=np.stack((c[0],a[0],b[0],c[0]),axis=-1).reshape(-1,2,2)
    hi=np.stack((c[1],a[1],b[1],c[1]),axis=-1).reshape(-1,2,2)
    while len(lo)>1:
        n=len(lo)//2*2;L0,L1=lo[1:n:2],hi[1:n:2];R0,R1=lo[:n:2],hi[:n:2]
        l=np.empty_like(L0);h=np.empty_like(L0)
        for i in range(2):
            for j in range(2):
                p=[mul((L0[:,i,v],L1[:,i,v]),(R0[:,v,j],R1[:,v,j])) for v in range(2)]
                l[:,i,j],h[:,i,j]=add(*p)
        if n<len(lo):l=np.concatenate((l,lo[-1:]));h=np.concatenate((h,hi[-1:]))
        lo,hi=l,h
    return (lo[0,0,1],hi[0,0,1]),(lo[0,1,1],hi[0,1,1])

def arfield(V):
    return arb(ar(fr((V[0]+V[1])/2)),ar(fr(np.nextafter(max((V[0]+V[1])/2-V[0],V[1]-(V[0]+V[1])/2),np.inf))).upper())

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    rec=dict(status='entered',cycles=[],previous_physical_optimizations=0,previous_endpoint_root_solves=0)
    def save():
        rec['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp';p.write_text(json.dumps(rec,allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(k,v):print(k,json.dumps(v,allow_nan=False),flush=True)
    try:
        spec=cfg['input_objects']['root'];p=tmp/spec['name'];raw=p.read_bytes()
        assert len(raw)==spec['bytes'] and hashlib.sha256(raw).hexdigest()==spec['sha256']
        with np.load(p,allow_pickle=False) as z:o={k:z[k].copy() for k in z.files}
        G=quad();axes=[restore_axis(o,i,G) for i in (0,1)]
        rec['exact_endpoint_corrections']=[v[2] for v in axes];save()
        L=float(o['normalized_length']);assert L>0 and ar(fr(L))<2*arb.pi()
        zeta=ar(fr(o['parameters'][1]));target=ar(fr(o['Pj']))*zeta;v=ar(fr(o['vj']));Y=-v/target
        assert v>0 and target>0
        theta=list(map(float,o['theta']));delta=float(o['delta'])
        # Restore the exact pole product and exact terminal shape on the corrected physical curves.
        c0=[]
        for i in (0,1):
            a=ar(F(3,2))*ar(fr(theta[i]));b=arb(axes[i][2]['pole_density'])
            c0.append(a/((1+ar(fr(delta)))*a+b))
        w0=max(c0);w1=max(ar(fr(z)) for z in o['ell'])/zeta
        wc=[w0,w0,*[ar(fr(z)) for z in o['multiplier_controls'][2:-1]],w1]
        if not all(z>=0 and z<=1 for z in wc):raise ValueError('Exact multiplier values outside the convex hull')
        W=bs_field(list(map(fr,o['multiplier_breaks'])),wc)
        par=np.array(o['verification_parameters']);wins=o['windows']
        assert wins[0,1]<=wins[1,0] and abs(par).max()<1
        # Include the greatest corner of the big rectangle to guarantee positive radius
        # throughout all interpolation paths. Positivity follows from the end sign and L<2pi.
        assert par.shape==(4,2) and par[0,0]==par[1,0]<par[2,0]==par[3,0]
        assert par[0,1]<par[1,1] and par[2,1]<par[3,1]
        cases=np.vstack((par,np.max(par,axis=0)))
        for levels in cfg['operator']['directed_cells']:
            count=int(levels);assert count&(count-1)==0
            x=np.arange(count+1)/count;xl,xh=x[:-1],x[1:]
            ab=[physical_bounds(d,p,x,L,t,delta) for (d,p,_),t in zip(axes,theta)]
            xx=(xl,xh);t=mul(C(.015),sq(mul(C(4.),mul(xx,sub(C(1.),xx)))))
            lo=minor(ab[0][0],ab[1][0],t[1])[0];hi=minor(ab[0][1],ab[1][1],max0(t[0]))[1]
            wbare=W.range(xl,xh);wbare=(max0(wbare[0]),np.minimum(wbare[1],1.))
            windows=[bump(xl,xh,float(a),float(b)) for a,b in wins];records=[]
            for coeff in cases:
                shift=add(mul(C(coeff[0]),windows[0]),mul(C(coeff[1]),windows[1]))
                w=add(wbare,mul(mul(wbare,sub(C(1.),wbare)),shift))
                k=mul((lo,hi),(max0(w[0]),np.minimum(1.,w[1])))
                k0=max0(k[0]);k1=np.minimum(1.,k[1])
                if np.any(k0>k1):raise ValueError('Lost the ordered curvature input')
                dt=posdiv(C(L),C(float(count)))
                Pl,vl=transfer(k1,dt);Pu,vu=transfer(k0,dt)
                pl,pu=arfield(Pl),arfield(Pu);vl,vu=arfield(vl),arfield(vu)
                positive=bool(pl>0 and pu>0)
                records.append(dict(coefficients=coeff.tolist(),positive=positive,
                    radius_difference=[low(pl-target),high(pu-target)],
                    logarithmic_slope_difference=[low(vl/pl-Y),high(vu/pu-Y)] if positive else None))
            good=all(r['positive'] for r in records)
            if good:
                good=all(records[i]['logarithmic_slope_difference'][0]>0 and records[i+1]['logarithmic_slope_difference'][1]<0 for i in (0,2))
                good=good and all(r['radius_difference'][0]>0 for r in records[:2]) and all(r['radius_difference'][1]<0 for r in records[2:4])
            row=dict(cells=count,corners=records,simultaneous_continuous_root=bool(good))
            rec['cycles'].append(row);save();emit('DIRECTED_CONTINUOUS_MERIDIAN_CLOCK_LEVEL',row)
            if good:break
        rec['status']='complete';rec['existence']=rec['cycles'][-1]['simultaneous_continuous_root'];save()
        emit('DIRECTED_CONTINUOUS_MERIDIAN_ROOT',dict(existence=rec['existence'],corrections=rec['exact_endpoint_corrections'],
                   last=rec['cycles'][-1],input=spec))
    except BaseException as e:
        rec.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:emit('DIRECTED_CONTINUOUS_MERIDIAN_FINAL',dict(status=rec['status'],inner_ns=rec['inner_ns'],error=rec.get('error')))

def max0(a):return np.maximum(0.,a)
if __name__=='__main__':main()
