"""Use the physical spectrum of each terminal height in the complete R614 trace test."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from r623_endpoint_measurements import DATA,ROWS,decimal,dyad,file_sha,sqrt_up


def double_up(x):
    return F(int(np.ceil(float(x)*10**12))+1,10**12)


def run(side,endpoint,pressure,first,output):
    old=json.loads(first.read_text())
    assert (file_sha(endpoint),file_sha(pressure),side)==(old['endpointSHA256'],old['pressureSHA256'],old['terminal'])
    with np.load(endpoint,allow_pickle=False) as e:
        field=e['terminal']
    with np.load(pressure,allow_pickle=False) as p:
        tip=list(map(dyad,p['pressure'][:,8]))
        r=list(map(dyad,p['allResidual'][:,8]))
        full=list(map(dyad,p['allWhole'][:,8]))
        if side=='north':
            controls=p['extensionChoices']
            width,dist,D,_=max(controls.tolist(),key=lambda a:a[0])
            assert abs(width-.0059)<1e-15 and 0<=dist<=30
            D=double_up(D); oldport=dyad(float(min(controls[:,-1])))
            # log((1+x)/(1-x)) >= 2x for 0<=x<1.
            d=double_up(dist)
            steps=max(1,int(2*d)+1)
            v=d/(2*steps)
            jac=((1+v)/(1-v))**steps
            robin=F('1.399');kmax=F(49)
        else:
            D=F('2.361861');jac=F('1.09360')
            oldport=dyad(20.98694);robin=F('1.719');kmax=F(58)
    assert file_sha(pressure)==DATA[side][0]
    # The prices F_i printed by the previous producer are common sums of
    # its stored R_i times its own literal port and the free trace budget.
    # The outward factor 1+1e-8 dominates both product/sum roundoffs.
    trace=[max(F(0),v-(1-F('1e-13'))*oldport*rv) for rv,v in zip(r,full)]
    # A separate linear tent for each mode, in the real drift coordinates.
    # Any dyadic width below .0059 gives a valid rational upper estimate.
    max_a=F('0.00589999')
    def mode_fee(j):
        n=3*j
        candidate=float((6*D/(kmax*n*n))**(1/3)) if n else float(max_a)
        a=min(max_a,dyad(candidate))
        return jac*(D/a+300*a/3+kmax*n*n*a*a/12)+robin
    fees=[mode_fee(j) for j in range(len(field))]
    # A single tent width chosen for mode K also tests the whole lower projection.
    # The 5d07483f translated density and R607 root chart bounds are in the proof.
    sup=F(3688000000 if side=='north' else 6647000000)
    strip=F('.000247' if side=='north' else '.000087')
    best_l2=None
    for K in (range(83000,120001,1000) if side=='north' else range(214000,290001,1000)):
        norm=sqrt_up(mode_fee(K));low=min(rv*norm+t for rv,t in zip(r,trace))
        term=total=F(1)
        for j in range(1,101):
            term*=strip*K/j;total+=term
        upper=sqrt_up(low**2+2*sup**2/total**2)
        if best_l2 is None or upper<best_l2[0]:
            best_l2=(upper,dict(K=K,low=decimal(low,1),tail=decimal(sqrt_up(F(2))*sup/total,1)))
    box=[(F(lo)-tip[i],F(hi)-tip[i]) for i,(lo,hi) in zip(ROWS,DATA[side][2])]
    results=[]
    for col,saved in enumerate(old['rows']):
        h=list(map(dyad,field[:,col,0]))
        p=dyad(field[355,col,1])*(1 if side=='north' else -1)
        center=p+sum(x*y for x,y in zip(tip,h))
        signed=[]
        for s,sidekey in ((1,'upperSupport'),(-1,'lowerSupport')):
            gs=[s*x for x in h]
            oldz=[dyad(float.fromhex(x)) for x in saved[sidekey]['weightHex']]
            zs=[[F(0)]*17,[gs[j] for j in ROWS],oldz]
            best=None
            for zi,z in enumerate(zs):
                y=gs.copy()
                for j,shift in zip(ROWS,z):
                    y[j]-=shift
                en=sqrt_up(sum(k*x*x for k,x in zip(fees,y)))
                l2=sqrt_up(sum(x*x for x in y))
                support=sum(v*(t if v>=0 else b) for v,(b,t) in zip(z,box))
                for row,(rv,tv) in enumerate(zip(r,trace)):
                    cost=support+rv*en+tv*l2
                    if best is None or cost<best[0]:
                        best=(cost,dict(cut=row,choice=zi,energy=decimal(en,1),l2=decimal(l2,1),
                                        residualPart=decimal(rv*en,1),freeTrace=decimal(tv*l2,1)))
            signed.append(best)
        results.append(dict(column=col,lower=decimal(center-signed[1][0],-1),
                            upper=decimal(center+signed[0][0],1),center=decimal(center,1),
                            upperPrice=signed[0][1],lowerPrice=signed[1][1]))
    result=dict(scope='true opposite cap evaluated on the specified trial endpoints',terminal=side,
                endpointSHA256=old['endpointSHA256'],pressureSHA256=old['pressureSHA256'],
                jacobian=decimal(jac,1),D=decimal(D,1),results=results,
                wholePressureL2=decimal(best_l2[0],1),wholePrice=best_l2[1],
                lowPressureL2={str(k):decimal(min(rv*sqrt_up(mode_fee(k))+t for rv,t in zip(r,trace)),1) for k in (7,255)})
    output.write_text(json.dumps(result,sort_keys=True,indent=2))
    print('SPECTRAL_CAP_TERMINAL',json.dumps(result,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('side',choices=tuple(DATA))
    for key in ('endpoint','pressure','first','output'): p.add_argument(key,type=Path)
    a=p.parse_args();run(a.side,a.endpoint,a.pressure,a.first,a.output)
