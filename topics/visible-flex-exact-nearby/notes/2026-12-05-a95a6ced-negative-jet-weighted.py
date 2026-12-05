"""R400 comparison with the exact physical weight (-v)^j on the two characteristics."""
import ctypes,math
from pathlib import Path
import numpy as np
def up(x):return np.abs(x)*(1+3e-12)+1e-280

def lower_profile(rows,parts,F,M,N,step,library):
    R=ctypes.CDLL(str(Path(library).resolve())).astro_rim
    pd=ctypes.POINTER(ctypes.c_double);R.argtypes=[pd,pd,ctypes.c_int,ctypes.c_int,pd];R.restype=ctypes.c_int
    ptr=lambda a:a.ctypes.data_as(pd);F=np.ascontiguousarray(F,float)
    freq=2*np.arange(M+1,dtype=np.longdouble)
    def edge(state):
        state=np.ascontiguousarray(state,np.complex128);out=np.zeros(9)
        if R(ptr(state),ptr(F),M,N,ptr(out)):raise ArithmeticError('anchor rim')
        u,v=state;Wv1=up(2*np.sum(np.abs(v)*freq))
        eps=up(2e-11*(1+2*np.sum(abs(u)+abs(v))))
        return (out[4]-eps-up(math.pi/(2*N)*Wv1))*(1-3e-12)
    nu=np.zeros(len(rows),dtype=np.longdouble)
    for part in parts:
        i0=int(part['rows'][0,0]);n=len(part['rows']);chunk=rows[i0:i0+n]
        h,k=chunk[:,14:18],chunk[:,18:22];A=chunk[:,5];b=chunk[:,6];nmax=chunk[:,2]
        rate=up(chunk[:,11]+A*(h[:,0]*k[:,1]+k[:,0]*h[:,1])+b*k[:,0]*(1+h[:,0]**2+nmax**2*k[:,0]**2))
        thickness=up(step*rate+chunk[:,25])
        l=edge(part['entry']);r=edge(part['exit'])
        # Charge an entire slab and both boundary jumps at the indicated cell.
        forward=up(np.cumsum(thickness,dtype=np.longdouble)*(1+1e-10))
        backward=up(np.cumsum(thickness[::-1],dtype=np.longdouble)[::-1]*(1+1e-10))
        nu[i0:i0+n]=(np.maximum(l-forward,r-backward)-.001)*(1-1e-11)
    if np.min(nu)<=0:raise ArithmeticError('weight lower bound')
    return nu

def compose(rows,header,initial,parts,F,library):
    M,J,N,d=map(int,header[:4]);dt=up(header[4])
    if list(rows[:,0].astype(int))!=list(range(J)):raise ValueError('incomplete weighted comparator')
    nu=lower_profile(rows,parts,F,M,N,dt,library)
    kstart=up(rows[0,18]+.001)
    S=np.r_[initial[0],kstart*initial[1],kstart**2*initial[2],0.,0.].astype(np.longdouble)
    maxima=np.zeros(5,dtype=np.longdouble);switch=None
    for row,mu in zip(rows,nu):
        i=int(row[0]);n0,n1,qmin,qmax,A,b,ns=row[1:8]
        h,k=row[14:18],row[18:22];ru,rv=row[8:11],row[11:14]
        jumps=row[22:28].reshape(2,3)
        if i==J//2:
            switch=S.copy()
            S=np.r_[up(ns*S[:3]),up(S[0]),up(S[1]/mu)]
        early=i<J//2
        if i==0:
            H=k.copy();rr=[]
            for j in range(3):
                f=sum(math.comb(j,l)*k[l]*k[j-l+1] for l in range(j+1))
                g=sum(math.comb(j,l)*math.comb(j-l,m)*k[l]*k[m]*k[j-l-m] for l in range(j+1) for m in range(j-l+1))
                rr.append(A*n1*f+b*(k[j]+n1**2*g))
            rr=up(rr)
        elif early:H=up(h/n0+k);rr=up(ru/n0+rv)
        else:H=up(h+n1*k);rr=up(ru+n1*rv)
        w=A*n1 if early else A;z=n1**2 if early else 1.
        q=max(0.,-qmin if early else qmax)
        mv=up(k[0]+.001);dm=up(n1**2*mv**2)
        def rate(X):
            e0=X[0];e1=up(X[1]/mu);T0=up(H[0]+e0);T1=up(H[1]+e1)
            out=np.zeros(5,dtype=np.longdouble)
            out[0]=q*e0+b*(1+3*z*T0**2)*e0+w*H[1]*e0+rr[0]
            low1=rr[1]+6*b*z*H[1]*T0*e0+w*H[2]*e0
            out[1]=(q+b*(2+3*dm+z*T0**2)+w*H[1])*X[1]+mv*low1
            low2=rr[2]+b*z*(6*H[2]*T0*e0+6*T1**2*e0+12*T0*T1*e1)+w*(H[3]*e0+3*H[2]*e1)
            out[2]=(q+b*(3+4*dm+z*T0**2)+w*(H[1]+e1))*X[2]+mv**2*low2
            if early:return up(out)
            v0,v1=X[3:];M0=h[0]+e0;M1=h[1]+e1;Nv=k[0]+v0
            out[3]=(w*h[1]+b*(1+3*n1*n1*Nv*Nv))*v0+w*X[1]+(w*k[1]+b*k[0]*(2*h[0]+e0))*e0+rv[0]
            out[4]=b*(1+3*n1*n1*Nv*Nv)*v1+w*X[2]/mu+w*h[2]*v0+w*k[2]*e0+b*((2*h[0]+e0)*k[1]*e0+3*n1*n1*(2*k[0]+v0)*k[1]*v0+2*(M0*M1*v0+k[0]*M1*e0+k[0]*h[0]*e1))+rv[1]
            return up(out)
        delta=up(1.015*dt*rate(S))
        for it in range(60):
            Y=up(S+delta)
            if Y[0]>=.001 or not early and Y[3]>=.001:raise ArithmeticError('physical weight bootstrap')
            need=up(dt*rate(Y))
            if np.all(need<=delta):break
            delta=up(1.012*np.maximum(delta,need))
        else:raise ArithmeticError('weighted scalar box')
        S=up(S+need)
        jp=jumps[1] if i==0 else (jumps[0]/n0+jumps[1] if early else jumps[0]+n1*jumps[1])
        S[:3]=up(S[:3]+jp*np.array([1,mv,mv*mv]))
        if not early:S[3:]=up(S[3:]+jumps[1,:2])
        maxima=np.maximum(maxima,up(S/np.array([1,mu,mu*mu,1,1])))
    errors=up(S/np.array([1,nu[-1],nu[-1]**2,1,1]))
    return errors,maxima,dict(minWeight=float(min(nu)),rootWeight=float(nu[-1]),switch=switch.tolist())
