"""Directed endpoint Wronskian and whole opposite-trial testing norm."""
import argparse
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,root_table
from r508_material_taylor import Taylor
from r508_material_field import scalar_fields
from verified_material_wave_panels import ScalarAngular,WaveAngular

def outward(x):
    return float(np.nextafter(x,np.inf))

def full_trial_norm(T, roots):
    a=T.rows[:-1,1:].reshape((-1,4,T.m+1))
    b=T.rows[1:,1:].reshape((-1,4,T.m+1))
    maxima=np.zeros(2)
    for j in range(0,len(a),512):
        sub=slice(j,j+512);d=Ball(T.time[1:][sub,None])-Ball(T.time[:-1][sub,None])
        for off in (0,1):
            p=Ball(a[sub,off]);q=Ball(b[sub,off])
            # Convex hull of the four cubic Bernstein coefficient vectors.
            hull=[p,p+d*Ball(a[sub,off+2])/3,q-d*Ball(b[sub,off+2])/3,q]
            for x in hull:
                c=x.mag();y=Ball(c[:,0])*Ball(c[:,0])
                y=y+(Ball(c[:,1:])*Ball(c[:,1:])).sum(axis=1)/2
                maxima[off]=max(maxima[off],outward(np.max((y*2.509).sqrt().mag())))
    growth=Ball(1.)
    for side in (0,1):
        index=0 if side==0 else -1
        inner=1 if side==0 else -2
        root=Ball.endpoints(*roots[side]['root'])
        jump=Ball(T.time[index])-root
        width=Ball(T.time[inner])-Ball(T.time[index])
        if side==1:width=-width
        fraction=Ball(jump.mag())/width
        v=Ball(1.)+2*fraction
        growth=Ball(max(float(growth.mag()),float((v*v*v).mag())))
    return (Ball(maxima)*growth).mag()

def endpoint(data,left,right,cut,N):
    cs=root_table(N);Z=Scalar(data/'meta.json',data/'jets.bin');AF=ScalarAngular(Z,N,cs)
    L=WaveAngular(left,cut,N,cs);R=WaveAngular(right,cut,N,cs)
    if N<=4*cut: raise ValueError('insufficient endpoint angular quadrature')
    raw=json.loads((data/'roots.json').read_text())
    a,b=raw[1]['root'];w=Ball.endpoints(*raw[1]['w'][0]);J=w*w
    i=int(np.searchsorted(Z.times,a,side='right')-1)
    if b>Z.times[i+1]:raise ValueError('root crosses scalar element')
    (v,va,_,_),(p,_,_,_)=scalar_fields(AF,i,a,b,'after')
    W=2*(v+Ball(0.,8.96e-11))-(p*p+va*va)/J
    for T in [L,R]:
        if a<T.time[-2] or abs(T.time[-1]-a)>1e-12:raise ValueError('root and trial clocks mismatch')
    (hl,_),(pl,_)=L.at(len(L.time)-2,a,b)
    (hr,_),(pr,_)=R.at(len(R.time)-2,a,b)
    poly=hl[0]*pr[0]-pl[0]*hr[0]
    geom=Taylor.const(AF.weight/J)/(W*W.sqrt())
    weighted=(poly*geom).rng().sum()/N
    # The holomorphic endpoint weight has modulus <10 on .045.
    d=2*cut;x=.04499*(N-d);factor=(1+x/2048)**(-2048)
    rem=2.00001*(2*d+1)*10*factor*(1+1e-10)*outward(np.max(poly.rng().mag()))+1e-280
    lo=float(np.nextafter(weighted.c-weighted.r-rem,-np.inf));hi=outward(weighted.c+weighted.r+rem)
    hn,pn=full_trial_norm(R,raw)
    # sqrt A<3.89, inverse(J W^(3/2))<2.01 on the whole locked band.
    # Use hypot via Cauchy in the two true forcing components.
    tester=(Ball(hn)*3.89)*(Ball(hn)*3.89)
    force=Ball(pn)*2.01;tester=tester+force*force/.65
    return dict(state='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
        cWindow=8.96e-11,minusTerminalWronskian=[-hi,-lo],northTrialH=hn,northTrialScaledP=pn,
        boundOnTestOfDisplacementAndMomentumResidual=outward(tester.sqrt().mag()),
        endpointConvention='exact at the true roots on the dyadic polynomial traces; close finite clocks are separately identified')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('left',type=Path)
    p.add_argument('right',type=Path);p.add_argument('out',type=Path);p.add_argument('--cut',type=int,required=True)
    p.add_argument('--nodes',type=int,default=2048)
    a=p.parse_args();res=endpoint(a.input,a.left,a.right,a.cut,a.nodes)
    a.out.write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res),flush=True)
