"""Directed scalar checks for the two-contour R607 physical-clock propagation."""
from fractions import Fraction as Q
from math import factorial

def d(s):
    return Q(str(s))

def expup(x):
    if x < 0 or x >= 20:
        raise ValueError('unsupported exponential')
    n = 96
    return sum(x**k/factorial(k) for k in range(n)) + (
        x**n / factorial(n) / (1-x/(n+1)))

def run():
    T=d('1.561'); H=d('.255926759')+d('.006101509')+2*T*d('.0017')
    eps=d('.006101509')+T*d('.0017')
    qlo,qhi=d('.9109'),d('1.017')
    assert d('.919')/expup(eps)>qlo and d('1.008')*expup(eps)<qhi
    assert expup(H)*d('.7654')<1 and expup(H/2)<d('1.144')
    # sinc on [.27*3.14159,.27*3.14160] by alternating Taylor.
    lo=d('.27')*d('3.14159'); hi=d('.27')*d('3.14160')
    sinc=1-hi**2/6+lo**4/120-hi**6/5040
    ain=d('.0023749'); spare=d('.00002')
    assert d('.0054')*sinc/(d('1.977')*qhi)>ain
    assert (ain-spare)*d('.7654')>d('.0018024')
    ell=d('.00002'); r=d('.024495'); eta=d('.150')
    assert r*r>=30*ell
    assert 3*d('1.414214')*r*ell/(qlo*d('.7654')*spare)<eta
    assert d('1.414214')**2>2

    # True-root point intervals from the pinned extended-roots.json,
    # padded for its printed deltaU and outward changes of root.
    us=d('.04466829'); un=d('.38955067')
    wlo=d('1.0019'); whi=d('1.593')
    IK=d('.344883'); IZ=d('.734')
    assert un-us<IK and IZ**2>T*IK
    assert 1+d('.464')+d('.464')**2/2+d('.464')**3/6+d('.464')**4/24>whi/wlo
    # True meridional tilt on X=.015, propagated to .0054 by three lines.
    wide=d('13.434'); tilt=d('2.166')
    assert (d('1.6')*d('1.476')/d('.242')+d('.75'))**2<wide**2*d('.612')
    assert d('.775490')**16*wide**9<tilt**25
    F=d('.00000004014875')
    ib=d('.464')/2+d('1.6')*IK/(wlo*d('.242'))+d('1.6')*whi*F/(d('.242')*d('.612'))
    iB=qhi/d('.242')*(2*IK+3*whi**2*F/d('.612'))
    assert ib<d('2.51') and iB<d('2.900')
    M=d('1.3')
    expo=3*H/2+ib+iB/M+M*T/qlo+tilt*(IZ+r*ell)
    # Full positive variation of ln z along a root-to-root passage.
    # Protected collars: the old k>=mu*t and the actual displaced endpoints.
    zstart=d('.006617')
    assert zstart*zstart<d('2.19')*ell
    gain=d('.396')/zstart*d('6.092')*d('1.926')
    assert gain<703
    bound=2*gain/(1-eta)*expup(expo)
    assert bound<13000000
    return {'rho':float(ain),'terminalRadiusLower':.0018024,
            'barePressureHeightTransferUpper':13000000,
            'rootAnalyticRatioUpper':.15,
            'tiltOnX0054Upper':float(tilt),
            'positiveLogVariationFactorUpper':float(gain),
            'integratedLogUpperBeforeScalarFactors':float(expo)}

if __name__ == '__main__':
    import json
    print(json.dumps(run(),sort_keys=True))

