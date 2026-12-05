"""Compose all verified slab upper bounds and the R400 five scalar inequalities."""
import argparse,json,math
from pathlib import Path
import numpy as np
from scipy.fft import irfft
from importlib.util import spec_from_file_location,module_from_spec
here=Path(__file__).parent
p=here/'2026-12-05-a95a6ced-negative-jet-slab-check.py'
s=spec_from_file_location('audit',p);audit=module_from_spec(s);s.loader.exec_module(audit)
up=audit.up

def rhs(x,H,h,k,rr,rv,q,w,b,n,early):
    y=x[:3];z=n*n if early else 1.;T=H[:3]+y;out=np.zeros(5)
    for j in range(3):
        c=sum(math.comb(j,i)*math.comb(j-i,l)*y[i]*T[l]*T[j-i-l] for i in range(j+1) for l in range(j-i+1))
        transport=sum(math.comb(j,l)*T[l]*y[j-l+1] for l in range(1,j+1))+sum(math.comb(j,l)*y[l]*H[j-l+1] for l in range(j+1))
        out[j]=q*y[j]+b*(y[j]+3*z*c)+w*transport+rr[j]
    if early:return up(out)
    u0,u1,u2=y;v0,v1=x[3:]
    N=k[0]+v0;M0=h[0]+u0;M1=h[1]+u1
    out[3]=(w*h[1]+b*(1+3*n*n*N*N))*v0+w*N*u1+(w*k[1]+b*k[0]*(2*h[0]+u0))*u0+rv[0]
    out[4]=b*(1+3*n*n*N*N)*v1+w*N*u2+w*h[2]*v0+w*k[2]*u0+b*((2*h[0]+u0)*k[1]*u0+3*n*n*(2*k[0]+v0)*k[1]*v0+2*(M0*M1*v0+k[0]*M1*u0+k[0]*h[0]*u1))+rv[1]
    return up(out)

def start_forcing(n,A,b,k):
    # Initial state u=0, v a fixed angular polynomial; first physical r_u/n
    # is A*n times the angular jets of v*v_theta.
    r=[]
    for j in range(3):
        flux=sum(math.comb(j,i)*k[i]*k[j-i+1] for i in range(j+1))
        cubic=sum(math.comb(j,i)*math.comb(j-i,l)*k[i]*k[l]*k[j-i-l] for i in range(j+1) for l in range(j-i+1))
        r.append(A*n*flux+b*(k[j]+n*n*cubic))
    return up(r)

def compose(rows,header,initial,whole=True):
    M,J,N,d=map(int,header[:4]);dt=up(header[4])
    X=np.zeros(5);X[:3]=initial;maxE=X.copy()
    if whole and [int(i) for i in rows[:,0]]!=list(range(J)):raise ValueError('missing or duplicate slab')
    for row in rows:
        i=int(row[0]);n0,n1,qmin,qmax,A,b,ns=row[1:8]
        R=row[8:14].reshape(2,3);H0,H1=row[14:22].reshape(2,4);jump=row[22:28].reshape(2,3)
        if i==J//2:X=np.r_[up(ns*X[:3]),X[:2]]
        early=i<J//2
        if i==0:H=H1.copy();rr=start_forcing(n1,A,b,H1)
        elif early:H=up(H0/n0+H1);rr=up(R[0]/n0+R[1])
        else:H=up(H0+n1*H1);rr=up(R[0]+n1*R[1])
        rate=lambda x:rhs(x,H,H0,H1,rr,R[1],max(0,-qmin if early else qmax),A*(n1 if early else 1),b,n1,early)
        # A positive constant box is a supersolution for the integral
        # comparison over a single interval if in+dt*rate(box)<=box.
        delta=up(1.015*dt*rate(X))
        for _ in range(60):
            Y=up(X+delta);needed=up(dt*rate(Y))
            if np.all(needed<=delta):break
            delta=up(1.012*np.maximum(delta,needed))
            if np.max(delta)>1e8:raise ArithmeticError('tube overflow at '+str(i))
        else:raise ArithmeticError('time box failed at '+str(i))
        X=up(X+needed)
        # The actual transformed error uses n at the right endpoint;
        # its lower and upper values are enclosed by [n0,n1] on the slab.
        if i!=J-1:
            if early:
                if i==0:X[:3]+=jump[1]
                else:X[:3]=up(X[:3]+jump[0]/n0+jump[1])
            else:X[:3]=up(X[:3]+jump[0]+n1*jump[1]);X[3:]=up(X[3:]+jump[1,:2])
        else:
            # Bound against the exact dyadic next state that the rim program reads.
            X[:3]=up(X[:3]+jump[0]+n1*jump[1]);X[3:]=up(X[3:]+jump[1,:2])
        maxE=np.maximum(maxE,X)
    return X,maxE

if __name__=='__main__':
    p=argparse.ArgumentParser(__doc__);p.add_argument('input');p.add_argument('parts',nargs='+');a=p.parse_args()
    M,J,N,d,h,r,re,fe,rho,F,raw=audit.read(a.input);fj=audit.W(F,3)+fe
    initial=audit.mat(re,.65,fj)[:3]
    data=[np.load(p0) for p0 in a.parts];rows=np.vstack([p0['rows'] for p0 in data])
    rows=rows[np.argsort(rows[:,0])]
    X,m=compose(rows,data[0]['header'],initial)
    print(json.dumps(dict(M=M,J=J,allSlabs=len(rows),physicalInitial=initial.tolist(),finalErrors=X.tolist(),maxima=m.tolist()),default=float))
