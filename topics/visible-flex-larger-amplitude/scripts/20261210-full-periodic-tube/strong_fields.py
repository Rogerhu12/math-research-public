"""A complete marked first variation on the new epsilon=.20 tube.
The meridian is always the physical arclength angle v. The rational angular
basis below is a representation of W, not a reparametrization of its metric.
"""
import json
import os
from pathlib import Path
import numpy as np
from scipy.linalg import lstsq, solve
from periodic_kernel import geometry, RHO

def pole_function(q,p,eps):
    j,c=geometry(q,eps)
    k=c*np.exp(1j*p)+np.conj(c)*np.exp(-1j*p)
    kv=1j*(c*np.exp(1j*p)-np.conj(c)*np.exp(-1j*p))
    return k*(1/RHO-k),kv*(1/RHO-2*k),j

def interp_coeff(q,p,N):
    # Retain the exact analytic parity p(-q)=-conj(p(q)) in the frozen word.
    modes=np.arange(N//2+1)
    ang=2*q[:,None]*modes
    weights=np.full(len(modes),2/N);weights[[0,-1]]=1/N
    x=np.sin(ang).T@p.real*weights;y=np.cos(ang).T@p.imag*weights
    x[[0,-1]]=0
    return x,y

def read_pole(q,coeff):
    x,y=coeff
    modes=np.arange(len(x))
    ang=2*np.asarray(q)[...,None]*modes
    p=np.sin(ang)@x+1j*np.cos(ang)@y
    pq=np.cos(ang)@(2*modes*x)-1j*np.sin(ang)@(2*modes*y)
    return p,pq

def find_pole(N):
    q=np.arange(N)*np.pi/N;ii=np.arange(N)
    delta=ii[:,None]-ii
    with np.errstate(divide='ignore',invalid='ignore'):
        D=(-1.)**delta/np.tan(np.pi*delta/N)
    np.fill_diagonal(D,0)
    hist=[];p=None
    for eps in (.04,.08,.12,.16,.18,.20):
        j,c=geometry(q,eps)
        if p is None:p=-np.angle(c)-1j*np.arccosh(1/(2*RHO*np.abs(c)))
        def residual(x):
            h,hv,j=pole_function(q,x,eps)
            ps=D@x/j
            return ps*ps-h,hv,ps
        rows=[]
        for it in range(14):
            r,hv,ps=residual(p);old=float(np.max(np.abs(r)))
            operator=(2*ps/j)[:,None]*D-np.diag(hv)
            v=solve(operator,-r,assume_a='gen')
            accepted=False
            for back in range(8):
                x=p+v*2**(-back)
                with np.errstate(over='ignore',invalid='ignore'):
                    test=np.max(np.abs(residual(x)[0]))
                if np.isfinite(test) and test<old:p=x;accepted=True;break
            rows.append([old,accepted])
        coeff=interp_coeff(q,p,N)
        test=np.pi*(np.arange(4*N+3)+.37)/(4*N+3)
        val,pq=read_pole(test,coeff);h,hv,j=pole_function(test,val,eps)
        hist.append(dict(eps=eps,iterations=rows,audit=float(np.max(np.abs((pq/j)**2-h))),
                         radius=[float(np.min(np.exp(val.imag))),float(np.max(np.exp(val.imag)))]))
    return coeff,hist

def calc(q,v,k,m,mode,co,eps):
    h=2*eps*np.cos(2*q);hq=-4*eps*np.sin(2*q)
    J,c=geometry(q,eps)
    kvcomplex=c*np.exp(1j*v)
    kr=2*kvcomplex.real;kd=-2*kvcomplex.imag
    H=1-RHO*kr
    if mode=='characteristic':
        p,pq=read_pole(q,co);a=np.exp(p.imag+1j*p.real);aq=a*(pq.imag+1j*pq.real)
    elif mode=='native-root':
        # Radius of the exact H=0 pole, analytic q derivative by the exact formulas.
        Jq=h*hq/J;hqq=-8*eps*np.cos(2*q)
        A=1/J**2;B=hq/J**3;Aq=-2*Jq/J**3;Bq=hqq/J**3-3*hq*Jq/J**4
        P=.5*np.arcsin(2*eps*np.sin(2*q)/np.hypot(1,2*eps));Pq=h/J
        kappa=np.hypot(A,B);kq=(A*Aq+B*Bq)/kappa
        th=P+np.arctan2(B,A);thq=Pq+(A*Bq-B*Aq)/kappa**2
        amp=np.exp(-np.arccosh(1/(RHO*kappa)))
        a=amp*np.exp(1j*th);aq=a*(kq/(kappa*np.sqrt(1-(RHO*kappa)**2))+1j*thq)
    elif mode=='finite':
        a=0j;aq=0j
    else:raise ValueError(mode)
    z=np.exp(1j*v);theta=2*np.angle(z-a)-v
    tv=(1-abs(a)**2)/np.abs(z-a)**2;tq=-2*np.imag(aq/(z-a))
    m1=RHO*h*np.cos(v)/J;m1q=RHO*hq*np.cos(v)/J**3;m1v=-RHO*h*np.sin(v)/J
    m2=RHO/J;m2q=-RHO*h*hq/J**3
    seed=np.r_[m1v/RHO+kd*m1/H+m2q/(J*H),2*(m1q/J-kd*m2)/H]
    cc=np.cos(theta[:,None]*np.arange(m+1));ss=np.sin(theta[:,None]*np.arange(m+1))
    allm=[(cc[:,0],np.zeros_like(v))];uc=[];wc=[]
    for t in range(1,m+1):
        cval=(cc[:,t],-t*ss[:,t]);sval=(ss[:,t],t*cc[:,t])
        allm.extend([cval,sval]);uc.append(sval)
        if t>=2:
            u=t%2;corr=(cc[:,t]-cc[:,u],-t*ss[:,t]+u*ss[:,u]);uc.append(corr);wc.append(corr)
        if t>=3:
            u=1 if t%2 else 2;wc.append((ss[:,t]-t*ss[:,u]/u,t*(cc[:,t]-cc[:,u])))
    qf=[(1.,0.)]
    for l in range(1,k+1):qf.extend([(np.sin(2*l*q),2*l*np.cos(2*l*q)),(np.cos(2*l*q)-1,-2*l*np.sin(2*l*q))])
    mat=[]
    for row,(f,fp) in enumerate(qf):
        for isw in (False,True):
            modes=allm if row else (wc if isw else uc)
            for g,gt in modes:
                v0=f*g;v1=f*gt*tv;s1=(fp*g+f*gt*tq)/J
                mat.append(np.r_[s1/H,2*(kr*v1-kd*v0)/H] if isw else np.r_[v1/RHO+kd*v0/H,2*s1/H])
    return np.asarray(mat).T,seed

def local_case(k,m,mode,co,train,audit):
    eps=.20;Q,V=train
    def stream(Q,V,off,ang):
        v=2*np.pi*(np.arange(V)+ang)/V
        for q in np.pi*(np.arange(Q)+off)/Q:yield calc(q,v,k,m,mode,co,eps)
    data=list(stream(Q,V,.23,.31));A=np.concatenate([p[0] for p in data]);b=-np.concatenate([p[1] for p in data]);del data
    scale=np.linalg.norm(A,axis=0);A/=scale
    x,error,rank,sv=lstsq(A,b,lapack_driver='gelsy',cond=1e-11,overwrite_a=True,overwrite_b=True)
    x/=scale;del A,b
    def measure(Q,V,off,ang):
        val=0.;peak=0.;mixed=0.;long=0.
        for A,b in stream(Q,V,off,ang):
            r=A@x+b;a,bb=r[:V],r[V:]
            val+=float(r@r);peak=max(peak,float(np.max((np.abs(bb)+np.hypot(bb,2*a))/2)))
            mixed=max(mixed,float(np.max(np.abs(a))));long=max(long,float(np.max(np.abs(bb))))
        return dict(rms=np.sqrt(val/(Q*V)),gram_peak=peak,mixed_peak=mixed,long_peak=long)
    return dict(eps=eps,k=k,m=m,mode=mode,unknowns=len(x),rank=int(rank),
                training=list(train),audit_shape=list(audit),train=measure(Q,V,.23,.31),audit=measure(*audit,.43,.17))

if __name__=='__main__':
    out=Path(os.environ.get('GLOBAL_RETURN','strong-fields-return.json'))
    stages=[];co=None
    for N in (24,48,96):
        co,hist=find_pole(N)
        stages.append(dict(N=N,history=hist,coefficients=[co[0].tolist(),co[1].tolist()]))
    rows=[]
    for k,m,training,audit in [(4,6,(25,47),(53,103)),(7,12,(37,73),(79,151)),(10,18,(49,97),(101,201))]:
        for mode in ('finite','native-root','characteristic'):
            row=local_case(k,m,mode,co,training,audit);rows.append(row);print(json.dumps(row),flush=True)
            out.write_text(json.dumps(dict(poles=stages,fields=rows),separators=(',',':'))+'\n')
