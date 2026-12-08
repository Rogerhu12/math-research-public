"""Exact rational time moments versus the frozen scalar samples used in the P6 sweep."""
import argparse,bisect,hashlib,json
from pathlib import Path
import numpy as np
from gmpy2 import mpq as Q
from material_terminal_moments import Bank


def polynomials(a,b,n):
    out=[[Q(1)],[a,b]]
    for k in range(2,n+1):
        v=[Q(0)]*(k+1)
        for i,c in enumerate(out[-1]):
            v[i]+=a*c;v[i+1]+=b*c
        for i in range(k+1):
            v[i]*=Q(2*k-1,k)
            if i<len(out[-2]):v[i]-=Q(k-1,k)*out[-2][i]
        out.append(v)
    return out


def powers(a,b):
    return [[Q(1)],[a,b],[a*a,2*a*b,b*b],[a**3,3*a*a*b,3*a*b*b,b**3]]


def twofold(v):
    y=float(v);lo=float(v-Q(y))
    # Both conversion errors can be bounded without an MPFR assumption.
    er=abs(v-Q(y)-Q(lo))
    bound=float(er)*(1+1e-13)+1.e-290
    if Q(bound)<er:raise ArithmeticError("uncovered rational transform")
    return np.longdouble(y)+np.longdouble(lo),np.longdouble(bound)+np.longdouble(4e-19)*(abs(y)+abs(lo))


def transform(l,r,u,v,a,b):
    l,r,u,v,a,b=map(Q,map(float,(l,r,u,v,a,b)));h=r-l;z=v-u
    P=polynomials((a+b-l-r)/h,(b-a)/h,12);Y=powers((a+b-u-v)/z,(b-a)/z)
    mid=np.empty((13,4),dtype=np.longdouble);rad=np.empty_like(mid)
    for k,p in enumerate(P):
        # Exact polynomial moment against 1,t,t^2,t^3 on [-1,1] / 2.
        dot=[sum((p[i]/(i+j+1) for i in range(j%2,len(p),2)),Q(0)) for j in range(4)]
        for j,poly in enumerate(Y):
            weight=(2*k+1)*(b-a)/h*sum((c*d for c,d in zip(poly,dot)),Q(0))
            mid[k,j],rad[k,j]=twofold(weight)
    return mid,rad


def samples13():
    """One exact sign-isolated root of P13 per disjoint bracket."""
    mid=[];rad=[]
    for g in np.polynomial.legendre.leggauss(13)[0]:
        l=Q(float(g)-1e-14);r=Q(float(g)+1e-14)
        def values(x):
            v=[Q(1),x]
            for k in range(2,14):v.append(((2*k-1)*x*v[-1]-(k-1)*v[-2])/k)
            return v
        if values(l)[-1]*values(r)[-1]>=0:raise ArithmeticError("invalid Gauss bracket")
        for _ in range(72):
            x=(l+r)/2;p=values(x)[-1]
            if not p:l=r=x;break
            if values(l)[-1]*p<0:r=x
            else:l=x
        v=[twofold(u) for u in values((l+r)/2)[:13]]
        mid.append([x for x,e in v]);rad.append([e+200*float(r-l)+1e-80 for x,e in v])
    return np.array(mid),np.array(rad)


def run(o):
    if np.finfo(np.longdouble).eps>1.1e-19:raise ArithmeticError("extended accumulator unavailable")
    if hashlib.sha256(o.clock.read_bytes()).hexdigest()!="f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d":raise ValueError("different physical clock")
    data=np.load(o.nodes)
    if hashlib.sha256(o.nodes.read_bytes()).hexdigest()!="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff":raise ValueError("different meridian nodes")
    B=Bank(o.bank,o.clock,o.head);P,E=samples13();n=np.polynomial.legendre.leggauss(13)[0]*.5+.5
    peak=np.zeros(4);domain=np.zeros(4);pieces=0
    for l,r in zip(data[o.first:o.end],data[o.first+1:o.end+1]):
        c=np.zeros((13,4*709),dtype=np.longdouble);err=c.copy()
        j=bisect.bisect_right(B.starts,l)-1;a=l
        while a<r:
            u,v=B.rows[j][0][:2];b=min(v,r)
            if not u<=a<b:raise ValueError("missing material cell")
            t,e=transform(l,r,u,v,a,b)
            z=B.data(j)[:,:4,:].reshape(4,-1).astype(np.longdouble);s=t@z
            err+=(e+3e-18*abs(t))@abs(z)+2e-18*(abs(c)+abs(s))+1e-275
            c+=s;a=b;j+=1;pieces+=1
        B.prepare(l,r,6,n);old=B.samples[:,:4,:].reshape(13,-1)
        s=P@c
        rad=abs(P)@err+E@(abs(c)+err)+5e-18*(abs(P)@(abs(c)+err))+1e-270
        residual=(abs(s-old)+rad+2e-18*(abs(s)+abs(old))).reshape(13,4,709)
        magn=(abs(s)+rad).reshape(13,4,709)
        def norm(z):return np.asarray(np.max(z[:,:,0]+2*np.sum(z[:,:,1:],axis=-1),axis=0),float)*(1+1e-12)+1e-250
        peak=np.maximum(peak,norm(residual));domain=np.maximum(domain,norm(magn))
    print(json.dumps(dict(first=o.first,end=o.end,pieces=pieces,maxFourierL1SampleError=peak.tolist(),maxExactSamples=domain.tolist())),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("clock","head","nodes"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--bank",type=Path,action="append",required=True)
    for k in ("first","end"):p.add_argument("--"+k,type=int,required=True)
    run(p.parse_args())
