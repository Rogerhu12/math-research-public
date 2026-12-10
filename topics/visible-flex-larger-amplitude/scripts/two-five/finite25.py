"""Actual (2,5) ring Cauchy data and finite Gauss-Codazzi solution on its entire negative-K core.
Uses one true Euclidean position, orthonormal meridian frame and signed meridian arclength.
No data from any fitted continuation. Numerical, not a validated PDE proof.
"""
import os,math,hashlib,json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root
from scipy.integrate import cumulative_simpson
out=Path(os.environ.get('LARGER_RESULT_DIR','result'))
out.mkdir(exist_ok=True,parents=True)
T=.75
a=np.sqrt(10/21)
A=13/21
def ode(x,y):return [y[1],2*a*y[1]+(x*x-A)*y[0]]
sol=[solve_ivp(ode,(0,d*T),[1.,1.],rtol=3e-14,atol=3e-16,method='DOP853',dense_output=True,max_step=.004) for d in (-1,1)]
assert all(s.success for s in sol)
scale=1/sol[1].sol(T)[0]
cw=1/(np.sqrt(15)*np.exp(2*a*T)*sol[0].sol(-T)[1])
def profile(x,d):
    r,p=sol[int(d>0)].sol(x)
    w=cw*np.exp(-2*a*x)*p
    r,p=r*scale,p*scale
    h=np.hypot(1,w);nu=w/h;ds=p*h
    k=(x*x-A)*r/p**2
    L=w*k/h**3;N=nu/r
    return r,p,w,1/h,ds,L,N,L*N
def modes(x,d):
    r,p,w,*_=profile(x,d)
    f=np.exp(a*x-x*x);g=np.exp(a*x-2.5*x*x)
    b=np.array([f,x*g]);br=np.array([(a-2*x)*f,(1+x*(a-5*x))*g])/p
    j=np.array([2.,5.]).reshape((2,)+(1,)*np.ndim(x))
    brr=(x*x-A)*r/p**2*(j*j*b/r-br)
    arm=w*(r*br-j*j*b)/(j*j-1)
    return b,br,brr,arm
def mx(x):return float(np.max(np.abs(x)))
def dot(x,y):return np.sum(x*y,axis=-1)
def norm(x):return np.linalg.norm(x,axis=-1)
def rng(x):return [float(np.min(x)),float(np.max(x))]
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def core():
    table={}
    for d in [-1,1]:
        x=np.linspace(0,T*d,8193);P=profile(x,d)
        r,p,w,g,s,L,N,K=P
        b,br,brr,arm=modes(x,d)
        table[str(d)]=dict(r=rng(r),rx=rng(p),slope=rng(w),curvature=[rng(L),rng(N)],K=rng(K),
          height=float(cumulative_simpson((w*p)*d,x=d*x,initial=0.)[-1]),
          endpoint=[float(y[-1]) for y in P],max_jets=[[mx(y[i]) for y in [b,br,brr,arm]] for i in range(2)],
          endpoint_modes=[[float(y[i,-1]) for y in [b,br,brr,arm]] for i in range(2)])
    return table
def trig(n):
    q=2*np.pi*np.arange(n)/n
    k=np.fft.fftfreq(n,d=1/n)
    k[n//2]=0
    def D(x):
        kk=k.reshape((n,)+(1,)*(x.ndim-1))
        return np.fft.ifft(1j*kk*np.fft.fft(x,axis=0),axis=0).real
    def I(x):
        kk=np.where(k==0,np.inf,k)
        return np.fft.ifft((-1j/kk[:,None])*np.fft.fft(x,axis=0),axis=0).real
    return q,D,I

def initial(n,word,ep):
    q,D,I=trig(n);r,p,w,g,s,L,N,K=profile(0,1)
    f,fr,frr,u=modes(0,1)
    co=np.cos(q);si=np.sin(q)
    er=np.stack([co,si,0*q],axis=-1)
    eq=np.stack([-si,co,0*q],axis=-1)
    ez=np.array([0.,0.,1.])
    j=np.array([2.,5.]);ang=j[:,None]*q-np.array([0,np.pi/2])[:,None]
    amp=np.array(word)*ep
    tang=-((j-1/j)*amp*u)@np.sin(ang)/r
    z=-(j*amp*f)@np.sin(ang)/r
    if mx(z)>=1:return None,dict(stop='vertical speed',vertical=mx(z))
    def curve(v):
        t=tang+v[0]*co+v[1]*si
        return np.sqrt(1-z*z)[:,None]*(np.cos(t)[:,None]*eq+np.sin(t)[:,None]*er)+z[:,None]*ez
    fit=root(lambda v:curve(v).mean(axis=0)[:2],[0.,0.],tol=1.e-12)
    W=curve(fit.x);Wq=D(W)
    margin=dot(Wq,Wq)-g*g
    info=dict(closure=mx(W.mean(axis=0)),tau=fit.x.tolist(),radicand=rng(margin),vertical=mx(z))
    if info['closure']>3e-13 or margin.min()<1e-10:
        return None,dict(info,stop='ring closure or real transverse slope')
    rho=np.sqrt(margin)
    e=(-g*Wq+rho[:,None]*np.cross(W,Wq))/dot(Wq,Wq)[:,None]
    no=np.cross(e,W)
    M=dot(D(e),no)/r
    Y=np.column_stack([I(r*W),e,W,no,M,rho/r])
    info['first_ring_tangent_remainder']=mx(W-eq-tang[:,None]*er-z[:,None]*ez)
    return Y,info
def propagate(n,word,ep,save):
    y0,info=initial(n,word,ep)
    if y0 is None:return dict(ring=info)
    q,D,I=trig(n)
    halves={}
    def evolve(y,P):
        r,p,w,g,s,l,b,K=P
        e,t,h=y[:,3:6],y[:,6:9],y[:,9:12]
        M,N=y[:,12],y[:,13]
        if not np.isfinite(y).all() or N.min()<1.e-5 or mx(y)>1e4:raise ArithmeticError
        L=(K+M*M)/N
        Q=D(np.stack([L,M],axis=-1))
        return np.column_stack((s*e,(s*L)[:,None]*h,(s*M)[:,None]*h,
            -s*(L[:,None]*e+M[:,None]*t),s*(Q[:,0]-2*g*M)/r,s*(Q[:,1]+g*(L-N))/r))
    records={}
    for d in [-1,1]:
        steps=2*n;dx=T*d/steps
        xs=np.arange(2*steps+1)*dx/2
        P=np.stack(profile(xs,d),axis=1)
        y=y0.copy()
        Cmax=0.;sample=None
        gram=np.zeros(3);frame=0.;defect=0.;least=1.e9;prim=0.;disp=0.;max_fund=0.
        scans=[];stop=None
        for j in range(steps+1):
            R=P[2*j];r,p,w,g,s,l,b,K=R
            try:K1=evolve(y,R)
            except ArithmeticError:
                stop=['transverse graph or growth',float(xs[2*j])];break
            M,N=y[:,12],y[:,13]
            L=(K+M*M)/N
            C=(np.abs(L+N)+np.hypot(L-N,2*M))/2
            if C.max()>Cmax:
                Cmax=mx(C);sample=[float(xs[2*j]),int(np.argmax(C))]
            least=min(least,float(N.min()))
            e,t,h=y[:,3:6],y[:,6:9],y[:,9:12]
            J=D(y[:,:3])/r
            frame=max(frame,mx(np.cross(e,t)-h),mx(dot(e,t)),mx(dot(t,t)-1),mx(dot(e,e)-1))
            defect=max(defect,mx(J-t),mx(D(t)+g*e-r*N[:,None]*h),mx(D(e)-g*t-r*M[:,None]*h))
            gram=np.maximum(gram,[mx(dot(e,e)-1),mx(dot(e,J)),mx(dot(J,J)-1)])
            # Compare the compensated quarter phase on this material ring with the unshifted position.
            c=np.cos(q);sn=np.sin(q);x1,x2,x3=y[:,:3].T
            corot=np.stack([c*x1+sn*x2,c*x2-sn*x1,x3],axis=1)
            disp=max(disp,mx(norm(corot-np.roll(corot,n//4,axis=0))))
            prim=max(prim,mx(norm(corot-corot.mean(axis=0))))
            max_fund=max(max_fund,mx(M),mx(L),mx(N))
            scans.append(y[:,:3].copy())
            if j==steps:break
            try:
                K2=evolve(y+dx*K1/2,P[2*j+1]);K3=evolve(y+dx*K2/2,P[2*j+1])
                K4=evolve(y+dx*K3,P[2*j+2])
            except ArithmeticError:
                stop=['transverse graph or growth inside step',float(xs[2*j])];break
            y+=(dx/6)*(K1+2*K2+2*K3+K4)
        independent=None
        if len(scans)>=9:
            Z=np.array(scans);count=len(scans)
            nodes=np.arange(count)
            index=np.minimum(np.maximum(nodes-4,0),count-9)[:,None]+np.arange(9)
            weights=[]
            for off in range(9):
                delta=np.arange(9,dtype=float)-off
                weights.append([sum(np.prod([-delta[k]/(delta[i]-delta[k]) for k in range(9) if k not in (i,m)])/(delta[i]-delta[m]) for m in range(9) if m!=i) for i in range(9)])
            weights=np.asarray(weights)[nodes-index[:,0]]
            Xs=np.einsum('ab,abij->aij',weights,Z[index])/dx/P[:2*count:2,4,None,None]
            Xq=D(Z.swapaxes(0,1)).swapaxes(0,1)/P[:2*count:2,0,None,None]
            independent=[mx(dot(Xs,Xs)-1),mx(dot(Xs,Xq)),mx(dot(Xq,Xq)-1)]
            if save:
                records['F_'+str(d)]=Z
                records['X_'+str(d)]=xs[:2*count:2]
        halves[str(d)]=dict(reached=(stop is None),stop=stop,rings=len(scans),maxC=Cmax,where=sample,
           minN=least,maxII=max_fund,frame=frame,frame_equations=defect,gram=gram.tolist(),
           independent_position_only_gram=independent,corotated_deviation=prim,quarter_material=disp)
    if records:
        path=out/('core-'+''.join(str(i) for i in word)+'-%+.5f.npz'%ep)
        np.savez_compressed(path,**records)
        info.update(file=path.name,bytes=path.stat().st_size,sha256=sha(path))
    return dict(ring=info,halves=halves)

word=tuple(map(int,os.environ["WORD25"]))
report=dict(word=word,script=sha(__file__),core=core(),results=[])
print('REFERENCE25',json.dumps(report['core']),flush=True)
for ep in [0.,.001,-.001,.003,-.003,.01,-.01,.03,-.03,.06,-.06,.12,-.12]:
    for n in [48,96,192]:
        item=dict(epsilon=ep,n=n)
        try:
            value=propagate(n,word,ep,n==192 and ep in [.001,.01,.03])
            item.update(value)
            if 'halves' in item:
                print('FINITE25',ep,n,[(r['rings'],round(r['maxC'],6),r['independent_position_only_gram'],r['quarter_material']) for r in item['halves'].values()],flush=True)
            else:print('RING25',ep,n,item['ring'],flush=True)
        except Exception as err:
            item['exception']=repr(err)
            print('ERROR25',ep,n,repr(err),flush=True)
        report['results'].append(item)
        path=out/'finite25.json'
        path.write_text(json.dumps(report,allow_nan=False,separators=(',',':'))+'\n')
print('RECEIPT25',sha(path),path.stat().st_size,report['script'],flush=True)
assert all('exception' not in z for z in report['results'])
