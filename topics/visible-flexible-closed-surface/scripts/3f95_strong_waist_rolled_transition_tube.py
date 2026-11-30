"""Directed normal-tube bounds on the transition region of the complete rolled family."""
from fractions import Fraction as Q
import argparse,hashlib,importlib.util,json
from pathlib import Path
import numpy as np

def load(n):
    sp=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    o=importlib.util.module_from_spec(sp);sp.loader.exec_module(o);return o
E=load('3f95_strong_waist_rolled_edge_bounds')
S,B,I,rat=E.S,E.B,E.I,E.rat
r0,rb=E.r0,E.rb
inside=Q(12,25);outside=Q(36,25);cut=Q(1,6)
ords=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
zero=I(0)
def derivative(poly,order):
    for _ in range(order):poly=[i*z for i,z in enumerate(poly) if i]
    return poly
def value(poly,x):
    v=zero
    for z in reversed(poly):v=v*x+rat(z)
    return v
# Exact Bernstein coefficients of the three normalized clamped Hermite basis functions.
hp=[[Q(v) for v in p] for p in [[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,Q(1,2),Q(-3,2),Q(3,2),Q(-1,2)]]]
def hermite(d,scale):
    middle=I((d.l+d.h)/2);offset=I(np.maximum(d.h-middle.l,middle.h-d.l))
    out=[]
    for i in range(3):
        row=[]
        for j in range(3):
            p=derivative(hp[j],i)
            # Enclose by Taylor about the literal binary midpoint. Each exact
            # coefficient is enclosed independently, with the true signed displacement.
            r=zero;q=p
            import math
            for k in range(len(p)):
                pk=value(q,middle)*rat(Q(1,math.factorial(k)))
                if k:r=r+pk*S.powi(d-middle,k)
                else:r=pk
                q=derivative(q,1)
            row.append(r*rat(scale**(j-i)))
        out.append(row)
    return out
def zeros():return [zero,zero,zero]
def add(v,w):return [p+q for p,q in zip(v,w,strict=True)]
def scales(s,v):return [s*q for q in v]
def footprint(t,a,b):
    # Outward tensor of the original bump support, placed anywhere on the
    # material circle. Its radial and angular derivatives here are in (r,u).
    R=rat(Q(3,1000));H=rat(Q(1,10**7))
    m=Q(5**5,6**6);n=Q(16,729)
    # In a disk q=|x-p|^2/R^2, d^2 q^p(1-q)^6 has operator norm
    # <= 2/R^2(max|f'|+2max q|f''|), uniformly 13/12 <= p <= 4/3 (enlarged to 5/3).
    p=Q(5,3);g=2*H/R*rat(p+6*m)
    h=2*H/R.square()*rat(p+6*m+2*(p*(p-1)+12*p*m+30*n))
    rad=I(1)+rat(Q(3,25))*t;l=rat(Q(3,25))
    bounds=[H,g*l,g*rad,h*l.square(),h*l*rad+g*l,h*rad.square()+g*rad]
    return [I(-p.h,p.h) for p in bounds]
def features(X,ori):
    P,V,U,A,M,C=X
    N=scales(ori,S.cross(V,U));nn=S.norm2(N).sqrt()
    if np.any(nn.l<=0):return [float('-inf'),float('-inf'),float('inf'),0]
    n=[q/nn for q in N]
    e=S.norm2(V);f=S.dot(V,U);g=S.norm2(U)
    l,m,k=[S.dot(n,q) for q in (A,M,C)]
    R=rat(Q(100,37));lo=1e9
    for sign in (-1,1):
        aa=R*e+sign*l;bb=R*f+sign*m;dd=R*g+sign*k
        lo=min(lo,np.min(aa.l),np.min(dd.l),np.min((aa*dd-bb.square()).l))
    rho=S.norm2(P[:2]).sqrt()
    if np.any(rho.l<=.37):return [float(lo),-1,1000,float(np.min(rho.l))]
    support=S.dot(P,n)-rat(S.axis)*S.dot(P[:2],n[:2])/rho
    offset=rat(S.axis)*(P[0]*n[1]-P[1]*n[0]).square()/S.powi(rho-rat(S.tube),3)
    return [float(lo),float(np.min(support.l)),float(np.max(offset.h)),float(np.min(rho.l))]
def radial_root(cells,kind,root,early):
    if kind=='flat':
        v=S.rows([S.box(*z) for z in cells]);r=1+rat(Q(3,25))*v
        if cells[0][0]>=cut:
            raw=S.flat((r-rat(r0))*10)
            return v,[raw[i]*rat((Q(6,5))**(i%3)) for i in range(12)]
        return v,[r,rat(Q(3,25)),zero,rat(S.c*S.fz),zero,zero]+[zero]*6
    v=S.rows([S.box(*z) for z in cells])
    if kind=='outer':
        pp,ba=[S.rows([S.box(*q) for q in z]) for z in zip(*[root.enclose(*s) for s in cells])]
    else:pp=ba=zero
    return v,S.physical(v,pp,ba,kind=='outer',early)
def run(path,rad,ang,prev=None,begin=0,end=1,sector=0,sectors=1):
    L,R,C,T=E.read_edges(path,ang)
    assert ang%sectors==0
    angular=slice(ang*sector//sectors,ang*(sector+1)//sectors)
    L,R=[[[[q[angular] for q in v] for v in row] for row in tab] for tab in [L,R]]
    C=C[angular];T=T[angular];root=S.F.Bound()
    if prev:
        data=json.loads(Path(prev).read_text())
        if data['field']!=E.expected or data['sectors']!=sectors or data['sector']!=sector:raise ValueError('prior')
        cells=[(kind,Q(a),Q(b)) for kind,a,b in data['unresolved']]
        cells=[(j,u,v) for j,a,b in cells for u,v in ((a,(a+b)/2),((a+b)/2,b))]
    else:
        cuts=sorted({Q(i,rad) for i in range(rad+1)}|{S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4),Q(21,100),Q(706,1000),Q(906,1000),cut,(rb-1)*Q(25,3),Q(7,120),Q(13,120)})
        cells=[(j,a,b) for j in ['flat','outer','inner'] for a,b in zip(cuts,cuts[1:])]
    cells=[s for s in cells if s[2]>begin and s[1]<end]
    stats=[1e10,1e10,0,1e10];bad=[];count=0
    def record(kind,a,b,val):
        nonlocal count
        count+=1
        for i,x in enumerate(val):stats[i]=(max if i==2 else min)(stats[i],x)
        if not(val[0]>0 and val[1]>.370000000001 and val[2]<2 and val[3]>.370000000001):bad.append([kind,str(a),str(b)])
    for kind,a,b in cells:
        v,native=radial_root([(a,b)],kind,root,b<=S.d)
        raw,rv,rvv=native[:3]
        # The inner numerical shoulder has separate exact local forms. Cover
        # radial boxes adjacent to its boundaries with the true clipped interval.
        if kind=='flat' and a>=cut and b<=(rb-1)*Q(25,3):continue
        p=B.coeff(kind,v,native,(b<=Q(21,100),kind=='outer' and a>=Q(706,1000) and b<=Q(906,1000)))
        aux=B.physical(p,C,T)
        tests=[]
        if raw.l<=rat(inside).h or raw.h>=rat(outside).l:tests.append(aux)
        for edge,endp,table in ((r0,inside,L),(rb,outside,R)):
            d=(raw-rat(edge))*rat(1/(endp-edge))
            if np.all(d.h<0) or np.all(d.l>1):continue
            d=I(np.maximum(0,d.l),np.minimum(1,d.h))
            h=hermite(d,endp-edge)
            def derv(i,j):
                return [sum((h[i][m]*table[m][j][c] for m in range(3)),zero) for c in range(3)]
            P,Pr,Pu,Prr,Pru,Puu=[derv(*o) for o in ords]
            E0=[P,scales(rv,Pr),Pu,add(scales(rv.square(),Prr),scales(rvv,Pr)),scales(rv,Pru),Puu]
            X=[add(old,new) for old,new in zip(aux,E0)]
            if kind=='flat' and b>=Q(7,120) and a<=Q(13,120):
                margins=footprint(v,a,b)
                for i in range(6):X[i][2]=X[i][2]+margins[i]
            tests.append(X)
        if not tests:raise ValueError(('uncovered',kind,a,b,raw.l,raw.h))
        vals=[features(x,(-1 if kind=='inner' else 1)) for x in tests]
        record(kind,a,b,[(max if k==2 else min)(x[k] for x in vals) for k in range(4)])
    return dict(field=E.expected,rad=rad,ang=ang,sectors=sectors,sector=sector,radial_rows=count,worst=stats,unresolved=bad)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('field');ap.add_argument('--radial',type=int,default=512);ap.add_argument('--angles',type=int,default=768)
    ap.add_argument('--previous');ap.add_argument('--out');ap.add_argument('--begin',default='0');ap.add_argument('--end',default='1')
    ap.add_argument('--sector',type=int,default=0);ap.add_argument('--sectors',type=int,default=1)
    a=ap.parse_args();r=run(a.field,a.radial,a.angles,a.previous,Q(a.begin),Q(a.end),a.sector,a.sectors)
    if a.out:Path(a.out).write_text(json.dumps(r)+'\n')
    print(json.dumps({**r,'unresolved':len(r['unresolved']),'first':r['unresolved'][:8]}),flush=True)
