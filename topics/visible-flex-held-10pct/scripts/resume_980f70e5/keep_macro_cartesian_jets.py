"""Verify finite nonaxisymmetric Cartesian jets on the original first macro atom, and their C2 extension through the signed deep polar metric."""
from fractions import Fraction as Q
import argparse
import json
import math

R=Q(float.fromhex('0x1.2e147ae147ae1p-2'))
W=Q(float.fromhex('0x1.05f170000b4bep-4'))
K=15*W/(8*R)
R0=Q(float.fromhex('0x1.4f8b588e368f2p-17'))
END=Q(9,500)
LAMBDA=Q(841,1000)
FIXED='8cbc474e6fba2c4b536974621eb27e6bc9c84af78ed846acba1cc7548ad78991'
UNMARKED='c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159'
# R228 gave this directed binary upper bound, and the earlier signed R209 deep derivative is <3.015.
BASE_DEEP=Q(float('4.994960137583959e-12'))

def add(*pp):
    out={}
    for p in pp:
        for key,x in p.items():out[key]=out.get(key,0)+x
    return {key:v for key,v in out.items() if v}
def sc(p,v):return {k:v*t for k,t in p.items() if v*t}
def mul(p,q):
    out={}
    for (a,b),v in p.items():
        for (c,d),w in q.items():out[a+c,b+d]=out.get((a+c,b+d),0)+v*w
    return {k:v for k,v in out.items() if v}
def select(p,n):return {k:v for k,v in p.items() if sum(k)==n}
def der(p,i):
    return {(a-(i==0),b-(i==1)):v*(a if i==0 else b) for (a,b),v in p.items() if a*(i==0)+b*(i==1)}
def integ(p,i):
    return {(a+(i==0),b+(i==1)):v/(a+1 if i==0 else b+1) for (a,b),v in p.items()}
def gram(X):
    V=[[der(p,i) for p in X] for i in (0,1)]
    return [add(*[mul(v,w) for v,w in zip(V[i],V[j])]) for i,j in ((0,0),(0,1),(1,1))]
def norm(p,r):return sum(abs(v)*r**(a+b) for (a,b),v in p.items())
def solve(K,R,lam,M):
    x={(1,0):Q(1)};y={(0,1):Q(1)};one={(0,0):Q(1)};s=add(mul(x,x),mul(y,y))
    omega=sc(add(one,sc(s,-Q(2,3)/R**2),sc(mul(s,s),Q(1,5)/R**4)),K)
    wr=mul(omega,omega)
    g=[add(one,mul(mul(x,x),wr)),mul(mul(x,y),wr),add(one,mul(mul(y,y),wr))]
    kx=K*lam;ky=K/lam;ax=(K*K-kx*kx)/6;ay=(K*K-ky*ky)/6
    u=add(x,{(3,0):ax});v=add(y,{(0,3):ay});z={(2,0):-kx/2,(0,2):-ky/2}
    X=[u,v,z];hist=[]
    for m in range(2,M+1):
        F=[select(add(a,sc(b,-1)),2*m) for a,b in zip(g,gram(X))]
        f=sc(add(der(der(F[0],1),1),der(der(F[2],0),0),sc(der(der(F[1],0),1),-2)),Q(1,2))
        coef=[lam*K/(6*R*R) if m==2 else -lam*K/(30*R**4) if m==3 else Q(0)]
        for j in range(m):
            a=2*(m-j)
            coef.append((f.get((a-2,2*j),0)-ky*a*(a-1)*coef[-1])/(kx*(2*j+1)*(2*j+2)))
        zh={(2*m-2*j,2*j):zz for j,zz in enumerate(coef) if zz}
        uh=integ(add(sc(F[0],Q(1,2)),sc(mul(x,der(zh,0)),kx)),0)
        vh=integ(add(sc(F[2],Q(1,2)),sc(mul(y,der(zh,1)),ky)),1)
        X=[add(X[0],uh),add(X[1],vh),add(X[2],zh)]
        residual=[add(a,sc(b,-1)) for a,b in zip(g,gram(X))]
        assert all(not any(sum(k)<=2*m for k in p) for p in residual)
        hist.append([m,residual])
    return X,hist

def deep_change(K,R,lam,M,r):
    # Compare against the full R228 local expression, including the exact rotational macro primitive.
    X,_=solve(K,R,lam,M);li=1/lam;s={(2,0):Q(1),(0,2):Q(1)}
    bx={(1,0):Q(1),(3,0):K*K*(1-lam*lam)/6};by={(0,1):Q(1),(0,3):K*K*(1-li*li)/6}
    z=add({(2,0):-K*lam/2,(0,2):-K*li/2},sc(mul(s,s),K/(6*R**2)),sc(mul(mul(s,s),s),-K/(30*R**4)))
    d0=d1=d2=Q(0);L=Q(15,48);L2=Q(15,36)+L
    for p,b in zip(X,(bx,by,z)):
        D=add(p,sc(b,-1))
        for (i,j),c in D.items():
            n=i+j;assert n>=4
            d0+=abs(c)*r**n;d1+=abs(c)*(n+L)*r**(n-1)
            d2+=abs(c)*(n*(n-1)+2*n*L+L2)*r**(n-2)
    return d0,d1,d2

def at(p,x,y):return sum(c*x**i*y**j for (i,j),c in p.items())

def outward(v,up):
    f=float(v)
    while (up and Q(f)<v) or (not up and Q(f)>v):
        f=math.nextafter(f,math.inf if up else -math.inf)
    return f

def verify():
    assert K==Q(2304076008151647,5668530730983664)
    _,rot=solve(K,R,Q(1),3)
    assert all(not p for p in rot[-1][1])
    base_norm_sq=(1+BASE_DEEP)*(1+(Q(3015,1000)*R0)**2)
    assert base_norm_sq<4
    omega=K*(1-Q(2,3)*(END/R)**2+Q(1,5)*(END/R)**4)
    X,hist=solve(K,R,LAMBDA,5);rows=[];olds=[]
    for m,E in hist:
        c0,c1,c2=[norm(p,END) for p in E];U=max(c0+c1,c1+c2)
        axial=[(abs(at(E[0],END,Q(0)))/(1+(omega*END)**2),'x-axis radial'),
               (abs(at(E[2],Q(0),END))/(1+(omega*END)**2),'y-axis radial')]
        L,axis=max(axial);olds.append((L,U))
        d0,d1,d2=deep_change(K,R,LAMBDA,m,R0)
        deep=BASE_DEEP+(4+d1)*d1
        Xm,_=solve(K,R,LAMBDA,m)
        disp=[add(Xm[0],{(1,0):Q(-1)}),add(Xm[1],{(0,1):Q(-1)})]
        horiz=sum(abs(c)*(i+j)*END**(i+j-1) for p in disp for (i,j),c in p.items())
        hessian=sum(abs(c)*(i+j)*(i+j-1)*END**(i+j-2) for p in Xm for (i,j),c in p.items() if i+j>=2)
        assert horiz<Q(1,1000) and hessian/(1-horiz)**2<1
        rows.append(dict(m=m,macro_horizontal_change=outward(horiz,True),macro_principal_curvature=outward(hessian/(1-horiz)**2,True),height_degree=2*m,cartesian_degree=2*m+1,
            first_possible_strain_degree=2*m+2,macro_upper=outward(U,True),
            actual_axis_lower=outward(L,False),witness=axis,deep_upper=outward(deep,True),
            deep_added_position=outward(d0,True),deep_added_gradient=outward(d1,True),
            deep_added_hessian=outward(d2,True),whole_through_018=outward(max(U,deep),True)))
    assert all(old[0]>new[1] for old,new in zip(olds,olds[1:]))
    assert olds[0][0]>Q(rows[1]['whole_through_018'])
    for j,(lo,hi) in enumerate(olds):
        assert hi<Q(('2.184100e-9','5.605192e-12','3.037369e-14','3.306553e-16')[j])
    assert rows[-1]['whole_through_018']<5.003e-12
    return dict(fixed_metric=FIXED,physical_metric=UNMARKED,source_constants=dict(K=str(K),W=str(W),R=str(R),r0=str(R0),b=str(END)),levels=rows)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',help='Optional path for the generated exact-arithmetic summary.')
    a=p.parse_args();result=json.dumps(verify(),indent=2)+'\n'
    if a.out:
        with open(a.out,'w',encoding='utf-8') as f:f.write(result)
    else:print(result,end='')
