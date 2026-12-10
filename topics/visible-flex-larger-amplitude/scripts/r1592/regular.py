"""Direct shape design of a finite nonround sphere with free regular polar controls."""
import numpy as np,hashlib,json,os,pathlib,zipfile
from scipy.integrate import solve_ivp
from scipy.fft import fft,ifft,fftfreq,dct
from scipy.linalg import solve
wrd=int(os.environ['COUPLED_PRICE'])
meta=[[16393635157,4460633,"aea0d85af54920aabf4f8dfe2097cc44a7e8a6f4c67b2722700d2df43b7ef65e"],[16393330328,4650286,"07b7cc2173463937800551b6ca6245b44ab4b3e12a13d6c6a52aecd8c685bbc1"],[16393015460,4649969,"2ad55f21b0263d396a71e31aca6d9e595a74f82e416a6fd18c56a81ed4081602"],[16393305431,4650239,"5e8cb236dfc1af6eb071e4bc47674946dcd4e9bc1c5fdcd741b1761302f6cdb9"],[16393765101,4650305,"3139bf4400a4853269608356c4be2f65445fa40455ef035074b5a8b25e4f0ae9"],[16393325367,4649821,"be8b2d93085d6bbbfadcf0df3d9f593dbdb0775176351b6543a76616bca1520e"]]
zid,size,dig=meta[wrd]
raw=pathlib.Path('mass-origin.zip').read_bytes()
assert len(raw)==size and hashlib.sha256(raw).hexdigest()==dig
with zipfile.ZipFile('mass-origin.zip') as ar:
    for name in ['mass.npz','return.json','source.py','orig_p_source.py']:
        key,=[j for j in ar.namelist() if j.split('/')[-1]==name]
        pathlib.Path('input_'+name).write_bytes(ar.read(key))
s=pathlib.Path('input_source.py').read_bytes()
assert hashlib.sha256(s).hexdigest()=='29097c508b5925de5d90819e5777ff4b5751f113262a654df1bda7bf292c7faa'
ap=pathlib.Path('input_orig_p_source.py').read_bytes()
assert hashlib.sha256(ap).hexdigest()=='c095f4c30e96b69710bb1216dc7b8ec49481f0f4ed796317228e59dd9490361b'
ns={};p=ap.decode();os.environ['CAP_WORD']='5'
exec(p[:p.index('def shoot')]+p[p.index('class Grid'):p.index('allrows=')],ns)
s=s.decode();word=wrd
exec(s[s.index('orig=('):s.index('out=[];states=')])
setm(1)
g=Grid(62,21)
rr=[r for r in json.loads(pathlib.Path('input_return.json').read_text()) if r['N']==62]
saved=np.load('input_mass.npz')

from scipy.sparse import csc_matrix
from scipy.sparse.linalg import splu
from numpy.polynomial.chebyshev import chebvander,chebint
def prim(g):
    D=2*g.x-1
    C=chebint(np.linalg.inv(chebvander(D,g.N)),axis=0)
    I=(np.pi/4)*chebvander(D,g.N+1)@C
    return I-I[0]
def prepare(n,j):
    global g,I
    g=Grid(n,j)
    I=prim(g)
nd=[9,11,13,12,14,10][wrd]
def split(X):
    global H,wt
    H=X[-nd]
    wt=X[-nd+1:]
    return X[:-nd-1],X[-nd-1],H
def geom(t,a):
    t=np.atleast_1d(t)*np.pi/2
    x=np.sin(t);l=np.cos(t);s=x*x
    y=np.array([a,b,d,e,f])
    U=1+np.polynomial.polynomial.polyval(s,np.r_[0.,y])
    Ux=np.polynomial.polynomial.polyval(s,y*np.arange(1,6))
    Uxx=np.polynomial.polynomial.polyval(s,y[1:]*np.arange(1,5)*np.arange(2,6))
    Ut=2*x*l*Ux;Utt=4*s*l*l*Uxx+2*(1-2*s)*Ux
    k=2*np.arange(2,nd+1)
    cs=np.cos(k[:,None]*t)
    U+=wt/(k*k)@(cs-1)
    Ut-=wt/k@np.sin(k[:,None]*t)
    Utt-=wt@cs
    p=-x*U+l*Ut;pp=-l*U-2*x*Ut+l*Utt
    V=np.sqrt(p*p+H**2*l*l)
    return 2/np.pi*l*U/V,-p/V,U*(-x*p-l*pp)/V**2,H/(U*V),U
def equality(g,X,jac=False):
    v,W,_=split(X)
    if not jac:return g.fun(v,W)
    ff,M=g.fun(v,W,True)
    cols=[]
    for i in range(len(v),len(X)):
        Z=X.astype(complex);Z[i]+=1.e-19j
        cols.append(equality(g,Z).imag*1.e19)
    split(X)
    T=-splu(csc_matrix(M),permc_spec="COLAMD").solve(np.column_stack((ff,*cols)))
    return ff,T
def prices(g,X):
    v,W,_=split(X)
    u=g.full(v,W)
    J=g.J;t=g.k
    radii=np.array([np.sum(u[0,:J+1]/(1-t*t)),np.sum(u[0,:J+1]*(-1.)**np.arange(J+1)/(1-t*t))])
    axes=np.column_stack((np.ones(J+1),(-1.)**np.arange(J+1)))
    B,c,la,ch,U=geom(g.x,v[-1])
    ds=H/(U*ch)
    p=u[:,:J+1]@g.C;y=u[:,J+1:]@g.S
    nu=1/p;m=y/p;ll=la[:,None]*p+y*m
    hh=(nu+ll)*.5;w=np.sqrt(.25*(nu-ll)**2+m*m+1.e-24)
    PP=u[:,:J+1]@axes
    th=I@((ds*ch*la)[:,None]*PP)
    A=radii-I@(ds[:,None]*np.sin(th))
    Z=I@(ds[:,None]*np.cos(th))
    return np.r_[(ch[:,None]*(hh+w)).ravel(),(ch[:,None]*(w-hh)).ravel()],np.sqrt(A*A+Z*Z).ravel(),radii[0]-radii[1],np.r_[p.ravel(),U],np.r_[A[-1],Z[-1],th[-1]-np.pi/2]
from scipy.optimize import minimize
def measure(p):
    c,r,h,y,end=p
    return dict(C=c.max(),D=2*r.max(),gap=h,p=y.min(),close=np.max(abs(end[[0,1,4,5]])),dz=end[2]-end[3],
                ratio=h/(2*r.max()),CD=c.max()*2*r.max())
def loss(p):
    c,r,h,y,end=p
    return np.log(2*r.max())+max(np.log(c.max()/9.90),np.log(.202/h))
def step(g,x,delta):
    f,T=equality(g,x,True)
    m=T.shape[1]-1
    tang=np.vstack((T[:,1:],np.eye(m)))
    p=prices(g,x)
    c,r,h,y,ep=p
    # Select envelope facets; line search will test the full, uncut grid.
    i=np.flatnonzero(c>.72*c.max());j=np.flatnonzero(r>.79*r.max())
    def bound(q):
        C,R,H,Y,_=q
        return np.r_[np.log(C[i]/9.90),np.log(.202/H),np.log(2*R[j])]
    start=bound(p)
    F=np.column_stack([bound(prices(g,x+1e-19j*z)).imag*1e19 for z in tang.T])
    F=np.c_[F,np.zeros((len(F),2))]
    F[:len(i)+1,-2]=-1;F[len(i)+1:,-1]=-1
    sc=np.r_[.13,.16,np.ones(m-2)*.95]
    # Trust region also controls all free state coefficients and both dependent knots.
    Z=tang[:-m]/.11
    Z[-2:]/=np.array([2.,8.])[:,None]
    B=(Z.T@Z)/g.N+np.diag(1/sc**2)
    C=np.linalg.inv(np.linalg.cholesky(B)).T
    M=np.zeros((m+2,m+2));M[:m,:m]=C;M[-2:,-2:]=np.eye(2)
    F=F@M
    z0=np.r_[np.zeros(m),max(start[:len(i)+1]),max(start[len(i)+1:])]
    opt=minimize(lambda z:z[-2:].sum()+.015*(z[:-2]@z[:-2]),z0,
        jac=lambda z:np.r_[.03*z[:-2],1.,1.],method='SLSQP',
        bounds=[(-delta,delta)]*m+[(None,None)]*2,
        constraints=[dict(type='ineq',fun=lambda z:-start-F@z,jac=lambda z:-F),
            dict(type='ineq',fun=lambda z:delta*delta-z[:-2]@z[:-2],jac=lambda z:np.r_[-2*z[:-2],0.,0.])],
        options=dict(ftol=3.e-10,maxiter=65))
    t=M@opt.x
    return tang@t[:-2],loss(p)-t[-2:].sum(),p
def retract(g,x):
    for i in range(10):
        f,T=equality(g,x,True)
        if max(abs(f))<3.e-10:return x
        if not np.isfinite(f).all():return None
        for j in range(6):
            d=x.copy();d[:T.shape[0]]+=2.**-j*T[:,0]
            if max(abs(equality(g,d)))<max(abs(f)):
                x=d;break
        else:return None
    return None
def solvepath(g,x,stage,niter,rad):
    for i in range(niter):
        dx,pred,p=step(g,x,rad)
        val=loss(p)
        v,W,R=split(x)
        key='j%d_i%d'%(g.J,i)
        result=dict(iter=i,J=g.J,W=W,R=R,rad=rad,pred=pred,H=H,a=v[-1],sg=v[-2],
                score=val,**measure(p))
        print('DESIGN',json.dumps(result),flush=True)
        rows.append(result);states[key]=x.copy()
        if i%4==0:save()
        if val<-.002 or pred<1.e-6 or rad<.00030:break
        for l in range(7):
            try:
                rate=2.**-l
                x1=x+rate*dx
                v1,W1,R1=split(x1)
                if H<.34 or W1<.1 or abs(v1[-2])>1.05:continue
                P=prices(g,x1)
                if P[2]<=0 or P[3].min()<.12 or not np.isfinite(loss(P)):continue
                if loss(P)>val+.002:continue
                x1=retract(g,x1)
                if x1 is None:continue
                P=prices(g,x1)
                if P[2]<=0 or P[3].min()<.12:continue
                gain=val-loss(P)
                if gain>.03*rate*pred:
                    x=x1
                    rad=min(1.8,rad*(1.42 if l==0 and gain>.56*pred else .74 if l>=2 else 1.))
                    break
            except (ArithmeticError,RuntimeError,ValueError,np.linalg.LinAlgError):
                continue
        else:rad*=.36
    return states[key]
rows=[];states={}
def save():
    pathlib.Path('design.json').write_text(json.dumps(rows))
    np.savez_compressed('design.npz',**states)
def run():
    nidx=max([i for i,r in enumerate(rr) if r['ok'] and r['t']==1. and r['W']<=.56],default=-1)
    if nidx==-1:nidx=max([i for i,r in enumerate(rr) if r['ok'] and r['W']<=.56])
    v=saved['w62_%d'%nidx];W=rr[nidx]['W']
    U=g.full(v,W);z=np.r_[H,np.zeros(nd-1)]
    for n,j,rad,count in [(42,9,.82,80),(64,15,.24,38),(92,23,.14,24)]:
        jm=g.J
        prepare(n,j)
        Y=project(np.sin(np.pi*g.x*.5) if j==9 else g.x,U)
        Y=np.c_[Y[:,:jm+1],np.zeros((n+1,max(0,j-jm))),Y[:,jm+1:],np.zeros((n+1,max(0,j-jm)))] if j>=jm else np.c_[Y[:,:j+1],Y[:,jm+1:jm+1+j]]
        y=np.r_[g.vec(Y,v[-2],v[-1]),W,z]
        x=retract(g,y)
        if x is None:
            print('NO_RETRACTION',j);return
        x=solvepath(g,x,0,count,rad)
        save()
        v,W,_=split(x)
        U=g.full(v,W);z=x[-nd:]
        print('HOLD',j,json.dumps(g.audit(v,W)),flush=True)
run()
for name in ['design.json','design.npz']:
    if not pathlib.Path(name).exists():continue
    data=pathlib.Path(name).read_bytes()
    print('DIGEST',name,len(data),hashlib.sha256(data).hexdigest())
