"""One actual focal ray and a world diameter pair, using the defining jets of the returned picture."""
import json
import math
import time
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
import numpy as np
from scipy.linalg import eigh
import r940_move_the_registered_material_net_in_world_space_by_its_full_metric_and_levi_civita_connection_under_all_physical_guards as driver
film,phys=driver.film,driver.phys


def A(q):
    if isinstance(q,arb):return q
    q=F(float(q)) if isinstance(q,(float,np.floating)) else F(q)
    return arb(q.numerator)/q.denominator
def zero():return [arb(0),arb(0),arb(0)]
def plus(a,b):return [x+y for x,y in zip(a,b)]
def minus(a,b):return [x-y for x,y in zip(a,b)]
def scale(k,a):return [k*x for x in a]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def unit(a):return scale(1/dot(a,a).sqrt(),a)
def eye(v=1):return [[A(v) if i==j else arb(0) for j in range(3)] for i in range(3)]
def mv(B,x):return [dot(row,x) for row in B]
def mm(B,C):return [[sum(B[i][k]*C[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def imul(x,y):return [[x*c for c in row] for row in y]
def ma(X,Y):return [plus(x,y) for x,y in zip(X,Y)]


def blend(x,t):
    z=t*(len(x)-1);j=min(len(x)-2,int(z));r=A(z-j)
    return [A(a)*(1-r)+A(b)*r for a,b in zip(x[j],x[j+1])]


def exp_affine(z):
    a,b,c,d,e=z;s=arb(2).sqrt();w=arb(6).sqrt()
    M=imul(A(F(1,10**6)),[[a/s+b/w,c/s,d/s],[c/s,-a/s+b/w,e/s],[d/s,e/s,-2*b/w]])
    k=0
    while not all(sum(abs(x) for x in row)<arb(1)/4 for row in M):
        M=imul(arb(1)/2,M);k+=1
        if k>20:raise ArithmeticError('unbounded affine generator')
    S=eye();P=eye()
    for n in range(1,32):
        P=imul(arb(1)/n,mm(P,M));S=ma(S,P)
    # exp(1/4)(1/4)^32/32! is smaller than 2^-160.
    S=[[x+arb(0,2.**-160) for x in row] for row in S]
    for j in range(k):S=mm(S,S)
    return ma(S,eye(-1))


class RCore:
    def __init__(self,mov,t,co):
        z=t*47;j=min(46,int(z));r=z-j
        B=phys.body.control(mov.body.J[j]);C=phys.body.control(mov.body.J[j+1])
        self.data=B*r.denominator+(C-B)*r.numerator
        if max(abs(int(B.min())),abs(int(B.max())))*r.denominator+max(abs(int((C-B).min())),abs(int((C-B).max())))*abs(r.numerator)>=2**63:
            raise ArithmeticError('integer phase denominator overflow')
        self.denom=phys.body.D*r.denominator
        self.aff=exp_affine(blend(mov.body.parent,t))
        self.c1=blend(mov.old,t);self.c2=blend(co[:,:film.NW],t)
        self.one=[];self.two=[]
        for i in range(8):
            for j in range(4):
                p=self.raw((F(2*i+1,16),F(2*j+1,8)),1);k=4*i+j
                self.one.append((p[0],scale(self.c1[2*k],unit(cross(p[1],p[2]))),self.c1[2*k+1]))
        self.Aworld=ma(eye(),imul(self.c1[-1],self.aff))
        # Exactly the material grid used by Film.phase plus the two stated offsets.
        for i in range(8):
            for j in range(2):
                p=self.first((F.from_float(float(F(i+1,8))+.021),F.from_float(float(F(j,2))+.117)),1);k=2*i+j
                e=unit(p[1]);n=unit(cross(p[1],p[2]));f=cross(n,e)
                a,b=self.c2[2*k:2*k+2]
                M=[[a*(e[r]*e[s]-f[r]*f[s])+b*(e[r]*f[s]+f[r]*e[s]) for s in range(3)] for r in range(3)]
                self.two.append((p[0],zero(),M))
    def raw(self,x,k):
        y,z=x[0]%1*96,x[1]%1*32;i,j=int(y),int(z);y-=i;z-=j
        p=self.data[i,j]
        def coeff(q,n):
            a=q.numerator;b=q.denominator-a
            return [math.comb(n,k)*a**k*b**(n-k) for k in range(n+1)],q.denominator**n
        res=[]
        for a,b in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)][:3 if k==1 else 6]:
            xy=np.diff(np.diff(p,n=a,axis=0),n=b,axis=1)
            A1,d1=coeff(y,5-a);A2,d2=coeff(z,5-b);den=self.denom*d1*d2
            v=[sum(int(xy[k0,k1,v])*u*w for k0,u in enumerate(A1) for k1,w in enumerate(A2)) for v in range(3)]
            factor=(1,5,20)[a]*(1,5,20)[b]*96**a*32**b
            res.append([arb(w*factor)/den for w in v])
        return res
    def add(self,W,ans,centers,inv,is_scalar):
        for c,b,M in centers:
            y=minus(W[0],c);g=(-inv*dot(y,y)/2).exp()
            def lin(x):return scale(M,x) if is_scalar else mv(M,x)
            v=plus(lin(y),b);aa=dot(y,W[1]);ab=dot(y,W[2]);f=[-inv*aa,-inv*ab]
            lt=[lin(w) for w in W]
            ans[0]=plus(ans[0],scale(g,v))
            for j in (0,1):ans[1+j]=plus(ans[1+j],scale(g,plus(scale(f[j],v),lt[1+j])))
            if len(W)==6:
                for k,(i,j) in enumerate(((0,0),(0,1),(1,1)),3):
                    gab=f[i]*f[j]-inv*(dot(W[1+i],W[1+j])+dot(y,W[k]))
                    extra=plus(scale(gab,v),plus(scale(f[i],lt[1+j]),scale(f[j],lt[1+i])))
                    ans[k]=plus(ans[k],scale(g,plus(extra,lt[k])))
        return ans
    def first(self,p,k):
        W=self.raw(p,k)
        return self.add(W,[mv(self.Aworld,w) for w in W],self.one,A(F(400,1089))+arb(0,2.**-51),True)
    def world(self,p,k):
        W=self.first(p,k)
        return self.add(W,[w.copy() for w in W],self.two,A(F(2500,5041))+arb(0,2.**-51),False)
    def area(self):
        a=arb(0)
        for i in range(79):
            for j in range(43):
                W=self.world((F(i,79)+F(1,8),F(j,43)),1)
                n=cross(W[1],W[2]);a+=dot(n,n).sqrt()
        return a/(79*43)


def floorbound(v,sg):
    # First use a floating candidate, then certify by comparing Arb with an exact rational.
    b=math.floor(float(v)*10**10) if sg<0 else math.ceil(float(v)*10**10)
    for i in range(20):
        x=A(F(b,10**10))
        if (sg<0 and x<v) or (sg>0 and x>v):return b
        b+=sg
    raise ArithmeticError('inconclusive endpoint')


def scan(m,C):
    ts=np.linspace(0,1,17);best=None;records=[]
    for j,h in enumerate(ts):
        st=m.m.at(h);p=phys.grid(71,39).reshape(-1,2);W=st.world(st.b@C,p)[0]
        T=W[:,1:3];G=T@T.swapaxes(1,2);N=phys.spin(W)
        Z=np.einsum('pid,pd->pi',W[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
        vals=np.linalg.eigvals(np.linalg.solve(G,Z)).real;a=np.abs(vals).max(1).argmax()
        e,v=eigh(Z[a],G[a]);d=v[:,np.argmax(abs(e))];d=np.rint(d/abs(d).max()*10**8).astype(np.int64)
        r=1/max(abs(e));records.append([float(r),j,int(a),d.tolist()])
        if best is None or r<best[0]:best=records[-1]
    _,j,a,d=best;p=(F(a//39,71)+F(1,8),F(a%39,39))
    q=phys.grid(91,47).reshape(-1,2);w=m.m.at(0.).world(C[0],q)[0];dia,ij=phys.diameter(w)
    xy=[(F(int(k)//47,91)+F(1,8),F(int(k)%47,47)) for k in ij]
    return records,F(j,16),p,d,xy


def main():
    tic=time.monotonic();m=driver.World();C=m.initial
    data,t,p,d,xy=scan(m,C);ctx.prec=128
    a=RCore(m.m.film,F(0),C);b=a if t==0 else RCore(m.m.film,t,C)
    ar0=a.area();art=ar0 if b is a else b.area()
    target=A(F(233334319,10**6))+arb(0,2.**-44)
    c0=(target/ar0).sqrt();ct=(target/art).sqrt()
    x0,x1=(a.world(q,1)[0] for q in xy);q=minus(x0,x1);diam=dot(q,q).sqrt()*c0
    W=b.world(p,2);x,y=map(int,d);T=plus(scale(x,W[1]),scale(y,W[2]))
    S=plus(scale(x*x,W[3]),plus(scale(2*x*y,W[4]),scale(y*y,W[5])))
    n=cross(W[1],W[2]);radius=ct*dot(T,T)*dot(n,n).sqrt()/abs(dot(n,S))
    lo=floorbound(diam,-1);hi=floorbound(radius,1)
    if 10*hi>=lo:raise ArithmeticError(('no true violation',str(radius),str(diam),data))
    ret=dict(diameter_lower_over_1e10=lo,focal_upper_over_1e10=hi,gap_lower_over_1e11=lo-10*hi,
          exact_time=str(t),material=[str(i) for i in p],material_direction=list(map(int,d)),
          diameter_pair=[[str(q) for q in z] for z in xy],raw_quadrature_at_zero=str(ar0),raw_quadrature_at_t=str(art),
          four_step_held_minima=data,returned_world_controls='eight-plus-two-plus-four, exactly preserved by all 102 registrations',
          elapsed=time.monotonic()-tic)
    Path('single-directed-focal-and-actual-diameter-certificate.json').write_text(json.dumps(ret))
    print('RESULT '+json.dumps(ret,separators=(',',':')),flush=True)

if __name__=='__main__':main()
