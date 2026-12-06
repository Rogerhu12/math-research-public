"""Directed physical angular density and its first two derivatives at both turns."""
import argparse,json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,EPS,root_table,dot_matrix,ballstack

def polynomial(a,x):
    v=a[-1]
    for b in reversed(a[:-1]):v=v*x+b
    return v
def traced(Z,t,side):
    i=int(np.searchsorted(Z.times,t.c))-1
    v,p,h,cf=Z.data(i);d=t-Ball(Z.times[i]);x=d/h
    if x.c<=x.r or x.c+x.r>=1:raise ValueError("root crosses scalar knot")
    V=v+d*p+d*d*polynomial([b/((j+1)*(j+2)) for j,b in enumerate(cf)],x)
    P=p+d*polynomial([b/(j+1) for j,b in enumerate(cf)],x)
    if side:
        L=Ball(6.)-Ball(5.05)
        V=V+Z.ca*((t-6.)*L/140+L*L/280)-Z.cb*(L*L/2520)
        P=P+Z.ca*(L/140)
    return V,P
def diff(coeff,odd):
    # J=dy/dtheta=3(A+B cos y). Convert physical differentiation to
    # a nearest-neighbor Fourier operation before evaluating any angular cell.
    a=Ball(.43);A=3*(1+a*a)/(1-a*a);B=(3*a)/(1-a*a);e=len(coeff.c)
    r=[Ball(0.) for _ in range(e+1)]
    for j in range(1,e):
        c=coeff.at(j)*(j if odd else -j)
        r[j]=r[j]+c*A;r[j+1]=r[j+1]+c*B;r[j-1]=r[j-1]+c*B
    if not odd:r[0]=Ball(0.)
    return ballstack(r)
def derivs(c,n):
    z=[c]
    for j in range(n):z.append(diff(z[-1],bool(j%2)))
    return z
def price(Z,row,side,c,s,N):
    root=Ball.endpoints(*row["root"]);V,P=traced(Z,root,side)
    fields=[*derivs(V,4),*derivs(P,2)];orders=[0,1,2,3,4,0,1,2]
    # One physical root lies in a single C-infinity metric germ. The
    # stored metadata uses independently directed root-specific w and u.
    w=Ball.endpoints(*row["exactW"]);u=Ball.endpoints(*row["exactU"]);w2=w*w
    keys=["Q","dLogQ","ddLogQ","ddQoverQ","dQ","ddQ","dPhi","ddPhi","dddPhi","a0deriv","dirLogSlope"]
    prices={key:[float("inf"),-float("inf")] for key in keys};q0=Ball.endpoints(*row["exactQ0"])
    q0=q0*Ball.endpoints(1-4e-8,1+4e-8)
    for start in range(0,N,256):
        i=np.arange(start,min(start+256,N))
        values=[]
        for f,k in zip(fields,orders):
            n=np.arange(len(f.c));ix=(n[:,None]*i)%N
            tr=s if k%2 else c
            y=dot_matrix(f,Ball(tr.c[ix],tr.r[ix]))
            # Bound displacement to either endpoint in the true physical
            # material parameter y by the absolute directional y derivative.
            err=(Ball(f.mag())*Ball(n)).sum()*(3.141592653589794/N)
            values.append(Ball(y.c,(y.r+err.mag())*(1+EPS)))
        v,a,aa,aaa,aaaa,p,pa,paa=values
        W=2*(v+Ball(0.,2.39490e-8))-(p*p+a*a)/w2
        W1=2*a-2*(p*pa+a*aa)/w2
        W2=2*aa-2*(pa*pa+p*paa+aa*aa+a*aaa)/w2
        C=(aa+u*p)/w2-1;C1=(aaa+u*pa)/w2;C2=(aaaa+u*paa)/w2
        Q=(-C)*w/W.sqrt()
        if np.any(Q.c-Q.r<=0):raise ArithmeticError("root angular density unresolved")
        log1=C1/C-W1/W/2
        log2=C2/C-(C1/C)*(C1/C)-(W2/W-(W1/W)*(W1/W))/2
        ratio=log2+log1*log1;dQ=Q*log1;ddQ=Q*ratio
        # d log(wW)/dtheta is another normalization used by the core.
        for name,vv in zip(keys,(Q,log1,log2,ratio,dQ,ddQ,Q/q0,dQ/q0,ddQ/q0,W1/W,C1/C)):
            a,b=vv.hull();prices[name][0]=min(prices[name][0],float(np.nextafter(np.min(a),-np.inf)))
            prices[name][1]=max(prices[name][1],float(np.nextafter(np.max(b),np.inf)))
    return prices

def main():
    args=argparse.ArgumentParser();args.add_argument("dir",type=Path);args.add_argument("turn",type=Path);args.add_argument("means",type=Path);args.add_argument("--nodes",type=int,default=32768)
    z=args.parse_args();Z=Scalar(z.dir/"meta.json",z.dir/"jets.bin")
    turn=json.loads(z.turn.read_text())["roots"];means=json.loads(z.means.read_text())["result"]["bounds"]
    c,s=root_table(z.nodes);result=[]
    for side in range(2):
        t=turn[side];m=means[side];den=2**160
        raw=lambda a:[np.nextafter(int(a[0])/den,-np.inf),np.nextafter(int(a[1])/den,np.inf)]
        data={"root":raw([t["lowerQ160"],t["upperQ160"]]),"exactU":raw(t["uIntervalQ160"]),"exactQ0":raw(m["q0Integer"]),"exactW":m["physicalW"]}
        result.append(price(Z,data,side,c,s,z.nodes))
    print(json.dumps({"state":"27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203","absC":2.39490e-8,"angle":"physical material theta, period 2pi / 3","fullArithmeticCellsPerPeriod":z.nodes,"bounds":result},indent=2))
if __name__=="__main__":main()
