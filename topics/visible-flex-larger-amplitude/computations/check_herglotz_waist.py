"""Read the full shoulder and compare its curvature integral with the boundary flux."""
import argparse
import json
import numpy as np
from scipy.optimize import brentq
from macro_positive_pair import Front

WORD = [.33,.41,.85,.04,.02,.6,.222,.28,.33138506568702414,.05198342035014162,
        -1.0684703118961953,-.3478123758339191,-.7343621067579982,0,0,0,-.0029629430625899528,2.95]

def data(front, s, state):
    r, _, K = front.jets(s)
    R, V = state[:,:2].T
    X, U, T, N = state[:,2:].reshape(-1,4,3).transpose(1,0,2)
    return r, K*R+V*V/R, V/R, 1/R, -np.sum(X*N,axis=1), np.sum(X*U,axis=1), np.sum(X*T,axis=1)

def bulk(d, shifts):
    r,l,m,n,h,_,_ = d
    terms=[]
    for k in shifts:
        s=lambda x: np.roll(x,-k)
        terms.append(2*np.pi*r*np.mean((h+s(h))*((s(l)-l)*(s(n)-n)-(s(m)-m)**2)))
    return np.array(terms)

def boundary(d, shifts):
    r,_,m,n,_,xu,xt=d
    N=len(n); hats=np.fft.rfft(np.stack((n,m,xu,xt)),axis=1)/N
    nn,mm,xx,tt=hats[:,2::2]
    b=16*np.pi*r*(np.conj(mm)*tt-np.conj(nn)*xx).real
    if N%4==0:b[-1]/=4  # Real Nyquist cosine splits between the continuous +/- modes.
    j=1+np.arange(len(b))
    # Evaluate even trigonometric polynomial divided by sin(alpha)^2 at a fine grid.
    aa=np.linspace(0.,np.pi/2,4097)
    ratios=np.sin(j[:,None]*aa[None,1:])/np.sin(aa[None,1:])
    H=np.r_[b@(j*j), b@(ratios**2)]
    ix=int(np.argmin(H)); sx=2*np.pi*np.array(shifts)/N
    raw=(np.sin(j[:,None]*sx)**2).T@b
    return raw,dict(minNormalized=float(H[ix]),minPhase=float(aa[ix]),
        maxNormalized=float(max(H)),zeroLimit=float(H[0]),quarter=float(H[-1]),
        leadingSufficient=float(b[0]+(b[1:].clip(max=0)@(j[1:]**2))),sixCoefficients=b[:6].tolist())

def main():
    p=argparse.ArgumentParser();p.add_argument('q',type=int);p.add_argument('steps',type=int)
    args=p.parse_args();N=args.q
    f=Front(WORD,N)
    root=brentq(lambda s:f.jets(s)[2],f.edge-f.tail,f.edge)
    stops=[f.edge-.4*(f.edge-root),f.edge-.16*(f.edge-root)]
    shifts=[1,N//64,N//32,N//16,N//8,N//4]
    integ=np.zeros(len(shifts));s0=0.;y=f.ini.copy()
    for stop in stops:
        steps=int(np.ceil((stop-s0)*args.steps/.30));dt=(stop-s0)/steps
        v=bulk(data(f,s0,y),shifts)
        for i in range(steps):
            s=s0+i*dt;a=f.field(s,y);b=f.field(s+dt/2,y+dt*a/2)
            c=f.field(s+dt/2,y+dt*b/2);d=f.field(s+dt,y+dt*c)
            y+=dt*(a+2*b+2*c+d)/6
            v1=bulk(data(f,s+dt,y),shifts);integ+=dt*(v+v1)/2;v=v1
        s0=stop; raw,summary=boundary(data(f,stop,y),shifts)
        print(json.dumps(dict(nq=N,targetSteps=args.steps,s=stop,root=root,shifts=shifts,raw=raw.tolist(),
            bulk=integ.tolist(),maxDifference=float(max(abs(integ-raw))),audit=f.audit(stop,y),**summary)),flush=True)

if __name__=='__main__':main()
