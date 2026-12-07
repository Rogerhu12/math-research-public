"""Compose the certified R518 body errors using rational upper endpoints."""
import json
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).parent
PREFIX = '2026-12-07-e68bc6c3-'
def receipt(name):
    return json.loads((HERE / (PREFIX + name + '.json')).read_text())
def up(x):
    return Fraction.from_float(x) + Fraction(1, 10**15)
def print_upper(x, digits=12):
    den = 10**digits
    n = -((-x.numerator * den) // x.denominator)
    return f'{n // den}.{n % den:0{digits}d}'
def main():
    first = receipt('R518-two-turn-initial-body-receipt')['bounds']
    faces = receipt('R518-physical-body-face-receipt')['bounds']
    original = receipt('R518-continuous-material-body-defect-receipt')
    sharpened = receipt('R518-north-first-body-defect-receipt')
    rows = {(r['side'], r['index']): r for r in original['pieces']}
    replacement = sharpened['piece']
    assert (replacement['side'],replacement['index'],replacement['count']) == (1,0,4)
    rows[1,0] = replacement
    assert set(rows) == {(s,i) for s in range(2) for i in range(4)}
    final = []
    for side in range(2):
        e = up(first[side]['errorInBMinusSqrtT0G0']) + up(faces['initial'][side])
        seq = 0
        for index in range(4):
            r = rows[side,index]
            assert r['initialIndex'] == seq
            seq = r['finalIndex'] + 1
            m = up(r['positiveMassExponent'])
            assert 0 <= m < 1
            e = e/(1-m) + up(r['sourceGain'])
        final.append(e)
    material = up(faces['reference']) + up(faces['qmid'])*sum(final)
    q = Fraction('0.060653411') + Fraction('1.762753853')*material
    a = Fraction('0.030518996') + Fraction('1.175169236')*material
    print(json.dumps(dict(south=print_upper(final[0]),north=print_upper(final[1]),
                          e0=print_upper(material),single=print_upper(q),roundtrip=print_upper(a)),
                     indent=2))
    assert material < Fraction('0.0590') and q < Fraction('0.2') and a < Fraction('0.1')
if __name__ == '__main__':
    main()
