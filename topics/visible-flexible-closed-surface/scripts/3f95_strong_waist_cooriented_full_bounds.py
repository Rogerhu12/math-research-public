"""Continuous world geometry and elliptic-region orientation of the cooriented R395 seed."""
from fractions import Fraction as Q
from pathlib import Path
from math import comb
import argparse,importlib.util,json
import numpy as np

def mod(n):
    s=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
S=mod('3f95_short_waist_outer_free_family')
I,rat,box=S.I,S.rat,S.box
def jet_mul(a,b):
    return [a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]]
def trip_add(a,b):return [x+y for x,y in zip(a,b)]
def coeff(chart,v,P,kinds):
    r=P[:3];z=P[3:6];B=P[6:9];C=P[9:12];zero=[I(0)]*3;one=[I(1),I(0),I(0)]
    if chart=='inner':return r,z,zero,zero,zero
    lo,cap=kinds
    if chart=='flat':ss=zero
    elif lo:
        t=v/rat(Q(21,100));h=1-t
        ss=[t*t*t*(10-15*t+6*t.square()),30*t.square()*h.square()/rat(Q(21,100)),
            60*t*h*(1-2*t)/rat(Q(21,100)**2)]
    else:ss=one
    if cap:
        t=(v-rat(Q(806,1000)))/rat(Q(1,10));h=1-t.square()
        r=trip_add(r,[rat(Q(1,2000))*q for q in
                   [h*h*h,-60*t*h.square(),100*(-6+36*t.square()-30*t.square().square())]])
    mu=[rat(Q(-707,1000))*(i-w) for i,w in zip(one,ss)]
    osc=[rat(Q(1,40))*i+rat(Q(39,40))*w for i,w in zip(one,ss)]
    scale=rat(S.eps)
    return (r,trip_add(z,[scale*q for q in jet_mul(C,mu)]),
            [-3*scale*q for q in jet_mul(B,osc)],[scale*q for q in jet_mul(B,osc)],
            [scale*q for q in jet_mul(C,osc)])

def physical(q,cn,sn):
    r,z,a,b,c=q
    radial=lambda i:[r[i]+a[i]*cn,b[i]*sn,z[i]+c[i]*cn]
    az=lambda i:[(-3*a[i]-b[i])*sn,r[i]+(a[i]+3*b[i])*cn,-3*c[i]*sn]
    return (radial(0),radial(1),az(0),radial(2),az(1),
            [-r[0]-(10*a[0]+6*b[0])*cn,-(10*b[0]+6*a[0])*sn,-9*c[0]*cn])
def intrinsic_numerator(o):
    r,v,a,z,w,b,B,Bp,Bpp,C,Cp,Cpp=o
    ell=rat(S.eps**2/2);d=10*Bp.square()+Cp.square();ds=20*Bp*Bpp+2*Cp*Cpp
    h=64*B.square()+9*C.square();hs=128*B*Bp+18*C*Cp
    hss=128*(Bp.square()+B*Bpp)+18*(Cp.square()+C*Cpp)
    E=v.square()+w.square()+ell*d;Es=2*(v*a+w*b)+ell*ds
    J1=4*h*(v.square()+r*a)+2*r.square()*hss-4*r*v*hs
    M1=2*h*r*v+r.square()*hs
    return (4*r*r.square()*(w.square()*a-w*b*v)+ell*(4*d*r*r.square()*a-2*ds*r*r.square()*v)
       +E*ell*(J1+ell*(2*h*hss-hs.square()))-Es*ell*(M1+ell*h*hs))
def check(o,P,chart,cn,sn,flat_orientation):
    X,V,U,A,B,C=physical(P,cn,sn)
    N=S.cross(V,U)
    if chart=='inner':N=[-q for q in N]
    nn=S.norm2(N).sqrt();n=[q/nn for q in N]
    l,m,k=(S.dot(n,q) for q in (A,B,C));e=S.norm2(V);f=S.dot(V,U);g=S.norm2(U)
    K=rat(Q(100,37));cur=I(100)
    margins=[]
    for s in [-1,1]:
        a=K*e+s*l;d=K*g+s*k;b=K*f+s*m;margins.extend([a.l,d.l,(a*d-b.square()).l])
    rho=S.norm2(X[:2]).sqrt()
    sup=S.dot(X,n)-rat(S.axis)*S.dot(X[:2],n[:2])/rho
    off=rat(S.axis)*(X[0]*n[1]-X[1]*n[0]).square()/S.powi(rho-rat(S.tube),3)
    if chart=='outer':
        reg=(intrinsic_numerator(o).l>=0)|((l.h<0)&(k.h<0)&((l*k-m.square()).l>0))
    else:reg=np.array(flat_orientation if chart=='flat' else True)
    val=[min(float(np.min(z)) for z in margins),float(np.min(sup.l)),float(np.max(off.h)),
         float(np.max(S.norm2(X).h)),float(np.min(rho.l)),bool(np.all(reg))]
    return val

def add(a,b):return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]
def sc(a,k):return [x*k for x in a]
def mul(a,b):
    z=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]+=x*y
    return z
def der(a):return [i*x for i,x in enumerate(a) if i]
def bern(a,l,h):
    n=len(a)-1;p=[sum(a[j]*comb(j,k)*l**(j-k)*(h-l)**k for j in range(k,n+1)) for k in range(n+1)]
    return [sum(p[k]*Q(comb(i,k),comb(n,k)) for k in range(i+1)) for i in range(n+1)]
def flat_check():
    # t=(r-1.02)/.1, upper sheet: z=h+eps*C*(mu+k*cos3u), r unchanged.
    r=[Q(51,50),Q(1,10)];cw=Q(1,10);R=S.R;p=S.p;val=p*R/3;d1=3*p;d2=Q(96,5)*p/R
    cp=[Q(0)]*3+[val-2*cw*d1/5+cw**2*d2/20,val-cw*d1/5,val]
    C=[sum(cp[i]*comb(5,i)*comb(5-i,j-i)*(-1)**(j-i) for i in range(j+1)) for j in range(6)]
    v=der(C);a=der(v);ell=S.eps**2/2
    E=add([cw*cw],sc(mul(v,v),ell));G=add(mul(r,r),sc(mul(C,C),9*ell))
    Eg=der(E);Gg=der(G);Ggg=der(Gg)
    bad=add(add(sc(mul(mul(E,G),Ggg),2),sc(mul(E,mul(Gg,Gg)),-1)),sc(mul(Eg,mul(G,Gg)),-1))
    k=Q(1,40);m=Q(707,1000)-k
    # Clear the positive transverse factors in the determinant bound and multiply by r^2.
    L=sc(a,m);Rr=add(sc(mul(r,v),m/cw),sc(C,-9*k))
    mixed=sc(add(mul(r,v),sc(C,cw)),3*k)
    det=add(mul(mul(L,Rr),mul(r,r)),sc(mul(mixed,mixed),-1))
    cut=Q(478,1000)
    assert all(x==0 for x in L[:1]+Rr[:2]+det[:3])
    for i in range(24):
        for poly in (L[1:],Rr[2:],det[3:],v[2:],C[3:]):
            assert min(bern(poly,cut*i/24,cut*(i+1)/24))>0
        assert min(bern(bad,cut+(1-cut)*i/24,cut+(1-cut)*(i+1)/24))>0
    return True

def prove(rad,ang):
    root=S.F.Bound();native_flat=flat_check()
    axis=S.D.trig_table(ang,3,True),S.D.trig_table(ang,3,False)
    edges=sorted({Q(i,rad) for i in range(rad+1)}|
                 {S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4),Q(21,100),Q(706,1000),Q(906,1000)})
    stats=[np.inf,np.inf,0.,0.,np.inf];bad=[];count=0
    for ch in ('outer','inner','flat'):
        types={}
        for a,b in zip(edges,edges[1:]):
            key=(b<=S.d,b<=Q(21,100),a>=Q(706,1000) and b<=Q(906,1000))
            types.setdefault(key,[]).append((a,b))
        for (early,lo,cap),spans in types.items():
            for idx in range(0,len(spans),24):
                batch=spans[idx:idx+24];v=S.rows([box(a,b) for a,b in batch])
                if ch=='flat':j=S.flat(v)
                else:
                    if ch=='outer':
                        rr=[root.enclose(a,b) for a,b in batch]
                        pp,aa=[S.rows([box(*z) for z in col]) for col in zip(*rr)]
                    else:pp=aa=I(0)
                    j=S.physical(v,pp,aa,ch=='outer',early)
                p=coeff(ch,v,j,(lo,cap and ch=='outer'));val=check(j,p,ch,*axis,native_flat);count+=len(batch)*ang
                for z in range(5):stats[z]=(min if z in (0,1,4) else max)(stats[z],val[z])
                if not(val[0]>0 and val[1]>.37000000001 and val[2]<2 and
                       val[3]<3.422499999 and val[4]>.37000000001 and val[5]):
                    bad.append((ch,str(batch[0][0]),str(batch[-1][1]),val))
    print(json.dumps(dict(radial=rad,angular=ang,upper_cells=count,unresolved_batches=len(bad),
                          worst=stats,flat_sign_exact=native_flat,failed=bad[:12],root=root.diagnostic)),flush=True)
    if bad:raise SystemExit(1)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--rad',type=int,default=4096);p.add_argument('--ang',type=int,default=512)
    a=p.parse_args();prove(a.rad,a.ang)
