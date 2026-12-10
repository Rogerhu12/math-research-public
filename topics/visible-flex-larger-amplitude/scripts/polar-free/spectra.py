"""Even regular Jacobi spectra on one shape, simultaneous angles and actual
diameter/curvature residuals. Every output is a search point, not a bound."""
import os,numpy as np,json,hashlib,pathlib
from scipy.special import eval_jacobi,comb
from scipy.linalg import eigh
from scipy.optimize import least_squares
word=int(os.environ['SPECTRAL_WORD'])
DEG,goal,indices,seed=[(11,2.93,[(2,0),(4,1)],3),(15,3.12,[(2,0),(4,1)],41),
 (15,3.45,[(2,0),(4,1)],7),(15,3.20,[(2,0),(4,1),(6,2)],23),
 (19,3.25,[(2,0),(4,1),(6,2)],12),(13,2.93,[(2,0)],86),
 (18,3.12,[(2,0),(4,1)],79),(15,3.75,[(2,0),(4,2)],125)][word]
rng=np.random.default_rng(seed)
def basis(y):
    def bern(n):
        j=np.arange(n+1)
        return comb(n,j)*y[:,None]**j*(1-y[:,None])**(n-j)
    A=bern(DEG);D=np.diff(np.eye(DEG+1),axis=0)
    U1=bern(DEG-1)@(DEG*D)
    U2=bern(DEG-2)@(DEG*(DEG-1)*np.diff(D,axis=0))
    return A,U1,U2
def physical(w,y,ABC):
    A,U1,U2=ABC
    H=w[0];a=np.r_[1.,w[1:]];v=1-y
    u=A@a;p=U1@a;q=U2@a
    # U-y derivatives: U+2xv U_x - v^2 U_xx, with v factors.
    G=u+4*y*v*p-v*v*(2*p+4*y*q)
    V=np.sqrt(H*H*v+y*(2*v*p-u)**2)
    k1=H*G/V**3;k2=H/(V*u)
    d=2*np.sqrt(v*u*u+H*H*y)
    P=H*(u-2*y*v*p)/V
    return d,k1,k2,P
def spectra(M,n):
    x,w=np.polynomial.legendre.leggauss(n);x=(1+x)*.5;w=w*.5
    y=x*x;v=1-y
    A,D,E=basis(y)
    L=(2-6*y[:,None])*D+(4*y*v)[:,None]*E
    prepared=[]
    for m,j in indices:
        B=np.array([eval_jacobi(2*i,m,m,x) for i in range(M)]).T
        B/=np.sqrt((w*v**m)@(B*B))
        prepared.append(((w*v**m)[:,None]*B,B,np.diag([(2*i+m)*(2*i+m+1) for i in range(M)])))
    def spec(w):
        a=np.r_[1.,w[1:]]
        U=A@a;R=(L@a)/U
        dR=(L[:,1:]-R[:,None]*A[:,1:])/U[:,None]
        eig=[];jac=[]
        for (m,j),(Q,B,T) in zip(indices,prepared):
            mat=T-(m*m-1)*(Q.T@(R[:,None]*B))
            e,F=eigh(mat,check_finite=False)
            z=F[:,j];eig.append(e[j])
            jac.append(np.r_[0.,-(m*m-1)*(((Q@z)*(B@z))@dR)])
        return np.array(eig),np.vstack(jac)
    return spec
spec=spectra(22,96)
check=spectra(52,180)
y=.5-.5*np.cos(np.linspace(0,np.pi,101))
ABC=basis(y);yy=np.linspace(0,1,4001);dense=basis(yy)
def shape(w):
    D,C,L,P=physical(w,y,ABC)
    proj=[(D-goal)*1.5,(C-8.65/goal),(-C-8.65/goal),L-8.65/goal,.47-P]
    return np.concatenate([np.maximum(0,z.real)+1j*(z.real>0)*z.imag for z in proj]+[
        .008*np.diff(np.r_[1,w[1:]],n=2),.0004*(w[1:]-1),np.array([.001*(w[0]-goal*.465)])])
def RJ(w,weight):
    f=shape(w)
    e,g=spec(w)
    G=np.column_stack([shape(w+1.e-19j*v).imag*1.e19 for v in np.eye(len(w))])
    return np.r_[f.real,weight*e],np.vstack([G,weight*g])
def record(w):
    D,C,L,P=physical(w,yy,dense)
    c=max(np.max(abs(C)),np.max(abs(L)))
    return dict(d=float(D.max()),k=float(c),cd=float(D.max()*c),p=float(P.min()),
                waist=float(C[0]),H=float(w[0]),hi=check(w)[0].tolist(),lo=spec(w)[0].tolist())
runs=[];out={}
for j in range(5):
    t=np.arange(1,DEG+1)/DEG
    w=np.r_[goal*.462,1+2.247*t-3*t**2+2.3*t**3+.28*np.sin((2+j)*np.pi*t)]
    if j:w[1:]+=rng.normal(size=DEG)*.22
    w[1:]=np.clip(w[1:],.41,4.3)
    for a,budget in [(.3,100),(3.,100),(25.,70)]:
        r=least_squares(lambda w:RJ(w,a)[0],w,jac=lambda w:RJ(w,a)[1],
          bounds=(np.r_[.8,np.full(DEG,.36)],np.r_[2.7,np.full(DEG,4.5)]),
          ftol=3e-12,gtol=1e-12,xtol=2e-13,max_nfev=budget,x_scale='jac')
        w=r.x
        row=dict(seed=j,a=a,n=r.nfev,cost=r.cost,**record(w))
        print('EIG',json.dumps(row));runs.append(row);out['v%d_%s'%(j,a)]=w
pathlib.Path('eigen.json').write_text(json.dumps(runs))
np.savez_compressed('eigen.npz',**out)
for name in ['eigen.json','eigen.npz']:
    data=pathlib.Path(name).read_bytes();print('DIGEST',name,len(data),hashlib.sha256(data).hexdigest())
