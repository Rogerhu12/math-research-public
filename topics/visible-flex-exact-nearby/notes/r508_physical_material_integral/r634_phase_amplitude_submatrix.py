"""Two actual parameter/phase coordinates of the meridional turn response."""
import argparse
from fractions import Fraction as F
import hashlib
import io
import json
import math
from pathlib import Path
import zipfile

import numpy as np


def root_upper(x):
    return F(math.isqrt((x.numerator << 200)//x.denominator)+1, 1<<100)


def dyads(archive, name, expected):
    with zipfile.ZipFile(archive) as z:
        b=z.read(name)
    if hashlib.sha256(b).hexdigest()!=expected:
        raise ValueError(name)
    return b


def compute(bk, upper, two):
    p=np.load(io.BytesIO(dyads(bk,'parameters.npy',
        '6862c771f39d1bed238055b425a22dae9a2c46a7f0f03623d0bdc0a5d2230043')),allow_pickle=False)
    with zipfile.ZipFile(bk) as z:
        b=json.loads(z.read('summary.json'))
    if b['names'][:3]!=['unit south cut mean','unit north cut mean','unit scaled amplitude observation'] or b['kind'][:3]!=['normal','normal','transpose'] or p.shape!=(2,8):
        raise ValueError('different physical comparison columns')
    d=json.loads(dyads(upper,'actual-parameter-and-field-skew-readers.json',
        '75b33a678791e50f21a09292166ef5e3dd74e0972ff73a8738af0f081f1b2236'))
    if d['inputs'][2:4]!=['unit mean','unit amplitude'] or d['outputs'][:2]!=['scaled metric coordinate','curvature coordinate']:
        raise ValueError('different gauge coordinates')
    q=lambda s:F(str(s))
    u=[[[F(x) for x in row]for row in mat]for mat in d['exactRationalUpperForms']]
    assert len(u)==2 and all(len(mat)==10 and mat[6][7]==mat[7][6] for mat in u)
    p0=F(float(two['directPhysicalCoordinates'][0]))
    q0=F(float(two['gaugeAdjoint'][1]))
    assert abs(p0-q('8.860492687696134e-6'))<q('1e-19')
    assert abs(q0+q('.014669611352384874'))<q('1e-16')
    # Existing strict rational bounds for the same common weight and witnesses.
    R=root_upper(F(1,2))
    pr=q('3.358096e-11')*abs(F(float(p[0,0])))+q('1.002192e-11')*abs(F(float(p[0,1])))
    pr+=q('2.002378')*R*q('2.983159e-6')+q('.538602')*q('3.074358e-18')
    qrad=q('.029194208')*abs(F(float(p[1,2])))
    qrad+=q('146.999206')*root_upper(2*max(mat[7][7] for mat in u))+q('1.012397e-7')*q('.001297349')
    pp=p0+pr; qm=abs(q0)+qrad; z=q('.3442154174030'); sh=q('.009818896')
    # Keep the signed centers checked by the original corner calculation.
    assert q(d['signedReads'][0][3][0])>z and q(d['signedReads'][0][3][1])<q('.5385010')
    assert max(abs(q(x)) for x in d['signedReads'][1][3])<q('.001297349')
    inv=root_upper((1+pp**2+qm**2)/z**2+(sh+pp*qm/z)**2)
    assert p0-pr>q('4.63562e-6') and pp<q('1.308536e-5') and qm<q('10.112555')
    assert inv<q('29.52187') and z/sh>q('35.0564')
    assert (p0-pr)/sh>q('.00047211') and pp/q('.00547921447066')<q('.00238819')
    def outward(x):return math.nextafter(float(x),math.inf)
    return {'scaledMetricPulseLower':-outward(-(p0-pr)),'scaledMetricPulseUpper':outward(pp),
            'phaseReadOnUnitAmplitude':outward(qm),'amplitudePhaseInverseUpper':outward(inv),
            'negativeDeterminantMagnitudeLower':-outward(-z/sh)}


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('original_eight_archive',type=Path)
    ap.add_argument('ordered_reads_archive',type=Path)
    ap.add_argument('original_phase_pair_json',type=Path)
    a=ap.parse_args()
    print(json.dumps(compute(a.original_eight_archive,a.ordered_reads_archive,
          json.loads(a.original_phase_pair_json.read_text())),indent=2))
