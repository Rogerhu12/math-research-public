"""Noncircular outer cuff with two exact circular arcs, in rotating-frame coordinates."""
import numpy as np
from numpy.polynomial.legendre import leggauss

def bump(v, mirror=False):
    x = 6*(np.asarray(v) - np.pi/2)/np.pi
    f = np.zeros_like(x)
    fp = np.zeros_like(x)
    mask = np.abs(x) < 1
    y = 1/(1 - x[mask]**2)
    f[mask] = np.exp(1 - y)
    fp[mask] = -(12/np.pi)*x[mask]*y**2*f[mask]
    if mirror:
        fp[mask] = (6/np.pi)*f[mask] + x[mask]*fp[mask]
        f[mask] *= x[mask]
    return f, fp

def cuff(radius, amplitude, angles, order=64, mirror=False):
    """Return the position difference and its two native-frame angular derivatives.

    Each returned (len(angles),3) value is to be multiplied by 1-q(y) on the
    shell. The world-space frame rotation is differentiated exactly as for the
    pilot inner() function. The final complex scalar is the upper arc center.
    """
    angles = np.asarray(angles, dtype=float)
    v2 = np.mod(angles, 2*np.pi)
    sign = np.where(v2 < np.pi, 1., -1.)
    v = np.mod(v2, np.pi)
    nodes, weights = leggauss(order)
    lo = np.pi/3
    hi = 2*np.pi/3

    def increment(limit):
        span = np.clip(np.asarray(limit) - lo, 0., hi-lo)[..., None]
        x = lo + span*(1 + nodes)/2
        f, _ = bump(x, mirror)
        vals = 1j*radius*np.exp(1j*x)*np.expm1(1j*amplitude*f)
        return span[..., 0]*(vals @ weights)/2

    center = -increment(hi)/2
    shift = sign*(center + increment(v))
    native = np.exp(-1j*angles)*shift
    f, fp = bump(v, mirror)
    twist = np.expm1(1j*amplitude*f)
    du = 1j*(radius*twist - native)
    duu = radius*(twist - amplitude*fp*(1 + twist)) - native
    def xyz(z):
        return np.stack((z.real, z.imag, np.zeros_like(z.real)), axis=-1)
    return xyz(native), xyz(du), xyz(duu), center

if __name__ == '__main__':
    R=1.6235443409
    u=np.linspace(-2*np.pi,2*np.pi,4097)
    for b in (.001,.01,.02,.05):
        d,da,daa,c=cuff(R,b,u,128)
        e=8*np.sqrt(2)*R*c.imag
        print(f"b={b:g} center={c!r} mark squared-chord change={e:.12g} max |outer shift|={np.max(np.linalg.norm(d,axis=-1)):.12g}")
        assert c.imag > .17*R*b
        d2,da2,daa2,c2=cuff(R,b,u,192)
        print("128/192 difference",np.max(np.abs(d-d2)))

    d, da, daa, c = cuff(R, .02, u, 128, mirror=True)
    delta = -8*np.sqrt(2)*R*c.real*np.sin(np.pi/24)
    print('mirror b=.02, center', c, 'squared-chord change', delta)
    assert c.real<0 and abs(c.imag)<1e-14 and delta>0
    assert np.max(abs(d[:,0]-d[::-1,0]))<1e-13
    assert np.max(abs(d[:,1]+d[::-1,1]))<1e-13
