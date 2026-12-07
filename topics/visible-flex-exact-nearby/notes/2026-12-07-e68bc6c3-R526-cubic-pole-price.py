"""Rational checks on the boundary and pole lower bounds used in R526."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

def main(path):
    caps = json.loads(Path(path).read_text())['parts']
    shift = F('.003') * F('8.960e-11') / (F('.04') - F('8.960e-11'))
    assert shift < F('7e-12')
    for name, port, norm, radius, source, claimed, abs_e in (
        ('signedSouthCap','.00115','.00125','.003','.0000091','.0011','0'),
        ('signedNorthCap','.000136','.00015','.0004','.00000017','.00013','.000022'),
    ):
        cap = caps[name]
        r, A, e = F(radius), F(norm), F(abs_e)
        assert F(int(cap['a1']['loQ128']), 2**128) - shift > F(port)
        assert F.from_float(cap['curvatureInputUpper']) + shift < A
        g = (1+e)*r*r/(1-r) + e*r
        assert g <= F(source)
        assert 2*A + 11*g < r
        assert 11*((1+e)*(2*r/(1-r)+r*r/(1-r)**2) + e) < F('.068')
        # exp(.001) <= 1/(1-.001) and exp(-.001) >= 1-.001.
        integ = (3-F('.9997'))*2/(1-F('.001'))
        assert integ < F('4.02')
        lower = (1-F('.001'))*(2*F(port) - F('5.02')*g)/2
        assert lower > F(claimed)
        print(name, 'positive leading coefficient exceeds', claimed)
if __name__ == '__main__':
    receipt = Path(__file__).with_name('2026-12-07-e68bc6c3-R487-continuous-green-and-signed-forcing-receipt.json')
    main(sys.argv[1] if len(sys.argv) > 1 else receipt)
