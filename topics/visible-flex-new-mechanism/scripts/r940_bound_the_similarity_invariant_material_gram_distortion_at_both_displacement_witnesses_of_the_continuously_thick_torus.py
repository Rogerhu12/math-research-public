"""The registered endpoint tangents at the two preserved material labels.

All material inverse errors are obtained from exact spline residuals and the
proved inverse norm. Every touched quintic knot piece is included.
"""
from pathlib import Path
from fractions import Fraction as F
import itertools
import json
import math
import time
import numpy as np
from flint import arb,ctx
import r940_certify_the_two_true_material_witnesses_and_the_image_diameter_of_the_newly_repaired_physical_torus_at_its_terminal_phase as ep
dom=ep.dom;first=dom.first;A=first.A

def hull(a,b):return arb(A((a+b)/2),A((b-a)/2))
def basis(n,x):
    return np.array([math.comb(n,k)*x**k*(1-x)**(n-k) for k in range(n+1)],object)
def vec(z):return np.asarray(z,object)
def dot(u,v):return sum(x*y for x,y in zip(u,v))
def mat(A,v):return np.array([dot(row,v) for row in A],object)
def quad(a,v):return np.array([mat(a,u) for u in v],object)

def world(mp,W):
    V=quad(mp.under.Aworld,W)
    def do(x,src,inv):
        for c,b,m0 in src:
            c=vec(c);b=vec(b);M=vec(m0);d=x[0]-c
            f=(-(inv/2)*dot(d,d)).exp();y=b+mat(M,d)
            yield np.stack([y*f,*[(mat(M,v)-y*(inv*dot(d,v)))*f for v in x[1:]]])
    for inc in do(W,[(c,b,first.imul(m,first.eye())) for c,b,m in mp.under.one],mp.u1):V+=inc
    T=V.copy()
    for inc in do(V,mp.under.two,mp.u2):T+=inc
    for i in range(3):T[i]=T[i]*mp.s
    Z=quad(mp.lin,T)
    for i,(c,no,k) in enumerate(zip(mp.p,mp.n,mp.c)):
        n=vec(no);d=T[0]-vec(c);inv=mp.inv[i%2];g=(-inv*dot(d,d)/2).exp();p=d-n*dot(d,n);f=dot(p,p)/2
        Z[0]+=n*(g*k*f)
        for j in (1,2):Z[j]+=n*(g*k*dot(p-d*(inv*f),T[j]))
    return Z

def raw(mp,ranges,cell):
    co=mp.under;nx,ny=co.data.shape[:2];i,j=cell;P=co.data[i%nx,j%ny]
    t=hull(*ranges[0])*nx-i;u=hull(*ranges[1])*ny-j
    def evalnet(P,a,b,k):
        B=basis(a,t);C=basis(b,u)
        return np.array([sum(B[x]*C[y]*int(P[x,y,z]) for x in range(a+1) for y in range(b+1))*k/co.denom for z in range(3)],object)
    return np.stack([evalnet(P,5,5,1),evalnet(np.diff(P,axis=0),4,5,5*nx),evalnet(np.diff(P,axis=1),5,4,5*ny)])

def breaks(a,b,n,offset=F(0)):
    i=math.floor((a-offset)*n);j=math.floor((b-offset)*n)
    return [offset+F(k,n) for k in range(i+1,j+1) if a<offset+F(k,n)<b]

def chartjet(c,xy,unit):
    der=[];sh=c.shape[:2];off=[F(1,8),F(0)];ii=[]
    for axis in (0,1):
        a,b=xy[axis];n=sh[axis];i=math.floor(((a+b)/2-off[axis])*n)
        v=(hull(a,b)-A(off[axis]))*n-i;ii.append(i)
        def weights(r):
            d=5-r;w=[]
            for o in range(-2,4):
                h=3-o
                w.append(sum((-1)**j*math.comb(6,j)*(v+h-j)**d for j in range(h+1))*n**r/math.factorial(d))
            return np.array(w,object)
        der.append([weights(i) for i in (0,1)])
    D=np.eye(2,dtype=int).astype(object)
    for axis in (0,1):
        B=der[0][int(axis==0)];C=der[1][int(axis==1)]
        for k in (0,1):
            D[axis,k]+=sum(B[x]*C[y]*int(c[(ii[0]+x-2)%sh[0],(ii[1]+y-2)%sh[1],k]) for x in range(6) for y in range(6))/unit
    return D

def inv(D):
    d=D[0,0]*D[1,1]-D[0,1]*D[1,0]
    if not d>0:raise ArithmeticError('positive chart derivative not separated')
    return np.asarray([[D[1,1]/d,-D[0,1]/d],[-D[1,0]/d,D[0,0]/d]],object)

def endpoint(mp,m,t,p):
    atlas=first.driver.film.atlas;film=m.m.film;C=film.charts[32*t]
    lo,hi=atlas.box(C);max_entry=int(np.max(np.maximum(abs(lo),abs(hi))))
    cert=film.check;dm=F(int(cert['numerator']),int(cert['denominator']));mi=F(2*max_entry,14400*atlas.UNIT)/dm
    shift=[dom.ff(z) for z in film.shifts[t*32]];goal=[a+b for a,b in zip(p,shift)]
    numerical=atlas.inverse(film.chart(float(t)),np.asarray([goal],float))[0][0]
    mid=[dom.ff(y) for y in numerical];res=[u-v for u,v in zip(ep.chart(C,mid,atlas.UNIT),goal)]
    r=mi*sum(abs(v-round(v)) for v in res)
    netshape=mp.under.data.shape[:2];gr=[]
    for k,x in enumerate(mid):
        a=x-r;b=x+r;d=breaks(a,b,netshape[k])+breaks(a,b,C.shape[k],F(1,8) if k==0 else F(0))
        points=sorted(set([a,*d,b]));gr.append(list(zip(points,points[1:])) or [(a,b)])
    merged=None;cnt=0
    for x,y in itertools.product(*gr):
        xy=[x,y];cell=[math.floor((a+b)*n/2) for (a,b),n in zip(xy,netshape)]
        T=world(mp,raw(mp,xy,cell))[1:];J=inv(chartjet(C,xy,atlas.UNIT))
        T=J@T;G=T@T.T
        if merged is None:merged=G
        else:merged=np.array([[i.union(j) for i,j in zip(a,b)] for a,b in zip(merged,G)],object)
        cnt+=1
    return merged,dict(material=[str(y) for y in p],inverse_center=[str(y) for y in mid],inverse_error=str(r),pieces=cnt,gram=[[str(v) for v in z] for z in merged])

def main():
    ctx.prec=165;st=time.monotonic();m=first.driver.World()
    z=np.load(next(Path('genuine-repair').rglob('actual-focal-repair-field-on-the-whole-registered-torus.npz')))
    maps=[dom.Map(m,z['controls'],z['labels'],F(t)) for t in (0,1)]
    rows=[];best=F(0)
    for mark in m.m.anchors:
        p=[dom.ff(v) for v in mark];q=[endpoint(mp,m,t,p) for t,mp in enumerate(maps)]
        g,k=[e[0] for e in q];d=g[0,0]*g[1,1]-g[1,0]**2
        dk=k[0,0]*k[1,1]-k[1,0]**2
        if not (d>0 and dk>0):raise ArithmeticError('rank')
        from scipy.linalg import eigh
        gm=np.asarray([[float(l.mid()) for l in row] for row in g]);km=np.asarray([[float(l.mid()) for l in row] for row in k])
        ev,V=eigh(km,gm)
        # A pair of fixed rational directions bounds the ratio of the extreme
        # Rayleigh quotients without subtracting near-equal squared traces.
        dirs=[np.array([A(dom.ff(v)) for v in a],object) for a in V.T]
        ratios=[dot(v,mat(k,v))/dot(v,mat(g,v)) for v in dirs]
        v=ratios[1]/ratios[0];root=v.sqrt();eps=(root-1)/(root+1)
        e=dom.lower(eps,10**10);best=max(best,e)
        rows.append(dict(endpoint=[a[1] for a in q],condition_lower=str(v),epsilon=str(e),rayleigh=[str(y) for y in ratios],directions=V.T.tolist()))
        print('DIRECTED TRUE MATERIAL TANGENTS',rows[-1],flush=True)
    out=dict(two_marked_witnesses=rows,all_spatial_conformal_postfactors_lower=str(best),threshold='1/1000000',seconds=time.monotonic()-st)
    Path('directed-similarity-independent-material-pair-distortion-on-the-continuously-thick-torus.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps({k:v for k,v in out.items() if k!='two_marked_witnesses'}|{'each':[v['epsilon'] for v in rows]},separators=(',',':')),flush=True)
if __name__=='__main__':main()
