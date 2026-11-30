"""Correlated physical Gram residual on all six charts of the rolled R395 waist."""
from fractions import Fraction as Q
import argparse,importlib.util,json
from pathlib import Path
import numpy as np

def load(n):
    q=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(q);q.loader.exec_module(m);return m
T=load('3f95_strong_waist_rolled_transition_tube')
E,B,S,I,rat=T.E,T.B,T.S,T.I,T.rat
zero=I(0)
def span(v):return I(np.min(v.l),np.max(v.h))
def mag(x):return I(np.maximum(abs(x.l),abs(x.h)))
def pos(q):return np.maximum(0,np.maximum(q.l,-q.h))

def native_strain(v,native,kind,early,cap,ct,st):
    r,rv,rvv,z,zv,zvv,b,bv,bvv,c,cv,cvv=native
    p=B.coeff(kind,v,native,(early,cap))
    R,Z,A,H,C=p
    # Native toroidal coefficients before the rolled correction; retain the
    # small mean-z term without subtracting two O(1) parent derivatives.
    if kind=='flat':devz=rat(S.eps*Q(-707,1000))*cv
    elif kind=='inner' or not early:devz=zero
    else:
        t=v/rat(Q(21,100));q=1-t
        s=t*t*t*(10-15*t+6*t.square());sd=30*t.square()*q.square()/rat(Q(21,100))
        devz=rat(S.eps*Q(-707,1000))*(cv*(1-s)-c*sd)
    # The cap term is an additional even radial physical displacement.
    dv=zero;dr=zero
    if cap:
        t=(v-rat(Q(806,1000)))/rat(Q(1,10));q=1-t.square()
        dr=rat(Q(1,2000))*q*q*q;dv=rat(Q(-3,100))*t*q.square()
    V=[dv+A[1]*ct,H[1]*st,devz+C[1]*ct]
    U=[(-3*A[0]-H[0])*st,dr+(A[0]+3*H[0])*ct,-3*C[0]*st]
    return V,U
def sdot(a,b):return S.dot(a,b)
def correlated(native,V,U,bump=None):
    r,rv,rvv,z,zv,zvv,b,bv,bvv,c,cv,cvv=native
    qe=rat(S.eps**2/2)*(10*bv.square()+cv.square())
    qg=rat(S.eps**2/2)*(64*b.square()+9*c.square())
    E=rv.square()+zv.square()+qe;G=r.square()+qg
    # These base order-one terms cancel with those of the frozen metric exactly.
    ee=2*(rv*V[0]+zv*V[2])+S.norm2(V)-qe
    ff=rv*U[0]+r*V[1]+zv*U[2]+sdot(V,U)
    gg=2*r*U[1]+S.norm2(U)-qg
    if bump is not None:
        bv,bu=bump
        # The reference itself contains the identical plane's b_v,b_u. This
        # cancels their quadratic outer product, leaving the physical cross.
        ee=ee+2*bv*(zv+V[2]);ff=ff+bv*U[2]+bu*(zv+V[2]);gg=gg+2*bu*U[2]
    return (ee,ff,gg),(E,G)
def score(err,g):
    e,f,z=err;E,G=g
    x=e/E;y=z/G;b=f/(E*G).sqrt()
    return ((mag(x+y)+((x-y).square()+4*b.square()).sqrt())/2).h
def extend(table,h,j):return [sum((table[m][j][c]*h[m] for m in range(3)),zero) for c in range(3)]
def radius_deltas(raw,rv,L,R):
    if np.min(raw.l)<=rat(T.inside).h or np.max(raw.h)>=rat(T.outside).l:yield T.zeros(),T.zeros()
    for edge,end,table in ((T.r0,T.inside,L),(T.rb,T.outside,R)):
        d=(raw-rat(edge))*rat(1/(end-edge))
        if np.all(d.h<0) or np.all(d.l>1):continue
        q=I(np.maximum(0,d.l),np.minimum(1,d.h));h=T.hermite(q,end-edge)
        yield T.scales(rv,extend(table,h[1],0)),extend(table,h[0],1)

def base(path,rad,ang,target,previous=None,extra=None):
    L,R,ct,st=E.read_edges(path,ang);root=S.F.Bound()
    if previous:
        old=json.loads(Path(previous).read_text())
        if old['field']!=E.expected or old['threshold']!=target:raise ValueError('different prior')
        spans=[(k,p,q) for k,a,b in old['unresolved'] for a,b in [(Q(a),Q(b))] for p,q in ((a,(a+b)/2),((a+b)/2,b))]
    else:
        pieces=sorted({Q(i,rad) for i in range(rad+1)}|{S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4),Q(21,100),Q(706,1000),Q(906,1000),T.cut,(T.rb-1)*Q(25,3),Q(7,120),Q(13,120)})
        spans=[(kind,a,b) for kind in ('outer','inner','flat') for a,b in zip(pieces,pieces[1:])]
    bad=[];done=0;peak=0.;paid=0.
    for kind,a,b in spans:
        if kind=='flat' and T.cut<=a and b<=(T.rb-1)*Q(25,3):continue
        v,native=T.radial_root([(a,b)],kind,root,b<=S.d)
        V,U=native_strain(v,native,kind,b<=Q(21,100),kind=='outer' and a>=Q(706,1000) and b<=Q(906,1000),ct,st)
        bump=None
        if kind=='flat' and b>=Q(7,120) and a<=Q(13,120):bump=T.footprint(v,a,b)[1:3]
        row=0.
        for dv,du in radius_deltas(*native[:2],L,R):
            V0,U0=T.add(V,dv),T.add(U,du)
            variants=extra(kind,a,b,native,V0,U0) if extra else [(V0,U0)]
            for vv,uu in variants:
                err,g=correlated(native,vv,uu,bump)
                # At marked sites the true target >= diag(E,G) as quadratic
                # forms, so this normalization gives a valid spectral upper bound.
                row=max(row,float(np.max(score(err,g))))
        done+=1;peak=max(peak,row)
        if row<target:paid=max(paid,row)
        else:bad.append((kind,str(a),str(b)))
    return dict(field=E.expected,radial=rad,angular=ang,rows=done,upper=peak,accepted_upper=paid,threshold=target,unresolved=bad)
def witness(path,n=12288):
    l,r,ct,st=E.read_edges(path,n);j=5*n//6
    L,R=[[[[q[j] for q in v] for v in row] for row in tab] for tab in (l,r)]
    v=Q(2,11);root=S.F.Bound()
    s,nat=T.radial_root([(v,v)],'outer',root,False)
    V,U=native_strain(s,nat,'outer',True,False,ct[j],st[j])
    d=list(radius_deltas(*nat[:2],L,R))
    assert len(d)==1
    err,g=correlated(nat,T.add(V,d[0][0]),T.add(U,d[0][1]))
    x=err[0]/g[0]
    return dict(material_v=str(v),angular_turn='5/6',radial_signed=[float(x.l[0,0]),float(x.h[0,0])],lower=float(pos(x)[0,0]))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('field');ap.add_argument('--radial',default=256,type=int);ap.add_argument('--angles',default=384,type=int)
    ap.add_argument('--threshold',default=.042,type=float);ap.add_argument('--previous');ap.add_argument('--out');ap.add_argument('--witness',action='store_true')
    a=ap.parse_args()
    if a.witness:print(json.dumps(witness(a.field,a.angles)));raise SystemExit()
    out=base(a.field,a.radial,a.angles,a.threshold,a.previous)
    if a.out:Path(a.out).write_text(json.dumps(out)+'\n')
    print(json.dumps({**out,'unresolved':len(out['unresolved'])}),flush=True)
