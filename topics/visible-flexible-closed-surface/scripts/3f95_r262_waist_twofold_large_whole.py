"""Whole-ring Gram enclosure for the three fixed larger twofold R395 shoulders."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import inspect
import json
from math import factorial
from pathlib import Path

import numpy as np
from mpmath import iv

HERE = Path(__file__).resolve().parent
SOURCE = '8d52d679305da3b3af74e84af0e470a1958ce2a6201a79d919e19c89649cb270'
ALLOWED = (Q(2,25), Q(9,50), Q(23,100))
BUDGET = Q(1, 2500000000)


def strip(alpha):
    if alpha not in ALLOWED:
        raise ValueError('Expected one of the three larger fixed cuffs')
    X = Q(1,5)
    width = Q(3,25)
    cosh = lambda x: 1/(1-x*x/2)
    sinh = lambda x: x/(1-x*x/6)
    amp = alpha*cosh(2*X)
    d = 2*amp
    h,c = sinh(amp),cosh(amp)
    p = h*h + d*d
    # Jensen, k² <= mean(1+4 alpha² cos² 2xi) = 1+2 alpha².
    k = 1+alpha**2
    assert p < Q('.316') and k < Q('1.054')
    assert width + X*(p+k-1) < X
    # sqrt has positive real part throughout, |w-1|<=|w²-1|<=p.
    # Thus |1-w/k|<=p+k-1 when 1<k (verified by the real integral).
    wlow = Q('.82')
    assert 1-p > wlow**2 and 1+p < 2
    lamlo,lamhi = Q('.08'),Q('.34')
    T = max(c*cosh(X),h)
    N = max((c+d*h)*cosh(X),d*c)/wlow
    B = 2*T*N
    e = N+lamhi*B
    normal = 2*e*T
    U0 = (c*c+2*d*d)*h+4*c*amp
    Up = c*d*(c*c+2*h*h+2*d*d+4)+12*h*d*amp
    logw = (c*h*d+4*d*amp)/wlow**2
    omega = k*U0/wlow**3
    beta = omega/lamlo
    bu = (k/wlow)**2*(Up+3*U0*logw)/(wlow**2*lamlo)
    a = lamhi*beta**2/Q('1.02')
    au = 2*lamhi*beta*bu/Q('1.02')
    A,eu = a*normal,T+omega*normal
    Au = au*normal+a*(omega*e+lamhi*T)
    native = max(e+A/10,Q('1.02')*T+eu/10+Au/200)
    assert native < 10**5
    # The physical archives contain at most 72 positive modes.
    # exp(.12*72)<10000 follows from the positive exponential series.
    y = width*72
    exp_hi = sum(y**j/factorial(j) for j in range(80))+y**80/factorial(80)/(1-y/81)
    assert exp_hi < 10000
    tangent = native+145*6*Q('.9')*128*2500*exp_hi
    assert 3*tangent*tangent+2 < 10**54
    return dict(strip=str(width),analytic_w_cap=2,complex_native_cap=float(native))


def real_moments(alpha,angular):
    # z=4xi; w is even and 2pi-periodic in z, analytic with |w|<2 for
    # |Im z|<=.8 by strip(). The real FFT degree 72 uses all 256 samples.
    N,K = 256,72
    I = angular.as_iv
    a = I(alpha)
    cosine = [iv.cos(2*iv.pi*j/N) for j in range(N)]
    w = []
    for j in range(N):
        ell = a*iv.sin(iv.pi*j/N)
        d = 2*a*iv.cos(iv.pi*j/N)
        w.append(iv.sqrt(iv.cos(ell)**2+d**2))
    alias = 4*iv.exp(-I(Q(4,5))*(N-K))/(1-iv.exp(-I(Q(4,5))*N))
    primitive_tail = iv.exp(-I(Q(4,5))*(K+1))/((K+1)*(1-iv.exp(-I(Q(4,5)))))
    if alias >= I(Q(1,10**60)) or primitive_tail >= I(Q(1,10**24)):
        raise ArithmeticError('Insufficient Fourier quadrature')
    alias_interval = iv.mpf([-1,1])*I(Q(1,10**60))
    c = [sum(w[j]*cosine[(j*k)%N] for j in range(N))/N + alias_interval for k in range(K+1)]
    k = c[0]
    lam = iv.sqrt(k*k-1)
    # Real inverse slope w/k >= cos(alpha)/(1+alpha²) > .90.
    if not (1<float(k.a) and float(k.b)<1.054 and .08<float(lam.a) and float(lam.b)<.34):
        raise ArithmeticError('Different real curvature')
    if (1-alpha**2/2)/(1+alpha**2)<=Q('.90'):
        raise ArithmeticError('Inverse slope gap')
    sine = {}
    dropped = I(Q(1,10**24))
    for j in range(1,K+1):
        term = c[j]/(2*j)
        if abs(term).b < I(Q(1,10**23)):
            dropped += abs(term)
        else:
            sine[j] = term
    return k,sine,iv.mpf([-1,1])*dropped


def make(alpha):
    metadata = strip(alpha)
    path = HERE/'3f95_r262_waist_twofold_whole_gram_recovered.py'
    if hashlib.sha256(path.read_bytes()).hexdigest()!=SOURCE:
        raise ValueError('Changed inherited physical kernel')
    spec = importlib.util.spec_from_file_location('twofold_original_body',path)
    prior = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prior)
    original = prior.numerical

    def numerical(name,path,src,g=None):
        if name=='twofold_real_seam':
            src=prior.alter(src,[
                ('for _ in range(5):xi=u-', 'for _ in range(24):xi=u-'),
                ('float(abs(residual).b)/.998', 'float(abs(residual).b)/.90'),
                ('v=iv.sin(2*x)/32;d=2*iv.cos(2*x)/32',
                 'v=as_iv(amplitude)*iv.sin(2*x);d=2*as_iv(amplitude)*iv.cos(2*x)')])
            mod=original(name,path,src,g)
            mod.amplitude=alpha
            moments=real_moments(alpha,mod)
            mod.primitive=lambda:moments
            return mod
        if name=='true_twofold_gram':
            src=prior.alter(src,[
                ('BUDGET = Q(2,10**12)','BUDGET = Q(1,2500000000)'),
                ('[4e-14]*5','[3e-12]*5'),
                ('(1.01,1.01,1.,1.2,5.)','(1.1,1.1,4.,3.,35.)'),
                ('kmax > 324','kmax > 72'),
                ('max(amplitude)>=.2 or max(roundoff)>=2e-15',
                 'max(amplitude)>=1.5 or max(roundoff)>=1e-14'),
                ('max(max_correction)>.08 or max_frame_velocity>1.2',
                 'max(max_correction)>.4 or max_frame_velocity>1.8')])
        return original(name,path,src,g)
    prior.numerical=numerical
    def actual_angular():
        filename = '3f95_r262_waist_rolled_angular_bounds'
        angular_path, source = prior.fixed(filename,
            'e9acf6a251d8c01edcd758ea0774155ba1ca425e314bc132754ddd6379bb252c')
        # Replace the angular geometry on the preserved R419 frame.  The
        # primitive for the new amplitude is computed separately above.
        source = prior.alter(source, [
            ('np.sin(6*j*xi)', 'np.sin(4*j*xi)'),
            ('iv.sin(6*j*x)', 'iv.sin(4*j*x)'),
            ('v=iv.sin(3*x)/64;d=3*iv.cos(3*x)/64',
             'v=iv.sin(2*x)/32;d=2*iv.cos(2*x)/32'),
            ('-9*c*v', '-4*c*v'),
            ('2*d*d-9)-27*h*d*v', '2*d*d-4)-12*h*d*v'),
            ('-9*d*v', '-4*d*v'),
        ])
        return numerical('twofold_real_seam', angular_path, source)

    prior.angular=actual_angular
    src=prior.alter(inspect.getsource(prior.build),[
        ('float(k.b)<1.002 and .037<float(lam.a) and float(lam.b)<.041',
         'float(k.b)<1.054 and .08<float(lam.a) and float(lam.b)<.34')])
    scope=dict(vars(prior))
    exec(compile(src,str(path),'exec'),scope)
    return scope['build'](),metadata


def scalar_budget():
    # For all sampled physical fields each Fourier tangent error is bounded
    # by its verified six-Hermite-term error plus the 12-term-block error
    # (root rounding, complex multiplication, pairwise summation).
    ef=Q('3e-12');ec=Q('1e-14')+Q('1.5e-14')+Q('1e-16')
    # The accurate native vector and its error both enter the quadratic
    # expansion only in products with corrections or powers of l<=.1.
    en=Q('1.13')*ef+Q('5e-15')
    dot=lambda x,y,ex,ey:3*(x*ey+y*ex+ex*ey)+Q('2e-15')*(3*x*y+1)
    errs=[dot(Q(v),Q(u),ef,ef) for v,u in
          [('4','4'),('1.1','35'),('4','3'),('4','35'),('3','35'),('35','35')]]
    baseline=max(Q('.01')*errs[0],
                 Q('.01')*(errs[1]/2+errs[2])+Q('.001')*errs[3]/2,
                 Q('.001')*errs[4]+Q('.0001')*errs[5]/4)
    cross=dot(Q('1.8'),Q('.4'),en,ec)
    correction=dot(Q('.4'),Q('.4'),ec,ec)
    # Covers node-radius and target roundoff, real l-polynomial products and
    # final summation, including the computed representative in each bound.
    bound=baseline+2*cross+correction+Q('2e-13')
    if not bound<BUDGET:
        raise ArithmeticError('Point rounding budget')
    return float(bound)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('field',type=Path)
    ap.add_argument('--amplitude',required=True,type=Q)
    args=ap.parse_args()
    proof,meta=make(args.amplitude)
    frame=proof.ang.angular(8192)
    result=proof.check(args.field,frame,proof.base.samples(20))
    print(json.dumps(dict(amplitude=str(args.amplitude),derived_point_budget=scalar_budget(),
                          frame_errors=list(map(float,frame[2])),**meta,**result)),flush=True)
