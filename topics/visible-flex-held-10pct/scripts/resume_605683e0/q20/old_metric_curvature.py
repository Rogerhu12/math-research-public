"""Certify one intrinsic Gauss curvature of the original R127 q20 metric."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import subprocess
import sys


SCRIPTS = Path(__file__).resolve().parents[2]
INTERVALS = SCRIPTS / 'finite_closure/m3_m8_collar_disk'
R127 = SCRIPTS.parent / 'notes/2026-11-29-f9f458c8-q20-actual-meridian-distance.json'
PORT = 'fd2bdd92b8e76ef9746c60a9d2d66213ae796bb29fc96e1c111bac4ccbbb84c9'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def change(source, original, improved):
    if source.count(original) != 1:
        raise ValueError(f'Expected one occurrence of {original!r}')
    return source.replace(original, improved)


def point_integrator():
    source = INTERVALS / 'certify_background_integrals_v2.py'
    assert digest(source) == '2fb5d74212176efd8229133b3439b6f083ea96d8b26a7e95240d58620cdc7249'
    s = source.read_text()
    lo = s.index('            S, Sp = smooth(x)')
    hi = s.index('            vals = [A,B,w*A,w*B]', lo)
    geometry = s[lo:hi]
    s = change(s, '        for panel in range(a.panels):\n            x = interval(mp.mpf(panel)/a.panels, mp.mpf(panel+1)/a.panels)\n'+geometry,
               '        def sample(x):\n'+geometry+'''            return w, dz, E, A, B
        def flux_at(x):
            w, _, E, _, _ = sample(x)
            return w / iv.sqrt(E)
        ordinary = n != 0 or j != 8
        if ordinary:
            previous = flux_at(point(0))
        for panel in range(a.panels):
            x = interval(mp.mpf(panel)/a.panels, mp.mpf(panel+1)/a.panels)
            w, dz, E, A, B = sample(x)
            if n == 0 and j == 1 and panel*64 == 59*a.panels:
                partial = list(cell_sum)
                witness = sample(point(mp.mpf(59)/64))
            if ordinary:
                following = flux_at(point(upper(x)))
                panel_secant = abs(following-previous) * a.panels / 8
                if lower(dz) >= 0 or upper(dz) <= 0:
                    A = panel_secant
                else:
                    A = interval(max(lower(A), lower(panel_secant)), upper(A))
                previous = following
''')
    end = s.index('result = dict(scope=')
    return s[:end]+'''r = r1 + partial[0] + normalization*partial[1]
w, dz, E, A, B = witness
rx = A + normalization*B
km = w*dz/(rx*E*iv.sqrt(E)); kt = w/(r*iv.sqrt(E))
K = w*w*dz/(r*rx*E*E)
assert lower(K) <= upper(km*kt) and upper(K) >= lower(km*kt)
output = {key:bound(z) for key,z in dict(normalization=normalization,r1=r1,
    partial_A=partial[0],partial_B=partial[1],r=r,w=w,dlogw_dx=dz,dr_dx=rx,
    k_meridian=km,k_parallel=kt,K=K).items()}
output.update(cells=N,panels=a.panels,precision=iv.dps,x='59/64',raw_cell=0,raw_piece=1,
    source_interval_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
a.out.write_text(json.dumps(output,indent=2)+'\\n')
'''


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source-topic', type=Path, required=True)
    p.add_argument('--port', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    a = p.parse_args()
    dest = a.out.resolve()
    dest.mkdir(parents=True, exist_ok=True)
    dump = INTERVALS / 'dump_background_constants.mjs'
    assert digest(a.port) == PORT
    assert digest(dump) == '4eb4a93f98987bf9371c5078d7d713ec350c8d5c3b1900bd8d2af4dfaae1a774'
    assert digest(a.source_topic / 'scripts/closing_weighted_tail.mjs') == '740e672edee58cff7a15f89d75e181577dd439c1c62777c57d0d0ab1af32141e'
    constants = dest / 'constants.json'
    subprocess.run(['node', dump, a.source_topic, a.port, constants], check=True)
    generated = dest / 'point-integrator.py'
    generated.write_text(point_integrator())
    result = dest / 'intervals.json'
    subprocess.run([sys.executable, generated, '--input', constants, '--out', result,
                    '--cells', '16', '--panels', '128'], check=True)
    fields = json.loads(result.read_text())
    f = Fraction
    Klo = f(fields['K']['lower_exact'])
    previous = json.loads(R127.read_text())
    assert previous['port_sha256'] == PORT
    z = f(previous['cut']['z_min']['exact'])
    e = f(21, 2000)
    dl = 2*(z-e)
    assert z>f('1.2716046073') and dl>f('2.5222092')
    assert Klo > f('15.75') and Klo*dl**2 > 100
    fields.update(port_sha256=PORT, r127_cut_z_lower_exact=str(z), prefix_C0_upper=str(e),
                  diameter_lower_exact=str(dl), Klo_times_diameter_lower_squared=str(Klo*dl**2))
    (dest/'certificate.json').write_text(json.dumps(fields, indent=2)+'\n')
    print(json.dumps({key:fields[key] for key in ['normalization','r','K','diameter_lower_exact']}))


if __name__ == '__main__':
    main()
