"""Recenter the angular origin on each latitude of the two spatial sleeves."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib, importlib.util, json
import numpy as np

def source(name, digest):
    p = Path(__file__).with_name(name + '.py')
    if hashlib.sha256(p.read_bytes()).hexdigest() != digest:
        raise ValueError(name)
    spec = importlib.util.spec_from_file_location(name, p)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

D = source('3f95_r262_spatial_pulse_descent', '2f0700c583c4a062d66838e2c91a66ba666bedb21b3674519b057418827c8d47')
P = source('3f95_r262_spatial_pulse_jets', 'c333fa992d9248af53cb24d088b85a9b2c76648660761f29cdb234904600118a')
K0 = -Q(159, 250)
def bounds():
    pulse = D.pulse()
    o = D.model(pulse)
    peak0 = pulse['positive_lo'] * (D.B - D.A)
    peak1 = pulse['positive_hi'] * (D.B - D.A)
    lo = min(-peak1, -2*pulse['quarter_end_hi'])
    hi = max(Q(0), peak1 - 2*pulse['quarter_end_lo'])
    radius = max(abs(lo-K0), abs(hi-K0))
    w0, err0 = D.bound(o, peak0, True)
    w1, err1 = D.bound(o, radius, False)
    lower, upper = Q(221, 1000), Q(108, 1000)
    assert 0 < w0 and w0**2*(1+lower+err0) > (lower+err0)**2
    assert 0 < err1 < upper and w1**2*(1+upper-err1) < (upper-err1)**2
    assert o['r']/o['D'] > Q(1,10) and o['held']/o['D'] > Q(1,20)
    assert o['H']/o['D'] > Q(1,5) and o['quotient'] > 0
    return dict(primitive_lo=lo, primitive_hi=hi, centered_radius=radius,
                old_Gram_lower=lower, new_Gram_upper=upper,
                old_shear_lower=w0, new_shear_upper=w1, scalar_diag_error=err1,
                reach_over_D=o['r']/o['D'], held_over_D=o['held']/o['D'],
                H_over_D=o['H']/o['D'], quotient_over_D=o['quotient']/o['D'])

class MarkedCapsule:
    def __init__(self, n=40):
        self.source = P.PulseCapsule(n)
        self.FH = 1-self.source.body.width*self.source.kbar

    def evaluate(self, t, s, u):
        m = self.source
        q, z, qs, zs = m.body.meridian(s)
        r, rs, kb = -q, -qs, m.kbar
        c = float(P.V.C.S.C)
        y = s % m.body.period
        rss = 0.
        for start, sign in ((2*c, 1.), (4*c+1., -1.)):
            if start < y < start+1.:
                v = y-start
                k = np.pi/(1-float(P.V.C.S.E))*m.smooth(min(v,1-v)/float(P.V.C.S.E))
                rss = sign*k*np.cos(P.V.C.S.angle(v))
        f = 1-r*kb
        d = float(Q(3,20)*K0)
        bt = d*(1/f-1/self.FH)
        bs = t*d*kb*rs/f**2
        bss = t*d*(kb*rss/f**2+2*kb**2*rs**2/f**3)
        x = m.evaluate(t,s,u+t*bt)
        return dict(P=x['P'], U=x['U'], V=x['V']+bs*x['U'],
                    A=x['A']+2*bs*x['B']+bs**2*x['D']+bss*x['U'],
                    B=x['B']+bs*x['D'], D=x['D'],
                    phase=x['phase']+bt*x['U'])

def fixture():
    old = P.PulseCapsule()
    new = MarkedCapsule()
    step = 3e-6
    err = initial = flat = hold = 0.
    for t,s,u in ((.52,.16,.17),(.23,.821,2.2),(.81,1.311,4.11),
                  (.43,1.87,5.13),(.62,2.63,1.38),(.77,3.11,5.6)):
        x = new.evaluate(t,s,u)
        p = old.evaluate(0,s,u)
        q = new.evaluate(0,s,u)
        initial = max(initial, *(np.max(np.abs(p[k]-q[k])) for k in ('P','U','V','B','A','D')))
        for dim, k, d in ((0,'P','phase'),(1,'P','V'),(1,'V','A'),(1,'U','B'),
                          (2,'P','U'),(2,'U','D'),(2,'V','B')):
            pos = [t,s,u]; neg = pos.copy()
            pos[dim] += step; neg[dim] -= step
            fd = (new.evaluate(*pos)[k]-new.evaluate(*neg)[k])/(2*step)
            err = max(err, np.max(np.abs(fd-x[d])))
        if s<.6 or 1.6<s<2.2:
            F = 1+new.source.body.meridian(s)[0]*new.source.kbar
            flat = max(flat,abs(x['V']@x['V']-1),abs(x['U']@x['U']-F**2),abs(x['U']@x['V']))
    for s in np.linspace(1.6,2.2,7):
        for u in (0.001, 0.002, 0.003):
            hold = max(hold,np.linalg.norm(new.evaluate(1,s,u)['P']-new.evaluate(0,s,u)['P']))
    assert initial == 0 and err < 3e-8 and max(flat,hold)<5e-13
    return dict(initial=initial, spatial_and_phase_FD=err, flat_sleeve_Gram=flat, held=hold)
if __name__ == '__main__':
    print(json.dumps({k:float(v) for k,v in bounds().items()},sort_keys=True))
    print(json.dumps(fixture(),sort_keys=True))
