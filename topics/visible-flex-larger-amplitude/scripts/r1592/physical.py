"""Macroscopic radial receivers. Solve full nonlinear Gauss-Codazzi
at each meridian design step. Free physical polar controls, both angular
amplitudes. Develop both axial geodesics in world space to price diameter."""
import numpy as np, os, io, json, pathlib, hashlib, zipfile
word=int(os.environ["METRIC_DESIGN"])
inputs=[[16402720824,1661569,"943b9d2f54f10a707289fce25311b89a75052f14521a0f66ce7ebab1a1657f22"],[16402461083,2090688,"656e553bceae9e5cf499a405c83b391af61ef5778f01cc5e1c4cbc07cbf914fd"],[16402491050,2393629,"0ffb16f6840ab61ddaed850cc457420677814199bddcc9c65ac6a8b030f855d8"],[16403156129,1964040,"dcafb104300d1efa7b746ac8b4ab0a563462096e925a7d121f9e2f54c351e486"],[16402755983,2795151,"64413aead67d525254ad864a64d06fbbfceb0e6388fc038fc7bb671b1d8a40b9"],[16403156256,3216330,"b34a4c1103c32abaeada5fb4bcd26c98ce08c6ef4669b0c19fee2d6c26012b9e"]]
aid,sz,sha=inputs[word]
raw=pathlib.Path('parent.zip').read_bytes()
assert len(raw)==sz and hashlib.sha256(raw).hexdigest()==sha
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    for name in ['source.py','control.zip','worlds.npz','continuation.json']:
        entry,=[k for k in z.namelist() if k.split('/')[-1]==name]
        pathlib.Path('parent.py' if name=='source.py' else name).write_bytes(z.read(entry))
s=pathlib.Path("parent.py").read_text()
os.environ['INVERSE_BVP']=str(word)
exec(s[:s.index('rows=[];states={}')])
fixed=np.array([i for i in range(len(base)) if i not in (ctrl0,ctrl1)])
prototype=base.copy()
archive=np.load("worlds.npz")
saved=json.loads(pathlib.Path("continuation.json").read_text())
from scipy.optimize import least_squares
from scipy.linalg import lstsq
def put(x):
    global L,b,extra,base
    base=prototype.astype(x.dtype)
    base[fixed]=x[-len(fixed):]
    L,b=base[:2]
    extra=x[-len(fixed)-3]
def split(x):
    put(x)
    return x[:-len(fixed)-2],x[-len(fixed)-2],x[-len(fixed)-1]
def equality(g,x,jac=False):
    v,W,R=split(x)
    if not jac:return evaluate(g,v,W,R)
    f,M=evaluate(g,v,W,R,True)
    cols=[]
    for i in range(len(v),len(x)):
        a=x.astype(complex);a[i]+=1.e-19j
        cols.append(equality(g,a).imag*1.e19)
    put(x)
    A=splu(csc_matrix(M),permc_spec="COLAMD")
    T=-A.solve(np.column_stack((f,*cols)))
    return f,T
def intmat(n):
    # Integrate including the terminal chart in a square-root coordinate.
    t=.5-.5*np.cos(np.arange(n+1)*np.pi/n)
    c=np.polynomial.chebyshev.chebint(np.linalg.inv(np.polynomial.chebyshev.chebvander(2*t-1,n)),axis=0)*.5
    I=np.polynomial.chebyshev.chebvander(2*t-1,n+1)@c
    return I-I[0],t
def prepare(ns):
    global charts,ints,trans
    charts=Charts(ns)
    ints=[intmat(n)[0] for n in ns]
    nt=ns[-1];t=charts.points[-1];w=1-(1-t)**2
    trans=np.polynomial.chebyshev.chebvander(2*w-1,nt)@np.linalg.inv(np.polynomial.chebyshev.chebvander(2*t-1,nt))
def prices(g,x):
    v,W,R=split(x)
    u=g.full(v[:-1],W)
    J=g.J;t=g.k
    radii=np.array([np.sum(u[0,:J+1]/(1-t*t)),np.sum(u[0,:J+1]*(-1.)**np.arange(J+1)/(1-t*t))])
    axes=np.column_stack((np.ones(J+1),(-1.)**np.arange(J+1)))
    geo=charts.geom(v[-2],direct=True)
    theta=np.zeros(2);a=radii.copy();z=theta.copy()
    allr=[];allc=[];allp=[];end=0
    for i,(n,I,d) in enumerate(zip(charts.ns,ints,geo)):
        Z=u[end:end+n+1];end+=n
        if i==K:
            # w=(1-t)^2. Obtain exact regular meridian values including pole.
            G0=1/d[0,4]
            D0=d[0,1]*G0/d[0,3]*L
            tau=1-charts.points[-1]
            G=.5*(G0+D0/b+(G0-D0/b)*tau*tau)
            H=.5*(G0+D0/b-(G0-D0/b)*tau*tau)
            V=np.sqrt(tau*tau+(b*H/L)**2)
            ch=G/V
            la=(b*ch/L)**2
            ds=L*V/(b*G*G)
            Z=trans@Z
        else:
            B,c,la,ch,r,h=d.T
            ds=r/B
        p=Z[:,:J+1]@g.C;y=Z[:,J+1:]@g.S
        nu=1/p;m=y/p;l=la[:,None]*p+y*m
        h=(nu+l)*.5;w=np.sqrt(.25*(nu-l)**2+m*m+1.e-24)
        allc.extend(((ch[:,None]*(h+w)).ravel(),(ch[:,None]*(w-h)).ravel()))
        pp=Z[:,:J+1]@axes
        th=theta+I@((ds*ch*la)[:,None]*pp)
        A=a-I@(ds[:,None]*np.sin(th))
        H=z+I@(ds[:,None]*np.cos(th))
        a,z,theta=A[-1],H[-1],th[-1]
        allr.append(np.sqrt(A*A+H*H).ravel())
        allp.append(p.ravel())
    return np.concatenate(allc),np.concatenate(allr),radii[0]-radii[1],np.concatenate(allp),np.r_[a,z,np.array(theta)-np.pi/2]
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
    sc=np.r_[.17,.105,.15,.25,np.ones(m-4)*1.35]
    # Trust region also controls all free state coefficients and both dependent knots.
    Z=tang[:-m]/.11
    Z[-3:]/=np.array([2.,10.,10.])[:,None]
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
        result=dict(iter=i,J=g.J,W=W,R=R,rad=rad,pred=pred,b=b,L=L,sg=v[-3],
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
                if b<.12 or L<.12 or W1<.1 or abs(v1[-3])>1.05:continue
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
    prepare([6]*K+[19])
    g=Grid(sum(charts.ns),8);g.mesh()
    init=max([r for r in saved if r['ok'] and r['J']==8 and r['ratio']==.255 and r['W']<=.7],key=lambda r:r['W'])
    orig=archive['d8_0_%d'%init['iw']]
    x=np.r_[orig,init['W'],init['W']*.255,base[fixed]]
    assert max(abs(equality(g,x)))<1.e-8
    x=solvepath(g,x,0,72,.72)
    save()
    for n,J,tail,count in [(8,12,27,42),(10,17,35,20)]:
        v,W,R=split(x)
        old=charts.ns;H=g.J;U=g.full(v[:-1],W)
        prepare([n]*K+[tail])
        g=Grid(sum(charts.ns),J);g.mesh()
        V=np.zeros(g.free.shape)
        i=k=0
        for a,c,t in zip(old,charts.ns,charts.points):
            tmp=project(t,U[i:i+a+1])
            V[k:k+c+1,:H+1]=tmp[:,:H+1];V[k:k+c+1,J+1:J+H+1]=tmp[:,H+1:]
            i+=a;k+=c
        new=np.r_[g.vec(V,v[-3],v[-2]),v[-1],W,R,x[-len(fixed):]]
        x=retract(g,new)
        if x is None:
            print('NO_RETRACTION',J);break
        x=solvepath(g,x,1,count,.19)
        v,W,R=split(x)
        print('HOLD',J,json.dumps(g.audit(v[:-1],W)),flush=True)
        save()
run()
for name in ['design.json','design.npz']:
    data=pathlib.Path(name).read_bytes()
    print('DIGEST',name,len(data),hashlib.sha256(data).hexdigest())
