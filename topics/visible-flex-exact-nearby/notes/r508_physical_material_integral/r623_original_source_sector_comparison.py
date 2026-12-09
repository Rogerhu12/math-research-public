"""Test the original meridian source separately below and above angular order 355.

The two whole fields and the two polar maps are the ones of R633. All
operations are on archived energy or interval data. The last calculation
encloses the signed two-by-two transfer for all possible mixed entries.
"""
import hashlib
import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np

from r623_native_reference_material_defects import only
from r623_parameter_and_field_skew import get_json

HIGH='95574057f2bd8df643661a710ccac88bcc1396e5f7ce620ce851988ef6b30fff'
LOW='2665de1c565d8b67d38f5e8fe5cdd495b0a51f492702e46425d0862cd7266259'
PATHS=['825e8eafbe7ae2a9da66e69da5e06fb8aef3129acc1351c43505a09d790f096a',
       'b13b69498d4ad3846fce5529056f8b978cea64b48c103a8fa652277c39e2c3f5']
WEIGHTS='3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231'
RAYS=np.array([[1.,0.],[0.,1.],[33/64,1.],[1.,-5/8]])
TURN=(4.67141821484540,6.2309203310798)
ROB=[1.719,1.399]
UP=1.000006
TINY=1.e-90


def hnorm(a,axis=None):
    return np.linalg.norm(a,axis=axis)*UP+TINY


def jet_cost(base,prev):
    with np.load(only(base,'installed-weights.npz',WEIGHTS)) as z:
        nn=z['nodes'];weight=np.sqrt((z['principal']/34+4.79154174e-10)*UP)
    if len(nn)!=4120 or weight.shape!=(4119,3):raise ValueError('wrong material partition')
    ht=np.diff(nn)*UP/3.14159265358979
    pos=[nn[:-1]<TURN[0]+1.e-11,nn[1:]>TURN[1]-1.e-11]
    paths=[]
    for name,sha in zip(('south-to-north','north-to-south'),PATHS):
        with np.load(only(base,name+'-full-scalar-phase.npz',sha)) as z:
            paths.append(np.sqrt(z['fieldComponentSquares'])*UP+TINY)
    neg=np.einsum('rd,dit->rit',abs(RAYS),np.array(paths))
    positive=np.array([prev['positive'][s]['highH1Projected'] for s in ('south','north')])
    # P6 interpolates both nodes; its derivative is the orthogonal 0..5
    # Legendre projection. The error vanishes at the two ends, so the value
    # and low angular derivative have additional costs h/pi and 1062 h/pi.
    n=neg.copy()
    n[:,:,1]+=1062*ht[None,:]*neg[:,:,0]
    n[:,:,2]+=ht[None,:]*neg[:,:,0]
    weighted=hnorm((n*weight[None,:,:]).reshape(4,-1),axis=1)
    for keep,jet in zip(pos,positive):
        m=weight[keep].max(axis=0);t=ht[keep]*weight[keep,2];a=ht[keep]*weight[keep,1]
        weighted+=hnorm(np.stack((m[0]*jet[:,0],m[1]*jet[:,1]+1062*a.max()*jet[:,0],
                                  m[2]*jet[:,2]+t.max()*jet[:,0]),axis=1),axis=1)
    negjets=np.sqrt(np.sum(neg**2,axis=1))*UP
    ztau=np.sqrt(negjets[:,0]**2+np.sum(positive[:,:,0]**2,axis=0))*UP
    action=5.807254e-14*weighted+(5.498117e-16+8.218105e-19)*ztau
    return action*UP,weighted,ztau,negjets,positive


def comparison(prev,neg,pos):
    # The annulus projection defines the new physical cut data. In each
    # disk use the true linear polar extension of those data. Projection
    # is never commuted with the polar operator.
    qfee=(1.444e-19+4.989246e-19)*hnorm(
        np.stack((26*neg[:,0]+3.1*neg[:,1],3.1*neg[:,0]+24*neg[:,1],130*neg[:,2]),axis=1),axis=1)
    for k,(side,robin) in enumerate(zip(('south','north'),ROB)):
        trial=prev['positive'][side];j=pos[k]
        trace=2*hnorm(np.array(trial['h1Jets']),axis=1)
        qfee+=1.444e-19*(np.array(trial['energyTrial'])*math.sqrt(168+4*robin)+2*robin*trace)
        # The bank compares to the R590 coefficient |XJ|<2.061; the
        # true G difference in real_geometry is below .02; the larger
        # V bound includes the typed and raw potential. Only x has cut height.
        scalar=hnorm(np.stack((3.212*j[:,0]+.451*j[:,1],.451*j[:,0]+2.082*j[:,1],
                                130*j[:,2]),axis=1),axis=1)
        qfee+=4.395e-17*scalar+1.444e-19*8*hnorm(j,axis=1)
    # Direct on H, and the analytic R608 columns tested on the low projection.
    coeff=abs(RAYS)@np.array([[.00008548550,.00003268784],[.00006777758,.00004013333]])
    j=np.sqrt(neg**2+np.sum(pos**2,axis=0))*UP
    eta=coeff[:,0]+math.sqrt(11.971)*(1.935*j[:,0]+188.512*j[:,2])+.000034433*2*hnorm(pos[1],axis=1)
    curv=coeff[:,1]+math.sqrt(11.971)*66*j[:,2]
    qfee+=1.444e-19*np.hypot(eta,curv)+7.223e-20*curv
    return qfee*UP+TINY


def pulse_support(operand,low,bare):
    # Work directly in the RAW rays, so the two row lengths enter only
    # in their squared norms. A single directed square root suffices for
    # the maximum skew. All corner tests below use exact rational arithmetic.
    from fractions import Fraction as Q
    from r623_parameter_and_field_skew import sqrt_upper, upper
    ray=((Q(33,64),Q(1)),(Q(1),Q(-5,8)))
    l=[sum(x*x for x in r) for r in ray]
    P=Q('.00010676873170')*l[0];N=Q('.00009444462085')*l[1]
    K=Q('.000031330768522')*sqrt_upper(l[0]*l[1])
    phase=[Q('1.324674'),Q('4.980497')]
    ctl=[Q('3.178944e-8'),Q('9.629747e-8')]
    bare=Q(float(bare));op=list(map(lambda t:Q(float(t)),operand))
    noise=list(map(lambda t:Q(float(t)),low))
    worst=Q(0)
    for signs in itertools.product((-1,1),repeat=5):
        f=[sum(ray[i][j]*signs[j]*op[j] for j in range(2))
           +signs[2+i]*(noise[i]+ctl[i]*bare) for i in range(2)]
        g=[phase[0],signs[4]*phase[1]]
        a=g[0]*f[0]/P;b=-g[1]*f[1]/N
        c=abs(g[0]*f[1]-g[1]*f[0])*K/(P*N)
        e=(g[0]*f[1]+g[1]*f[0])**2/(P*N)
        for u,v in itertools.product((0,1),repeat=2):
            d=1-K*K*u*v/(P*N)
            h=abs(a*u+b*v)+c*u*v
            m=(h+sqrt_upper(h*h+d*e*u*v))/(2*d)
            worst=max(worst,m)
    # For every trial bound m the acceptance inequality is
    # m^2 >= m*abs(a*u+b*v)+(m*c+e/4+m^2*K^2/(P*N))*u*v.
    # Its right side is separately convex on the full (P/p,N/n) square.
    # Thus the four rational corners cover every symmetric mixed entry,
    # every admissible diagonal and both signs of the true skew.
    return upper(bare+worst/Q('.0054792144706'))


def main(base,out):
    prev=get_json(base,'original-source-two-high-weak-actions.json',HIGH)
    lowdoc=get_json(base,'original-source-low-pairings.json',LOW)
    delta,weighted,ztau,neg,pos=jet_cost(base,prev)
    q=5.70e-16*np.array(prev['raw'])/1.220e-15+np.array(prev['tail'])
    ac=comparison(prev,neg,pos)
    high=np.minimum(q+ac+delta,np.array(prev['raw'])+prev['comparison'])*UP
    low=np.array([r['total'] for r in lowdoc['rows']])
    inv=abs(np.linalg.inv(RAYS[2:]))
    f=min(hnorm(high[:2])+hnorm(inv@low),hnorm(inv@(high[2:]+low)))*UP
    result=dict(weights=weighted.tolist(),zero=ztau.tolist(),prior=prev['originalCoordinates'],
        complementGauss=q.tolist(),complementComparison=ac.tolist(),projectedLowSource=delta.tolist(),
        fieldDifference=high.tolist(),twoWaveSource=f,pulse={})
    for name,bare in [('published',5.356319e-9),('reweighted',2.226792e-9),('zero',0.)]:
        result['pulse'][name]=dict(bare=bare,whole=pulse_support(high[:2],low,bare),
                                    twoWave=14584*(f+8.88866e-8*bare)*UP)
    out.mkdir(parents=True,exist_ok=True);p=out/'projected-original-two-wave-source.json'
    p.write_text(json.dumps(result,sort_keys=True,allow_nan=False))
    print('TWO_HIGH_PROJECTED_ORIGINAL_SOURCE',p.read_text(),hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    main(Path(sys.argv[1]),Path(sys.argv[2]))
