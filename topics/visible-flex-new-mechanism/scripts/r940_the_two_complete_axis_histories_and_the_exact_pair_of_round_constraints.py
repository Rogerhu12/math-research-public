"""The two exact disk tests for the entire p5000 axis history."""
import math,hashlib,json
from pathlib import Path
import numpy as np
from flint import arb as A,arb_poly as P,ctx
ctx.prec=144

N=960
L=A(1534398)/10**6
PI=A.pi()
h=L/N

def dyadic(x):
    p,q=float(x).as_integer_ratio()
    return A(p)/q

def row(data,mid):
    a=[dyadic(x) for x in data]
    a[0]=A(0);a[-1]=PI/2
    if mid:
        a[N//2]=PI/4
        for i in range(N//2):a[N-i]=PI/2-a[i]
    return a


one=A(1);zero=A(0);unit=A(0,1)
def symmean(t):
    return sum((t[j]/((j+1)*2**j) for j in range(0,len(t),2)),zero)
def extend(x):
    return [-x[1]]+x+[PI-x[-2]]
def once(x):
    y=extend(x)
    r=(h*A('3.33961')/2)**4/24
    X=Y=zero
    for i in range(N):
        a,b,u,v=y[i:i+4]
        g=P([a+4*b+u,3*(u-a),3*(a-2*b+u),-a+3*b-3*u+v])*(one/6)
        # Write g(z+1/2)=m+d(z),  z in [-1/2,1/2].
        M=g(one/2)
        d=P([0,g.derivative()(one/2),g[2]+3*g[3]/2,g[3]])
        v=d*d
        even=one-symmean(v)/2
        odd=symmean(d)-symmean(d*v)/6
        si=M.sin();co=M.cos()
        X+=even*si+odd*co
        Y+=even*co-odd*si
    return (X+unit*N*r)*h,(Y+unit*N*r)*h

def size(t):
    return ((abs(t[0]).upper())**2+(abs(t[1]).upper())**2).sqrt().upper()

def main():
    path=Path("positive-waist.npz")
    assert hashlib.sha256(path.read_bytes()).hexdigest()=="8647a1aa8e31a1db479654e4953d530b6bf6f6a7dc2fb62f2904a0724498d18b"
    with np.load(path,allow_pickle=False) as p:
        data=p['p5000']
    assert data.shape==(285,N+1) and np.isfinite(data).all()
    angles=[row(v,j==284) for j,v in enumerate(data)]
    coords=[]
    for j,a in enumerate(angles):
        assert all(z>y and z-y<A('3.33961')*h for y,z in zip(a,a[1:]))
        coords.append(once(a))
        if j%48==0:print("NODE",j,*map(str,coords[-1]),flush=True)
    assert coords[0][0]-coords[0][1]>A('.8964553')
    output=[]
    for radius in ('.303','.318','.319','.3191','.3192','.31925','.3193','.3195','.320'):
        r=A(radius)
        T=1/(A('.621')*r)
        length=A('1.534397').union(A('1.534399'))
        theta=(length-PI*r/2)/(T-r)
        assert theta>0 and theta<PI/2
        cases=[]
        for index,(k,angle) in enumerate(((r,theta),(T,PI/2-theta))):
            rho=2*(T-r)*(angle/2).sin()
            distances=[size((x-k,y-k)) for x,y in coords]
            gaps=[]
            for j in range(284):
                step=max(abs(x-y).upper() for x,y in zip(angles[j],angles[j+1]))
                gaps.append((rho-max(distances[j],distances[j+1])-L*step**2/8).lower())
            gap=min(gaps)
            cases.append([str(rho),str(gap),gaps.index(gap)])
            if radius=='.319':assert gap>A('.00005')
            if radius in ('.3193','.320') and index==1:
                assert ((k-coords[0][0])**2+(k-coords[0][1])**2).sqrt()>rho
        rec=dict(radius=radius,disks=cases)
        output.append(rec)
        print("HISTORY",json.dumps(rec),flush=True)
    Path("axis-history.json").write_text(json.dumps(output))
if __name__=="__main__":main()
