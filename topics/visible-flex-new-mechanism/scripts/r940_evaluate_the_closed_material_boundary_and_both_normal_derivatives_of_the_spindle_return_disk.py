"""Physical input for the changing spindle disk and its periodic negative-curvature seam."""
import json
import os
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss


def deriv(x):
    n=len(x);k=np.fft.fftfreq(n)*n
    return np.fft.ifft(np.fft.fft(x,axis=0)*(1j*k).reshape((n,)+(1,)*(x.ndim-1)),axis=0).real


def angular_curve(theta,layout):
    C,S=np.cos(theta),np.sin(theta)
    t=(C**256+S**256)**(-1/256)
    if layout=='majority':
        v=1.019*t*S
        s=(1.878+.170*np.exp(-(v/.210)**4))*t*C
    elif layout=='barrier':
        v=1.009*t*S
        s=(1.383+.323*np.exp(-(v/.185)**4))*t*C
    else:
        raise ValueError(layout)
    return s,v


def compute_world(a,s,v):
    nodes,weights=leggauss(32)
    w=v[:,None]*(1+nodes[None,:])/2
    z=v/2*(np.sqrt(1-a*a*np.sin(w)**2)@weights)
    H=np.sqrt(1-a*a*np.sin(v)**2)
    c,si=np.cos(s/a),np.sin(s/a)
    ep=np.stack([-si,c,np.zeros(len(s))],axis=1)
    er=np.stack([c,si,np.zeros(len(s))],axis=1)
    ez=np.array([0.,0.,1.])
    ev=(-a*np.sin(v))[:,None]*er+H[:,None]*ez
    P=(a*np.cos(v))[:,None]*er+z[:,None]*ez
    N=H[:,None]*er+(a*np.sin(v))[:,None]*ez
    return P,N,ep,ev,H


def start(a,n,layout):
    theta=np.arange(n)*2*np.pi/n
    s,v=angular_curve(theta,layout)
    P,N,ep,ev,H=compute_world(a,s,v)
    ds,dv=deriv(s),deriv(v)
    sp=np.hypot(np.cos(v)*ds,dv)
    p=np.cos(v)*ds/sp;q=dv/sp
    T=p[:,None]*ep+q[:,None]*ev
    U=q[:,None]*ep-p[:,None]*ev
    cc=np.cos(v)*(deriv(ds)-2*np.tan(v)*ds*dv)
    dd=deriv(dv)+np.sin(v)*np.cos(v)*ds*ds
    k_out=(cc*q-dd*p)/sp**2
    ks=H/(a*np.cos(v));kv=1/ks
    L=ks*p*p+kv*q*q;M=(ks-kv)*p*q
    state=np.column_stack([np.ones(n),-k_out,L,M,P,T,U,N])
    return theta,sp,state


def smooth(x):
    if x<=0:return 0.
    if x>=1:return 1.
    v=1/(1-x)-1/x
    return np.exp(min(v,0.))/(np.exp(min(v,0.))+np.exp(min(-v,0.)))


def curvature(u,w):
    return 1-1.01*smooth(3*u/(2*w))*smooth(3*(2*w-u)/(2*w))


def rhs(a,w,sp,u,b):
    J,H,L,M=b[:,:4].T
    T,U,N=b[:,7:10],b[:,10:13],b[:,13:16]
    K=curvature(u,w);P=(M*M+K*J*J)/L
    dl=lambda x:deriv(x)/sp
    Lu=dl(M)-dl(J)/J*M+H/J*L+J*H*P
    Mu=dl(P)-H*M/J
    scale=lambda v,x:v[:,None]*x
    return np.column_stack([H,-K*J,Lu,Mu,U,-scale(M/J,N),-scale(P,N),scale(M/J,T)+scale(P,U)])


def boundary_input(a,w,n,steps,layout):
    theta,sp,b=start(a,n,layout)
    du=w/steps
    for j in range(steps):
        u=j*du
        f1=rhs(a,w,sp,u,b)
        f2=rhs(a,w,sp,u+du/2,b+du/2*f1)
        f3=rhs(a,w,sp,u+du/2,b+du/2*f2)
        f4=rhs(a,w,sp,u+du,b+du*f3)
        b+=du/6*(f1+2*f2+2*f3+f4)
    J,H,L,M=b[:,:4].T
    X,T,U,N=b[:,4:7],b[:,7:10],b[:,10:13],b[:,13:16]
    P=(M*M+curvature(w,w)*J**2)/L
    dtheta=J[:,None]*sp[:,None]*T
    Xu=U
    Xuu=-P[:,None]*N
    Xut=sp[:,None]*(H[:,None]*T-M[:,None]*N)
    Xtt=deriv(dtheta)
    d0=np.linalg.norm(deriv(X)-dtheta,axis=1).max()
    d1=np.linalg.norm(deriv(U)-Xut,axis=1).max()
    ortho=np.linalg.norm(np.stack([T,U,N],axis=2).transpose(0,2,1)@np.stack([T,U,N],axis=2)-np.eye(3),axis=(1,2)).max()
    return dict(theta=theta,X=X,Xtheta=dtheta,Xu=Xu,Xtt=Xtt,Xut=Xut,Xuu=Xuu,N=N,
                J=J,L=L,M=M,P=P,speed=sp,K=curvature(w,w)),dict(position_angular_residual=d0,
                transverse_angular_residual=d1,frame_error=ortho,J_min=J.min(),L_min=L.min())


def main():
    layout=os.environ.get('LAYOUT','majority');n=int(os.environ.get('SITES','16384'))
    w=float(os.environ.get('WIDTH','.0001'))
    a0=.74 if layout=='majority' else .66
    frames={};report=[]
    for a in np.linspace(1.,a0,5):
        data,price=boundary_input(a,w,n,64,layout)
        for k,v in data.items():frames[f'{len(report)}_{k}']=v[::max(1,n//2048)] if np.ndim(v) else v
        report.append(dict(a=a,**price))
    np.savez_compressed('spindle-cauchy.npz',**frames)
    Path('spindle-cauchy.json').write_text(json.dumps(report,indent=2))
    print('FREE_DISK_INPUT',layout,json.dumps(report),flush=True)


if __name__=='__main__':
    main()
