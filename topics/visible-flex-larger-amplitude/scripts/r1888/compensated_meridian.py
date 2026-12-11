"""Local meridian diffeomorphisms with two exit conditions and a measured fixed-boost total-curvature condition."""
import os,json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import qr, null_space
from scipy.special import roots_legendre
import fixed_dirichlet_cap as cap
D=.0000029430145053315812
CENTERS=np.linspace(.42,2.78,10)
WIDTH=.37
def jets(x):
    t=(np.asarray(x)[...,None]-CENTERS)/WIDTH
    ok=abs(t)<1.;v=np.where(ok,np.maximum(1e-12,1-t*t),1.)
    l1=-2*t/v**2;l2=-2/v**2-8*t*t/v**3;l3=-24*t/v**3-48*t**3/v**4
    b=np.where(ok,np.exp(1-1/v),0.)
    return np.stack((b,b*l1/WIDTH,b*(l2+l1*l1)/WIDTH**2,b*(l3+3*l1*l2+l1**3)/WIDTH**3))
def base(x):
    u,lr,z,lk=cap.sol.sol(np.asarray(x));r=np.exp(lr);h=np.exp(lk+2*lr);pq=np.tanh(x);p=cap.p(pq);px=cap.p1(pq);V=p*p-px/2
    return u,r,z,h,p,px,V
def mesh(n):
    x,w=roots_legendre(n);breaks=np.unique(np.r_[0.,3.2,CENTERS-WIDTH,CENTERS,CENTERS+WIDTH])
    l=breaks[:-1,None];h=breaks[1:,None]
    return ((l+h+(h-l)*x)/2).ravel(),((h-l)*w/2).ravel()
def qq(n):
    return 2*np.pi*np.arange(n)/n
class Mother:
    def __init__(self,c,fine=False):
        self.c=np.asarray(c)
        def fun(x,Y):
            B=jets(x)@self.c;pos=x+B[0];p=1+B[1]
            if p<.48 or pos<-.001 or pos>3.201:raise ValueError('orientation checkpoint')
            _,_,_,h,_,_,_=base(pos)
            h2=h*h/p;sch=B[3]/p-1.5*(B[2]/p)**2
            return [Y[1]/h2,-1.5*sch*h2*Y[0]]
        self.sol=solve_ivp(fun,(0,3.2),[1.,0.],method='DOP853',rtol=9e-13 if fine else 9e-12,
                            atol=1.e-15 if fine else 3.e-14,max_step=.023 if fine else .037,dense_output=True)
        if not self.sol.success:raise ValueError(self.sol.message)
    def fields(self,x):
        x=np.asarray(x);b=jets(x)@self.c;pos=x+b[0];d=1+b[1];dd=b[2];ddd=b[3]
        u,r,z,h,p,px,V=base(pos)
        w,beta=self.sol.sol(x);ht=h/np.sqrt(d);sch=ddd/d-1.5*(dd/d)**2;nv=d*d*V-.5*sch
        un=u*d-dd/(2*d);pn=p*d+dd/(4*d)-beta/(2*ht*ht*w)
        return un,r*np.sqrt(d),z,ht*w,pn,2*(pn*pn-nv),nv-un*un
    def states(self):
        a,b=self.sol.sol(3.2)
        return np.array([a-1,b/base(3.2)[3]**2])
def physical(mom,x,q,d=D):
    u,r,z,h,p,px,up=mom.fields(x);w=u+p/2;wx=p*p-u*u;wxx=2*p*px-2*u*up
    R=[r,-u*r,(u*u-up)*r];Z=[z,cap.L*r*r,-2*cap.L*u*r*r]
    G=[r*h,-(u+2*p)*r*h,((u+2*p)**2-up-2*px)*r*h]
    H=[h*w/cap.L,h*(wx-2*p*w)/cap.L,h*(wxx-4*p*wx+(4*p*p-2*px)*w)/cap.L]
    def raw(e):
        out=[]
        for m,n in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            def C(k):return k**n*np.cos(k*q+n*np.pi/2)
            def S(k):return k**n*np.sin(k*q+n*np.pi/2)
            a=R[m][:,None];b=e*G[m][:,None];ell=e*H[m][:,None]
            out.append(np.stack((a*C(1)+b*(3*C(1)+C(3))/4,a*S(1)-b*(3*S(1)-S(3))/4,(Z[m][:,None] if n==0 else 0)+ell*C(2)),axis=-1))
        return out
    plus,minus=raw(.332),raw(-.332);b=.004;s=np.sqrt(1+b*b);c=np.sqrt(1+b*b+d*d)
    P=[];M=[]
    for a,k in zip(plus,minus):
        X=c*a[...,0]+d*k[...,0]
        P.append(np.stack(((X+b*(k[...,2]-a[...,2]))/s,a[...,1],(b*X+b*b*k[...,2]+a[...,2])/s),axis=-1))
        M.append(np.stack(((c*k[...,0]+d*a[...,0])/s,k[...,1],(b*X+(1+b*b)*k[...,2])/s),axis=-1))
    return np.stack(P),np.stack(M)
def dot(a,b):return np.sum(a*b,axis=-1)
def quantities(A):
    X,U,V,XX,XQ,QQ=A;N=np.cross(V,U);ar=np.sqrt(dot(N,N));E=dot(U,U);f=dot(U,V);G=dot(V,V)
    H=-.5*dot(N,G[...,None]*XX-2*f[...,None]*XQ+E[...,None]*QQ)/(ar*ar)
    vol=dot(N,X)/3
    unit=N/ar[...,None];h=-dot(unit,XX);m=-dot(unit,XQ);k=-dot(unit,QQ)
    K=(h*k-m*m)/ar**2;mean=H/ar;curv=np.abs(mean)+np.sqrt(np.maximum(mean*mean-K,0.))
    return H,vol,curv,dot(X,unit),np.sqrt(dot(X,X)),np.stack([E,f,G])
def observable(c,n=8,nq=96,fine=False):
    mom=Mother(c,fine);x,w=mesh(n);q=qq(nq);P,M=physical(mom,x,q);a=quantities(P);b=quantities(M)
    def integrate(z):return float(4*np.pi*np.sum(w*np.mean(z,axis=1)))
    H=integrate(b[0]-a[0]);V=integrate(b[1]-a[1]);ex=mom.states()
    # Both shoulders are related by the central involution. The unchanged
    # exterior contributes exactly the same constant as for the baseline.
    g=a[-1];den=np.stack([g[0],np.sqrt(g[0]*g[2]),g[2]])
    return np.r_[ex,H],dict(H=H,volume=V,maxC=[float(v[2].max()) for v in (a,b)],
            minSupport=[float(v[3].min()) for v in (a,b)],maxR=[float(v[4].max()) for v in (a,b)],
            pairGram=float(np.max(abs((g-b[-1])/den))),exit=ex.tolist(),minPsiPrime=float(np.min(1+jets(x)[1]@c)))
def firstjac(step):
    I=np.eye(len(CENTERS));left=[observable(step*e)[0] for e in I];right=[observable(-step*e)[0] for e in I]
    return (np.array(left)-np.array(right)).T/(2*step)
def main():
    word=int(os.environ['SECTION']);n=len(CENTERS);zero=np.zeros(n)
    M0=observable(zero)[0];J0=firstjac(4e-6);J1=firstjac(2e-6);J=(4*J1-J0)/3
    sig=np.linalg.svd(J[:2],compute_uv=False);N=null_space(J[:2]);response=J[2]@N
    error=np.linalg.norm((J1-J0)[2]@N)
    use=2+word
    if word and (np.linalg.norm(response)<40*(error+2e-11)):use=2
    JJ=J[:use];scale=np.linalg.norm(JJ,axis=1);K=JJ/scale[:,None]
    _,_,pivot=qr(K,mode='economic',pivoting=True);pivot=pivot[:use];KK=K[:,pivot]
    v=np.sin(np.arange(n)*.81+.4+word);v-=K.T@np.linalg.solve(K@K.T,K@v)
    x=np.linspace(0,3.2,1201);v/=np.max(abs(jets(x)[1]@v))
    HbaseFine=observable(zero,14,151,True)[0]
    print('RETURN_LINEAR',word,sig.tolist(),float(np.linalg.norm(response)),float(error),use,pivot.tolist(),np.linalg.cond(KK),flush=True)
    batch=[];controls=[]
    for amp in (.004,.012,.024):
        c=amp*v;hist=[]
        for k in range(12):
            obs,stats=observable(c);f=(obs[:use]-M0[:use])/scale
            hist.append(f.tolist())
            if max(abs(f))<2e-10:break
            if k==0:
                Kp=KK.copy()
            else:
                jac=[]
                for j in pivot:
                    e=np.eye(n)[j]*2e-6
                    jac.append(((observable(c+e)[0]-observable(c-e)[0])/(4e-6))[:use]/scale)
                Kp=np.asarray(jac).T
            dz=np.linalg.lstsq(Kp,-f,rcond=1e-10)[0];old=np.linalg.norm(f)
            accepted=False
            for t in (1.,.5,.25,.125,.0625,.03125):
                trial=c.copy();trial[pivot]+=t*dz
                if np.min(1+jets(x)[1]@trial)<.5:continue
                g=(observable(trial)[0][:use]-M0[:use])/scale
                if np.linalg.norm(g)<old:accepted=True;c=trial;break
            if not accepted:break
        obs,stats=observable(c,14,151,True);hH=float(obs[2]-HbaseFine[2])
        stats.update(amplitude=amp,actualMaxPsiChange=float(np.max(abs(jets(x)[0]@c))),actualMaxSlopeChange=float(np.max(abs(jets(x)[1]@c))),
                     fineDeltaH=hH,history=hist)
        print('COMPENSATED_MOTHER',word,amp,stats,flush=True)
        controls.append(c);batch.append(stats)
    np.savez_compressed('compensated-mother.npz',controls=controls,centers=CENTERS,width=WIDTH,J=J,nullspace=N,pivot=pivot)
    Path('compensated-mother.json').write_text(json.dumps(dict(word=word,rows=use,response=np.linalg.norm(response),error=error,
        singular=sig.tolist(),scale=scale.tolist(),base=M0.tolist(),fineBase=HbaseFine.tolist(),stats=batch),allow_nan=False))
if __name__=='__main__':main()
