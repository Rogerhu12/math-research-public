"""Integrate proposed low-strain world velocities on the observed path, with a scalar nonrigid-speed constraint."""
import numpy as np
from scipy.ndimage import spline_filter
from canonical_normal_response import NormalResponse
from return_jets import invariants


def packsym(S):
    return np.stack([S[...,0,0],np.sqrt(2)*S[...,0,1],S[...,1,1]],axis=-1).ravel()


def candidates(W,z,shape,speed):
    FF=W.reshape(*shape,6,3)
    _,o=invariants(W,shape)
    R=NormalResponse(FF,np.linalg.inv(o.H),o.D)
    x,y=z.reshape(*shape,2).transpose(2,0,1)
    V=[];Q=[];G=R.G;root=np.linalg.inv(np.linalg.cholesky(G))
    def add(v,dg):
        V.append(v.ravel());Q.append(packsym(root@dg@root.swapaxes(-1,-2)))
    for i in range(4):
        for j in range(-3,4):
            if i==0 and j<0:continue
            angle=2*np.pi*(i*x+j*y)
            for h in ([np.cos(angle)] if i==j==0 else [np.cos(angle),np.sin(angle)]):
                dr,v,dv,dg=R.apply(h,True);add(v,dg)
    for j in (0,1):
        v=R.T[...,j,:];dv=R.d2[...,j,:,:]
        a=dv@R.T.swapaxes(-1,-2);add(v,a+a.swapaxes(-1,-2))
    # World translations and rotations carry no intrinsic material rate.
    Wrig=[]
    center=R.X.mean((0,1))
    for axis in np.eye(3):Wrig.append(np.broadcast_to(axis,R.X.shape))
    for axis in np.eye(3):Wrig.append(np.cross(axis,R.X-center))
    rigid=np.stack([v.ravel() for v in Wrig],axis=1);zero=np.zeros_like(G)
    for v in Wrig:add(v,zero)
    data=speed.ravel()
    motion=data-rigid@np.linalg.lstsq(rigid,data,rcond=1e-12)[0]
    A=np.stack(V,axis=1);M=np.stack(Q,axis=1);n=len(z)
    AA=A.T@A/n;MM=M.T@M/n;rhs=A.T@data/n;constraint=A.T@motion/n
    d2=motion@motion/n;out=[];stats=[]
    for weight,fraction in ((.04,.80),(.22,.94)):
        P=MM+weight*AA+1e-9*max(1.,np.diag(MM+weight*AA).max())*np.eye(len(V))
        a=np.linalg.solve(P,weight*rhs)
        if d2>1e-13:
            v=np.linalg.solve(P,constraint);sl=constraint@v
            if sl<1e-12*max(d2,1):raise ArithmeticError(('empirical nonrigid motion control unavailable',sl,d2))
            a+=v*((fraction*d2-constraint@a)/sl)
        predicted=(A@a).reshape(*shape,3)
        out.append(predicted-speed.reshape(*shape,3))
        stats.append([float(np.linalg.norm(M@a)/np.sqrt(n)),float(np.linalg.norm(A@a-data)/np.sqrt(n)),
                      float(d2),float(constraint@a/max(d2,1e-30))])
    return np.array(out),stats


def integrated_velocities(raw,z,ts,shape):
    pos=np.array([W[:,0] for W in raw]);speeds=np.gradient(pos,ts,axis=0,edge_order=2)
    rates=[];stats=[]
    for W,speed in zip(raw,speeds):
        d,r=candidates(W,z,shape,speed);rates.append(d);stats.append(r)
    rates=np.array(rates);disp=np.zeros_like(rates)
    for i in range(1,len(ts)):disp[i]=disp[i-1]+.5*(ts[i]-ts[i-1])*(rates[i]+rates[i-1])
    # Allow the initial surface to move as well. A spatially constant-in-time
    # integration field changes the reference shape and preserves these sampled increments.
    disp-=.5*disp[-1:]
    norms=np.linalg.norm(disp,axis=-1).max(axis=(0,2,3))
    disp/=np.maximum(norms,1e-8)[None,:,None,None,None]
    coeff=np.empty_like(disp)
    for ind in np.ndindex(len(ts),len(norms),3):
        i,j,k=ind
        coeff[i,j,:,:,k]=spline_filter(disp[i,j,:,:,k],order=5,mode='grid-wrap')
    return coeff,dict(selected_rates=stats,world_scalings=norms.tolist())
