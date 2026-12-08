"""Certify the identity error for any two binary64 five-node Hermite selectors."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from r596_full_physical_trial_load import NAMES,HASH


def run(folder):
    rows=json.loads(next(folder.rglob('directional-head.json')).read_text())
    t=np.array(rows['grid']);n=len(t)-1;anchor=rows['anchor']
    y=[]
    for gh,name in zip(HASH,NAMES):
        data=next(folder.rglob(name+'.bin')).read_bytes()
        assert hashlib.sha256(data).hexdigest()==gh
        y.append(np.frombuffer(data,'<f8')[:-2].reshape(n+1,47))
    y=np.stack(y,axis=-1)
    ed=np.zeros((n,2,47,5));eq=np.zeros_like(ed)
    maxcond=0.
    for l,r in ((0,anchor),(anchor,n)):
        for start in range(l,r+1,200):
            k=np.arange(start,min(start+200,r+1));p=5
            idx=np.maximum(l,np.minimum(k-2,r-4))[:,None]+np.arange(p)
            z=t[idx]-t[k,None];hh=np.max(abs(z),axis=1)
            X=z/hh[:,None];A=np.stack([X**i for i in range(p)],axis=1)
            inv=np.linalg.inv(A);ab=np.abs
            R=np.eye(p)-np.matmul(A,inv);rad=2e-14*np.matmul(ab(A),ab(inv))+1e-175
            rn=np.max(np.sum(ab(R)+rad,axis=2),axis=1)*(1+1e-12)
            rnt=np.max(np.sum(ab(R)+rad,axis=1),axis=1)*(1+1e-12)
            assert np.all(rn<.01) and np.all(rnt<.01)
            invN=np.max(np.sum(ab(inv),axis=2),axis=1)*(1+1e-12)/(1-rn)
            invNT=np.max(np.sum(ab(inv),axis=1),axis=1)*(1+1e-12)/(1-rnt)
            maxcond=max(maxcond,float(invN.max()))
            yy=y[idx].reshape(len(k),p,-1)
            # Coefficients of the quartic interpolating the actual 235
            # scalar values. Only the backward defect of the *weights*
            # for the nonconstant four coefficients pays the growth bound.
            IT=np.transpose(inv,(0,2,1));AT=np.transpose(A,(0,2,1))
            coef=IT@yy
            defect=np.max(ab(yy-AT@coef)+2e-14*((ab(AT)@ab(coef))+ab(yy))+1e-165,axis=1)
            coefferr=defect*invNT[:,None]*(1+2e-12)
            coeff=ab(coef)+coefferr[:,None,:]
            cov=1.0e-14*coeff[:,0]+6.0e-13*np.sum(coeff[:,1:],axis=1)
            for side,key in ((1,ed),(2,eq)):
                rhs=np.zeros(p);rhs[side]=1
                wc=inv[:,:,side]
                rr=ab(rhs-(A@wc[:,:,None])[:,:,0])+2e-14*(ab(A)@ab(wc[:,:,None]))[:,:,0]+1e-180
                wexact=np.sum(ab(wc),axis=1)+5*invN*np.max(rr,axis=1)
                zeta=5*6e-13*invN
                assert np.all(zeta<.25)
                wsolve=wexact/(1-zeta)*(1+2e-12)
                # Includes both solvers, two final dot products and two
                # normalizations of the binary right-hand sides.
                e=2.000000001*(cov+4e-15*np.max(ab(yy),axis=1))*wsolve[:,None]
                e=e.reshape(len(k),47,5)*(1 if side==1 else 2)/hh[:,None,None]**side
                take=k<r
                key[k[take],0]=e[take]
                take=k>l
                key[k[take]-1,1]=e[take]
    for v in (ed,eq):
        z=(v[anchor-1,1]+v[anchor,0])*.500000000001
        # Rounding of the two selected arithmetic means is included by
        # the dot-product padding, separately for the two sides.
        v[anchor-1,1]=z;v[anchor,0]=z
    h=np.diff(t)[:,None,None]
    # Actual extrema of the two Hermite first derivative basis functions
    # are bounded by one in value and two after differentiation; for the
    # second derivative endpoint shape x²(1−x)³/2, both bounds are one.
    d=ed[:,0]+ed[:,1];q=eq[:,0]+eq[:,1]
    ve=h*d+h*h*q;te=2*d+h*q
    nu=np.r_[1.,np.full(46,.5)][None,:,None];j=3*np.arange(47)[None,:,None]
    def ang(a):return np.sqrt(np.sum(nu*a*a,axis=1))*(1+2e-12)+1e-160
    vp,vt,va=ang(ve),ang(te),ang(j*ve)
    energy=np.sum(h[:,0]*(vp*vp+vt*vt+va*va),axis=0)
    weak=np.sum(h[:,0]*(4*(vt+va)+64*vp)**2,axis=0)
    print('R596_FIVE_STENCIL_COMPARISON',json.dumps(dict(state=rows['state'],maxInverse=maxcond,
          energies=(np.sqrt(energy)*(1+5e-11)+1e-110).tolist(),weak=(np.sqrt(weak)*(1+5e-11)+1e-110).tolist())),flush=True)

if __name__=='__main__':run(Path(sys.argv[1]))
