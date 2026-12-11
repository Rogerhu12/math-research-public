"""Certify height separation and initial Euclidean radius of the same explicit polar disk used by the free shoulder."""
import json,hashlib
from pathlib import Path
import numpy as np
from flint import arb,ctx
ctx.prec=180
def cb(n,N):
    v=np.asarray([float((arb.pi()*k/N).cos()) for k in range(2*N)])
    return v[(np.arange(N+1)[:,None]*np.arange(n+1))%(2*N)]
def fb(m,N):
    v=np.asarray([float((2*arb.pi()*k/N).cos()) for k in range(N)])
    w=np.asarray([float((2*arb.pi()*k/N).sin()) for k in range(N)])
    ks=(np.arange(N)[:,None]*np.arange(1,m+1))%N
    out=np.ones((N,2*m+1));out[:,1::2]=v[ks];out[:,2::2]=w[ks];return out
def center_dct(a):
    n=len(a)-1;out=[]
    for k in range(n+1):
        v=arb(0)
        for i in range(n+1):
            w=(arb.pi()*i*k/n).cos()*(2 if k not in (0,n) else 1)/(2*n if i in (0,n) else n)
            fl=float(a[i]);p,q=fl.as_integer_ratio();v+=w*arb(p)/q
        if not v.is_finite():raise ValueError('center')
        out.append(float(v))
    return np.asarray(out)
def main():
    J=np.load('coeff/enclosed-cap-jets.npz');U=J['coeff'][0];err=J['tail'][0]
    data=np.load('source-data/whole-radial-cartesian-cap.npz')['position'];center=data[:,0,0]
    assert U.shape==(3,24,61,97) and center.shape==(25,3) and np.max(err)<.00001
    # In z=1-2y, integrate every retained radial Chebyshev coefficient
    # exactly from z=1. Constants are fixed by the original binary pole.
    V=np.zeros((3,25,62,97));V[:,:24,0]+=.5*U[:,:,0];V[:,:24,1]-=.5*U[:,:,0]
    V[:,:24,0]+=.125*U[:,:,1];V[:,:24,2]-=.125*U[:,:,1]
    for k in range(2,61):
        p=U[:,:,k]/(4*(k+1));m=U[:,:,k]/(4*(k-1))
        V[:,:24,0]+=p-m;V[:,:24,k+1]-=p;V[:,:24,k-1]+=m
    for c in range(3):V[c,:,0,0]+=center_dct(center[:,c])
    raw=np.sum(abs(U),axis=(1,2,3));err=(err+2e-12*(1+raw))*1.00000001
    radius=V.sum(axis=1);R=768;Q=1536
    rr=cb(61,R);qq=fb(48,Q)
    P=np.stack([rr@v@qq.T for v in radius],axis=-1)
    vp=np.sum(abs(radius),axis=(1,2));vr=np.sum(abs(radius)*np.arange(62)[None,:,None],axis=(1,2))
    vrr=np.sum(abs(radius)*(np.arange(62)[None,:,None]**2),axis=(1,2))
    ks=(np.arange(97)+1)//2;vq=np.sum(abs(radius)*ks,axis=(1,2));vqq=np.sum(abs(radius)*ks**2,axis=(1,2))
    # Interpolate the scalar square of the retained vector. Quantities omitted
    # before integration are bounded in position, never differentiated.
    rounderr=2e-12*(1+np.sum(abs(V),axis=(1,2,3)))
    raderr=err+rounderr
    sqerr=np.sum(2*vp*raderr+raderr*raderr)
    iR=2*np.sum(vr*vr+vp*vrr);iQ=2*np.sum(vq*vq+vp*vqq)
    nodes=np.einsum('...c,...c->...',P,P);R2=nodes.max()+(sqerr+(iR*(np.pi/R)**2+iQ*(2*np.pi/Q)**2)/8)*1.000001+1e-11
    Z=np.einsum('trk,r->tk',V[2],(-1.)**np.arange(62));T=192;qt=cb(24,T)@Z@qq.T
    izt=np.sum(abs(Z)*np.arange(25)[:,None]**2);izq=np.sum(abs(Z)*ks**2)
    zmin=qt.min()-(err[2]+rounderr[2]+(izt*(np.pi/T)**2+izq*(2*np.pi/Q)**2)/8)*1.000001-1e-11
    if not np.isfinite([R2,zmin]).all():raise ValueError('nonfinite spatial bound')
    report=dict(initialRadiusUpper=float(np.sqrt(R2)*(1+2e-14)),allRimHeightLower=float(zmin),
                squaredNode=float(nodes.max()),heightNode=float(qt.min()),initialL1=vp.tolist(),
                inputJetRadii=err.tolist(),psi0=center[0].tolist(),cells=[R,Q,T])
    Path('actual-position-radii.json').write_text(json.dumps(report,allow_nan=False))
    print('EXPLICIT_CAP_POSITION',report,flush=True)
if __name__=='__main__':main()
