"""Prepare radial bounds for a single physical cosine on the full material interval."""
import argparse
import gzip
import hashlib
import io
import json
import struct
from pathlib import Path
from zipfile import ZipFile

import numpy as np

BANK = '83d4cc596b97e52d71a8a7bd3af39e1a5fd9e1bd2b25ace5933488f2ebd5a987'
GEOMETRY = 'fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec'
UP = 1.00001


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def read_inputs(bank_path, geometry_path):
    bank = bank_path.read_bytes()
    if digest(bank) != BANK:
        raise ValueError("wrong original coefficient bank")
    with ZipFile(geometry_path) as archive:
        member, = [i for i in archive.infolist()
                   if Path(i.filename).name == 'full-material-coefficient-budgets.json.gz']
        data = archive.read(member)
    if digest(data) != GEOMETRY:
        raise ValueError("wrong original complete material geometry")
    geom = json.loads(gzip.decompress(data))
    records = []
    with ZipFile(io.BytesIO(bank)) as archive:
        paths = sorted(p for p in archive.namelist() if p.endswith('/rows.bin'))
        if len(paths) != 24:
            raise ValueError("missing original time bank")
        for member in paths:
            raw = archive.read(member)
            if raw[:10] != b'MTERM001\x08\x04':
                raise ValueError(member)
            pos = 10
            while pos < len(raw):
                header = struct.unpack_from('<10d', raw, pos)
                pos += 80
                means = np.zeros((4, 4))
                for row in range(32):
                    length, = struct.unpack_from('<H', raw, pos)
                    pos += 2
                    if length > 709:
                        raise ValueError(member)
                    if length and row < 16:
                        means[row // 4, row % 4] = struct.unpack_from('<d', raw, pos)[0]
                    pos += 8 * length
                records.append((header, means))
            if pos != len(raw):
                raise ValueError(member)
    records.sort(key=lambda row: row[0][0])
    headers = np.array([row[0] for row in records])
    coeff = np.array([row[1] for row in records])
    if len(records) != 9659 or np.any(headers[:-1, 1] != headers[1:, 0]):
        raise ValueError("discontinuous reference grid")
    return geom, headers, coeff


def fees(row, left, right, interior):
    base, geom = row['B'], row['G']
    residual = row['F'][1] + 1.885e-9
    w_lower = max(min(geom['W'], base['Wmin']) / UP, .612)
    jac = UP * geom['J']
    inverse_c = UP * min(jac / geom['amin'], 1 / .242)
    scale, du = geom['ds'], geom['du']
    inverse_w = max(base['iw'], geom['iw'])
    dw, dc, dm, dx = 2.001e-6, 1.001e-5, 1.801e-5, .010301
    if not geom['shell'] and interior:
        v, p, z, ss, st, aa = np.array(row['jets']) * UP + 1e-80
        dw = min(dw, UP * (2*v + scale*(1.54**2 + .72**2)
                           + (1+scale)*((3.08+p)*p + (1.44+z)*z)))
        dc = min(dc, UP * (scale*(base['C']+1) + (1+scale)*(aa+du*inverse_w*(1.54+p))))
        dm = min(dm, UP * (scale*(base['M']+1) + (1+scale)*(st+du*inverse_w*(.72+z))))
        dx = min(dx, UP * (scale*(base['X']+1) + (1+scale)*(ss+du*inverse_w*(1.54+p))))
    dj = 1.501 * dw / w_lower**2.5
    dd = min(geom['dA'], jac*dc + base['C']*dj)
    de = min(geom['dE'], jac*dm + base['M']*dj)
    raw = min(geom['dD'], jac*dx + base['X']*dj)
    k, x, m = base['K'], base['X'], base['M']
    dk = ((1+scale)*(2502*8.450e-13*geom['active'] + inverse_w**2*1.715475e-7*geom['shell'])
          + scale*k)
    typed = x*dj + jac*inverse_c*((2*m+dm)*dm + (k+dk)*dw + dk*7.278 + x*dc + 1.886e-9)
    if right <= 4.29 or left >= 7.11:
        dg = raw
    elif left >= 4.54 and right <= 6.86:
        dg = min(raw + jac*inverse_c*residual, typed)
    else:
        dg = min(raw + jac*inverse_c*residual, max(raw, typed))
    potential = geom['w']**2 * jac * (2*geom['K'] + 3*residual/w_lower)
    return np.array([dd, de, dg, potential]) * UP + 1e-60



def verify_scalar_prices():
    from fractions import Fraction as F
    from math import factorial

    d = lambda value: F(str(value))
    j, low, n = 20000, 354, 60000
    def exp_lower(x, degree):
        s = term = F(1)
        for k in range(1, degree + 1):
            term *= x / k
            s += term
        return s

    x = d(.267335669)
    foot_exp = exp_lower(x, 12) + x**13 / factorial(13) / (1 - x/14)
    foot = 3*d(5.225)/d(.911511)*d(1.000230)*foot_exp/d(.7981161361)
    assert foot < 29
    assert d(12.252)*d(2.090) < d(25.61)
    assert d(1.476)*d(2.090) < d(3.09)
    assert d(8.217)*d(2.090) + d(.79)/d(.898)**2/d(.242) < d(21.26)
    assert 2*d(14.91)*d(2.090) + 3*d(.79)/d(.612) < d(66.22)
    assert sum(map(d, [25.61, 6.18, 21.26, 66.22]))*38 < 10000
    delta = d(.015)*(j-low)
    body = 10000 / exp_lower(delta, 600)
    cap = F(10**14) / d(1.01)**(j-low)
    assert body < d('1.05e-124') and cap < d('1.27e-71')
    assert d(14.91)*d(7.278)/d(.898)**2 < 12**2
    assert (d(1.476)+12)/d(.242) < 56
    assert 12/d(.612)/d(.242) < 82
    assert (d(.391)*56+12*d(1.53)*d(1.726)/d(.612))/(d(.898)**2*d(.242)) < 380
    assert (d(.391)*d(8.217)/d(.242)+12*56*d(1.53)*d(1.726)/d(.612))/(d(.898)**2*d(.242)) < 15000
    assert 6**2 * 12 * 29**4 * (82**2 + 380**2 + 15000**2) < 10**18
    assert d(.143429934)*n > d(.000090)*(n+1)
    eps = d('4e-70')
    assert 121974907*eps+d(6.351968)*10**9 < d('6.353e9')
    assert 631394013*eps+d(182.507914)*10**9 < d('1.826e11')
    feedback = 10**6*eps*(d('6.353e9')+d('1.826e11'))
    assert feedback < d('7.56e-53') and F(10**6)/(1-feedback)<1000001
    assert (121974907+631394013)*d('1.220e-15') < d('1e-6')
    high = 1000001*(4/exp_lower(d(300), 600) + eps*d('1e-6'))
    assert high < d('4.1e-70')
    assert high*d('6.353e9') < d('3e-60') and high*d('1.826e11') < d('8e-59')


def prepare(bank, geometry, output):
    verify_scalar_prices()
    geom, headers, means = read_inputs(bank, geometry)
    nodes = np.array(geom['nodes'])
    if len(nodes) != 4120 or len(geom['rows']) != 4119:
        raise ValueError("incomplete true material geometry")
    edges = np.unique(np.r_[nodes, headers[:, 0], headers[-1, 1]])
    edges = edges[(edges >= nodes[0]) & (edges <= nodes[-1])]
    e = np.searchsorted(nodes[1:], edges[:-1], side='right')
    j = np.searchsorted(headers[:, 1], edges[:-1], side='right')
    if np.any(edges[1:] > headers[j, 1]) or np.any(edges[:-1] < headers[j, 0]):
        raise ValueError("missing bank slab")
    prices = np.array([fees(row, l, r, l >= nodes[0]+2**-16 and r <= nodes[-1]-2**-16)
                       for row, l, r in zip(geom['rows'], nodes[:-1], nodes[1:])])
    original = 11 * np.abs(headers[j, 2:6]) + 1e-16
    dd, de, dg = (prices[e, i]+original[:, i] for i in range(3))
    rows = np.c_[edges[:-1], edges[1:], headers[j, 0], headers[j, 1],
                 means[j, 0], means[j, 2], dd+de, dg+de, prices[e, 3]]
    if rows.shape != (13776, 15) or not np.all(np.isfinite(rows)):
        raise ValueError("wrong common refinement")
    data = np.ascontiguousarray(rows, dtype='<f8').tobytes()
    output.write_bytes(data)
    print(json.dumps(dict(commonCells=len(rows), first=edges[0], last=edges[-1],
                          maxLogMetricSlope=max(abs(r['G']['u']) for r in geom['rows']),
                          material=GEOMETRY, native=BANK, comparisonSHA256=digest(data)),
                     sort_keys=True))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    for key in ('bank', 'geometry', 'output'):
        parser.add_argument(key, type=Path)
    prepare(**vars(parser.parse_args()))
