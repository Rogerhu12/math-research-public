"""Emit the exact 1,001 dyadic knot data and eleven free accelerations for the widened shoulder."""
import argparse
import hashlib
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline, CubicSpline

def checked(path, expected):
    data = Path(path)
    if hashlib.sha256(data.read_bytes()).hexdigest() != expected:
        raise ValueError('frozen source identity differs')
    return np.load(data, allow_pickle=False)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('nested')
    ap.add_argument('guide')
    ap.add_argument('output')
    args = ap.parse_args()
    with checked(args.nested, 'ef3f79284d17c96d7ac0f65a980bc1ce29cea6cd50ddd9b00ff131893dde1845') as arc:
        s, r, x = (arc[k] for k in ('radial_grid', 'radius', 'metric_and_cap'))
    u = np.linspace(0., 1., 1001)
    with checked(args.guide, 'c9cfd21b7e98c5e3d84849a149c7e5f7bcf892dc4241a3b4bbba5a9fd49012e3') as g:
        nr, nm, length = int(g['nr']), int(g['nm']), float(g['guide_L'])
        knots = np.r_[np.zeros(4), np.linspace(0., 1., nr+1)[1:-1], np.ones(4)]
        b = BSpline(knots, np.eye(len(knots)-4), 3)(u)
        B = np.c_[b[:,3:-2], b[:,-2]+b[:,-1]]
        k = B.shape[1]
        hg = g['phase'][k*nm:k*(nm+1)]
        energy = CubicSpline(g['x'], np.log(g['E']), bc_type=((1,0.),(1,0.)))
        angular = CubicSpline(g['x'], np.log(g['G']), bc_type=((1,2*length/r[-1]),(1,0.)))
    primitive = CubicSpline(u, np.exp(energy(u)/2)).antiderivative()
    at = primitive(1)-primitive(u)
    val = np.exp(angular(u)/2)/(1+B@hg)
    cut = np.linspace(.014, s[-1]-.014, 13)
    free = [1.5866157584512293,1.8249379328599196,1.8249379328599196,1.8249379328599196,1.8249379328599196,1.824937932859919,1.6653160193255534,1.1716993026548534,0.4848750983584182,-0.9118608508493258,-1.343473980902936]
    def hexa(a):
        return ' '.join(float(v).hex() for v in np.ravel(a))
    rows = [hexa([.010,.450,r[0]]), str(len(at)), *(hexa(pair) for pair in zip(at[::-1],val[::-1])),
            str(len(cut)), hexa(cut), hexa(.009*x[:9]), hexa(free)]
    packet = ('\n'.join(rows)+'\n').encode('ascii')
    if hashlib.sha256(packet).hexdigest()!='a44681832d174c5e174257412e99cd85652ee66325813381a5c994dedf8ae400':
        raise ValueError('recovered dyadic packet differs')
    Path(args.output).write_bytes(packet)

if __name__=='__main__':
    main()
