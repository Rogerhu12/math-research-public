"""Numerical marked-character separation using the first-order H^-1 test and a second-order remainder."""
import argparse
import json
from pathlib import Path
import numpy as np


def character_map(k,z):
    result={(0,0):1.+0j}
    for label,v in zip(k,z,strict=True):
        a,b=map(int,label);result[a,b]=v;result[-a,-b]=v.conjugate()
    return result


def estimates(k,cs,other,H0,H1,l2):
    den=np.linalg.eigvalsh(H0)[0]
    N=max(max(abs(a),abs(b)) for a,b in cs)
    energy=sum(abs(v)**2 for v in cs.values())
    residue=max(0.,l2**2-energy)
    out=[]
    for a,b in k:
        a,b=int(a),int(b)
        v=np.array([a,b]);vnorm=v@H1@v
        p=0.
        for (c,d),z in cs.items():
            i=v-np.array([c,d])
            if np.any(i):p+=abs(z)**2/(i@H0@i)
        p+=residue/(den*max(1,N+1-max(abs(a),abs(b)))**2)
        g=np.sqrt(p*vnorm)
        q=np.sqrt(10.)*l2*vnorm/(2*den)
        diff=abs(abs(cs[a,b])-abs(other[a,b]))
        low,high=0.,min(.5,2*diff+1e-12)
        for _ in range(46):
            mid=(low+high)/2
            K=np.sqrt((1+mid)/(1-mid))
            km1=2*mid/((1-mid)*(K+1))
            rootE=km1/np.sqrt(K)
            upper=2*km1/(K+1)+g*rootE+q*rootE**2
            if upper<diff:low=mid
            else:high=mid
        out.append(dict(k=[a,b],abs0=abs(cs[a,b]),abs1=abs(other[a,b]),difference=diff,
            first_derivative=g,remainder=q,epsilon_model=low))
    return sorted(out,key=lambda q:-q['epsilon_model'])


def main(a):
    with np.load(a.moments,allow_pickle=False) as z:
        k,c0,c1=[z[x] for x in ('k','c0','c1')]
        physical=str(z['physical']);order=int(z['order'])
    period=json.loads(next(l for l in a.period.read_text().splitlines() if l.startswith('{"stage": "finite conformal-period')))
    char=json.loads(a.observation.read_text().splitlines()[-1])
    if char['physical']!=physical or period['physical']!=physical or char['order']!=order:
        raise ValueError('different physical family or quadrature rule')
    H=[np.asarray(s) for s in period['observed_trial_matrices']]
    cs=[character_map(k,z) for z in (c0,c1)]
    for i in range(2):
        o=estimates(k,cs[i],cs[1-i],H[i],H[1-i],char['harmonic_density_L2'][i])
        print(json.dumps(dict(physical=physical,order=order,direction=i,top=o[:4],
                              continuum_bounds_on_harmonic_potentials=False)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for s in ('period','moments','observation'):p.add_argument('--'+s,type=Path,required=True)
    main(p.parse_args())
