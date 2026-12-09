"""Measure intrinsic systolic tests for the current spatially nonconformal comparison tensor, without changing its physical parent or its material chart."""
import numpy as np
from flint import ctx,arb
from directed_terminal_point import a as enclosure
from exact_periods import Periods
from scipy.optimize import minimize
from registered_wide_world import gfield


def measure(w):
    r=.263486453;coeff=w.target['deviation'];par=w.gpar
    # This only constructs smooth material loops of specified lattice winding.
    # An upper estimate above the threshold is not a lower bound for a systole.
    n=193;k=np.arange(1,9);s=np.arange(n)/n;phase=2*np.pi*s[:,None]*k
    B=np.c_[np.ones(n),np.sin(phase),np.cos(phase)];dB=np.c_[np.zeros(n),2*np.pi*k*np.cos(phase),-2*np.pi*k*np.sin(phase)]
    # The smallest eigenvalue of each spline coefficient bracket has the simple
    # Gershgorin lower bound below. All entries defining S are binary controls.
    ctx.prec=160
    E=min((1+enclosure(c[i])-abs(enclosure(c[1]))).lower() for c in coeff for i in (0,2))
    v,b=np.split(par['logdensity'],2)
    f=enclosure(w.base.f.A)/(.5*sum(enclosure(j) for j in w.base.f.Z))*(-sum((enclosure(p)**2+enclosure(q)**2).sqrt() for p,q in zip(v,b))).exp()
    S=[[enclosure(k) for k in rr] for rr in par['S']]
    M=[[sum(S[i][k]*S[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    det=M[0][0]*M[1][1]-M[0][1]*M[1][0];mineig=det/(M[0][0]+M[1][1])
    N=2+int(np.ceil(np.sqrt(float((min(M[0][0],M[1][1])/mineig).upper()))))
    shortest=min((M[0][0]*i*i+2*M[0][1]*i*j+M[1][1]*j*j).lower() for i in range(-N,N+1) for j in range(-N,N+1) if i or j)
    global_lower=(f*E*shortest).sqrt() if np.array_equal(par['S'],par['S'].T) else None
    sh=(71,89);yy=np.indices(sh).reshape(2,-1).T/np.array(sh);gt,_=gfield(yy,coeff,par,False)
    J=np.sqrt(np.linalg.det(gt));T=np.pad(np.linalg.cholesky(gt),((0,0),(0,0),(0,1)))
    H=Periods(T.reshape(*sh,2,3)).H;H=(H+H.T)/2;C=np.sqrt(np.linalg.det(H))*np.linalg.inv(H)
    flatval,flatdir=min((np.sqrt(J.mean()*np.array([i,j])@C@np.array([i,j])),[i,j]) for i in range(-8,9) for j in range(-8,9) if i or j)
    answers=[]
    for h in ([1,0],[0,1],[1,1],[1,-1]):
        v=np.array(h);q=np.array([-v[1],v[0]])/np.sum(v*v)
        def fun(flat):
            a=flat.reshape(-1,2);z=s[:,None]*v+B@a;dz=v+dB@a
            G,H=gfield(z,coeff,par,True);g=np.einsum('nij,nj->ni',G,dz)
            speed=np.sqrt(np.sum(g*dz,axis=1))
            grad_z=np.einsum('ni,nkij,nj->nk',dz,H,dz)/(2*speed[:,None])
            J=(B.T@grad_z+dB.T@(g/speed[:,None]))/n
            return np.mean(speed),J.ravel()
        init=np.zeros((len(k)*2+1,2));p=[]
        for u in np.arange(4)/4:
            init[0]=u*q;res=minimize(fun,init.ravel(),jac=True,method='L-BFGS-B',options={'maxiter':95,'ftol':1e-13,'gtol':1e-7})
            p.append((res.fun,res.x.copy()))
        length,a=min(p,key=lambda x:x[0]);t=np.arange(1531)/1531
        ph=2*np.pi*t[:,None]*k;C=np.c_[np.ones(len(t)),np.sin(ph),np.cos(ph)]
        dC=np.c_[np.zeros(len(t)),2*np.pi*k*np.cos(ph),-2*np.pi*k*np.sin(ph)]
        a=a.reshape(-1,2);z=t[:,None]*v+C@a;dz=v+dC@a
        G,_=gfield(z,coeff,par,False);held=np.mean(np.sqrt(np.einsum('ni,nij,nj->n',dz,G,dz)))
        answers.append(dict(winding=h,working_length=float(length),held_length=float(held),to_fenchel_threshold=float(held/(2*np.pi*r)),coefficients=a.tolist()))
    return dict(required_noncontractible_geodesic_length=2*np.pi*r,global_length_lower=str(global_lower),lattice_search=N,measured_area=float(J.mean()),measured_marked_H=H.tolist(),measured_area_modulus_upper=float(flatval),modulus_trial_winding=flatdir,candidates=answers)
