"""Solve a common positive radial cap from the actual transverse port in conformal depth."""
import sys,json,hashlib
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.special import betainc
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_simpson
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy import sparse as sp
from scipy.sparse.linalg import spsolve
from scipy.fft import dct,dst
import time
def report(label,**q): print(label,json.dumps(q,allow_nan=False),flush=True)
def val(a):return float(np.max(np.abs(a)))
def boundary(cfg):
    p=Path(cfg['input']);u=json.loads(p.read_text());q=u['q']
    assert len(q['ring'])==14*4096 and abs(q['per']-6.165559485997429)<1.e-8
    A=np.asarray(q['ring']).reshape(-1,14)
    ang=np.linspace(0,2*np.pi,len(A)+1)
    trace=A[:,0]+1j*A[:,1]
    B=CubicSpline(ang,np.r_[trace,trace[:1]],bc_type='periodic')
    z=np.arange(16384)*np.pi/8192
    report('ACTUAL_GC_BOUNDARY',sha256=sha(p),L=q['L'],rho=q['initial_slope'],period=q['per'],half=val(B(z)-B(z+np.pi)),
            mirror=val(B(z)-B(-z).conj()),low=float(B(z).real.min()),high=float(B(z).real.max()))
    return B,q['L'],q['initial_slope']
def derivative(x):
    D=np.zeros((len(x),len(x)))
    for i in range(len(x)):
        j=min(max(0,i-2),len(x)-5);d=x[j:j+5]-x[i]
        D[i,j:j+5]=np.linalg.solve(d[None,:]**np.arange(5)[:,None],[0,1,0,0,0])
    return sp.csr_matrix(D)
def angular(n,angles):
    j=np.arange(n+1)*2.
    return np.cos(np.outer(angles,j)),np.sin(np.outer(angles,j[1:-1]))
def interpolation(n,angles):
    grid=np.linspace(0,np.pi/2,n+1)
    C,S=angular(n,grid);H,G=angular(n,angles)
    A=np.linalg.inv(C);B=np.linalg.inv(S[1:-1])
    j=np.arange(1,n)*2.
    return H@A,G@B,(-np.sin(np.outer(angles,2*np.arange(n+1)))*(2*np.arange(n+1)))@A,(H[:,1:-1]*j)@B

def repeated(I,n):return sp.kron(I,np.ones((n,1)),format='csr')
def diag(v,A):return A.multiply(np.ravel(v)[:,None]).tocsr()
def rownorm(x):return np.sqrt(np.mean(x*x))
def seed(t,L0,r0):
    def solve(a):
        return solve_ivp(lambda t,v:[v[1],-np.exp(2*v[0])*a*(-np.expm1(-9*t))],
                (0.,t[-1]),[np.log(L0),r0],t_eval=t,method='DOP853',atol=2.e-14,rtol=4.e-14).y
    def eq(a):
        l,r=solve(a);return r[-1]+1-.5*a*np.exp(2*l[-1])
    a=brentq(eq,.01,5.,xtol=1.e-14)
    l,r=solve(a);return l,(1+r)*np.exp(-2*l),a*(-np.expm1(-9*t))
class Model:
    # Each ring stores k[0:n+1], m[1:n], log L, eta=(1+rho)/L^2 and K, in that order.
    def __init__(self,bc,n,N,T,previous=None):
        self.bc=bc;B,L0,r0=bc;self.n=n;self.N=N
        t=T*np.sinh(2.65*np.linspace(0,1,N+1))/np.sinh(2.65);self.t=t
        p=np.linspace(0,np.pi/2,n+1);self.p=p
        d=2*n+3;self.d=d
        if previous is None:
            l,e,K=seed(t,L0,r0)
            a=np.exp(-1.85*t[:,None])
            k=(1-a)*np.sqrt(K[-1])+a*B(p).real
            m=a*B(p[1:-1]).imag
        else:
            f=previous;F=interpolation(len(f['p'])-1,p)
            v=CubicSpline(f['t'],f['x'])(t);k0,m0,l,e,K=unpack(v)
            k=k0@F[0].T;m=m0@F[1][1:-1].T
            K[1:]=np.maximum(K[1:],.00001);e=np.maximum(e,.005);k=np.maximum(k,.06)
        x=np.c_[k,m,l,e,K]
        x[0]=np.r_[B(p).real,B(p[1:-1]).imag,np.log(L0),(1+r0)/L0**2,0.]
        self.x=x
        D=derivative(t);q=sp.eye(N+1,format='csr');self.D=D
        # A basis of free physical columns. First ring is eliminated exactly.
        I=sp.vstack([sp.csr_matrix((d,d*N)),sp.eye(N*d,format='csr')],format='csr')
        fit=np.arange((N+1)*d).reshape(N+1,d)
        kI=I[fit[:,:n+1].ravel()];mI=I[fit[:,n+1:2*n].ravel()]
        lI,eI,gI=[I[fit[:,j]] for j in range(2*n,d)]

        P=np.eye(n+1)[:,1:-1];self.P=P;self.fullM=sp.kron(q,P,format='csr')@mI
        aa,bb,dc,ds=interpolation(n,p);self.ds=ds;self.dc=dc[1:-1]
        self.dtK=sp.kron(D,sp.eye(n+1),format='csr')@kI
        self.dtM=sp.kron(D,sp.eye(n-1),format='csr')@mI
        self.mdk=sp.kron(q,ds,format='csr')@mI
        self.dn=sp.kron(q,self.dc,format='csr')
        self.var=kI,mI,lI,eI,gI
        self.weights=np.sqrt(np.r_[np.diff(t)[0],np.diff(t)]/np.mean(np.diff(t)))
        self.weights[0]*=.62
    def evaluate(self,x,jac):
        k,m,l,e,K=unpack(x);kI,mI,lI,eI,gI=self.var;d,n=self.d,self.n
        M=m@self.P.T;h=(M*M+K[:,None])/k;L2=np.exp(2*l);r=e*L2-1
        D=self.D
        A=D@k-m@self.ds.T-r[:,None]*(h-k)
        B=D@m-h@self.dc.T+2*r[:,None]*m
        C=D@l-r;G=D@e+K+2*r*e
        disc=np.sqrt((k-h)**2+4*M*M+1.e-20)
        high=(k+h+disc)*.5;gate=np.maximum(high-1/.295,0.)
        # At the regular truncated pole the remaining second form must be the
        # polar entries of one Cartesian matrix. Derivatives and eta have their own tests.
        Q=np.c_[np.ones(n+1),np.cos(2*self.p)]
        Q=np.vstack([Q,np.c_[np.zeros(n-1),-np.sin(2*self.p[1:-1])]])
        pole=np.eye(2*n)-Q@np.linalg.pinv(Q)
        filt=pole@x[-1,:2*n]
        w=self.weights;f=3*np.sqrt(n)
        res=[(A*w[:,None]).ravel(),(B*w[:,None]).ravel(),f*C*w,f*G*w,4*gate.ravel(),
             6*filt,np.array([f*(2*e[-1]-K[-1])]),.0008*np.sqrt(n)*(D@K)]
        residual=np.concatenate(res)
        stats=dict(meridian=float(np.trapezoid(np.exp(l),self.t)),max_focal=.294*float(high.max()),
            max_A=val(A),max_B=val(B),logL=val(C),eta=val(G),pole=val(filt),K_pole_difference=abs(float(2*e[-1]-K[-1])),
            Kmax=float(K.max()),Kmin=float(K[1:].min()),peak=float(np.max(np.abs(residual))),
            loss=float(np.dot(residual,residual)),rms=float(rownorm(residual)))
        if not jac:return residual,stats

        ri=diag(L2,eI)+diag(2*e*L2,lI)
        hi=diag(2*M/k,self.fullM)-diag(h/k,kI)+diag(1/k,repeated(gI,n+1))
        ja=self.dtK-self.mdk-diag(h-k,repeated(ri,n+1))-diag(np.repeat(r,n+1),hi-kI)
        jb=self.dtM-self.dn@hi+diag(2*m,repeated(ri,n-1))+diag(np.repeat(2*r,n-1),mI)
        jc=D@lI-ri;jg=D@eI+gI+diag(2*e,ri)+diag(2*r,eI)
        jq=diag(.5*(1+(k-h)/disc),kI)+diag(.5*(1-(k-h)/disc),hi)+diag(2*M/disc,self.fullM)
        jp=sp.csr_matrix(pole)@sp.vstack([kI[-(n+1):],mI[-(n-1):]],format='csr')
        J=sp.vstack([diag(np.repeat(w,n+1),ja),diag(np.repeat(w,n-1),jb),diag(f*w,jc),diag(f*w,jg),
             diag(4.*(gate>0),jq),6*jp,f*(2*eI[-1:]-gI[-1:]),.0008*np.sqrt(n)*(D@gI)],format='csr')
        J.eliminate_zeros()
        return residual,stats,J
def unpack(x):
    n=(x.shape[1]-3)//2
    return x[:,:n+1],x[:,n+1:2*n],x[:,-3],x[:,-2],x[:,-1]
def audit(model,x):
    t=model.t;p=model.p;n=model.n;B,L0,r0=model.bc
    s=t[:-1]+.4217*np.diff(t)
    a=np.pi/2*(np.arange(3*n+5)+.317)/(3*n+5)
    F,G,dF,dG=interpolation(n,a)
    spl=CubicSpline(t,x);u=spl(s);du=spl(s,1)
    k,m,l,e,K=unpack(u);kt,mt,lt,et,gt=unpack(du)
    k1=k@F.T;m1=m@G.T;kp=k@dF.T;mp=m@dG.T
    h=(m1**2+K[:,None])/k1
    hp=(2*m1*mp-h*kp)/k1
    r=e*np.exp(2*l)-1
    A=kt@F.T-mp-r[:,None]*(h-k1)
    B2=mt@G.T-hp+2*r[:,None]*m1

    v=unpack(x)
    gap=v[0][0]@F.T+1j*(v[1][0]@G.T)-B(a)
    focal=.294*.5*(k1+h+np.sqrt((k1-h)**2+4*m1**2))
    err=np.hypot(A,B2);i,j=np.unravel_index(np.argmax(err),err.shape)
    return dict(off_ring_max=float(err[i,j]),off_ring_rms=float(rownorm(err)),off_location=[float(s[i]),float(a[j])],
        entry=val(gap),Kmin=float(K.min()),kmin=float(k1.min()),focal=float(focal.max()),logL=val(lt-r),eta=val(et+K+2*r*e))
def optimize(M,out,itmax,prefix):
    x=M.x.copy();r,start,J=M.evaluate(x,True)
    q=np.zeros_like(x);q[1:]=np.random.default_rng(141).normal(size=x[1:].shape)
    eps=1.e-6
    ref=(M.evaluate(x+eps*q,False)[0]-M.evaluate(x-eps*q,False)[0])/(2*eps)
    test=J@q[1:].ravel()
    mismatch=float(np.linalg.norm(ref-test)/np.linalg.norm(test))
    report('CAP_GC_START',name=prefix,variables=J.shape[1],rows=J.shape[0],nnz=J.nnz,relative_test=mismatch,start=start)
    if mismatch>.00005:raise ArithmeticError('direction mismatch')
    rows=[];mu=.025
    for step in range(itmax):
        r,stats,J=M.evaluate(x,True)
        H=(J.T@J).tocsc();g=J.T@r
        ok=False
        for attempt in range(5):
            V=spsolve(H+sp.diags(mu*(1+H.diagonal()),format='csc'),-g,permc_spec='NATURAL')
            U=np.zeros_like(x);U[1:]=V.reshape(x[1:].shape)
            # Project only the increment. Always reprice the projected direction on the full nonlinear equations.
            U[1:,-1]=np.maximum(U[1:,-1],-.94*x[1:,-1])
            U[1:,-2]=np.maximum(U[1:,-2],-.85*x[1:,-2])
            V=U[1:].ravel()
            for cut in range(9):
                factor=2.**(-cut);w=x+factor*U
                k,m,l,e,K=unpack(w)
                if k.min()<.035 or e.min()<.002 or K[1:].min()<=0 or K.max()>14 or val(l)>12:continue
                rr,z=M.evaluate(w,False)
                if z['loss']<stats['loss']+factor*.0001*min(0.,np.dot(g,V)):
                    ok=True;break
            if ok:break
            mu*=12
        if not ok:break
        x=w;rows.append(dict(step=step,damping=mu,factor=factor,stats=z))
        if step%4==0:report('CAP_GC_ACCEPTED',name=prefix,**rows[-1])
        mu=max(1.e-9,mu*(.4 if cut<=1 else (2. if cut>4 else 1.)))

    f=out/(prefix+'.npz');np.savez_compressed(f,t=M.t,p=M.p,x=x)
    last=M.evaluate(x,False)[1];off=audit(M,x)
    result=dict(initial=start,final=last,accepted=len(rows),independent=off,relative_jacobian_error=mismatch,
                member=f.name,sha256=sha(f),bytes=f.stat().st_size)
    report('ACTUAL_RADIAL_CAP_RING_RETURN',**result)
    (out/(prefix+'-history.json')).write_text(json.dumps(rows,indent=2,allow_nan=False)+'\n')
    return dict(t=M.t,p=M.p,x=x),result

def develop(cfg,M,x,out,prefix):
    # Integrate the actual spatial frame and its first two angular variational equations.
    q=json.loads(Path(cfg['input']).read_text())['q'];rows=np.asarray(q['ring']).reshape(-1,14)
    F0=CubicSpline(np.linspace(0,2*np.pi,len(rows)+1),np.vstack([rows,rows[:1]])[:,2:],bc_type='periodic')
    na=3*M.n+21;angles=(np.arange(na)+.19273)*(np.pi/2)/na
    A=np.stack([F0(angles,i).reshape(na,4,3) for i in range(3)])
    d=np.arange(M.n+1)*2.;U,V,Up,Vp=interpolation(M.n,angles)
    C,S=angular(M.n,M.p);c,s=angular(M.n,angles)
    Upp=(-c*d**2)@np.linalg.inv(C);Vpp=(-s*d[1:-1]**2)@np.linalg.inv(S[1:-1])
    Uprime=(-np.sin(np.outer(angles,d))*d)@np.linalg.inv(C)
    # At unused angles the highest cosine derivative does not vanish.
    Us=np.stack([U,Uprime,Upp]);Vs=np.stack([V,Vp,Vpp])
    def rk(s,x):
        v=spline(s);k,m,l,e,K=unpack(v[None,:])
        k=Us@k[0];m=Vs@m[0];L=np.exp(l[0])
        if k[0].min()<.005:raise ArithmeticError('angular interpolation lost the positive carrier')
        h=(K[0]+m[0]**2)/k[0];hp=(2*m[0]*m[1]-k[1]*h)/k[0]
        hpp=(2*m[1]**2+2*m[0]*m[2]-k[2]*h-2*k[1]*hp)/k[0]
        H=np.stack([h,hp,hpp])
        J=x.reshape(3,na,4,3);f=np.zeros_like(J)
        for j in range(3):
            f[j,:,0]=J[j,:,2]
            for i in range(j+1):
                z=2 if j==2 and i==1 else 1
                a=z*m[i,:,None];b=z*H[i,:,None];E=J[j-i]
                f[j,:,1]-=a*E[:,3]
                f[j,:,2]-=b*E[:,3]
                f[j,:,3]+=a*E[:,1]+b*E[:,2]
        return (L*f).ravel()

    spline=CubicSpline(M.t,x);t=M.t
    s=np.sort(np.r_[t,t[:-1]+.57321*np.diff(t)])
    sol=solve_ivp(rk,(0.,s[-1]),A.ravel(),method='DOP853',rtol=1.e-9,atol=1.e-11,t_eval=s,max_step=.026)
    assert sol.success
    M0,M1,M2=sol.y.T.reshape(len(s),3,na,4,3).transpose(1,0,2,3,4)
    X,T,H,N=M0.transpose(2,0,1,3)
    Xp=M1[:,:,0];Xpp=M2[:,:,0];Hp=M1[:,:,2]
    v=spline(s);k,m,l,e,K=unpack(v);L=np.exp(l)[:,None]
    ks=k@U.T;ms=m@V.T;ns=(K[:,None]+ms**2)/ks
    P=Xp/L[:,:,None]
    dot=lambda a,b:(a*b).sum(axis=-1)
    E,F,G=dot(P,P),dot(P,H),dot(H,H)
    gram=.5*(abs(E+G-2)+np.hypot(E-G,2*F));det=E*G-F**2
    normal=np.cross(P,H);length=np.linalg.norm(normal,axis=-1)
    orient=dot(normal,N)
    normal/=np.maximum(length[:,:,None],1.e-16)
    R=-dot(Xpp,normal)/L**2;S=-dot(Hp,normal)/L;Z=ns*dot(N,normal)
    tr=(R*G-2*S*F+Z*E)/np.maximum(det,1.e-18);prod=(R*Z-S*S)/np.maximum(det,1.e-18)
    focal=.294*(abs(tr)+np.sqrt(np.maximum(0,tr**2-4*prod)))/2
    Xo=X[-1]+L[-1,0]*H[-1]
    idx=np.unravel_index(gram.argmax(),gram.shape)
    path=out/(prefix+'-rays.npz')
    np.savez_compressed(path,X=X,t=s,phi=angles,gram=gram,focal=focal,orientation=orient)
    return dict(shape=list(gram.shape),diameter_estimate=2*float(np.linalg.norm(X,axis=-1).max()),nfev=sol.nfev,
        gram=val(gram),focal=val(focal),min_orient=float(orient.min()),t_phi=[float(s[idx[0]]),float(angles[idx[1]])],
        pole_radius=float(L[-1,0]),pole_scatter=float(np.linalg.norm(Xo-Xo.mean(axis=0),axis=-1).max()),
        member=path.name,sha256=sha(path),bytes=path.stat().st_size)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    cfg['input']=str(out/'return-4096.json')
    t=time.monotonic();bc=boundary(cfg)
    result=dict(parent=sha(Path(cfg['input'])),L0=bc[1],rho0=bc[2],levels=[],scope='Free radial curvature, finite shape system and open physical ray strip, no regular pole or continuous tube conclusion.')
    table=None
    for n,N,itmax in cfg['levels']:
        M=Model(bc,n,N,cfg['T'],table)
        name='actual-424-physical-ring-%d-%d'%(n,N)
        table,row=optimize(M,out,itmax,name);result['levels'].append(row)
        try:
            row['actual_rays']=develop(cfg,M,table['x'],out,name)
        except ArithmeticError as exc:
            row['physical_failure']=str(exc)
        report('ACTUAL_SPATIAL_RAY_CHECK',record=row)
        (out/'positive-cap-actual-shape-fields.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    result['elapsed_seconds']=time.monotonic()-t;report('ACTUAL_RADIAL_CAP_RESIDUAL_FINAL',**result)
if __name__=='__main__':main()
