"""Two-ended Wronskian matching on the proposed broad reciprocal-radius mother."""
import json,os
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.integrate import cumulative_trapezoid

def Hk(mu,c,d,f):
    u=mu;ss=1-u*u
    l=-2*c*u-4*d*u**3-6*f*u**5
    lp=-2*c-12*d*u*u-30*f*u**4
    den=3-u*u+u*ss*l
    H=(-4-6*u*l+ss*(l*l+lp))/den
    return H,1+ss*H,den
def six(c,d,f,full=False):
    mu=np.linspace(0,1,161);H,k,den=Hk(mu,c,d,f)
    if den.min()<.18 or abs(H).max()>75:return None
    m=6
    def coeff(u):
        h,k,_=Hk(u,c,d,f)
        return 2*m+1+k,(m-1)*(-m*h-(m+1)-k)
    def rhs(u,y):
        a,b=coeff(u);return y[1],(u*a*y[1]-b*y[0])/(1-u*u)
    cut=.46 if full else .61
    eps=1e-8
    a,b=coeff(1.);hp=b/a
    tol=dict(rtol=7e-13 if full else 8e-10,atol=3e-15 if full else 9e-12,
             method='DOP853',dense_output=full)
    north=solve_ivp(rhs,(1-eps,cut),[1-eps*hp,hp],**tol)
    equator=solve_ivp(rhs,(0,cut),[1.,0.],**tol)
    if not north.success or not equator.success:return None
    yn=north.y[:,-1];ye=equator.y[:,-1]
    sn=np.linalg.norm(yn);se=np.linalg.norm(ye)
    if min(sn,se)<1e-30:return None
    residual=(ye[0]*yn[1]-ye[1]*yn[0])/(sn*se)
    if not full:return residual
    scale=np.dot(ye,yn)/(sn*sn)
    def branch(points):
        points=np.asarray(points);near=points>=cut;out=np.zeros((2,len(points)))
        if np.any(~near):out[:,~near]=equator.sol(points[~near])
        if np.any(near):out[:,near]=scale*north.sol(np.minimum(points[near],1-eps))
        pole=points>1-eps
        if np.any(pole):out[:,pole]=scale*np.array([1.+hp*(points[pole]-1.),np.full(sum(pole),hp)])
        return out
    return residual,branch

def profile(c,d,f):
    def rhs(u,y):
        H,k,den=Hk(u,c,d,f);return y[1],H*np.exp(y[2]),-u*H
    sol=solve_ivp(rhs,(0,1),[1.,0.,0.],rtol=4e-13,atol=2e-15,method='DOP853',dense_output=True)
    if not sol.success:return None
    b,bp,lG=sol.sol(np.linspace(0,1,401))
    return None if b.min()<.10 else sol
def shape_solver(c,d,f):
    actual=six(c,d,f,True);base=profile(c,d,f)
    if actual is None or base is None:return None
    hres,sixsol=actual;h0=1.
    def get(theta,q,amp,third):
        mu=np.cos(theta);st=np.sin(theta);ss=st*st
        b,bp,lG=base.sol(mu);G=np.exp(lG);H,k,_=Hk(mu,c,d,f);Gp=-mu*H*G
        rho=1/b;R=np.broadcast_to((rho*st)[:,None],(len(theta),len(q))).copy()
        T=np.zeros_like(R);Z=np.broadcast_to((rho*mu)[:,None],R.shape).copy()
        for m,am in [(2,2*amp/3),(6,-6*amp*third/35)]:
            if m==2:
                h=np.exp(-c*mu**2-d*mu**4-f*mu**6);dh=h*(-2*c*mu-4*d*mu**3-6*f*mu**5)
            else:
                l6,dl6=sixsol(mu);h=l6/h0;dh=dl6/h0
            zz=st**m*h;zp=st**m*dh-m*mu*st**(m-2)*h
            X=(st**3*(zp*G+zz*Gp)+st*mu*zz*k*G)/(m*m-1)
            Y=-(st*zz*G+mu*X)/m
            pm=X-zz*st*bp
            co=np.cos(m*q);si=np.sin(m*q)
            R+=am*(zz*st+rho*pm*mu)[:,None]*co
            T+=am*(rho*Y)[:,None]*si
            Z+=am*(zz*mu-rho*pm*st)[:,None]*co
        return np.stack([R*np.cos(q)-T*np.sin(q),R*np.sin(q)+T*np.cos(q),Z],axis=-1)
    return hres,get
def geometry(get,A,beta,nt=104,nq=96):
    th=np.linspace(.003,np.pi/2,nt);q=2*np.pi*np.arange(nq)/nq
    # The reflected formulas are regular on both sides of the equator.
    def world(t,b):
        ang=np.where(t>np.pi/2,np.pi-t,t)
        value=get(ang,q,b,beta);value[...,2]*=np.where(t>np.pi/2,-1.,1.)[:,None]
        return value
    step=1e-4;freq=np.fft.fftfreq(nq,1/nq)[None,:,None]
    def derq(a,order):return np.fft.ifft((1j*freq)**order*np.fft.fft(a,axis=1),axis=1).real
    def dot(a,b):return np.sum(a*b,axis=2)
    def state(b):
        pos=world(th,b);lp=world(th+step,b);lm=world(th-step,b);lp2=world(th+2*step,b);lm2=world(th-2*step,b)
        X=(lm2-8*lm+8*lp-lp2)/(12*step);XX=(-lp2+16*lp-30*pos+16*lm-lm2)/(12*step**2)
        V=derq(pos,1);VV=derq(pos,2);XV=derq(X,1);raw=np.cross(X,V);sp=np.linalg.norm(raw,axis=2);N=raw/np.maximum(sp,1e-100)[...,None]
        E,F,G=dot(X,X),dot(X,V),dot(V,V);det=sp**2
        B0,B1,B2=-dot(XX,N),-dot(XV,N),-dot(VV,N)
        tr=(E*B2+G*B0-2*F*B1)/det;k=(B0*B2-B1**2)/det
        kr=.5*abs(tr)+np.sqrt(np.maximum(0.,.25*tr**2-k))
        return (dict(C=float(kr.max()),p=float(dot(pos,N).min()),R=float(np.linalg.norm(pos,axis=2).max()),Kmin=float(k.min()),Kmax=float(k.max())),
            (E,F,G),pos)
    plus,g,y=state(A);minus,gm,_=state(-A);mid,_,_=state(0)
    pole=float(np.linalg.norm(get(np.array([0.]),q,A,beta)[0,0]));D=2*max(plus['R'],pole);a=A*(2/3-6*beta/35)
    spec=max(np.max(abs(g[0]-gm[0])/np.maximum(g[0],1e-10)),np.max(abs(g[1]-gm[1])/np.sqrt(g[0]*g[2])),np.max(abs(g[2]-gm[2])/g[2]))
    return dict(A=A,beta=beta,D=D,mark=2*a/D,init=plus,axis=mid,minus=minus,endpoint_gram=float(spec),
                focal_D=1/(D*plus['C']),support_D=plus['p']/D)
def main():
    mode=os.environ['FAMILY_WORD'];fgrid={'quartic':[0.],'sextic':[-1.2,-.5,.6,1.3]}[mode]
    records=[];count=0;gates=0
    for f in fgrid:
        for c in [-1.5,-1.,-.6,-.25,.1,.5,.9,1.4]:
            ds=np.linspace(-3.8,3.8,25);vals=[six(c,d,f) for d in ds];count+=len(ds)
            gates+=sum(v is None for v in vals)
            for i in range(len(ds)-1):
                if vals[i] is None or vals[i+1] is None or vals[i]*vals[i+1]>=0:continue
                try:root=brentq(lambda d:six(c,d,f),ds[i],ds[i+1],xtol=2e-10)
                except (TypeError,ValueError):continue
                def audited(d0):
                    a=six(c,d0,f,True)
                    return np.nan if a is None else a[0]
                fine=np.linspace(ds[i],ds[i+1],9)
                ff=[audited(d0) for d0 in fine]
                brackets=[(fine[k],fine[k+1]) for k in range(len(fine)-1)
                          if np.isfinite(ff[k]) and np.isfinite(ff[k+1]) and ff[k]*ff[k+1]<=0]
                if not brackets:
                    records.append(dict(c=c,f=f,coarse=root,geometry='independent shooting cut has no bracket'))
                    continue
                aa,bb=min(brackets,key=lambda ab:abs((ab[0]+ab[1])/2-root))
                root=brentq(audited,aa,bb,xtol=3e-15,rtol=1e-15)
                sol=shape_solver(c,root,f)
                if sol is None:
                    records.append(dict(c=c,d=root,f=f,geometry='reciprocal-radius positivity or physical regularity guard'));continue
                rr,get=sol
                if abs(rr)>3e-7:
                    records.append(dict(c=c,d=root,f=f,geometry='independent six-mode audit',det=rr))
                    continue
                words=[geometry(get,A,beta) for A,beta in [(.48,.08),(.52,.10),(.56,.14)]]
                row=dict(c=c,d=root,f=f,six_root=rr,words=words);records.append(row)
                print('TWO_ENDED_DUAL_CARRIER',json.dumps(row,allow_nan=False),flush=True)
        Path('two_end_sector.json').write_text(json.dumps(dict(schedule=mode,tests=count,guarded=gates,records=records),allow_nan=False)+'\n')
    print('ROOT_CENSUS',mode,count,gates,len(records),flush=True)
if __name__=='__main__':main()
