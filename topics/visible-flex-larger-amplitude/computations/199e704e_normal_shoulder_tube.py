"""Directed curvature, projected-angle and radius tests on the complete binary64 R1346 Fourier map."""
import argparse,hashlib,importlib,json,math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
kern=importlib.import_module('199e704e_normal_shoulder_gram')
def dn(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)
def add(a,b):return dn(a[0]+b[0]),up(a[1]+b[1])
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    t=np.array([a[i]*b[j] for i in range(2) for j in range(2)])
    return dn(t.min(0)),up(t.max(0))
def sq(a):
    x=a[0]*a[0];y=a[1]*a[1]
    return dn(np.where(a[0]*a[1]<=0,0,np.minimum(x,y))),up(np.maximum(x,y))
def root(a):
    if not np.all(a[0]>0):raise ArithmeticError('normal Gram lower')
    return dn(np.sqrt(a[0])),up(np.sqrt(a[1]))
def dot(a,b):
    return add(add(mul(a[0],b[0]),mul(a[1],b[1])),mul(a[2],b[2]))
def norm(a):return add(add(sq(a[0]),sq(a[1])),sq(a[2]))
def cross(a,b):return [sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])) for i in range(3)]
def deriv(X,k):
    Y=X[...,::-1].copy();Y[...,0]*=-1;return Y*k[None,:,None,None]
def point(X,table):
    # The exact inputs are real and imaginary Fraction Bernstein coefficients.
    t=np.asarray(X,dtype=float);t[:,1:-1]*=2
    amp=2+np.ceil(np.sum(abs(t),axis=(1,3)).max());err=amp*2e-12
    co,si=table;w=t[...,0].swapaxes(1,2)@co-t[...,1].swapaxes(1,2)@si
    return w,err,amp
def enclose(d,k,table,delta,n):
    z=[]
    for j in range(n+1):
        y=deriv(d,k);v,e,_=point(d,table);u,f,_=point(y,table)
        dd=np.asarray(deriv(y,k),dtype=float);dd[:,1:-1]*=2
        cap=2+np.ceil(np.sum(abs(dd),axis=(1,3)).max())
        diff=up(e+up(delta*up(abs(u)+f))+up(delta*delta*cap*.51))
        z.append([(dn(v-diff).min(0)[i],up(v+diff).max(0)[i]) for i in range(3)])
        d=y
    return z
def div(a,b):
    if not np.all(b[0]>0):raise ArithmeticError('division domain')
    return mul(a,(dn(1/b[1]),up(1/b[0])))
def det2(a,b):return sub(mul(a[1],b[2]),mul(a[2],b[1]))
def boundary(H,side,k,tab,delta,damp):
    # End coordinates at exact physical radial knots, without a radial interval hull.
    fromfra=np.vectorize(lambda t:Q(float(t)),otypes=[object]);arr=fromfra(np.stack((H.real,H.imag),axis=-1))
    X,U,Z=enclose(arr[0:1],k,tab,delta,2);V,M=enclose(arr[1:2],k,tab,delta,1)
    P=cross(V,U);length=root(norm(P));N=[div(t,length) for t in P];p1=cross(M,U);p2=cross(V,Z);J=[add(s,t) for s,t in zip(p1,p2)];z=dot(N,J);Nq=[div(sub(j,mul(t,z)),length) for j,t in zip(J,N)]
    cuts=np.linspace(-damp,damp,257);lo=np.inf;hi=-np.inf;minimum=np.array([np.inf,np.inf])
    for x,y in zip(cuts[:-1],cuts[1:]):
        h=(dn(x),up(y));Y=[add(t,mul(h,u)) for t,u in zip(X,N)];T=[add(t,mul(h,u)) for t,u in zip(U,Nq)]
        omega=det2(Y,T);margin=sub(mul(N[0],omega),mul(T[0],det2(Y,N)))
        if side:margin=neg(margin)
        minimum=np.minimum(minimum,[np.min(omega[0]),np.min(margin[0])])
        lo=min(lo,float(Y[0][0].min()));hi=max(hi,float(Y[0][1].max()))
    return minimum.tolist(),lo,hi
def run(a):
    if hashlib.sha256(a.world.read_bytes()).hexdigest()!='435b9cb5ab9b246be28459689fb70dca0bac6995bab3d29c387f5c0a7cceba03':raise ValueError('different physical map')
    d=np.load(a.world);H=d['jet_coefficients'];v=list(map(Q,d['knots']));k=np.arange(H.shape[2]);N=a.angles;tab=kern.certified_angles(N,k)
    h0=H[0,0,:,1:];M=np.stack((2*h0[1].real,-2*h0[1].imag),axis=1);mat=[[Q(float(t)) for t in row] for row in M]
    det=mat[0][0]*mat[1][1]-mat[0][1]*mat[1][0];fro=sum(t*t for row in mat for t in row)
    tail=np.concatenate((h0[:1],2*h0[2:-1],h0[-1:]));err=sum(Q(float(abs(t))) for s in (tail.real,tail.imag) for t in s.ravel())
    if det<=0 or err*err*fro>=det*det:raise ValueError('angular winding comparison')
    delta=up(3.141592653589794/N);C=(dn(3.85),up(3.85));radius=(dn(1.29),up(1.29));fromfra=np.vectorize(lambda t:Q(float(t)),otypes=[object])
    mins=np.full(9,np.inf);bad=[];reach=up(.2581)
    if a.ports:
        z=[boundary(H[i],side,k,tab,delta,reach) for side,i in enumerate((0,-1))];m=min(min(p[0]) for p in z);gap=dn(z[1][1]-z[0][2]);print(json.dumps(dict(ports=z,x_separation=gap)),flush=True)
        if not (m>0 and gap>0):raise ArithmeticError('uncertified terminal offset tubes')
        return
    for i in range(a.first,min(a.end,len(v)-1)):
        h=v[i+1]-v[i];arr=H[i:i+2];P,V=kern.controls(*fromfra(np.stack((arr.real,arr.imag),axis=-1)),h)
        S=4*(V[1:]-V[:-1])/h
        X,U,Z=enclose(P,k,tab,delta,2);VV,M=enclose(V,k,tab,delta,1);A,=enclose(S,k,tab,delta,0)
        nor=cross(VV,U);length=root(norm(nor));den=mul(length,C)
        E,G,F=mul(den,norm(VV)),mul(den,norm(U)),mul(den,dot(VV,U));ee,gg,ff=dot(nor,A),dot(nor,Z),dot(nor,M)
        omega=sub(mul(X[1],U[2]),mul(X[2],U[1]))
        det=sub(mul(VV[0],omega),mul(U[0],sub(mul(X[1],VV[2]),mul(X[2],VV[1]))))
        rows=[add(E,ee),sub(mul(add(E,ee),add(G,gg)),sq(add(F,ff))),sub(E,ee),sub(mul(sub(E,ee),sub(G,gg)),sq(sub(F,ff))),sub(sq(radius),norm(X)),omega,det,length,sub(neg(add(mul(nor[1],X[1]),mul(nor[2],X[2]))),mul((reach,reach),length))]
        cur=np.array([np.min(q[0]) for q in rows])
        if not np.isfinite(cur).all():raise ArithmeticError('nonfinite interval')
        mins=np.minimum(mins,cur)
        if min(cur)<=0:bad.append((i,int(cur.argmin()),min(cur)))
        if i%100==0:print(json.dumps(dict(i=i,lower=mins.tolist(),bad=bad[:2])),flush=True)
    print(json.dumps(dict(first=a.first,end=min(a.end,len(v)-1),minima=mins.tolist(),bad=bad[:6],count=len(bad))),flush=True)
    if bad:raise ArithmeticError('one or more geometry boxes unresolved')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('world',type=Path);p.add_argument('--first',type=int,default=0);p.add_argument('--end',type=int,default=100000);p.add_argument('--angles',type=int,default=2048);p.add_argument('--ports',action='store_true');run(p.parse_args())
