"""Full disk energies. Inputs are dyadic numbers. All analytic functions are evaluated in real balls."""
from pathlib import Path
from fractions import Fraction as Q
from math import factorial,comb
from functools import lru_cache
import numpy as np
import sys,json,hashlib,multiprocessing as mp
from flint import arb,ctx
from r940_prove_the_full_normal_tube_and_material_invertibility_of_a_closed_moving_oval_by_bernstein_boxes import basis,D,replace

def ball(x):
    q=Q(x)
    return arb(int(q.numerator))/int(q.denominator)
def conv(a,b):
    return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(len(a))]
def add(a,b):return [x+y for x,y in zip(a,b)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def scale(a,c):return [c*x for x in a]
def inv(a):
    if not a[0]>0:raise ArithmeticError("positive inverse")
    x=[1/a[0]]
    for i in range(1,len(a)):x.append(-x[0]*sum(x[i-j]*a[j] for j in range(1,i+1)))
    return x
def sqrt(a):
    if not a[0]>0:raise ArithmeticError("positive speed")
    x=[a[0].sqrt()]
    for i in range(1,len(a)):
        x.append((a[i]-sum(x[i-j]*x[j] for j in range(1,i)))/(2*x[0]))
    return x
def trig(x,k,d):
    a=k*x;s=a.sin();c=a.cos()
    return [v*k**j/factorial(j) for j,v in enumerate([c,-s,-c,s,c][:d])],[v*k**j/factorial(j) for j,v in enumerate([s,c,-s,-c,s][:d])]
def dot(A,B):
    return sum(x*y for x,y in zip(A,B))
def cheb(y,d):
    # Independent variable u. Values and derivatives of u*T_i(2u-1).
    u=[y]+[arb(0)]*d;u[1]=arb(1)
    v=[arb(1)]+[arb(0)]*d
    x=scale(u,2);x[0]-=1
    P=[v,x]
    for i in range(2,12):P.append(sub(scale(conv(x,P[-1]),2),P[-2]))
    F=[conv(u,p) for p in P]
    v=sub(v,u)
    G=[conv(v,p) for p in F]
    return list(zip(*[p[:d] for p in F])),list(zip(*[[j*p[j] for j in range(1,d+1)] for p in G]))

def worker(arg):
    cfg,index=arg;ctx.prec=cfg["precision"];ell=arb.pi()/2
    s0,s1=cfg["sources"];a=np.load(s0["input"],allow_pickle=False)
    data=np.load(s1["input"],allow_pickle=False)
    assert a["times"][index]==data["times"][index]==int(index!=0)
    h=a["restored"][index]
    f=data["coefficients"][index,1]
    assert len(f)==145 and f[0]==1
    B=[[ball(float(x)) for x in row] for row in f[1:].reshape(12,12)]
    controls=np.array([Q(float(x)) for x in h],dtype=object).reshape(16,12)
    t=int(index!=0)
    M=Q(".895")/(Q(4**10,21*comb(20,10))-Q(1,21))
    C=Q(".323")+M*Q(comb(20,10),4**10)
    rho=np.array([C]+[Q(2*(-1)**i*comb(20,10+i),4**10)*M for i in range(1,11)]+[Q(0)],dtype=object)
    rho[[2,4,6]]+=np.array([25,-168,143],dtype=object)*Q(".0168")*t/336
    jets=[ball(z/C) for z in rho]
    base=np.array([0,0,0,10,-15,6],dtype=object)*Q(1)
    pole=np.array([0,1,0,-6,8,-3],dtype=object)*Q(1)
    fade=np.array([0,0,0,Q(1,2),-1,Q(1,2)],dtype=object)
    H=ball("1.424");P=ball("1.08");K=ball(".25")*(H*ell)**2
    kn=[Q(str(x)) for x in cfg["knots"]]
    coeff=[]
    for i,(lo,hi) in enumerate(zip(kn,kn[1:])):
        N=basis(i,kn);Y=N.T@controls
        def local(p):
            return [ball(c) for c in replace(p,1-lo,lo-hi)]
        def jet(p,rate,quotient):
            if quotient:
                assert not p[0]
                p=np.r_[p[1:],Q(0)]
            rows=[]
            for j in range(5):
                rows.append(local(p/Q(factorial(j))))
                p=D(p)-rate*p
            return rows
        def copies(p,rate):
            return jet(D(p)-rate*p,rate,False),jet(p,rate,hi==1)
        parts=[]
        for j in range(12):
            p=Y[:,j]+base*rho[j]/(1-4*j*j)
            parts.append(copies(p,0))
        coeff.append((parts,copies(pole,0),copies(fade,18)))
    @lru_cache(None)
    def angular(l,r):
        x=ell*ball(l).union(ball(r));d=1 if l==r else 5
        even=[trig(x,2*j,d) for j in range(12)]
        cc=list(zip(*[v[0] for v in even]))
        ss=list(zip(*[scale(v[1],-2*j) for j,v in enumerate(even)]))
        A=x+sum(jets[j]*even[j][1][0]/(2*j) for j in range(1,12))
        D0=[dot(v,jets) for v in cc]
        c=[A.cos()];s=[A.sin()]
        for i in range(1,d):
            c.append(-sum(s[j]*D0[i-1-j] for j in range(i))/i)
            s.append(sum(c[j]*D0[i-1-j] for j in range(i))/i)
        odd=[trig(x,2*j+1,d) for j in range(12)]
        O=list(zip(*[v[0] for v in odd]))
        Q1=list(zip(*[scale(v[1],-2*j-1) for j,v in enumerate(odd)]))
        return (cc,ss,scale(c,-1),scale(conv(s,D0),-1),
                [[dot(row,v) for row in B] for v in O],[[dot(row,v) for row in B] for v in Q1])
    @lru_cache(4000)
    def radial(i,l,r):
        lo=kn[i];hi=kn[i+1];width=hi-lo
        x=ball(l).union(ball(r));u=ball(lo)+ball(width)*x
        d=1 if l==r else 5
        y=[1-u]+[arb(0)]*(d-1)
        if d>1:y[1]=arb(-1)
        U=cheb(u,d)
        V=scale(trig(u,ell,d)[0],H*ell)
        S,T,E=coeff[i];decay=K*(-18*u).exp()
        def poly(p):
            z=p[-1]
            for c in p[-2::-1]:z=z*x+c
            return z
        def evaluate(which):
            p=[[poly(part[which][j])+decay*ball(rho[m])*poly(E[which][j]) for m,part in enumerate(S)] for j in range(d)]
            for j in range(d):p[j][0]+=P*ell*poly(T[which][j])
            if which==1:
                p=[[(1-4*m*m)*v for m,v in enumerate(row)] for row in p]
                if hi!=1:p=list(zip(*[conv(x,inv(y)) for x in zip(*p)]))
            return p
        return y,V,evaluate(0),evaluate(1),*U
    def density(g,A,axis):
        y,V,U,R,ta,tu=g
        cc,ss,cu,ca,O,Q1=A
        d=1 if axis is None else 5
        def jets(v,var):
            return v if axis==var else [v[0]]+[arb(0)]*(d-1)
        def bilinear(x,z):
            if axis==1:return [dot(x[0],row) for row in z]
            return [dot(row,z[0]) for row in x]
        h=bilinear(U,cc);b=bilinear(U,ss)
        rho=bilinear(R,cc)
        fa=add(jets(ca,1),bilinear(ta,Q1))
        fu=add(jets(cu,1),bilinear(tu,O))
        v=jets(V,0)
        w2=add(conv(h,h),conv(v,v))
        w=sqrt(w2)
        z=sub(conv(rho,fu),conv(b,fa))
        num=add(conv(w2,conv(fa,fa)),conv(z,z))
        return conv(jets(y,0),conv(num,inv(conv(w,rho))))[-1]
    @lru_cache(200000)
    def point(i,u,v):
        return density(radial(i,u,u),angular(v,v),None)
    total=arb(0);error=arb(0);tol=ball(cfg["tolerance"])
    count=0;deep=0
    for i,(a,b) in enumerate(zip(kn,kn[1:])):
        cells=[(Q(j,4),Q(j+1,4),Q(k,32),Q(k+1,32),0) for j in range(4) for k in range(32)]
        while cells:
            l,r,L,R,depth=cells.pop();deep=max(depth,deep)
            assert depth<30
            x=(l+r)/2;z=(L+R)/2
            du=ball((r-l)*(b-a));da=ell*ball(R-L)
            try:
                g=radial(i,l,r);A=angular(L,R)
                p=abs(density(g,A,0)).upper()*du**4/120
                q=abs(density(g,A,1)).upper()*da**4/120
                if p+q<tol:
                    val=sum(w*v*point(i,j,k) for j,w in [(l,1),(x,4),(r,1)] for k,v in [(L,1),(z,4),(R,1)])
                    total+=du*da*val/36;error+=du*da*(p+q);count+=1
                    continue
                cut=p>q
            except ArithmeticError:
                cut=depth%2==0
            if cut:cells.extend([(l,x,L,R,depth+1),(x,r,L,R,depth+1)])
            else:cells.extend([(l,r,L,z,depth+1),(l,r,z,R,depth+1)])
        print("SPAN",t,i,count,deep,str(error),flush=True)
    energy=4*(total+(-error).union(error))
    assert 2<energy and energy<arb.pi()
    return dict(t=t,energy=str(energy),upper=str(energy.upper()),interval_error=str(4*error),
                leaves=count,depth=deep,quotient_upper=str((energy/arb.pi()).upper()))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    ctx.prec=cfg["precision"]
    for s in cfg["sources"]:assert hashlib.sha256(Path(s["input"]).read_bytes()).hexdigest()==s["sha"]
    with mp.Pool(2) as pool:
        data=pool.map(worker,[(cfg,0),(cfg,-1)])
    E=[arb(z["upper"]) for z in data]
    q=E[0]*E[1]/arb.pi()**2
    floor=(1-q)/(1+q)
    assert floor>ball(".0056")
    result=dict(rows=data,floor=str(floor),quotient_product_upper=str(q))
    p=out/"entire-disks.json";p.write_text(json.dumps(result,indent=2))
    print("DIRECTED_DISK_SWAP",json.dumps(dict(result,sha=hashlib.sha256(p.read_bytes()).hexdigest())),flush=True)
if __name__=="__main__":main()
