"""Restrict nearly diametral chords using directional supports of the actual original world hull; evaluate saturation only on proven possible projection intervals."""
from pathlib import Path
from math import isqrt
from fractions import Fraction
import json
import numpy as np
from flint import arb,ctx
from canonical_joint_normal import report
from forward_bounds import I,isum
from adaptive_actual_accepted_diameter import ReturnedEndpoint,Patches
from canonical_joint_normal import material


def bound_hull(p,n):
    frames=np.load(p/'complete-physical-forward-parameter-frames-at-all-newly-validated-torus-times.npz')
    raw=np.load(p/'new-common-density-and-returned-physical-torus-direction.npz')
    base=dict(np.load(p/'forward-coordinates-and-all-composed-physical-endpoint-fields-0.npz'))
    d=json.loads((p/'dense-interpolated-torus-contact-witnesses.json').read_text())
    index=d['index']
    if frames['steps'][index]!=.375:raise ArithmeticError('different original physical input')
    h=np.load(p/'complete-three-eighths-torus-after-actual-compact-world-and-density-steps.npz')
    if np.any(h['physical'][0]):raise ArithmeticError('old initial physical change')
    old=ReturnedEndpoint(frames,raw,base,index,0);plan=Patches(old)
    q=np.indices((n,n)).reshape(2,-1).T
    P=plan.corners(q,n)[:,0];S=plan.Q
    err=(I(plan.err)+isum(I(v) for v in old.hess)/(8*n*n)).h
    return P,S,Fraction.from_float(float(err))+Fraction(1,2**49),old.hess


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);ctx.prec=112
    z=np.load(p/'coupled-nonuniform-world-strains-on-both-registered-torus-endpoints.npz')
    S=2**28;M=1536;qr=2**25
    weights=z['control'][0,0]-z['control'][1,0]
    if np.min(weights)<0:raise ArithmeticError('positive endpoint strains')
    ids=np.flatnonzero(weights);N=np.rint(z['normals'][ids]*qr).astype(np.int64);b=z['levels'][ids];h=z['widths'][ids]
    if np.any(np.sum(N*N,axis=1)>qr*qr) or not np.array_equal(N/qr,z['normals'][ids]):raise ArithmeticError('physical normal bounds')
    c=np.array(weights[ids]);sumc=sum(Fraction.from_float(float(v)) for v in c)
    wc=np.array([int(Fraction.from_float(float(v))*qr) for v in c],np.int64)
    D=Fraction(724255760999517136588851,274877906944000000000000);old=Fraction(526938002097,200000000000)
    L=Fraction(263127,100000)
    node_count=128;P,Q,err,H=bound_hull(p,node_count)
    # min and max on the Euclidean ball around every bilinear world patch.
    R=P@N.T;lo=R.min(axis=0);hi=R.max(axis=0)
    aerr=arb(err.numerator)/err.denominator
    table=np.zeros((len(c),int(D*M)+2),dtype=np.int64)
    for i in range(len(c)):
        left=arb(int(lo[i]))/(Q*qr)-aerr;right=arb(int(hi[i]))/(Q*qr)+aerr
        band=arb(float(h[i]));center=arb(float(b[i]))
        for j in range(1,table.shape[1]):
            ell=arb(j)/M
            if right-left<ell:continue
            q=min((((left+ell-center)/band).tanh()-((left-center)/band).tanh()).lower(),
                  (((right-center)/band).tanh()-((right-ell-center)/band).tanh()).lower())
            exact=ell*band*q;k=max(0,int(float(exact.lower())*S)-1)
            if k and not exact>=arb(k)/S:raise ArithmeticError('truncated projected contribution')
            table[i,j]=k
    hist=[];answer=old
    # A small first grid identifies which direction families can actually host
    # a long chord. Every cell in each final angular cover is independently tested.
    for grid in (32,80,144):
        removed=0;best=None;winner=None;count=0
        # An outward rounded rational upper bound on the projection interpolation error.
        uerr=(err*Q).numerator//(err*Q).denominator+1
        ij=np.indices((grid,grid)).reshape(2,-1).T
        for axis in range(3):
            a1,b1=[j for j in range(3) if j!=axis]
            vec=np.full((len(ij),3),grid,np.int64);vec[:,a1]=2*ij[:,0]+1-grid;vec[:,b1]=2*ij[:,1]+1-grid
            for start in range(0,len(vec),96):
                v=vec[start:start+96];proj=P@v.T
                width=proj.max(axis=0)-proj.min(axis=0)
                # |n_hat dot m_hat|>=sqrt(1-2/grid^2)>=1-2/grid^2.
                # Test using floor/ceil Euclidean length and integer-only arithmetic.
                g=np.sum(v*v,axis=1);sn=2**15
                minnorm=np.array([isqrt(int(k)*sn*sn) for k in g],dtype=np.int64)
                maxnorm=(minnorm+1+sn-1)//sn
                dist=width+2*uerr*maxnorm
                feasible=np.array([int(x)*sn*grid*grid*L.denominator>=L.numerator*Q*int(n)*(grid*grid-2) for x,n in zip(dist,minnorm)],bool)
                removed+=int((~feasible).sum());v=v[feasible]
                if not len(v):continue
                denom=np.array([1+isqrt(int(grid**2+(abs(i)+1)**2+(abs(j)+1)**2)) for i,j in v[:,[a1,b1]]],dtype=np.int64)
                dp=np.maximum(0,abs(v@N.T)-(abs(N[:,a1])+abs(N[:,b1])))
                scale=L*M
                if int(dp.max())*scale.numerator>=2**62:raise ArithmeticError('integer product')
                ix=dp*scale.numerator//(denom[:,None]*qr*scale.denominator)
                g=table[np.arange(len(c)),ix]@wc;bestidx=np.argmin(g);val=int(g[bestidx]);count+=len(v)
                if best is None or val<best:best=val;winner=v[bestidx].tolist()
        if best is None:up=L
        else:
            gain=Fraction(best,qr*S);sq=D*D-(2-sumc)*gain;q=10**12
            up=max(L,Fraction(1+isqrt(sq.numerator*q*q//sq.denominator),q))
        answer=min(answer,up)
        hist.append(dict(resolution=grid,discarded_by_true_hull=removed,possible_directions=count,remaining_worst=winner,diameter=str(up)))
    res=dict(full_directed_initial_diameter_upper=str(answer),display=float(answer),old_upper=str(old),threshold=str(L),
       genuine_forward_samples=len(P),source_pure_second_derivative_bounds=H,projection_interpolation_error=str(err),angular_cover=hist,
       new_working_radius=float(answer/10),ratio_to_previous_certified_cap=float(answer/D))
    report(out,'initial-chord-cone-cut-by-the-complete-physical-base-hull.json',res)
    print('actual directional hull and the five-step physical diameter',res,flush=True)


if __name__=='__main__':main()
