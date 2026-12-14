"""Sample the terminal frame and Cauchy evolution on the physical initial B disk."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.spatial.transform import Rotation
from numba import njit

import coupled as source
from cap import positions
from waist_frame import integrate


def smooth(x):
    a=np.clip(x,0.,1.)
    return a**3*(10.-15.*a+6.*a*a)


def records():
    nq=769
    nr=1401
    q=np.linspace(0,np.pi/2,nq); grid=np.linspace(0.,.078,nr)
    p,X,Y=positions(0,grid,nq,source.load_inputs(),source.raw_layers()[0])
    def angular(v,odd):
        # Each Cartesian component has its true vertical mirror parity.
        signs=np.where(np.array([False,True,False])^odd,-1,1)
        other=np.where(np.array([True,False,False])^odd,-1,1)
        h=np.concatenate([v,v[:,-2:0:-1]*other],axis=1)
        h=np.concatenate([h,h*np.array([-1,-1,1])],axis=1)
        ff=np.fft.rfft(h,axis=1)
        ff*=1j*np.arange(ff.shape[1])[None,:,None]
        return np.fft.irfft(ff,axis=1)[:,:nq]
    XX=np.gradient(X,grid,axis=0,edge_order=2)
    XY=angular(X,False);YY=angular(Y,True)
    dot=lambda u,v:np.einsum('...i,...i->...',u,v)
    n=np.cross(X,Y);det=dot(n,n);n/=np.sqrt(det)[:,:,None]
    E,F,G=dot(X,X),dot(X,Y),dot(Y,Y)
    def pair(H):
        return (G*dot(X,H)-F*dot(Y,H))/det, (E*dot(Y,H)-F*dot(X,H))/det
    cxx,dxx=pair(XX);cxs,dxs=pair(XY);css,dss=pair(YY)
    k0_curv=np.linalg.norm(np.cross(Y[0],YY[0]),axis=-1)/np.linalg.norm(Y[0],axis=-1)**3
    gauss=(dot(XX,n)*dot(YY,n)-dot(XY,n)**2)/det
    valid=np.max(gauss,axis=1)<-.0001
    last=next((i for i in range(nr) if not valid[i]),nr)
    k=np.sqrt(np.maximum(0.,-gauss))
    D=k*np.sqrt(det)
    Dx=np.gradient(D,grid,axis=0,edge_order=2)
    Dq=np.gradient(D,q,axis=1,edge_order=2)
    Dq[:,0]=Dq[:,-1]=0
    print('RAW_B_SECTION',grid[last-1],[(grid[i],gauss[i].min(),gauss[i].max())
         for i in [0,2,12,30,100,300,600,800,1000,1200]],flush=True)
    arcl=cumulative_trapezoid(np.sqrt(G[0]),q,initial=0);ell=arcl[-1]
    s=(np.arange(18000)+.5)*ell/18000
    kval=CubicSpline(arcl,k[0])(s)

    def trace(c0,cwidth,angle_width,low,sign):
        def data(cut):
            high=1/.35
            base=low+(high-low)*smooth((s-cut+angle_width)/(2*angle_width))
            switch=smooth(s/cwidth)
            kap=(1-switch)*(kval/c0)+switch*base
            # Smooth positive part sufficiently far from the turning seams.
            arg=kval-c0*kap
            soft=np.where(arg>.01,arg,np.where(arg>0,.01*smooth(arg/.01)*(arg/.01),0.))
            tau=sign*soft
            return kap,tau
        def frame(cut):
            K,T=data(cut)
            return integrate(K,T,ell/len(s))
        cut=brentq(lambda w:Rotation.from_quat(frame(w)[1]).as_matrix()[1,0],
                    ell-.69,ell-.45,xtol=2e-13)
        w,Q=frame(cut);vel=Rotation.from_quat(Q).as_matrix()[:,0]
        # Rotate the complete curve about e_y, sending the last tangent to -e_x.
        ax=w[0]*vel[0]+w[2]*vel[2]
        kap,tau=data(cut);other=(tau*tau-kval*kval)/kap
        rate=(abs(kap+other)+np.hypot(kap-other,2*tau))/2
        return ax,w[1],rate.max(),cut,kap,tau

    ans=[]
    for const in [-1.,.85,1.,1.15,1.3,1.45]:
        for width in ([.05] if const<0 else [.025,.05]):
            if const<0:
                ax,ay,rate,cut=1.3751324,.8582773,float(k0_curv.max()),0.
                kap=np.interp(s,arcl,k0_curv)
                tau=np.zeros_like(s)
            else:
                ax,ay,rate,cut,kap,tau=trace(const,width,.05,.014,1)
            if const>0 and (rate>=3.05 or ax>.395):
                ans.append(dict(c=const,width=width,axis_x=float(ax),axis_y=float(ay),waist_rate=float(rate)))
                continue
            b=np.interp(arcl,s,kap)*G[0]
            m=-np.interp(arcl,s,tau)*np.sqrt(det[0])
            U=(m+D[0])/b;V=(m-D[0])/b
            # Extend scalars under reflection. m is odd across both stations.
            def odd_extend(a,b):
                return np.r_[a,-b[-2:0:-1]]
            def even(a):
                return np.r_[a,a[-2:0:-1]]
            def odd(a):
                return np.r_[a,-a[-2:0:-1]]
            U,V=odd_extend(U,V),odd_extend(V,U)
            mesh=np.arange(len(U))*q[1]
            maxrate=rate
            stop=0
            worst=0
            first=[]
            for i in range(last-1):
                dt=grid[i+1]-grid[i]
                dis=np.maximum(abs(U),abs(V)).max()
                splits=int(np.ceil(dt*dis/(q[1]*.9)))
                if splits>512:break
                splits=max(1,splits)
                fields=[even(D[i]),even(Dx[i]),odd(Dq[i]),even(dxs[i]),odd(cxs[i]-dss[i]),even(css[i]),odd(dxx[i]),even(cxx[i]-dxs[i]),odd(cxs[i])]
                Ed,Fd,Gd,dd=even(E[i]),odd(F[i]),even(G[i]),even(det[i])
                dd0,u0,s0,pb,pc,pp,gb,gc,gp=fields
                for z in range(splits):
                    gap=U-V
                    if np.min(gap)<.000001:break
                    A=gap/(2*dd0);M=(U+V)/2
                    f=pb+pc*M-pp*U*V
                    g=gb+gc*M-gp*U*V
                    su=g+(u0*A)-(f+s0*A)*U
                    sv=g-(u0*A)-(f-s0*A)*V
                    dz=dt/splits
                    oldU,oldV=U,V
                    U=np.interp(mesh+dz*oldV,mesh,oldU+dz*su,period=np.pi)
                    V=np.interp(mesh+dz*oldU,mesh,oldV+dz*sv,period=np.pi)
                gap=U-V
                if np.min(gap)<=0:break
                B=(2*dd0)/gap;M=(U+V)/2;C=M*B;P=B*U*V
                tr=(Ed*B-2*Fd*C+Gd*P)/dd
                sr=(abs(tr)+np.sqrt(tr*tr+4*dd0*dd0/dd))/2
                maxrate=max(maxrate,float(np.max(sr)))
                worst=int(np.argmax(sr))
                if i<7:first.append([float(grid[i]),float(sr[worst]),float(mesh[worst]),float(U[worst]),float(V[worst])])
                if maxrate>3.04:break
                stop=i+1
            ans.append(dict(c=const,width=width,axis_x=float(ax),axis_y=float(ay),
                      waist_rate=float(rate),cut=cut,first_steps=first,q_at_failure=float(mesh[worst]),first_failed_radius=float(grid[min(stop+1,nr-1)]),
                      traversed=float(grid[stop]),max_absolute_rate=float(maxrate)))
    print('CAP_CONTINUATION',json.dumps(ans),flush=True)
    return ans

if __name__=='__main__':
    Path('cap-continuation.json').write_text(json.dumps(records(),indent=2))
