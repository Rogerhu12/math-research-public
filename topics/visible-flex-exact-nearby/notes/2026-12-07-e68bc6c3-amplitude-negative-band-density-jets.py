"""Closed-cell prices for angular derivatives of the true foot-density transport."""
import argparse
import json
import sys
from pathlib import Path
import numpy as np
sys.path.append(str(Path(__file__).parent/"r508_physical_material_integral"))
from r508_material_scalar import Ball, Scalar, EPS, root_table, dot_matrix, ballstack

def poly(coeff,x):
    out=coeff[-1]
    for c in reversed(coeff[:-1]):out=c+x*out
    return out

def field(Z,i,l,r):
    v,p,h,cf=Z.data(i)
    d=Ball.endpoints(l,r)-Ball(Z.times[i]); x=d/h
    v=v+d*p+d*d*poly([b/((j+1)*(j+2)) for j,b in enumerate(cf)],x)
    p=p+d*poly([b/(j+1) for j,b in enumerate(cf)],x)
    q=poly(cf,x)
    L=Ball(6.)-Ball(5.05)
    if l>=6.:
        v=v+Z.ca*((Ball.endpoints(l,r)-6.)*L/140+L*L/280)-Z.cb*L*L/2520
        p=p+Z.ca*L/140
    elif r>5.05:
        if l<5.05 or r>6.:raise ValueError("split both bubble cuts")
        t=(Ball.endpoints(l,r)-5.05)/L
        for col,cc in [(Z.ca,[0,0,0,1,-3,3,-1]),(Z.cb,[0,0,0,-1,5,-9,7,-2])]:
            # The polynomials and their two primitives use the same physical t.
            q=q+col*poly([Ball(z) for z in cc],t)
            p=p+col*L*poly([Ball(0.)]+[Ball(z)/(j+1) for j,z in enumerate(cc)],t)
            v=v+col*L*L*poly([Ball(0.),Ball(0.)]+[Ball(z)/((j+1)*(j+2)) for j,z in enumerate(cc)],t)
    return v,p,q

def outward(x):return float(np.nextafter(np.max(x),np.inf))
def clip(a,l,r):
    low=np.maximum(l,np.nextafter(a.c-a.r,-np.inf)); hi=np.minimum(r,np.nextafter(a.c+a.r,np.inf))
    if np.any(low>hi):raise ArithmeticError("incompatible independent physical bound")
    return Ball.endpoints(low,hi)

def fourier_table(N,e):
    # Centers in y, all cells of half-width pi/N around consecutive N roots.
    c,s=root_table(N);nr=np.arange(e)
    ids=(nr[:,None]*np.arange(N//2+1))%N
    def cells(a):
        return Ball(a.c[ids],(a.r[ids]+nr[:,None]*(3.141592653589794/N))*(1+EPS)+1.e-300)
    cos,sin=cells(c),cells(s)
    return [cos,sin],cos.at(1),sin.at(1)

def observe(Z,metric,N=256):
    tr,c,s=fourier_table(N,len(Z.ca.c))
    a=Ball(.43); A=(1+a*a)/(1-a*a);B=(a*2)/(1-a*a)
    j=A+B*c;j1=-B*s;j2=-B*c;j3=B*s
    j2p=j*j;j3p=j2p*j;j4=j3p*j
    def dist(X,k):
        ys=[];m=np.arange(len(X.c))
        for d in range(k+1):
            a=dot_matrix(X*Ball(m**d),tr[d%2])
            ys.append(a if d%4 in (0,3) else -a)
        out=[ys[0]]
        if k>=1:out.append(j*ys[1])
        if k>=2:out.append(j2p*ys[2]+j*j1*ys[1])
        if k>=3:out.append(j3p*ys[3]+3*j2p*j1*ys[2]+j*(j1*j1+j*j2)*ys[1])
        if k>=4:
            out.append(j4*ys[4]+6*j3p*j1*ys[3]+j2p*(7*j1*j1+4*j*j2)*ys[2]+j*(j1*j1*j1+4*j*j1*j2+j2p*j3)*ys[1])
        return out
    # |F0| is R497. For the frozen metric F0 is a trigonometric polynomial
    # of degree <=196 in y, so Bernstein gives the first and second real
    # derivatives there. Angle x has dy/dx<=2.51, |d2y/dx2|<2.7.
    f0=1.885e-9; df=Ball(0.,.000000929);ddf=Ball(0.,.000459)
    F=Ball(0.,.000000121); out=[Ball(0.),Ball(0.)]; maxlog=0.;cells=0
    if len(metric)<2000:raise ValueError("incomplete final-field radial clock")
    last=metric[0]["l"]
    for row in metric:
        i=row["i"];l,r=row["l"],row["r"]
        if l!=last or Z.times[i]!=l or Z.times[i+1]!=r:raise ArithmeticError("metric/scalar clock mismatch")
        last=r
        cuts=[l]+[t for t in (5.05,6.) if l<t<r]+[r]
        w=Ball.endpoints(*row["w"]);u=Ball.endpoints(*row["u"]);w2=w*w
        for aa,bb in zip(cuts,cuts[1:]):
            vv,pp,qq=field(Z,i,aa,bb)
            v,v1,v2,v3,v4=dist(vv,4);p,p1,p2=dist(pp,2);q,q1,q2=dist(qq,2)
            W=clip(2*(v+Ball(0.,2.39490e-8))-(p*p+9*v1*v1)/w2,.63144,4.42428)
            W1=2*v1-2*(p*p1+9*v1*v2)/w2
            W2=2*v2-2*(p1*p1+p*p2+9*(v2*v2+v1*v3))/w2
            C=clip((9*v2+u*p)/w2-1.,-7.526,-.3879)
            C1=(9*v3+u*p1)/w2;C2=(9*v4+u*p2)/w2
            S=(q-u*p)/w2-1.;S1=(q1-u*p1)/w2;S2=(q2-u*p2)/w2
            U=W.sqrt()/(-w*C)
            # First/second x jets through W and C denominators with correlated terms.
            ratio=p/W;ratio1=(p1-ratio*W1)/W;ratio2=(p2-ratio*W2-2*ratio1*W1)/W
            D=(u*S+F*ratio)/C
            Dx=(u*S1+df*ratio+F*ratio1-C1*D)/C
            Dxx=(u*S2+ddf*ratio+2*df*ratio1+F*ratio2-C2*D-2*C1*Dx)/C
            width=Ball(bb)-Ball(aa)
            for k,val in enumerate([Dx*U,Dxx*U*U]):
                out[k]=out[k]+width*Ball(outward(val.mag()))
            maxlog=max(maxlog,outward(((C1/C-W1/W/2)*U).mag()))
            cells+=1
    if metric[0]["l"]>=4.67141821484562 or last<=6.23092033107799:raise ValueError("missing a true turn")
    return {"state":"27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203","clock":"86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8","parameter":"x=3theta","maxAbsC":2.39490e-8,"radial":cells,"angular":N,"timeRange":[metric[0]["l"],last],"integralAbsDxOverQ":outward(out[0].mag()),"integralAbsDxxOverQ2":outward(out[1].mag()),"supAbsLogQxOverQ":maxlog}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("data",type=Path);p.add_argument("metric",type=Path);p.add_argument("--angles",type=int,default=256);a=p.parse_args()
    print(json.dumps(observe(Scalar(a.data/"meta.json",a.data/"jets.bin"),json.loads(a.metric.read_text()),a.angles),indent=2))
