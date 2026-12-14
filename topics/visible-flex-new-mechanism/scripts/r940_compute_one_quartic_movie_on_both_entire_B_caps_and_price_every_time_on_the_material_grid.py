"""A single complete-sphere quartic through the three archived B placements."""
import io
import json
import zipfile
from math import comb
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve
import bend
import full
import focus
import released
import richer


def card(t):
    return np.array([(1-t)*(1-2*t),4*t*(1-t),t*(2*t-1)])


def modes(t):
    f=4*t*(1-t)*(1-2*t)
    return np.array([f,f*(2*t-1)])


def unpack(a):
    x,b,y=a.T
    return np.stack([x,b/np.sqrt(2),b/np.sqrt(2),y],axis=1).reshape(-1,2,2)


def symmetric(a):
    return np.stack([a[:,0,0], np.sqrt(2)*a[:,0,1],a[:,1,1]],axis=1)


def orthonormalize(C,F):
    return np.einsum('nij,jhn...->ihn...',C,F,optimize=True)


def norm(a):
    x,y,z=a.T
    return .5*(abs(x+z)+np.sqrt((x-z)**2+2*y*y))


def prepare(grid,nq,material,spaces,weights):
    data=released.datasets(grid,nq,material,[0.,.5,1.])
    b0,b1=[full.basis(space,data[0]) for space in spaces]
    jets=np.array([full.jets(d,b0,b1,w) for d,w in zip(data,weights)])
    areas=data[0]['area'].ravel()
    G=released.grams(jets[0])
    norms=[];bases=[]
    for side in range(2):
        C=np.linalg.inv(np.linalg.cholesky(unpack(G[side])))
        norms.append(np.array([orthonormalize(C,f[side]) for f in jets]))
        bases.append(orthonormalize(C,b0))
    return dict(norms=norms,bases=bases,areas=areas,jets=jets,raw=b0,data=data[0])


def initial_frame(t,fields):
    return np.tensordot(card(t),fields,axes=1)


def measure(D,co,t):
    out=[]
    for Fs,B in zip(D['norms'],D['bases']):
        F=initial_frame(t,Fs)+np.tensordot(B,modes(t)@co,axes=1)
        g=released.grams([F])[0]
        g[:,[0,2]]-=1
        out.append(g)
    return out


def bernstein(D,co):
    # Degree 4 in position, degree 8 in each Gram. Subdivide and use convexity
    # of the symmetric spectral norm. Native calculation uses floating point.
    n=8
    u=np.linspace(0.,1.,n+1)
    H=np.stack([comb(n,i)*u**i*(1-u)**(n-i) for i in range(n+1)],axis=1)
    inverse=np.linalg.inv(H)
    upper=lower=0.;where=None
    for j in range(16):
        values=np.array([measure(D,co,(j+x)/16) for x in u])
        controls=(inverse @ values.reshape(n+1,-1)).reshape(values.shape)
        argmax=float(norm(controls.reshape(-1,3)).max())
        hi=np.unravel_index(norm(values.reshape(-1,3)).argmax(),values.shape[:-1])
        val=float(norm(values[hi[0],hi[1]])[hi[2]])
        if val>lower:
            lower=val
            nr,nq=D['data']['nx'].shape
            where=[float((j+u[hi[0]])/16),int(hi[1]),float(D['data']['d'][hi[2]//nq]),float(D['data']['q'][hi[2]%nq])]
        upper=max(upper,argmax)
    return dict(sampled_time=lower,space_sampled_temporal_bernstein=upper,where=where)


def fit(D,co):
    n=co.shape[1]
    # Train at six distinct interior times. The whole interval is priced
    # separately, including the archived end and middle positions.
    stations=(.085,.20,.345,.655,.80,.915)
    def objective(w,derivative):
        value=0.;A=np.zeros((2*n,2*n));rhs=np.zeros(2*n)
        for t in stations:
            phi=modes(t)
            for fields,B in zip(D['norms'],D['bases']):
                F=initial_frame(t,fields)+np.tensordot(B,phi@w,axes=1)
                err=released.grams([F])[0]
                err[:,[0,2]]-=1
                # Exact objective with smooth fourth-order Frobenius tail.
                coeff=D['areas'];sq=np.sum(err**2,axis=1)
                value+=np.dot(coeff,sq+sq**2/(2*.012**2))
                if derivative:
                    wt=np.sqrt(coeff*(1+sq/.012**2))
                    L=(full.jacobian(B,F)*wt[:,None,None]).reshape(-1,n)
                    b=(err*wt[:,None]).ravel()
                    A+=np.kron(np.outer(phi,phi),L.T@L)
                    rhs-=np.outer(phi,L.T@b).ravel()
        return value,A,rhs
    damping=1.e-4
    for it in range(16):
        val,A,rhs=objective(co,True)
        diag=np.maximum(np.diag(A),1e-7)
        cf=cho_factor(A+np.diag(damping*diag))
        direction=cho_solve(cf,rhs).reshape(co.shape)
        for alpha in (1.,.5,.25,.125,.0625,.03125):
            cand=co+alpha*direction
            if objective(cand,False)[0] < val*(1-1e-10):
                co=cand;damping=max(1e-9,.4*damping)
                break
        else:
            damping*=7
            if damping>.1:break
        if it%4==0:print('B_QUARTIC_STEP',it,val,flush=True)
    return co


def focal(D,co):
    B=D['raw'];mat=D['data']
    times=np.linspace(0.,1.,33)
    peaks=[]
    for t in times:
        values=[]
        for side in range(2):
            f=initial_frame(t,D['jets'][:,side])+np.tensordot(B,modes(t)@co,axes=1)
            acc=focus.second(mat,f[:,:,:,None])[...,0]
            values.append(focus.focal_rows(f,acc,None,None,3.,3.)[-1])
        peaks.append(max(values))
    j=int(np.argmax(peaks))
    return dict(peak=peaks[j],time=times[j],three=[peaks[0],peaks[16],peaks[32]])


def main():
    with zipfile.ZipFile('prior.zip') as z:
        with np.load(io.BytesIO(z.read('B-common-diameter-rails.npz'))) as f:
            w=f['w'];nr=int(f['nr']);m=int(f['modes'])
    mat=bend.source.load_inputs()
    material=[(mat,a) for a in bend.source.raw_layers()]
    S=[richer.EnrichedSpace(nr,m,False,mat),bend.Space(nr,m,True)]
    training=prepare(42,27,material,S,w)
    co=np.zeros((2,S[0].size))
    co=fit(training,co)
    del training
    hold=prepare(76,51,material,S,w)
    records={}
    for name,z in [('interpolation',np.zeros_like(co)),('corrected',co)]:
        records[name]=dict(metric=bernstein(hold,z),curvature=focal(hold,z))
        print('B_FULL_QUARTIC',name,json.dumps(records[name]),flush=True)
    np.savez_compressed('B-full-quartic.npz',time_correction=co,archived=w,nr=nr,modes=m)
    Path('B-full-quartic.json').write_text(json.dumps(records,indent=2))


if __name__=='__main__':
    main()
