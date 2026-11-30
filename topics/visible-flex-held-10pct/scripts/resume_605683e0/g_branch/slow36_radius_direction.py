"""Exact support radii and actual local coefficient slopes from two original M48 archives."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
import math
from pathlib import Path

import numpy as np

TOPIC=Path(__file__).resolve().parents[3]


def coefficients(path):
    manifest=json.loads((path/'manifest.json').read_text())
    for file,expected in manifest.items():
        with (path/file).open('rb') as src:
            if hashlib.file_digest(src,'sha256').hexdigest()!=expected:raise ValueError('Incomplete original '+file)
    result=json.loads((path/'run.json').read_text());raw=result['raw_return']
    with np.load(path/raw['file'],allow_pickle=False) as z:
        higher=(z['p'][1:]*z['pscale']).tolist()
    gauge=result['core_settings']['gauge_design']
    actual=[gauge-math.fsum(higher[1::2]),*higher]
    if actual!=raw['core_summary']['coefficients'] or len(actual)!=48 or not result['solver_success']:
        raise ValueError('Expected complete accepted M48 support')
    return list(map(Q.from_float,actual)),manifest['run.json']


def radius_row(a):
    weights=[(9*j*j-1)*v for j,v in enumerate(a,1)]
    monotonicity=weights[0]-sum(j*j*abs(v) for j,v in enumerate(weights[1:],2))
    return sum(a[::2]),1-sum(weights),1+sum((-1)**(j+1)*v for j,v in enumerate(weights,1)),monotonicity


def report(first,second):
    rows=[coefficients(p) for p in (first,second)]
    a,b=(r[0] for r in rows)
    g0,r0,_,m0=radius_row(a);g,r,rpi,m=radius_row(b)
    if not (m0>0 and m>0 and g>g0):raise ValueError('Different original local secant')
    delta=g-g0;slope=[(v-u)/delta for u,v in zip(a,b)];dr=(r-r0)/delta
    source=TOPIC/'notes/2026-11-29-f9f458c8-math-compact-gap-cores.json'
    ref=json.loads(source.read_text())['exact_inputs'][1]
    z=[Q(int(v),int(ref['common_denominator'])) for v in ref['integer_normal_support_numerators']]
    z+=([Q(0)]*(48-len(z)))
    target,tr,trpi,_=radius_row(z)
    assert target==Q(711,5000) and z[0]==Q(619,5000)
    remain=target-g;guide=[(v-u)/remain for u,v in zip(b,z)]
    W=lambda j:9*j*j-1
    def directions(d):
        return dict(first=[float(x) for x in d[:8]],odd_tail=float(sum(d[2::2])),
                    rho0_components=[float(-W(j)*v) for j,v in enumerate(d[:4],1)],
                    rho0_rest=float(-sum(W(j)*v for j,v in enumerate(d[4:],5))),
                    rho0=float(-sum(W(j)*v for j,v in enumerate(d,1))))
    return dict(original_record_sha256=[v[1] for v in rows],monotonicity_lower=list(map(str,(m0,m))),
                exact_min=list(map(str,(r0,r))),exact_max=str(rpi),current_coefficients=list(map(float,b[:5])),
                last_secant=directions(slope),average_to_certified_R119B=directions(guide),
                secant_hits={str(l):float(g+(l-r)/dr) for l in [Q(0),Q(3,50),Q(423,5000)]},
                provider_cap_hit=float(g+(Q(31,250)-b[0])/slope[0]),
                required_average_at_target=dict(rho0=float((Q(3,50)-r)/remain),
                    odd_tail=float(((target-Q(31,250))-sum(b[2::2]))/remain),
                    a3_from_R125=float((Q(213167,10**8)-b[2])/remain)),
                target_R119B_rho0=str(tr),target_R119B_rhopi=str(trpi),
                comparison_scope='Complete finite support coefficient directions; radial BVP and DN are not solved by the interpolation.')


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('first',type=Path);ap.add_argument('second',type=Path)
    q=ap.parse_args();print(json.dumps(report(q.first,q.second),indent=2))
