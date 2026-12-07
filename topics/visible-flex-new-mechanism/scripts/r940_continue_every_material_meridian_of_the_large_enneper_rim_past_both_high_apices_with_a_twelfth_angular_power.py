"""Build an all-angle Enneper continuation in the actual seam frames and price its six spatial traces."""
from pathlib import Path
import json
import numpy as np
from scipy.spatial import ConvexHull,cKDTree,distance
from numpy.polynomial.legendre import leggauss
from rods import hard,cap,rot

q=23/20
r=.49
R=.510
switch=.44
width=.10
soft=.018
late=1.75

def positive_step(x):
    x=np.clip(x,0,1)
    return x**3*(10-15*x+6*x*x)

def step_integral(t,h):
    z=np.clip(t/h,0,1)
    return (np.maximum(0,t-h)+h*z**4*(2.5-3*z+z*z))

def seam(u):
    w=1+q*q
    ct,st=np.cos(u),np.sin(u)
    ct3,st3=np.cos(3*u),np.sin(3*u)
    c,cu,cuu=np.cos(2*u),-2*np.sin(2*u),-4*np.cos(2*u)
    p3=q**3/3
    xx=np.stack
    C=xx((q*ct-p3*ct3,q*st+p3*st3,q*q*c),-1)
    Cu=xx((-q*st+3*p3*st3,q*ct+3*p3*ct3,q*q*cu),-1)
    Cuu=xx((-q*ct+9*p3*ct3,-q*st-9*p3*st3,q*q*cuu),-1)
    T=xx((ct-q*q*ct3,st+q*q*st3,2*q*c),-1)/w
    Tu=xx((-st+3*q*q*st3,ct+3*q*q*ct3,2*q*cu),-1)/w
    Tuu=xx((-ct+9*q*q*ct3,-st-9*q*q*st3,2*q*cuu),-1)/w
    N=xx((-2*q*ct,2*q*st,np.full(len(u),1-q*q)),-1)/w
    Nu=xx((2*q*st,2*q*ct,0*u),-1)/w
    Nuu=xx((2*q*ct,-2*q*st,0*u),-1)/w
    return C,Cu,Cuu,T,Tu,Tuu,N,Nu,Nuu

def all_fields(s,u,order):
    w=1+q*q
    c,cu,cuu=np.cos(2*u),-2*np.sin(2*u),-4*np.cos(2*u)
    d=(1-c)/2
    v=d**6
    vu=-3*d**5*cu
    vuu=7.5*d**4*cu**2-3*d**5*cuu
    C,Cu,Cuu,T,Tu,Tuu,N,Nu,Nuu=seam(u)
    def angle(t):
        t=np.asarray(t)[...,None]
        b=step_integral(t,soft);j=step_integral(t-switch,width)
        g=2*(t-b)/w**2
        k=2*b/R-(late+1/R)*j
        phi=g*c+k*v-b/R
        pu=g*cu+k*vu;puu=g*cuu+k*vuu
        cp,sp=np.cos(phi),np.sin(phi)
        return np.stack((cp,sp,-sp*pu,cp*pu,-cp*pu**2-sp*puu,-sp*pu**2+cp*puu),axis=-2)
    z,weights=leggauss(order)
    raw=[]
    for y in s:
        knots=sorted({0.,float(y),*[x for x in (soft,switch,switch+width) if x<y]})
        integrals=np.zeros((6,len(u)))
        for left,right in zip(knots,knots[1:]):
            x=(left+right+(right-left)*z)/2
            integrals+=np.einsum('n,nij->ij',weights,angle(x))*(right-left)/2
        A,B,Au,Bu,Auu,Buu=integrals[...,None]
        a,b,au,bu=angle(y)[:4,:,None]
        k=(2*(1-positive_step(y/soft))*c/w**2 + positive_step(y/soft)*(2*v-1)/R - (late+1/R)*positive_step((y-switch)/width)*v)[:,None]
        raw.append(np.stack((C+A*T+B*N,a*T+b*N,Cu+Au*T+Bu*N+A*Tu+B*Nu,
                k*(-b*T+a*N),au*T+bu*N+a*Tu+b*Nu,Cuu+Auu*T+Buu*N+2*Au*Tu+2*Bu*Nu+A*Tuu+B*Nuu),axis=1))
    W=np.array(raw);X,Xs,Xu,Xss,Xsu,Xuu=np.moveaxis(W,2,0)
    cp=np.cross(Xs,Xu);area=np.linalg.norm(cp,axis=-1);normal=cp/area[...,None]
    dot=lambda x,y:np.einsum('...i,...i->...',x,y)
    E,F,G=dot(Xs,Xs),dot(Xs,Xu),dot(Xu,Xu)
    n,m,l=dot(normal,Xss),dot(normal,Xsu),dot(normal,Xuu)
    mean=(n*G-2*m*F+l*E)/(2*area**2)
    spread=np.sqrt(np.maximum(0,mean**2-(n*l-m*m)/area**2))
    return W,normal,area,np.stack((mean-spread,mean+spread),axis=-1),np.stack((E,F,G),axis=-1)

def diameter(C):
    I=ConvexHull(C).vertices
    CC=C[I]
    best=0;where=(0,0)
    for i in range(0,len(CC),80):
        ds=distance.cdist(CC[i:i+80],CC,'sqeuclidean');k,l=np.unravel_index(np.argmax(ds),ds.shape)
        if ds[k,l]>best:best=ds[k,l];where=(int(I[i+k]),int(I[l]))
    return float(np.sqrt(best)+2*r),where

def clouds(s,u,W,N,nr,pose):
    pp,tt=np.meshgrid(np.linspace(0,q,nr),u,indexing='ij')
    X0,N0=hard(tt.ravel(),pp.ravel())
    Q,NQ,L,e=cap(pose,len(u))
    X=np.concatenate((W[:,:,0].reshape(-1,3),X0,Q));nn=np.concatenate((N.reshape(-1,3),N0,NQ))
    cc,dd=X-r*nn,X+r*nn
    stats={'split':[len(s)*len(u),len(X0),len(Q)],'center_diameter':diameter(cc)}
    for key,A,B,lim in [('outside',dd,X,r),('inside',cc,X,r),('opposite',dd,cc,2*r)]:
        dist,ids=cKDTree(B).query(A);i=int(np.argmin(dist));stats[key]=[float(lim-dist[i]),i,int(ids[i])]
    return stats

def required_dynamic(s,u,W,pose):
    pp,tt=np.meshgrid(np.linspace(0,q,29),u,indexing='ij')
    p=pp.ravel();t=tt.ravel();z=p*np.exp(1j*t);X0,_=hard(t,p);Q,unused,L,e=cap(pose,len(u));H=np.vstack((X0,Q))
    worst=[-1.,0,0,0];sigma=np.sqrt((1-1.e-6)/(1+1.e-6))
    for j,ang in enumerate(u):
        h=q*np.exp(1j*ang);d=h-z;a=(h+z)/2;d2=np.abs(d)**2
        B=np.sqrt(d2*(1+d2/6+2*abs(a)**2+abs(a*a+d*d/12)**2))
        low=np.zeros(len(Q))
        for tau in np.linspace(0,np.pi/4,65):
            v=hard(ang+tau,q)[0]
            low=np.maximum(low,np.linalg.norm(Q-(L+rot(v-L,e,-tau)),axis=1))
        B=np.r_[B,low]
        ds=distance.cdist(W[:,j,0],H)
        gap=2*r*np.sin(np.clip((sigma*B[None,:]-s[:,None])/(2*r),0,np.pi/2))-ds
        i,k=np.unravel_index(np.argmax(gap),gap.shape)
        if gap[i,k]>worst[0]:worst=[float(gap[i,k]),int(i),j,int(k)]
    return worst

def main():
    out=Path('out');out.mkdir(exist_ok=True)
    for tag,nu,ns,nr,order in [('work',96,49,21,12),('held',384,113,57,18)]:
        s=np.unique(np.r_[np.linspace(0,.90,ns),soft,switch,switch+width])
        u=2*np.pi*np.arange(nu)/nu
        W,N,J,K,G=all_fields(s,u,order)
        h=(len(s)-1,0);W0,N0=hard(u,np.full_like(u,q))
        stats={'max_k':float(abs(K).max()),'worst_k':list(map(int,np.unravel_index(np.argmax(abs(K)),K.shape))),
            'min_area':float(J.min()),'high_end_Tz':float(W[h][1,2]),'max_high_height':float(W[:,0,0,2].max()),
            'hard_X_err':float(abs(W[0,:,0]-W0).max()),'hard_N_err':float(abs(N[0]-N0).max()),
            'gram_range':[[float(a.min()),float(a.max())] for a in np.moveaxis(G,2,0)]}
        for pose in (0,1,2):
            stats['pose'+str(pose)]=clouds(s,u,W,N,nr,pose)
            step=max(1,nu//96)
            stats['pose'+str(pose)]['dynamic']=required_dynamic(s[::2],u[::step],W[::2,::step],pose)
        np.savez_compressed(out/('entire-new-annulus-'+tag+'.npz'),s=s,u=u,six=W,N=N,area=J,k=K,gram=G)
        (out/('entire-new-annulus-'+tag+'.json')).write_text(json.dumps(stats,indent=1))
        print('ENTIRE_RING',tag,json.dumps(stats),flush=True)
if __name__=='__main__':main()
