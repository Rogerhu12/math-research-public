"""Bound the positive Gauss curvature mass by a directed connection integral on the boundary of an explicit union of material squares."""
from pathlib import Path
import numpy as np
from certify_true_tensor import Field,P,add,sub,mul,neg,divide,scale,square,total
from entire_intrinsic_density import down,up,sum_interval,PI
from canonical_joint_normal import report


def omega(field,x,y,N,d):
    g,dx,dy=[field.poly(x,y,N,a,b,False) for a,b in ((0,0),(1,0),(0,1))]
    _,ux,uy,*_=field.fourier(x,y,N,False)
    E,F,G=g;Ex,Fx,Gx=dx;Ey,Fy,Gy=dy
    det=sub(mul(E,G),square(F))
    if np.any(det[0]<=0) or np.any(E[0]<=0):raise ArithmeticError('local frame rank')
    rt=(down(np.sqrt(det[0])),up(np.sqrt(det[1])))
    Fe=divide(F,E)
    X=divide(total([scale(Ey,.5),neg(Fx),scale(mul(Fe,Ex),.5),
                   scale(mul(F,ux),-.5),scale(mul(E,uy),.5)]),rt)
    if d==0:return X
    dD=total((mul(Ex,G),mul(E,Gx),scale(mul(F,Fx),-2.)))
    w=add(sub(divide(dD,det),divide(Ex,E)),ux)
    return sub(mul(Fe,X),scale(mul(divide(rt,E),w),.5))


def price(f,M,m):
    n=len(M);N=n*m;value=P(0.);edges=[]
    for d,counts in enumerate((M-np.roll(M,1,1),np.roll(M,1,0)-M)):
        i,j=np.where(counts!=0)
        ori=np.repeat(counts[i,j],m)
        ix=np.repeat(m*i,m);iy=np.repeat(m*j,m)
        if d==0:ix+=np.tile(np.arange(m),len(i))
        else:iy+=np.tile(np.arange(m),len(i))
        edges.append(len(i))
        for start in range(0,len(ix),1024):
            sl=slice(start,start+1024)
            w=omega(f,ix[sl],iy[sl],N,d)
            lo,hi=sum_interval(mul(P(ori[sl].astype(float)),w))
            value=add(value,divide((lo,hi),P(float(N))))
    return value,edges


def main():
    cwd=Path('previous');out=Path('world');out.mkdir(exist_ok=True);f=Field(cwd);n=32
    i,j=np.indices((n,n),dtype='int64').reshape(2,-1)
    # Any 0/1 mask gives a valid lower bound. These signs only choose a profitable one.
    k,_=f.evaluate(i,j,n,True);M=((k[0]+k[1])>0).astype(int).reshape(n,n)
    hist=[]
    for m in (4,8,16,32,64,128,256):
        v,edges=price(f,M,m);hist.append([n*m,float(v[0]),float(v[1])])
        print('boundary connection lower bound on actual positive Gauss mass',edges,hist[-1],flush=True)
        if v[0]>4*PI[1]+.05:break
    ans=dict(mask_squares=n,selected=int(M.sum()),edge_counts=edges,levels=hist,
             integral_lower=float(v[0]),integral_upper=float(v[1]),passed=bool(v[0]>4*PI[1]))
    report(out,'positive-curvature-mass-from-the-oriented-boundary-of-the-actual-general-metric.json',ans)
    print('positive curvature mass of the complete nonconformal torus target',ans,flush=True)


if __name__=='__main__':main()
