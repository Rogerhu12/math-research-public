"""Balanced transfers of broad physical-potential perturbations; all marked open end germs preserved."""
import os,json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import null_space
from numpy.polynomial.legendre import legvander,legder
import compensated_meridian as model
import fixed_dirichlet_cap as cap
COUNT=10
LEFT=.05
RIGHT=3.15
def control(x):
    x=np.asarray(x);t=(x-LEFT)/(RIGHT-LEFT);good=(t>0)&(t<1);tc=np.clip(t,1.e-8,1-1.e-8)
    z=2*tc-1;D=tc*(1-tc);env=np.where(good,np.exp(1-.25/D),0.)
    env1=env*.25*(1-2*tc)/D**2/(RIGHT-LEFT)
    pol=legvander(z,COUNT-1).reshape(x.shape+(COUNT,))
    der=(legvander(z,COUNT-2)@legder(np.eye(COUNT),axis=0)).reshape(x.shape+(COUNT,))*2/(RIGHT-LEFT)
    return env[...,None]*pol,env1[...,None]*pol+env[...,None]*der
class Direct:
    def __init__(self,c,fine=False):
        self.c=np.asarray(c)
        def rhs(x,Y):
            dw,da,dc,dz=Y;u,r,z,h,p,px,V=model.base(x);w=u+p/2;s=control(x)[0]@self.c
            return [(p-2*w)*dw+(1.5*p+w)*s+.75*s*s+s*dw-dw*dw,-dw+s/2,-2*s,cap.L*r*r*np.expm1(2*da)]
        self.sol=solve_ivp(rhs,(0.,3.2),np.zeros(4),method='DOP853',rtol=2e-12 if fine else 2e-11,
                           atol=3e-16 if fine else 4e-15,max_step=.032 if fine else .055,dense_output=True)
        if not self.sol.success:raise ValueError(self.sol.message)
    def fields(self,x):
        dw,da,dc,dz=self.sol.sol(np.asarray(x));u,r,z,h,p,px,V=model.base(x);B,B1=control(x)
        s=B@self.c;sp=B1@self.c;un=u+dw-s/2;pn=p+s;pxn=px+sp
        return un,r*np.exp(da),z+dz,h*np.exp(dc),pn,pxn,pn**2-pxn/2-un**2
    def states(self):return np.asarray(self.sol.sol(3.2))
def observ(c,n=8,nq=97,fine=False):
    mom=Direct(c,fine);x,w=model.mesh(n);q=model.qq(nq);P,M=model.physical(mom,x,q)
    a=model.quantities(P);b=model.quantities(M)
    area=lambda z:float(4*np.pi*np.sum(w*np.mean(z,axis=1)))
    hf=area(b[0]-a[0]);vol=area(b[1]-a[1]);ex=mom.states()
    g=a[-1];den=np.stack([g[0],np.sqrt(g[0]*g[2]),g[2]])
    return np.r_[ex,hf],dict(H=hf,volume=vol,curvature=[float(z[2].max()) for z in (a,b)],
                    minSupport=[float(z[3].min()) for z in (a,b)],maxR=[float(z[4].max()) for z in (a,b)],
                    pairGram=float(np.max(abs((g-b[-1])/den))),exit=ex.tolist())
def jac(c,eps,n=8,nq=97):
    mat=[]
    for e in np.eye(len(c))*eps:
        mat.append((observ(c+e,n,nq)[0]-observ(c-e,n,nq)[0])/(2*eps))
    return np.stack(mat,axis=1)
def main():
    word=int(os.environ['SECTION']);nq=97;nr=8;c=np.zeros(COUNT)
    base,report=observ(c);fine0,_=observ(c,14,151,True)
    j0=jac(c,8.e-5);j1=jac(c,4.e-5);JJ=(4*j1-j0)/3
    NN=null_space(JJ[:4]);HK=np.linalg.norm(JJ[4]@NN);er=np.linalg.norm((j1-j0)[4]@NN)
    rows=4+int(HK>20*(er+4.e-11));scale=np.linalg.norm(JJ[:rows],axis=1)
    U,s,vt=np.linalg.svd(JJ[:rows]/scale[:,None],full_matrices=False)
    L=(U.T/s[:,None])/scale[None,:];K=L@JJ[:rows];corr=vt.T
    v=np.cos(np.arange(COUNT)*.67+.8*word+.5);v-=corr@(corr.T@v)
    xx=np.linspace(0.,3.2,1201);B,B1=control(xx);v/=np.max(abs(B@v))
    print('BROAD_POTENTIAL_LINEAR',word,rows,HK,er,s.tolist(),flush=True)
    amps=(.001,.004,.009,.016) if word==0 else (.0015,.005,.012,.021)
    out=[];controls=[];prev=0.;z=np.zeros(rows)
    for amp in amps:
        # Continuation in the actual physical potential, with a minimum-norm
        # transverse subspace instead of extrapolating from one coordinate pivot.
        hist=[]
        for tt in np.linspace(prev,amp,4)[1:]:
            for k in range(10):
                c=tt*v+corr@z
                obs,rep=observ(c);f=L@(obs[:rows]-base[:rows]);fn=np.linalg.norm(f)
                hist.append(float(fn))
                if fn<8e-9:break
                if k in (0,3,7):
                    D=[]
                    for a in corr.T:
                        e=1.5e-5*a
                        D.append(L@((observ(c+e)[0][:rows]-observ(c-e)[0][:rows])/(3.e-5)))
                    A=np.stack(D,axis=1)
                dz=np.linalg.lstsq(A,-f,rcond=1e-10)[0];accepted=False
                for beta in (1.,.5,.25,.125,.0625,.03125):
                    n=z+beta*dz;trial=tt*v+corr@n;g=observ(trial)[0]
                    if np.linalg.norm(L@(g[:rows]-base[:rows]))<fn:
                        z=n;accepted=True;break
                if not accepted:break
        prev=amp;c=amp*v+corr@z;g,rep=observ(c,14,151,True)
        rep.update(amplitude=amp,trueMaxP=float(np.max(abs(B@c))),trueMaxPx=float(np.max(abs(B1@c))),
                deltaH=float(g[-1]-fine0[-1]),scaledNorm=float(np.linalg.norm(L@(g[:rows]-fine0[:rows]))),iterations=len(hist))
        print('BROAD_POTENTIAL_POINT',word,rep,flush=True);out.append(rep);controls.append(c.copy())
    np.savez_compressed('broad-potential.npz',controls=controls,firstJac=JJ,corr=corr,left=L,rows=rows,singular=s,vector=v)
    Path('broad-potential.json').write_text(json.dumps(dict(word=word,rows=rows,HK=HK,delta=er,singular=s.tolist(),base=report,records=out),allow_nan=False))
if __name__=='__main__':main()
