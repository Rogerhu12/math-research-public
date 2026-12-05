"""Exact native two-moment substitution on the first analytic strip of the 2228 sphere."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import numpy as np
from c9e73f4a_curvature_packet import powers
from c9e73f4a_mobile_embedding import I, angles, inputs, rounded

# H and w are native t widths; every physical x width is bounded separately.
H=Q(1,256)
W=Q(1,4194304)


def exact_world(source,warm,H,w):
    s,raw,g,edges,_,_=inputs(source,warm)
    if not (0<w<H/16 and H<min(x for x in edges if x>0)):
        raise ValueError('collar must lie in first common spline piece')
    if H>=1-Q(s['cylindrical_cap']['width'])/Q(s['meridian_scale']):
        raise ValueError('collar touches rolled lift')
    U,M=powers(raw,0,H),powers(g,0,H)
    degree=U.shape[-1]-1+2*(M.shape[-1]-1)
    P=np.full((7,3,degree+1),Q(0),dtype=object)
    for i in range(4):
        for j in range(4):
            for a in range(U.shape[-1]):
                for b in range(M.shape[-1]):
                    v=U[i,:,a]*M[j,b]/2
                    P[i+j,:,a+2*b]+=v
                    d=a-2*b
                    P[i+j,0,abs(d)]+=v[0]
                    P[i+j,2,abs(d)]+=v[2]
                    if d:P[i+j,1,abs(d)]+=v[1]*(1 if d>0 else -1)
    if np.any(P[0,0]) or np.any(P[1,1:]) or np.any(P[2,0]):
        raise ValueError('waist parity')
    return P


def pull(p,a,d):
    # Power coefficients after s=a+d*z.
    return [sum(comb(i,j)*a**(i-j)*d**j*p[i] for i in range(j,len(p))) for j in range(len(p))]


def deriv(p):
    return [i*p[i] for i in range(1,len(p))] if len(p)>1 else [0*p[0]]


def integrate(p,v):
    return [v]+[x/Q(i+1) for i,x in enumerate(p)]


def moment(p):
    return sum(x/Q(i+1) for i,x in enumerate(p))


def product(p,q):
    return [sum(p[k]*q[i-k] for k in range(max(0,i-len(q)+1),min(i+1,len(p)))) for i in range(len(p)+len(q)-1)]


def collar(source,warm,H=H,w=W):
    P=exact_world(source,warm,H,w)
    Z=list(P[:,1:]);Zss=deriv(deriv(Z));r=w/H
    knots=[Q(0),r,2*r,Q(1,4),Q(5,12),Q(7,12),Q(3,4),Q(1)]
    pieces=list(zip(knots,knots[1:]))
    flat=[Q(1)];transition=list(map(Q,[1,0,0,-10,15,-6]))
    loss=[]
    for (a,b),chi in zip(pieces[:2],[flat,transition]):
        f=product(pull(Zss,a,b-a),chi)
        loss.append(((b-a)*moment(f),(b-a)*(a*moment(f)+(b-a)*moment([0*f[0]]+f))))
    m0,m1=map(sum,zip(*loss))
    A=2*m0-3*m1;B=3*m1-m0
    beta=[Q(0)]*4+[Q(3780)*(-1)**j*comb(4,j) for j in range(5)]
    V,Vs=Z[0],Z[1];output=[]
    for k,(a,b) in enumerate(pieces):
        d=b-a;f=pull(Zss,a,d)
        if k<2:
            chi=flat if k==0 else transition
            f=product(f,[1-chi[0]]+[-c for c in chi[1:]])
        if k in (3,5):
            c=A if k==3 else B
            f=[(f[j] if j<len(f) else 0*c)+(beta[j]*c if j<len(beta) else 0*c) for j in range(max(len(f),len(beta)))]
        D=integrate([d*x for x in f],Vs)
        Y=integrate([d*x for x in D],V)
        x=pull(list(P[:,0]),a,d)
        rr=np.full((max(len(x),len(Y)),3,P.shape[2]),Q(0),dtype=object)
        rr[:len(x),0]=x;rr[:len(Y),1:]=Y
        output.append((H*a,H*b,rr));V,Vs=sum(Y),sum(D)
        if k>=5:
            if np.any(V!=sum(pull(Z,b,0))) or np.any(Vs!=sum(pull(deriv(Z),b,0))):
                raise ValueError('native moment return failed')
    if any(np.any(p[1:]) for p in [output[0][2][:,1:]]):
        raise ValueError('failed hard cylinder')
    return output


def hull(p):
    n=len(p)-1
    c=np.array([sum(Q(comb(k,j),comb(n,j))*p[j] for j in range(k+1)) for k in range(n+1)],dtype=float)
    return I(np.nextafter(c.min(0),-np.inf),np.nextafter(c.max(0),np.inf))


def certify(data,N,sub):
    if N<1 or sub<1:raise ValueError('positive grid required')
    k=np.arange(data[0][2].shape[2])[:,None]
    co,si=angles(len(k)-1,N)
    A=I(.30620187886078987);R=rounded(Q('0.25663'));C=rounded(Q('3.89666'))
    D=rounded(Q(2566299,2000000)).square()
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    norm=lambda a:sum(x.square() for x in a)
    def spec(c,j):
        out=[]
        for axis in range(3):
            v=(si if axis==1 else co) if j==0 else ((co if axis==1 else -si)*k if j==1 else (si if axis==1 else co)*(-k*k))
            out.append((c[axis,:,None]*v).sum(0))
        return out
    minima=np.full(8,np.inf);boxes=0
    for a,b,p in data:
        for j in range(sub):
            width=(b-a)/sub
            c=pull(p,Q(j,sub),Q(1,sub));d=[v/width for v in deriv(c)];dd=[v/width for v in deriv(d)]
            z,z1,z2=map(hull,(c,d,dd))
            x,T,U=spec(z,0),spec(z1,0),spec(z,1)
            TT,TU,UU=spec(z2,0),spec(z1,1),spec(z,2)
            n=[U[(i+1)%3]*T[(i+2)%3]-U[(i+2)%3]*T[(i+1)%3] for i in range(3)]
            n2=norm(n);length=n2.sqrt();E=C*length*norm(T);F=C*length*dot(T,U);G=C*length*norm(U)
            e,f,g=dot(n,TT),dot(n,TU),dot(n,UU)
            support=length*dot([A*x[0],x[1],x[2]],n)-R*(A*n[0].square()+n[1].square()+n[2].square())-rounded(Q('.0023'))*n2
            rows=[E+e,(E+e)*(G+g)-(F+f).square(),E-e,(E-e)*(G-g)-(F-f).square(),D-norm(x),support,T[0],n2]
            for i,v in enumerate(rows):
                if not(np.isfinite(v.lo).all() and np.isfinite(v.hi).all() and (v.lo<=v.hi).all()):
                    raise ArithmeticError('invalid interval')
                minima[i]=min(minima[i],float(v.lo.min()))
            boxes+=N
    if not boxes or not np.isfinite(minima).all():raise ArithmeticError('empty cover')
    width_lower=(rounded(data[0][1])*I(minima[6])).lo
    return dict(complete=bool((minima>0).all()),angular=N,radial_per_piece=sub,boxes=boxes,
                strict_lower=minima.tolist(),physical_halfwidth_lower=float(width_lower))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source','warm','out'):p.add_argument(k,type=Path)
    p.add_argument('--angular',type=int,default=768);p.add_argument('--split',type=int,default=4)
    a=p.parse_args();data=collar(a.source,a.warm)
    obj={'native_H':str(H),'native_w':str(W),'power_coordinate':'(t-left)/(right-left)',
         'angular_basis':['cos(k*u)','sin(k*u)','cos(k*u)'],'pieces':[
            {'left':str(l),'right':str(r),'coefficients':np.vectorize(str)(c).tolist()} for l,r,c in data]}
    payload=(json.dumps(obj,separators=(',',':'))+'\n').encode();a.out.write_bytes(payload)
    rec=certify(data,a.angular,a.split);rec.update(bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest())
    print(json.dumps(rec),flush=True)
    if not rec['complete']:raise SystemExit(1)


if __name__=='__main__':main()
