"""Trace true-metric Fermi rays from the entire original B waist, as a numerical screen."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson

import coupled as src
from cap import positions


def angular(v, odd):
    lo=np.where(np.array([False,True,False])^odd,-1,1)
    hi=np.where(np.array([True,False,False])^odd,-1,1)
    half=np.concatenate([v,v[:,-2:0:-1]*hi],axis=1)
    full=np.concatenate([half,half*np.array([-1,-1,1])],axis=1)
    ff=np.fft.rfft(full,axis=1)
    ff*=1j*np.arange(ff.shape[1])[None,:,None]
    return np.fft.irfft(ff,axis=1)[:,:v.shape[1]]


def build(nr,nq,beta=.94,gamma=.98):
    mats=src.load_inputs()
    layers=src.raw_layers()[0]
    q=np.linspace(0,np.pi/2,nq)
    v0=np.column_stack([q,np.zeros_like(q),np.zeros_like(q),np.ones_like(q),np.zeros_like(q)])
    arrays={}; details=[]
    for side,grid in enumerate([np.linspace(0,src.xk[-1],nr+1),np.linspace(src.yk[-1],.56,nr//2+1)]):
        coord=grid if not side else -grid
        p,X,Y=positions(side,grid,nq,mats,layers)
        if side:
            X=-X
            v0[:,1]/=-src.seam[0]
        XX=np.gradient(X,coord,axis=0,edge_order=2)
        XY=angular(X,False);YY=angular(Y,True)
        dot=lambda a,b:np.einsum('...i,...i->...',a,b)
        n=np.cross(X,Y);det=dot(n,n)
        E,F,G=dot(X,X),dot(X,Y),dot(Y,Y)
        def gamma2(A):
            return (G*dot(X,A)-F*dot(Y,A))/det,(E*dot(Y,A)-F*dot(X,A))/det
        ax,bx=gamma2(XX);aq,bq=gamma2(XY);au,bu=gamma2(YY)
        ff=np.stack([E,F,G,-bx,ax-2*bq,2*aq-bu,au],axis=1)
        if not side:
            from scipy.integrate import cumulative_trapezoid
            sq=cumulative_trapezoid(np.sqrt(G[0]),q,initial=0)
            ell=sq[-1]
            eq=2*ell/np.pi
        def evaluate(vec,field):
            ang,w=vec[:,:2].T
            e,f,g,c0,c1,c2,c3=[np.interp(ang,q,row) for row in field]
            return np.column_stack([w,c0+w*(c1+w*(c2+w*c3)),np.sqrt(e+2*f*w+g*w*w)])
        heights=[];angles=[]
        for i in range(len(grid)):
            a=v0[:,0]
            assert np.min(np.diff(a))>0
            heights.append(np.interp(q,a,v0[:,2])*gamma*beta)
            angles.append(np.interp(q,a,sq)*beta)
            if i==len(grid)-1:break
            z=coord[i+1]-coord[i]
            y=v0[:,:3]
            gmid=(ff[i]+ff[i+1])/2
            k1=evaluate(y,ff[i]);k2=evaluate(y+z*k1/2,gmid)
            k3=evaluate(y+z*k2/2,gmid);k4=evaluate(y+z*k3,ff[i+1])
            v0[:,:3]=y+z*(k1+2*k2+2*k3+k4)/6
            v0[0,:2]=[0,0];v0[-1,:2]=[np.pi/2,0]
        # Piecewise affine (h,sigma) on two triangles per coarse rectangle.
        H=np.array(heights)[::4,::2];A=np.array(angles)[::4,::2]
        rx=coord[::4];qy=q[::2]
        assert rx[-1]==coord[-1] and qy[-1]==q[-1]
        arrays.update({str(side)+k:v for k,v in [('h',H),('a',A),('x',rx),('q',qy)]})
        finest=10.
        for ri in range(len(rx)-1):
            dx=rx[ri+1]-rx[ri];dy=qy[1]-qy[0]
            for typ in [0,1]:
                if typ==0:
                    hx=np.diff(H[ri:ri+2,:-1],axis=0)[0]/dx;hy=np.diff(H[ri])/dy
                    sx=np.diff(A[ri:ri+2,:-1],axis=0)[0]/dx;sy=np.diff(A[ri])/dy
                    hmin=np.minimum(np.minimum(H[ri,:-1],H[ri+1,:-1]),H[ri,1:])
                else:
                    hx=(H[ri+1,1:]-H[ri,1:])/dx;hy=np.diff(H[ri+1])/dy
                    sx=(A[ri+1,1:]-A[ri,1:])/dx;sy=np.diff(A[ri+1])/dy
                    hmin=np.minimum(np.minimum(H[ri,1:],H[ri+1,1:]),H[ri+1,:-1])
                c=np.cos(np.minimum(np.pi/2,hmin/(beta*eq)))**2
                for xi in range(5):
                    for yi in range(3):
                        if (typ==0 and xi/4+yi/2>1) or (typ==1 and xi/4+yi/2<1):continue
                        rr=4*ri+xi;qq=np.arange(len(qy)-1)*2+yi
                        e0=E[rr,qq];g0=G[rr,qq]
                        e=(e0-hx*hx-c*sx*sx)/e0
                        g=(g0-hy*hy-c*sy*sy)/g0
                        off=(F[rr,qq]-hx*hy-c*sx*sy)/np.sqrt(e0*g0)
                        price=(e+g-np.hypot(e-g,2*off))/2
                        needed=hmin<beta*ell
                        if np.any(needed):finest=min(finest,float(np.min(price[needed])))
        details.append([float(finest),float(H[-1].min()),float(H[-1].max())])
    arrays['radius']=np.array([beta*eq]);arrays['ell']=np.array([ell])
    np.savez_compressed('B-cap-lipschitz-map.npz',**arrays)
    print('B_CAP_MAP',json.dumps(dict(beta=beta,gamma=gamma,ell=ell,details=details)),flush=True)

if __name__=='__main__':
    build(1200,257)
