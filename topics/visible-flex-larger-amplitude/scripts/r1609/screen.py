"""Material angular speed by a whole-latitude scale. Price both actual principal curvatures of the new motion."""
from pathlib import Path
import os, json, hashlib
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import null_space,solve
from scipy.optimize import least_squares
from numpy.polynomial.chebyshev import chebvander, chebder
import math

word=int(os.environ['LONGITUDE_FIT'])
B,L,e=.5704,.2415,.332
K=np.array([1.4375,.546,.502,.565,1.])
def pot(x):
    t=np.tanh(x);w=t*t
    def b(c):
        n=len(c)-1
        return sum(math.comb(n,j)*a*w**j*(1-w)**(n-j) for j,a in enumerate(c))
    P=B*t*w*b(K)
    Q=B*(1-w)*(1.5*w*b(K)+w*w*b(4*np.diff(K)))-P*P
    return P,Q
def rhs(x,y):
    P,Q=pot(x)
    return (y[1],-Q*y[0],-2*P)
ode=solve_ivp(rhs,[0,55],[1.,0.,0.],method='DOP853',rtol=5.e-14,atol=5.e-15,dense_output=True)
assert ode.success



from scipy.integrate import cumulative_simpson
X=8.;n=1800
x=np.linspace(0,X,n+1)
g,gp,d=ode.sol(x);r=1/g;h=np.exp(d);p=gp/g
P,Q=pot(x);b=h*(p+P/2)/L;w=2.25*h*h+4*(b/r)**2
zp=L*r*r
q=np.linspace(0,np.pi/2,165)
s=np.sin(2*q);c=np.cos(2*q)
t=np.sin((np.arange(32)+.5)*np.pi/64)**2
def mag(a):
    v=a*a*w[:,None]*t
    u=np.sqrt(1+v);mass=u.mean(1)
    return mass,((t*u).mean(1)/mass,(t/u).mean(1)/mass,(t*(1-t)/u).mean(1)/mass)
def der(a):
    return np.gradient(a,x,axis=0,edge_order=2)
me,mo=mag(e)
def merid(R,A,D,m):
    r1,a1,b1=der(R),der(A),der(D)
    v,u,l=m
    X=1.5*A*r1/R+.5*a1;Y=2*D/R;Z=(1.5*A*a1+2*D*b1)/R
    p0=r1*r1+(a1*a1+b1*b1)*(1-v)+.25*a1*a1*v-u*X*X-l*Z*Z
    return p0,-u*X*Y,1-u*Y*Y
k,f,o=merid(r,e*r*h,e*b,mo);target=k+2*f*zp+o*zp*zp

def geom(R,A,D,V):
    Z=cumulative_simpson(V,x=x,initial=0)
    W=np.column_stack((R,A,D,Z))
    W1=der(W);W1[:,3]=V
    W2=der(W1)
    def jet(W):
        r,a,d,z=W.T[:,:,None]
        H=r+a*(c-.5j*s);Z=z+d*c
        Hq=1j*r-1.5*a*s;Zq=-2*d*s
        return H,Z,Hq,Zq,-r-3*a*c-1.5j*a*s,-4*d*c
    H,Z,K,T,Wq,Q=jet(W)
    U,Y,J,G,_,_=jet(W1)
    E,F,*_=jet(W2)
    nh=1j*(T*U-Y*K);nz=np.imag(np.conj(K)*U)
    surface=np.hypot(abs(nh),nz);nh/=surface;nz/=surface
    dot=lambda u,v:np.real(np.conj(nh)*u)+nz*v
    l,m,n=dot(E,F),dot(J,G),dot(Wq,Q)
    gauss=(l*n-m*m)/surface**2
    mean=.5*((abs(K)**2+T*T)*l-2*(np.real(np.conj(U)*K)+Y*T)*m+(abs(U)**2+Y*Y)*n)/surface**2
    C=abs(mean)+np.sqrt(np.maximum(0,mean**2-gauss))
    support=(np.real(np.conj(nh)*H)+.12*nz*Z)/(abs(nh)**2+.12*nz**2)
    a=C[2:-3];i,j=np.unravel_index(a.argmax(),a.shape)
    return dict(curv=a.max(),xc=x[i+2],qc=q[j],support=support[2:-3].min(),pole=Z[-1].mean())
rows=[]
for a in np.linspace(0,e,13):
    M,m=mag(a)
    R=r*me/M;A=R*h*a;D=b*a*me/M
    p0,p1,p2=merid(R,A,D,m)
    root=(p1*p1+p2*(target-p0))/zp**2
    v=(-p1+np.sqrt(np.maximum(0,root))*zp)/p2
    if word==0:z=zp
    if word==1:z=v
    if word==2:z=zp*me/M
    row=dict(amp=a,minroot=root[2:-3].min(),minv=(v/zp)[2:-3].min(),maxv=(v/zp)[2:-3].max(),
             **geom(R,A,D,z))
    print('RING',json.dumps(row),flush=True)
    rows.append(row)
data=json.dumps(rows).encode();Path('ring.json').write_bytes(data)
print('DIGEST','ring.json',len(data),hashlib.sha256(data).hexdigest())
