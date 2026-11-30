"""Fit and regenerate the marked families of the two rigid spherical domes."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog
from scipy.special import comb

ELL=.5;ANGLE=.05;E=.2;D=.05


def ramp(t,e):
    t=np.asarray(t)
    y=np.minimum(t,1-t)
    value=np.where(y<e,.5*y*y/e,(y-e/2))/(1-e)
    return np.where(t<=.5,value,1-value),np.minimum(y/e,1)/(1-e)


def derivative(x):
    t=np.clip(x,0,1)
    y=np.minimum(t,1-t)
    v=np.minimum(y/E,1)
    vel,dvel=ramp(v,D)
    return vel/(1-E),np.where(y<E,dvel/(E*(1-E))*np.sign(.5-t),0.)


def basis(x,u,degree,modes):
    x,u=np.broadcast_arrays(x,u);x=x.ravel();u=u.ravel()
    p=x**3*(1-x)**3;dp=3*x*x*(1-x)**2*(1-2*x)
    j=np.arange(degree+1)[None,:]
    b=comb(degree,j)*x[:,None]**j*(1-x[:,None])**(degree-j)
    db=np.zeros_like(b)
    for k in range(degree+1):
        if k:db[:,k]+=k*comb(degree,k)*x**(k-1)*(1-x)**(degree-k)
        if k<degree:db[:,k]-=(degree-k)*comb(degree,k)*x**k*(1-x)**(degree-k-1)
    rad=b*p[:,None];rd=dp[:,None]*b+p[:,None]*db
    k=2*np.arange(1,modes+1)[None,:]
    c=np.cos(u[:,None]*k);sn=np.sin(u[:,None]*k)
    def cross(r,v):return np.einsum('nj,nk->njk',r,v).reshape(len(x),-1)
    return x,u,((cross(rad,c),cross(rd,c),cross(rad,-k*sn)),
                (cross(rad,sn),cross(rd,sn),cross(rad,k*c)))


def residual(mesh,co,jacobian=False):
    x,u,(rad,az)=mesh
    n=rad[0].shape[1]
    v=co[:n];z=co[n:]
    A,P,K=[arr@v for arr in rad];H,Q,L=[arr@z for arr in az]
    xp=x+A;up=u+H
    t,t2=derivative(xp)
    w=-ANGLE*t/ELL;wp=-ANGLE*t2/ELL
    w0=-ANGLE*derivative(x)[0]/ELL
    g=1+w0*w0/2
    d=np.exp(2*ELL*A);p=1+P;k=ELL*K;q=Q/ELL;l=1+L
    s=np.sin(up);c=np.cos(up)
    M=1+(w*s)**2
    v0=np.stack([p/np.sqrt(g),k]);v1=np.stack([q/np.sqrt(g),l])
    pairs=((0,0),(0,1),(1,1));J=[];F=[]
    for i,j in pairs:
        e=v0[i]*v0[j];gg=v1[i]*v1[j]
        I=d*(M*e+gg)
        F.append(I-int(i==j))
        if jacobian:
            r0=2*ELL*I+d*(2*w*wp*s*s)*e
            u0=d*2*w*w*s*c*e
            a=np.zeros_like(v0);h=np.zeros_like(v1)
            a[i]+=d*M*v0[j];a[j]+=d*M*v0[i]
            h[i]+=d*v1[j];h[j]+=d*v1[i]
            J.append(np.column_stack([r0[:,None]*rad[0]+(a[0]/np.sqrt(g))[:,None]*rad[1]+(ELL*a[1])[:,None]*rad[2],
                                      u0[:,None]*az[0]+(h[0]/(ELL*np.sqrt(g)))[:,None]*az[1]+h[1,:,None]*az[2]]))
    F=np.stack(F)
    if jacobian:return F,np.stack(J)
    return spectral(F)


def spectral(f):return (abs(f[0]+f[2])+np.hypot(f[0]-f[2],2*f[1]))/2


def elevate(parent,n,m):
    n0=parent['degree'];m0=parent['modes'];mat=np.asarray(parent['coefficients']).reshape(2,n0+1,m0)
    a=np.zeros((2,n0+1,m));a[:,:,:m0]=mat
    while a.shape[1]<n+1:
        k=a.shape[1];x=(np.arange(k+1)/k)[None,:,None];b=np.zeros((2,k+1,m))
        b[:,1:,:]+=x[:,1:,:]*a;b[:,:-1,:]+=(1-x[:,:-1,:])*a;a=b
    return a.ravel()


def save(path,n,m,co):
    data=dict(degree=n,modes=m,coefficients=co.tolist())
    path.write_text(json.dumps(data,sort_keys=True,separators=(',',':'))+'\n')
    return data


def fit(parent,n,m,path,ls_path):
    def grid(r,a,shift):
        x=(np.arange(r)+shift)/(r-1+2*shift)
        v=(np.arange(a)+shift)*np.pi/(2*(a-1+2*shift))
        return basis(x[:,None],v[None,:],n,m)
    train=grid(81,31,0);other=grid(119,54,.38)
    co=np.zeros(2*(n+1)*m) if parent is None else elevate(parent,n,m)
    def score(z):return max(residual(mesh,z).max() for mesh in (train,other))
    val=score(co);history=[]
    for it in range(20):
        f,j=residual(train,co,True);site=spectral(f);take=None;best=val
        for power in (1,4,10,22):
            ww=np.sqrt(.00025+(site/val)**power)[None,:]*np.array([1.,np.sqrt(2),1.])[:,None]
            mat=(j*ww[:,:,None]).reshape(-1,len(co))
            rhs=(ww*f).ravel()
            step=cho_solve(cho_factor(mat.T@mat+3e-8*np.eye(len(co))),-mat.T@rhs)
            for scale in (1,.65,.35,.2,.1,.04,.012):
                z=co+scale*step;v=score(z)
                if v<best-2e-11:best=v;take=z
        if take is None:break
        co=take;val=best;history.append(val)
    save(ls_path,n,m,co)
    spec=importlib.util.spec_from_file_location("pricing",Path(__file__).with_name("3f95_strong_tilted_centers_minimax.py"))
    pricing=importlib.util.module_from_spec(spec);spec.loader.exec_module(pricing)
    for it in range(18):
        base=val;take=None
        sites=[residual(mesh,co,True) for mesh in (train,other)]
        cuts=[]
        for f,j in sites:cuts+=pricing.supports(f,j,None,base,90)
        for inner in range(5):
            mat=np.vstack([a for a,b in cuts]);rhs=np.hstack([b for a,b in cuts])
            scale=np.maximum(np.max(abs(mat),axis=0),.06)
            fit=linprog(np.r_[np.zeros(len(co)),1.],
                  A_ub=np.column_stack([mat/scale,-np.ones(len(rhs))]),b_ub=-rhs,
                  bounds=[(-.6,.6)]*len(co)+[(0,1.1)],method='highs')
            if not fit.success:break
            dz=fit.x[:-1]/scale
            for alpha in (1.,.7,.4,.2,.09,.03,.01,.002):
                z=co+alpha*dz;current=score(z)
                if current<val-1e-10:val=current;take=z
            for f,j in sites:cuts+=pricing.supports(f,j,dz,base,30)
        if take is None:break
        co=take;history.append(val)
    data=save(path,n,m,co)
    print(json.dumps(dict(degree=n,modes=m,steps=len(history),sampled=val,
                          field=hashlib.sha256(path.read_bytes()).hexdigest())),flush=True)
    return data


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('work',type=Path)
    p.add_argument('--capsule',action='store_true');p.add_argument('--max-degree',type=int,default=10)
    o=p.parse_args();o.work.mkdir(exist_ok=True,parents=True)
    if o.capsule:ELL=7/6;ANGLE=21/400
    data=None
    for n,m in [(2,1),(4,2),(7,3),(10,4)]:
        if n>o.max_degree:break
        data=fit(data,n,m,o.work/f'mast-{n}-{m}.json',o.work/f'ls-{n}-{m}.json')
