"""Exact bounds for the strong change when admitting the 60000th physical frequency."""
import argparse
import gzip
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
from zipfile import ZipFile

GEO = 'fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec'


def dec(x):
    return F(str(x))


def exp_sum(x, count):
    value = term = F(1)
    for i in range(1, count+1):
        term *= x/i
        value += term
    return value, term


def exp_upper(x, count):
    lower, term = exp_sum(x, count)
    return lower + term*x/(count+1)/(1-x/(count+2))


def verify(path):
    with ZipFile(path) as z:
        item, = [i for i in z.infolist() if Path(i.filename).name == 'full-material-coefficient-budgets.json.gz']
        data = z.read(item)
    if hashlib.sha256(data).hexdigest() != GEO:
        raise ValueError("actual material geometry has changed")
    obj = json.loads(gzip.decompress(data), parse_float=F)
    rows = [r['G'] for r in obj['rows']]
    nodes = obj['nodes']
    n = 60000
    j = dec(2.090)
    w, iw, u, k = map(dec, ['1.726',103,'1.003','4.954'])
    a, upper, mix, angular = map(dec, ['.05','5.568','.421','6.179'])
    assert len(rows)==4119 and len(nodes)==4120
    assert min(nodes[i+1]-nodes[i] for i in range(4119)) > dec('.00037')
    for col, value in [('w',w),('iw',iw),('u',u),('K',k),('Amax',upper),('E',mix),('D0',angular)]:
        assert max(r[col] for r in rows) < value
    assert min(r['amin'] for r in rows)>a
    cx, zz, mm, wmin = map(dec,['12.252','8.217','1.476','.612'])
    peak = dec('.79')
    typed = peak / dec('.898')**2 / dec('.242')
    wt = 2*w*(dec('1.54')*zz + dec('.72')*mm)
    ct = dec('1.475')/(dec('.0219184')/3) + dec('.0000181')/dec('.005') + u*(cx+zz)+ k*w*dec('1.54')
    at = j*ct + dec('1.5')*upper*wt/wmin
    div0 = j*u*(cx+zz) + 2*k*j*w*dec('1.54')+3*peak*iw*dec('1.54')/wmin
    div1 = j*2*u*mm + 2*k*j*w*dec('.72')+3*peak*iw*dec('.72')/wmin
    potential = 2*dec('14.91')*j + 3*peak/wmin
    assert at < 1250 and div0 < 730 and div1 < 326 and potential < 67 and typed < dec('4.06')
    # Strong body of the original finite response on a physical .004 contour.
    # Physical Hessians and both gradients cost <.002 on the real circle.
    assert dec('.002')*(w*w+u*w)<dec('.01')
    one_jet = 27*exp_upper(dec('.004')*1062, 40)*dec('.01')
    assert one_jet < 20
    strong_scalar = 20*(dec('25.61')+2*dec('3.09')+dec('21.26')+div0+div1+typed/dec('.001')+potential)
    # The three linear coordinate increments at the original response cost <1.
    # Bound the metric strong density directly, with |g''| <= 2502*w².
    metric = (2*(2502*w*w) + 25*wt*j + 25*j*w*(dec('1.54')*cx+dec('.72')*mm)
              + 4*w*w*j*(zz+cx+2*k*6)
              + 2*peak*(1+36/wmin) + peak*(4*(1+1/dec('.242'))+25*dec('1.54')/(dec('.898')*dec('.242'))))
    assert strong_scalar+2*metric+66+peak < 1000000
    residual = 2*10**6/exp_sum(dec('.012')*20000, 500)[0]
    assert residual < dec('1e-97')
    energy = dec('3e-60') + dec('8e-59')*dec('.0036') + dec('4.1e-70')
    assert energy < dec('3.4e-60')
    source = residual + (444+5)*dec('3e-60') + dec('8e-59')
    assert source < dec('2e-57')
    length = dec('.00001')
    grow = exp_upper(at*length/(2*a),12)
    assert grow < dec('1.14')
    rate = n*(angular+typed)+div1
    p_e, p_s = F(27000), dec('.00014')
    assert grow**2*(upper/length + (rate**2+potential**2)*length/(3*a))/a < p_e**2
    assert grow**2*length**2/(3*a*a) < p_s**2
    # Global free-end trace, with the zero and nonzero modes priced separately.
    q0,q1,q2 = map(dec,['1.26',246,14800000])
    assert dec('1.001')*n<q1*q1 and dec('1.001')*n**3<q2*q2
    radial = p_e*energy+p_s*source
    ss = ((2*n*mix+div0)*radial +
          (angular*q2+(div1+n*typed)*q1+potential*q0)*energy+source)/a
    exponential = exp_upper(F(54),200)
    assert (exponential+1)**2/2 + 32**2 < (3*10**23)**2
    pt = 3*10**23
    jet = [pt*q0*energy,iw*pt*radial,iw*pt*q1*energy,
           iw**2*pt*(ss+u*radial),iw**2*pt*(n*radial+u*q1*energy),
           iw**2*pt*(q2*energy+u*radial),iw**2*pt*radial,iw**2*pt*q1*energy]
    assert max(jet) < dec('1e-21')
    print(json.dumps(dict(geometry=GEO, angle=20000, physicalFrequency=n,
                          completeRealCells=len(rows), strip=.0009, maximumChange=1e-21,
                          strongControlColumns=[444,5,1], wholeH1Change=3.4e-60,
                          wholeBodyStrongChange=2e-57, eight=[float(x) for x in jet]), sort_keys=True))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('archive',type=Path)
    verify(parser.parse_args().archive)
