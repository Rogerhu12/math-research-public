"""Sharpen the same three complete Gram covers using their actual componentwise error caps."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from math import comb
from pathlib import Path

FIELDS = {
    96: ('b070fc5ef62e6f4816b9fc994d45995e54ef662356d227f9c3e294555f05ac2f',
         '5a9083eb1acb77e2a9d6697081859981d1396c396e526dca6c913c851b6defc7'),
    108: ('4d55e2334173ea2c283a607a2ab571ab0fdce8a6f711d8fda52f6cfde923c50e',
          '1eab08cb4705a4bcc8c95ecc9fa99837f2a009b328003d416db7b38587f5b649'),
    144: ('4fa711fe32ad5b12df031c7d6f5ffc451b27641eec8aeedff0b29b5299ba23c6',
          '2d34ecc67bf1dfe17fbc1418cf607f5becaaef0991a4d0f504fd69522e250369')
}
FRAME = '9042dfcb1771c347cdf95d3304c26cbc2864bc1293a2d2a4c2ba53c953da24e6'
FRAME_CAP = list(map(Q, ('2e-15','3e-15','3e-14','1e-14','2e-13')))
TOL = Q('2e-13')
TAIL = Q('1e-19')


def rows(path):
    for line in path.read_text(encoding='utf-8-sig').splitlines():
        if '{' not in line:
            continue
        try:
            row=json.loads(line[line.index('{'):])
        except json.JSONDecodeError:
            continue
        if isinstance(row,dict):
            yield row


def digest(row):
    return hashlib.sha256((json.dumps(row)+'\n').encode()).hexdigest()


def derived_error():
    # Each 12-term complex block and the balanced sum of at most 13 blocks
    # cost < gamma_40+4u in componentwise absolute sums. Unit roots have
    # l1 error <=1e-15. The factor of two for nonzero frequencies is exact.
    machine=Q(1,2**53)
    gamma40=40*machine/(1-40*machine)
    fourier=Q('1.1e-15')+Q('.31')*(Q('1e-15')+gamma40+5*machine)+Q('1e-24')
    if fourier>=Q('5e-15'):
        raise ArithmeticError('Fourier accumulation')
    l=Q('.100001')
    t,e,acc,eu,au=FRAME_CAP
    # True sample radii have |delta l| <= 5e-17. The stored 1.02 is within
    # 2e-16; 2e-15 covers the at most five scalar operations of either jet.
    ev=e+l*acc+4*Q('5e-17')+Q('2e-15')
    ew=Q('1.021')*t+l*eu+l*l*au/2+(3+l*35)*Q('5e-17')+Q('2.3e-15')
    if max(ev,ew)>=Q('2e-14'):
        raise ArithmeticError('Physical reference tangent')
    def dot(x,y,dx,dy):
        x,y=Q(x),Q(y)
        return 3*(x*dy+y*dx+dx*dy)+Q('2e-15')*(3*x*y+1)
    p=l*l*dot(4,4,acc,acc)
    q=l*l*(dot('1.1',35,e,au)/2+dot(4,3,acc,eu))+l**3*dot(4,35,acc,au)/2
    h=l**3*dot(3,35,eu,au)+l**4*dot(35,35,au,au)/4
    cross=dot('1.13','.06',Q('2e-14'),Q('5e-15'))
    cov=dot('.06','.06',Q('5e-15'),Q('5e-15'))
    # Target entries E-1 and G-r*r have radius <=1e-17. A radial node
    # uncertainty of 5e-17 multiplies a baseline derivative <30:
    # |e2|<=48, |f2|<94, |f3|<=210, |g3|<=315, |g4|<919.
    # All other scalar operations in the three residuals (including the
    # dot-product prefactors inside these coefficients) contribute <3e-14:
    # outside the dot calls, the scaled intermediate terms are <2, and nine
    # roundings of each unscaled coefficient, propagated by its prefactor,
    # cost <15u per unit of the summed magnitudes (<6).
    total=max(p,q,h)+2*cross+cov+Q('4e-14')
    if not total<TOL:
        raise ArithmeticError('Residual enclosure')
    return total


def radial_upper():
    # The five Bernstein derivative controls of the frozen target polynomial
    # C are formed before squaring. E=1+(C_r/400)^2/2.
    r,l=Q(28,25),Q(1,10)
    v,d,dd=r**5/3,3*r**4*l,Q(96,5)*r**3*l*l
    c=[0,0,0,10*v-4*d+dd/2,-15*v+7*d-dd,6*v-3*d+dd/2]
    p=[(j+1)*Q(a)/l for j,a in enumerate(c[1:])]
    b=[sum(p[j]*Q(comb(i,j),comb(4,j)) for j in range(i+1)) for i in range(5)]
    if max(map(abs,b))>21:
        raise ArithmeticError('Frozen diagonal radial metric')
    return 1+Q(21**2,2*400**2)


def main(old,new):
    fs=[z for z in rows(old) if 'frame_errors' in z and digest(z)==FRAME]
    if len(fs)!=1 or any(Q(x)>cap for x,cap in zip(fs[0]['frame_errors'],FRAME_CAP,strict=True)):
        raise ArithmeticError('Different analytic material frame or insufficient error bound')
    floating=derived_error()
    emax=radial_upper()
    # Both original norming constants have denominator 1-(11/14)^2/2.
    norm=Q(392,271)
    prior=Q(fs[0]['exact_lower'])
    for mode,(field,sha) in FIELDS.items():
        matches=[r for r in rows(new) if r.get('stage')=='scientific-result' and r.get('label')=='gram-'+str(mode)]
        if len(matches)!=1 or matches[0]['report_sha256']!=sha:
            raise ValueError('Missing original full-grid receipt')
        data=matches[0]['rows'][0]
        if (digest(data)!=sha or data['field']!=field or data['mode']!=mode or
                data['integration_sites']!=[144,21,8192] or data['angular_cutoff']!=2048):
            raise ValueError('Actual field, output or complete grid mismatch')
        for key,cap in [('hermite_errors','1.1e-15'),('coefficient_envelopes','.31'),
                        ('correction_component_bounds','.06')]:
            if max(map(Q,data[key]))+Q('1e-27')>=Q(cap):
                raise ArithmeticError('Actual physical cap: '+key)
        if Q(data['frame_velocity'])>=Q('1.13'):
            raise ArithmeticError('Actual physical frame velocity')
        raw=list(map(Q,data['entry_peaks']))
        vals=[norm*(norm*(x+TOL+TAIL)+TAIL) for x in raw]
        hi=vals[1]+max(vals[0],vals[2])
        lo=max(Q(0),raw[0]-TOL)/emax
        if not hi<prior:
            raise ArithmeticError('The actual comparison did not establish strict decrease')
        print(json.dumps(dict(mode=mode,field=field,source_report=sha,true_lower=str(lo),
              true_upper=str(hi),parent_true_lower=str(prior),upper=float(hi),lower=float(lo),
              derived_point_error=float(floating),strict=True)),flush=True)
        prior=lo


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('frame_log',type=Path,help='Raw public Actions job log 142238922831')
    ap.add_argument('levels_log',type=Path,help='Raw public Actions job log 142245848537')
    a=ap.parse_args()
    main(a.frame_log,a.levels_log)
