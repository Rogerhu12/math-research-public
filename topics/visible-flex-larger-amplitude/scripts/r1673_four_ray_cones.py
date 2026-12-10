"""Independent tangent direction at each of the four pairs of actual geodesic continuations.
Quadratic certificates, with rational verification and no solver residual assumed."""
import os, json, itertools, hashlib, sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigvalsh
import cvxpy as cv
from flint import ctx,arb,fmpz_mat
ctx.prec=128
def ceilint(v):
    return int(v.upper().ceil().unique_fmpz())
def floorint(v):
    return int(v.lower().floor().unique_fmpz())
# Index 0 is the affine coordinate, then four separating directions, then
# four positions relative to the radii capped by the circular geodesic.
N=25
A=np.eye(N)
one=A[0]
h=[A[1+3*i:4+3*i] for i in range(4)]
d=[A[13+3*i:16+3*i] for i in range(4)]
h.append(h[0]);d.append(d[0])
e=np.array([[1,0,0],[0,1,0],[-1,0,0],[0,-1,0],[1,0,0]],float)
def dot(a,b):
    c=np.outer(a,b) if a.ndim==1 else a.T@b
    return (c+c.T)*(0.5 if c.dtype==float else F(1,2))
def sq(a):return dot(a,a)
C=sq(one)
def matrow(sigma,opts,rs,exact=False):
    # Each matrix in ge or eq has expectation >=0 or =0
    mill,a0,mode,kap=opts
    scale=10**6
    t=arb(mill)/1000
    sn=floorint(scale*t.sin())
    rad=a0*1000-sn
    width=scale-ceilint(scale*t.cos())+1
    f=F(1,scale) if exact else 1./scale
    R=rad*f;B=width*f
    L=(1000*mill-sn)*f
    A=np.eye(N,dtype=object if exact else float)
    one=A[0];C=sq(one)
    h=[A[1+3*i:4+3*i] for i in range(4)]
    d=[A[13+3*i:16+3*i] for i in range(4)]
    h.append(h[0]);d.append(d[0])
    e=np.array([[1,0,0],[0,1,0],[-1,0,0],[0,-1,0],[1,0,0]],object if exact else float)
    ge=[];eq=[];obj=[];cost=[]
    P=[np.outer(e[i],one)*R+d[i] for i in range(5)]
    p=kap/1000
    for i in range(4):
        eq.append(sq(h[i])-C)
        # X deviations from (a-sin s)e_i.  Smaller a is handled by translation
        # of each apex along e_i. The oriented inequalities ah have fixed sign.
        x=e[i]@d[i]
        y=e[i+1]@d[i]
        z=d[i][2]
        ge.append(B*B*C-sq(d[i]))
        ge.append(-dot(x,one))
        ge.append(-dot(x,x+L*one))
        if mode:
            # In local axes T=(0,c, -(-1)^i w), initial T·X has
            # absolute value at most .109*s**3. Tolerance added in the support.
            U=(661*y-(-1)**i*750*z)*(1000*f)
            S=mill*1000*f
            H=12000*f*B
            J=109000*f*S**3
            ge.append((J+H)**2*C-sq(U))
            ge.append((3*S**6+64*(2*J*H+H**2))*C-12*S**2*(sq(y)+sq(z))-64*sq(U))
        obj.append(dot(P[i]-P[i+1],h[i]))
        cost.append(C-sigma[i]*dot(h[i],h[(i-1)%4]))
        # positive radial projection of the separator and its needed lower bound
        a=(e[i]-e[i+1])@h[i]
        floor=rs*100*f-2*B
        ge.append(dot(R*a-floor*one,one))
        ge.append(dot(R*a-floor*one,1415000*f*one-a))
    return ge,eq,obj,cost
def solve(sigma,opts,rs):
    ge,eq,obj,cost=matrow(sigma,opts,rs)
    p=opts[-1]/1000
    mu=cv.Variable(4)
    alpha=cv.Variable(4)
    g=cv.Variable(len(ge))
    q=cv.Variable(len(eq))
    b=cv.Variable()
    M=b*C
    for i in range(4):M=M-mu[i]*obj[i]+alpha[i]*cost[i]
    for i,x in enumerate(ge):M=M-g[i]*x
    for i,x in enumerate(eq):M=M-q[i]*x
    prob=cv.Problem(cv.Minimize(b),[cv.sum(mu)==1,mu>=0,alpha>=0,
            alpha<=p*mu,alpha<=p*mu[[3,0,1,2]],g>=0,M>>1.e-9*np.eye(N)])
    try:prob.solve(solver="CLARABEL",tol_gap_abs=1.e-8,max_iter=125)
    except cv.error.SolverError:
        prob.solve(solver="SCS",eps=1e-6,max_iters=20000)
    if mu.value is None:raise RuntimeError(prob.status)
    # Quantize the multipliers and drop any outward cost excess. Unit weight is
    # restored by dividing the final bound by the actual sum.
    f=10**9
    v=[max(0,round(float(x)*f)) for x in mu.value]
    a=[max(0,min(round(float(alpha.value[i])*f),opts[-1]*min(v[i],v[i-1])//1000)) for i in range(4)]
    j=[max(0,round(float(x)*f)) for x in g.value]
    w=[round(float(x)*f) for x in q.value]
    raw=round(float(b.value)*f)
    assert sum(v)>0 and max([abs(raw)]+v+a+j+list(map(abs,w)))<10**14
    data=(raw,v,a,j,w)
    return data
def verify(sig,opts,rs,data):
    ge,eq,obj,cost=matrow(sig,opts,rs,True)
    raw,v,a,j,w=data
    assert len(ge)==len(j) and len(eq)==len(w)
    assert min(v+a+j)>=0 and sum(v)>0
    assert all(1000*a[i]<=opts[-1]*min(v[i],v[i-1]) for i in range(4))
    mat=np.zeros((N,N),object);mat[0,0]=raw
    for i in range(4):mat+=a[i]*cost[i]-v[i]*obj[i]
    for y,x in zip(j,ge):mat-=y*x
    for y,x in zip(w,eq):mat-=y*x
    assert np.all(mat==mat.T)
    scale=10**36
    Z=[F(x)*scale for x in mat.flat]
    assert all(x.denominator==1 for x in Z)
    for eps in [0,100,1000,10000,100000,1000000]:
        L=fmpz_mat(N,N,[int(x)+(eps*scale if k%(N+1)==0 else 0) for k,x in enumerate(Z)])
        # integer Sylvester check
        if all(fmpz_mat(k,k,[L[i,l] for i in range(k) for l in range(k)]).det()>0 for k in range(1,N+1)):
            # squared length of the 25-vector is 1+4+sum |d|^2 < 7
            return F(raw+7*eps,sum(v))
    raise ArithmeticError('unconfirmed bound')
# All cyclic sign patterns up to phase. The optional T bounds are unchanged
# under one step and a vertical reversal.
patterns=[(-1,-1,-1,-1),(1,-1,-1,-1),(1,1,-1,-1),(1,-1,1,-1),(1,1,1,-1),(1,1,1,1)]
def run(opts,rs=19200):
    z=[]
    for sig in patterns:
        try:
            data=solve(sig,opts,rs)
            val=verify(sig,opts,rs,data)
            z.append([str(val),data])
        except Exception as e:
            print("UNRESOLVED",sig,opts,repr(e),flush=True)
            if not z:
                import traceback;traceback.print_exc()
            z.append(None)
    print("CONE",opts,[None if t is None else round(float(F(t[0])),7) for t in z],flush=True)
    return [opts,z]
sel=int(os.environ["RAY_ANGLE"])
# a continuous interval in a and each analytic time are covered by one certificate
S=[770,825,875,915,960,1000,1030]
m=sel//len(S)
if not sel:
    for num,tr,ded in [(540,640,300),(580,680,1110),(630,750,2690)]:
        k=arb(num)/1000
        t=arb(tr)/1000
        eta=arb(ded)/100000
        ok=(2*k-1)**2/(4*k)<eta
        for i in range(floorint(t.sin()*20000),20000):
            s=arb(i)/20000
            ok=ok and t.sin()*s-(1-t.cos())*(1-s*s).sqrt()-k*((arb(i+1)/20000)**2)+eta>0
        print("TANGENT",num,tr,ded,bool(ok),flush=True)
out=[run([S[sel%len(S)],a0,m,p]) for a0 in [2335,2375,2420] for p in [540,580,630]]
raw=json.dumps(out,separators=(',',':')).encode()
Path("cert.json").write_bytes(raw)
print("DIGEST","cert.json",len(raw),hashlib.sha256(raw).hexdigest())
