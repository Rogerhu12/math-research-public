"""Directed macroscopic motion for the actual degree-one harmonic material charts.

A rigorous inverse bound converts an exact rational cardinal-spline residual
to a material error. The true physical world derivative then covers both
normal-offset endpoints. When needed the complete orthogonal Procrustes
energy is certified without resolving the signs of any singular vectors.
"""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import json,time
import numpy as np
from flint import arb,ctx
from scipy.spatial.distance import pdist,squareform
import r940_enclose_the_true_parallel_area_increment_and_both_actual_material_chords_on_a_complete_compactly_repaired_torus as paid
import r940_measure_the_full_harmonic_material_metric_and_all_terminal_two_mark_translations_of_the_area_normalized_parallel_torus as atlas
prev=paid.previous
first=prev.first
A=prev.A
ff=prev.ff
Q=2**24
DEN=2**45
# Directed area intervals and the ratio of their endpoints from 48137586207.
SLO=F(997644448259,10**12)
SHI=F(1003968192855,10**12)
DET=F(18577826563242186723600,58366651170721628160000)
def norm(v):return first.dot(v,v).sqrt()
def frob(m):return sum(first.dot(v,v) for v in m).sqrt()
def single(co,q):
    # Integrate the cardinal quintic at one dyadic material coordinate exactly.
    dims=co.shape[:2];starts=[];weights=[]
    for a,m in enumerate(dims):
        v=q[a]*m;h=int(v//1);starts.append(h)
        weights.append([sum((-1)**j*comb(6,j)*max(F(0),v-h-k+3-j)**5 for j in range(7))/120 for k in range(-2,4)])
    r=list(q)
    for j in range(6):
        for k in range(6):
            ij=co[(starts[0]+j-2)%dims[0],(starts[1]+k-2)%dims[1]]
            for a in range(2):r[a]+=weights[0][j]*weights[1][k]*F(int(ij[a]),Q)
    return r

def setup(world,t):
    z=world.m;mp=prev.dom.Map(z.world,z.repair['controls'],z.repair['labels'],F(t));par=z.parent
    raw=mp.under.data.astype(object);n,m=raw.shape[:2]
    drow=[F(5*i*int(np.max(abs(np.diff(raw,axis=j)))),int(mp.under.denom)) for i,j in ((n,2),(m,3))]
    lip=2*sum(drow)
    def gm(a,series,iv):
        return frob(a)+sum(2*frob(M)+norm(b)*iv.sqrt() for c,b,M in series)
    firststage=[(c,b,first.imul(k,first.eye())) for c,b,k in mp.under.one]
    lip=A(lip)*gm(mp.under.Aworld,firststage,mp.u1)*gm(first.eye(),mp.under.two,mp.u2)*abs(mp.s)
    lip*=frob(mp.lin)+sum(2*abs(k)/mp.inv[j%2].sqrt() for j,k in enumerate(mp.c))
    lip*=A(F(1316*1622,10**6))*(1+A(paid.fixed.OFFSET)/A(F(2,25)))
    c=first.blend(par['coef'],F(t));M=prev.matrix(c[:5],par['affine_basis']);iv=1/A(ff(par['width']))**2;gs=[]
    for label,k in zip(par['labels'],c[5:]):
        w=mp.true_six(tuple(ff(v) for v in label))
        gs.append((w[0],first.unit(first.cross(w[1],w[2])),k,iv))
    return mp,M,gs,paid.local_params(z,t*16),prev.dom.upper(lip,10**8)

def directed(scene,t,zlist,ids):
    co=scene['coefficients'][t*24].reshape(atlas.NX,atlas.NY,2)
    cn=co.reshape(-1,2)/Q
    z=np.array([[float(v) for v in zlist[i]] for i in ids])
    ox,mt,res=atlas.invert(cn,z)
    mp,M,gs,sites,lip=scene['input'][t]
    inverse=F(4,1)+4*(atlas.NX+atlas.NY)*F(int(np.max(abs(co))),Q)
    inverse/=DET;rows=[];maxerr=F(0);record=[]
    for p,i in zip(ox,ids):
        center=[F(round(float(x)*DEN),DEN) for x in p]
        U=single(co,center);rem=[a-b-round(a-b) for a,b in zip(U,zlist[i])]
        error=sum(map(abs,rem))*inverse*lip
        if error>F(1,10000):raise ArithmeticError(('material inverse accuracy',str(error)))
        y=paid.marked_value(prev.six(mp.true_six(tuple(center)),gs,M),sites)
        if error:
            e=arb(0,float(error)*1.0000001+1e-20);y=[a+e for a in y]
        rows.append(y);maxerr=max(maxerr,error)
        record.append(dict(material=i,center=[str(x) for x in center],inverse_residual=[str(v) for v in rem],
                           world_bounds=[prev.floors(v) for v in y]))
    return rows,record,dict(max_position_error=str(maxerr),physical_lipschitz=str(lip),inverse_lipschitz=str(inverse))

def covariance(X,Y,w):
    def mean(v):return [sum(z*a[j] for z,a in zip(w,v)) for j in range(3)]
    u,v=mean(X),mean(Y)
    x=[first.minus(a,u) for a in X];y=[first.minus(a,v) for a in Y]
    ax=sum(a*first.dot(p,p) for a,p in zip(w,x));by=sum(a*first.dot(p,p) for a,p in zip(w,y))
    C=[[sum(a*p[i]*q[j] for a,p,q in zip(w,x,y)) for j in range(3)] for i in range(3)]
    # tr(S)+tr(C^T S^-1 C) is twice an upper bound for the nuclear norm.
    matrix=np.asarray(C,float);U,s,V=np.linalg.svd(matrix)
    S=(U*np.maximum(s,1e-4))@U.T;S=np.rint((S+S.T)*2**28).astype(np.int64)
    S=[[A(F(int(c),2**29)) for c in row] for row in S];adj=[]
    for i in range(3):
        row=[]
        for j in range(3):
            r=[k for k in range(3) if k!=j];l=[k for k in range(3) if k!=i]
            row.append((-1)**(i+j)*(S[r[0]][l[0]]*S[r[1]][l[1]]-S[r[0]][l[1]]*S[r[1]][l[0]]))
        adj.append(row)
    det=sum(S[0][j]*adj[j][0] for j in range(3))
    if not(S[0][0]>0 and adj[2][2]>0 and det>0):raise ArithmeticError('nuclear-norm upper test')
    nuclear=(sum(S[i][i] for i in range(3))+sum(C[i][j]*adj[i][k]*C[k][j] for i in range(3) for j in range(3) for k in range(3))/det)/2
    sq=ax+A(SLO)**2*by-2*A(SHI)*nuclear
    return sq.sqrt() if sq>0 else arb(0)

def main():
    tic=time.monotonic();ctx.prec=160;world=atlas.Scene()
    art=np.load(next(Path('positive-charts').rglob('positive-marked-material-lifts-and-the-complete-unfiltered-area-on-the-parallel-torus.npz')))
    if not np.allclose(art['origins'][[0,-1]]%1,0):raise ValueError('unexpected terminal origin')
    # Independent rational determinant verified by comparing every coefficient.
    lo,den=atlas.exact_orientation(art['coefficients'])
    if F(lo,den)!=DET:raise ArithmeticError('unregistered chart coefficients')
    zlist=[(F(i,64),F(j,40)) for i in range(64) for j in range(40)];z=np.asarray(zlist,float)
    xy=[];s=F(1,2)*(SLO+SHI)
    for t in (0,1):
        p,mt,res=atlas.invert(art['coefficients'][24*t]/Q,z)
        x,_=world.physical(F(t),p);xy.append(x if not t else float(s)*x)
    delta=abs(pdist(xy[0])-pdist(xy[1]));i,j=np.unravel_index(np.argmax(squareform(delta)),(len(z),len(z)))
    idx=np.flatnonzero(np.all(art['endpoint_beta']==0,axis=1))
    if len(idx)!=1:raise ArithmeticError('zero-shift weight witness')
    allw=art['material_weights_2p24'][idx[0]];order=np.argsort(-allw)
    scene=dict(coefficients=art['coefficients'],input=[setup(world,t) for t in (0,1)])
    attempts=[];allrecords=[]
    for population in (2,16,48,160,len(z)):
        ids=list(map(int,[i,j] if population==2 else order[:population]));data=[directed(scene,t,zlist,ids) for t in (0,1)]
        X,Y=[q[0] for q in data]
        if population==2:
            l=norm(first.minus(*X));h=norm(first.minus(*Y))
            v=max(prev.dom.lower((A(SLO)*h-l)/2,10**10),prev.dom.lower((l-A(SHI)*h)/2,10**10))
        else:
            wt=np.array([allw[x] for x in ids]);v=prev.dom.lower(covariance(X,Y,[A(F(int(k),int(sum(wt)))) for k in wt]),10**10)
        attempts.append(dict(population=population,value=str(v),indices=ids,geometric_errors=[q[2] for q in data]))
        allrecords.append([q[1] for q in data])
        print('DIRECTED REGISTERED WITNESS',population,str(v),flush=True)
        if v>F(3,10)*F(95379,10000):break
    out=dict(value=str(v),passes=bool(v>F(3,10)*F(95379,10000)),population=population,
             trials=len(attempts),raw_diameter_upper='95379/10000',phase=1,seconds=time.monotonic()-tic)
    Path('directed-registered-harmonic-world-witness.json').write_text(json.dumps(dict(summary=out,attempts=attempts,sources=allrecords)))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
