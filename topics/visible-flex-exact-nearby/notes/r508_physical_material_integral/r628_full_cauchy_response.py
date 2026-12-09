"""Full-frequency projection error, polar acceleration and a closed R628 Cauchy lift."""
import gzip
import hashlib
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys

import numpy as np

UP=1.00000001
JET='1fc79fa774a8a02f9089dff4163fb3554d90ca4c07e95ae16b59415ba3a4325c'
GEOM='fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec'
V=lambda text: list(map(F,text.split()))
U1=F('1.01')
MID=F('1.003')
DATA=[
    V('.000026409930 .00001209820 .000000002234805 .00000006777445 .0000001235159 .0000000000001027694 0 .000712 .0183156 .01831565 .018316 .99798 .99801 .999001 .0000000008 .0000000038'),
    V('.000145159660 .00006517239 .00000001320773 .0000003510294 .0000006576566 .0000000000005640791 .000000000002289 .000128 .0097332 .009733305 .006179 .63428 .63471 2.511 .000000023 .000000114')
]


def ceil_root(x):
    n=10**40
    return F(isqrt(x.numerator*n*n//x.denominator)+1,n)


def upper(x):
    return np.nextafter(float(x),np.inf)


def cut(data,weight):
    uw,ur,h0r,h1r,h1w,mean,g,scale,wmin,wmax,rho,rmin,rmax,K,Qr,Qw=data
    d,de,ea,eb,eps=V('2.12 .0000012 .003039 .0030945 .003041408')
    C=d*rmax*(1+ea)*(1+de)
    ci=1/(F('2.09')*rmin*(1-ea)*(1-de))
    M=F('1.0001')*d*rmax*eb*(1+de)
    mc=F('1.0001')*eb/(1-ea)
    xc=(eb**2+K/rmin**2)/(1-ea)**2
    X,W=xc*C,d*d*(1+de)**2
    s2,s1=d*rmax,d*rho
    pb,ab=V('.085 .000065')
    e1,e2=3*g,3*g*g
    E=1+e1

    def linear(at):
        U,h2,ha,h0=(ur,ur,h1r,h0r) if at==1 else (uw,F('1.5')*uw,h1w,uw/6)
        p=ha+(F('.0431')/3+F('.0141')/F('.9997'))*U+(
              F('.00027')/3+F('1.001')/F('.9997'))*mean+F('4.53')*g
        pt=h2+F('.0431')*U+F('.00027')*mean+F('.024533')*g
        C1=s2*(h2+p)+2*g*(C+1)
        M1=s2*(pt+ha)+2*g*M
        K1=2*g*K
        W1=2*(d*d*mean+scale*h0)+2*g*(pb*pb+ab*ab)+2*s1*(pb*p+ab*ha)
        X1=2*mc*M1+ci*(K*W1+W*K1)+xc*C1
        return p,pt,ha,h2,C1,M1,K1,W1,X1,s2*p+X1+2*g*(1+X)
    p,pt,ha,h2,C1,M1,K1,W1,X1,_=linear(weight)
    q1=linear(U1)[-1]
    tail=(weight/U1)**355
    derivative=3/(F('2.7')*(1-weight/U1))
    first=F('.0431')*uw+F('.00027')*mean+F('.024533')*g
    sub=tail*first/(1065*(1-eps))
    sub_theta=(tail*first+derivative*eps*sub)/(1-eps)
    Q=Qr if weight==1 else Qw
    CQ=e2*(C+1)+e1*s2*(h2+p)+E*s2*Q
    MQ=e2*M+e1*s2*(pt+ha)+E*s2*derivative*Qw
    WQ=e2*(pb*pb+ab*ab)+2*e1*s1*(pb*p+ab*ha)+E*(
        2*pb*s1*Q+s1*s1*((p+Q)**2+ha**2))
    KQ=e2*K
    room=1-ci*(C1+CQ)
    if room<=F('.99'):
        raise ValueError('regular cap pivot')
    XQ=ci/room*(2*M*MQ+(M1+MQ)**2+K*WQ+W*KQ+(K1+KQ)*(W1+WQ)
                +X*CQ+(C1+CQ)*X1)
    qQ=s2*Q+E*XQ+e1*X1+e2*(1+X)
    jm=eb/(1-de)**2
    jx=(eb*eb+K/rmin**2)/((1-ea)*(1-de)**2)
    j0=1/(rmin*F('2.09')*(1-de)**3)
    frozen=ceil_root(F(709))*F('4.0001')*d*d/rmin*F('1.826561e-12')*weight**354
    defect=(tail*q1+s2*((1+eps+jx+2*K*j0*wmax*pb)*sub+2*jm*sub_theta)
            +frozen)/(1-eps)
    b=scale*(sub+Q)
    a=(defect+qQ)*wmax**2
    wide_b=scale*(Qw+first/(1065*(1-eps)))
    return b,a,wide_b,defect,qQ


def basis_bounds(t0,t1):
    # Restrict each polynomial to the interval and use its Bernstein convex hull.
    from math import comb
    polys=((0,1,0,-6,8,-3),(0,0,F(1,2),F(-3,2),F(3,2),F(-1,2)))
    bounds=[]
    for poly in polys:
        v=[]
        p=list(map(F,poly))
        for order in range(3):
            degree=len(p)-1
            normalized=[sum(p[k]*comb(k,j)*t0**(k-j)*(t1-t0)**j
                            for k in range(j,degree+1)) for j in range(degree+1)]
            b=[sum(normalized[j]*F(comb(k,j),comb(degree,j)) for j in range(k+1))
               for k in range(degree+1)]
            v.append(max(map(abs,b)))
            p=[k*p[k] for k in range(1,len(p))]
        bounds.append(v)
    # Intersect the local hulls with the exact uniform bounds of R620.
    known=[V('.197555 1.000001 3.941407'),V('.017283 .067805 1.000001')]
    return [[min(p,q) for p,q in zip(x,y)] for x,y in zip(bounds,known)]


def fit(records,data,k,t0,t1):
    real,narrow=records
    D=F(1,2**k)
    w=data[8]*(1-2*D)
    b=[real[0],113*real[2],52000*real[2]]
    a=[real[1],375*narrow[1],570000*narrow[1]]
    A,B=basis_bounds(t0,t1)
    h=[A[0]*D*u+B[0]*D*D*v for u,v in zip(b,a)]
    p=[A[1]*u+B[1]*D*v for u,v in zip(b,a)]
    tt=A[2]*b[0]/D+B[2]*a[0]
    jets=[h[0],p[0]/w,h[1]/w,(tt+MID*p[0])/w**2,(p[1]+MID*h[1])/w**2,
          (h[2]+MID*p[0])/w**2,p[0]/w**2,h[1]/w**2]
    h2=[F('.122505')*D*u+F('.010404')*D*D*v for u,v in zip(b,a)]
    p2=F('.478092')*b[0]+F('.039842')*D*a[0]
    energy=ceil_root(D*(h2[0]**2+h2[1]**2+p2**2))
    return np.array(list(map(upper,jets))),upper(energy)


def load_input(jets,bank):
    if hashlib.sha256(jets.read_bytes()).hexdigest()!=JET:
        raise ValueError('different complete physical response')
    raw=bank.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=GEOM:
        raise ValueError('different geometry')
    rows=json.loads(gzip.decompress(raw))
    with np.load(jets,allow_pickle=False) as z:
        n=z['nodes'];v=z['physical']
    if not np.array_equal(n,rows['nodes']) or v.shape!=(4119,8):
        raise ValueError('different complete domain')
    return n,v,rows['rows']


def operator(row,physical):
    g,b=row['G'],row['B']
    pulse=7/2048
    drift=(1.85154e-12*g['g']+1.349704e-8*pulse*pulse*g['shell'])*UP
    beta=(1.85154e-12*24.2*g['active']+1.349704e-8*pulse*g['shell'])*g['iw']*UP
    accel=(2502*1.85154e-12*g['active']+1.349704e-8*g['iw']**2*g['shell'])*UP
    s=3*drift
    E=1+s
    v,p,a,tt,st,aa=physical[:6]*UP
    W=(g['W']-(2*v+s*(1.54**2+.72**2)+E*((3.08+p)*p+(1.44+a)*a)))/UP
    if W<=0:
        raise ValueError('denominator')
    X=b['X']+.010301
    M=b['M']+.00001801
    C=b['C']+.00001001
    X=X+s*(X+1)+E*(tt+beta*(1.54+p))
    C=C+s*(C+1)+E*(aa+beta*(1.54+p))
    M=M+s*M+E*(st+beta*(.72+a))
    K=E*(g['K']+accel)
    Fmax=X*C+M*M+2*K*(2.23+v)
    gradient=(max(X,C)+M)/W**1.5
    value=g['w']**2*E*(2*K/W**1.5+3*Fmax/W**2.5)
    return max(gradient,value)*UP


def main(jets,bank,out):
    nodes,physical,rows=load_input(jets,bank)
    result=[];chosen=[];lift=np.zeros_like(physical)
    exact_nodes=list(map(lambda x:F.from_float(float(x)),nodes))
    pad=F('2e-13')
    for side,data in enumerate(DATA):
        records=[cut(data,1),cut(data,MID)]
        tests=[]
        for k in range(7,18):
            D=F(1,2**k)
            cells=[];local=[];ops=[];h1=0.
            for i in (range(4119) if side==0 else range(4118,-1,-1)):
                lo,hi=(exact_nodes[i]-exact_nodes[0],exact_nodes[i+1]-exact_nodes[0]) if side==0 else (
                    exact_nodes[-1]-exact_nodes[i+1],exact_nodes[-1]-exact_nodes[i])
                if lo-pad>D:
                    break
                t0=max(F(0),(lo-pad)/D);t1=min(F(1),(hi+pad)/D)
                y,h1=fit(records,data,k,t0,t1)
                cells.append(i);local.append(y);ops.append(operator(rows[i],physical[i]+y))
            idx=np.array(cells);extra=np.array(local)
            peak=float(np.max(physical[idx]+extra)*UP)
            weak=max(ops)*h1*UP
            tests.append((peak,weak,k,cells,extra,h1,max(ops)))
        passing=[e for e in tests if e[0]<.001]
        best=min(passing,key=lambda x:x[1]) if passing else min(tests,key=lambda x:x[0])
        peak,weak,k,cells,extra,h1,op=best
        lift[cells]=extra
        chosen.append([h1,weak])
        result.append(dict(side=['south','north'][side],widthPower=k,cells=cells,
            gapReal=[upper(records[0][0]),upper(records[0][1])],
            gapWeight1003=[upper(records[1][0]),upper(records[1][1])],
            gapSlopeWeight101=upper(records[0][2]),peak=peak,H1=h1,weak=weak,
            jacobian=op,liftJets=np.max(extra,axis=0).tolist(),
            widths=[[e[2],e[0],e[1]] for e in tests]))
    out.mkdir(parents=True,exist_ok=True)
    final=dict(cuts=result,annularSlots=np.max(physical+lift,axis=0).tolist(),
               liftH1=float(np.linalg.norm(np.array(chosen)[:,0])*UP),
               fullChange=float(np.linalg.norm(np.array(chosen)[:,1])*UP))
    (out/'full-cauchy.json').write_text(json.dumps(final,indent=2)+'\n')
    np.savez_compressed(out/'cauchy-lift-slots.npz',nodes=nodes,physical=lift)
    print('REAL_R628_CLOSED_CAUCHY_RESPONSE',json.dumps(final),flush=True)


if __name__=='__main__':
    main(*(Path(s) for s in sys.argv[1:]))
