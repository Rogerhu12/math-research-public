"""Recalculate the freely perturbed inner-axis Taylor fields, exact Cartesian rim harmonics and certified residual before a global cap solve."""
import argparse,json,math
from fractions import Fraction as Q
from pathlib import Path
from keep_macro_cartesian_jets import (add,sc,mul,select,der,integ,gram,norm,K,R,R0,END,LAMBDA,BASE_DEEP,outward,FIXED,UNMARKED)

def free_fields(K,R,lam,M,parameters):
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
        coef[0]+=parameters.get(m,Q(0))*K*END**(2-2*m)/(2*m*(2*m-1))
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

def radial_port(X,b,derivative):
    # Signed coefficients for actual physical radial derivatives in standard Cartesian cosine/sine/cosine modes.
    result=[]
    for coord,p in enumerate(X):
        row={}
        for (i,j),v in p.items():
            degree=i+j
            if degree<derivative:continue
            a=math.prod(range(degree-derivative+1,degree+1))*v*b**(degree-derivative)/2**degree
            assert j%2==(1 if coord==1 else 0)
            sign=(-1)**(j//2)
            for u in range(i+1):
                for w in range(j+1):
                    m=degree-2*(u+w)
                    if m<0 or (m==0 and coord==1):continue
                    z=a*sign*(-1)**w*math.comb(i,u)*math.comb(j,w)*(1 if m==0 else 2)
                    row[m]=row.get(m,Q(0))+z
        result.append({m:v for m,v in row.items() if v})
    return result

def deep_bounds(X,lam):
    ratio=max(Q(1),(1/lam**2-1)/(1/LAMBDA**2-1),(1/lam-1)/(1/LAMBDA-1))
    assert Q(4,5)<=lam<=Q(19,20)
    s={(2,0):Q(1),(0,2):Q(1)}
    xy=[{(1,0):Q(1),(3,0):K*K*(1-lam*lam)/6},{(0,1):Q(1),(0,3):K*K*(1-1/lam**2)/6}]
    z=add({(2,0):-K*lam/2,(0,2):-K/(2*lam)},sc(mul(s,s),K/(6*R**2)),sc(mul(mul(s,s),s),-K/(30*R**4)))
    D=Q(0);H=Q(0);L=Q(15,48);L2=L+Q(15,36)
    for p,old in zip(X,xy+[z]):
        for (i,j),c in add(p,sc(old,-1)).items():
            n=i+j;assert n>=4
            D+=abs(c)*(n+L)*R0**(n-1);H+=abs(c)*(n*(n-1)+2*n*L+L2)*R0**(n-2)
    return BASE_DEEP*ratio**2+(4+D)*D,H

def make(parameters,order=5,lam=LAMBDA):
    X,hist=free_fields(K,R,lam,order,parameters)
    U=list(map(lambda p:norm(p,END),hist[-1][1]));macro=max(U[0]+U[1],U[1]+U[2]);deep,H=deep_bounds(X,lam)
    # The binary boundary is a fixed, slightly smaller member of the certified rational disk.
    b=Q(float(.018));assert b<END and END-b<Q(1,10**17)
    return X,dict(fixed_metric=FIXED,physical_metric=UNMARKED,marked_cuff_to_edge=outward(max(macro,deep),True),
        macro_upper=outward(macro,True),deep_upper=outward(deep,True),deep_extra_hessian=outward(H,True),radius=str(b),
        lambda_ratio=str(lam),parameters={str(m):str(v) for m,v in parameters.items()},order=order,
        port=[[[[m,str(v)] for m,v in sorted(row.items())] for row in radial_port(X,b,j)] for j in range(3)])
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--parameter',action='append',default=[],help='Order:value; the actual finite axis coefficient is value*K*b^(2-2m)/(2m*(2m-1)).')
    p.add_argument('--lambda-ratio',default='841/1000');p.add_argument('--order',type=int,default=5);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    params={int(k):Q(v) for k,v in (line.split(':',1) for line in a.parameter)}
    assert all(2<=m<=a.order for m in params);_,doc=make(params,a.order,Q(a.lambda_ratio))
    a.out.write_text(json.dumps(doc,indent=2)+'\n');print(doc['macro_upper'],doc['deep_upper'])
if __name__=='__main__':main()
