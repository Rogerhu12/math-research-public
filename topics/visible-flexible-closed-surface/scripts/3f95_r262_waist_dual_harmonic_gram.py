"""Original R395 Gram metric on the entire shoulder with latitude .30 sin(2xi)+.0075 sin(6xi)."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import inspect
import json
from math import factorial
from pathlib import Path

from mpmath import iv

HERE=Path(__file__).resolve().parent
A,B=Q(3,10),Q(3,400)
SOURCE_LARGE='d0fb215854f7e93547cb9bebdd391dc40c5ca6899ba4f346d8584b348984a560'
SOURCE_KERNEL='8d52d679305da3b3af74e84af0e470a1958ce2a6201a79d919e19c89649cb270'
SOURCE_ANGULAR='e9acf6a251d8c01edcd758ea0774155ba1ca425e314bc132754ddd6379bb252c'


def frozen(name,digest):
    path=HERE/(name+'.py')
    if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
        raise ValueError('Changed directed dependency '+name)
    spec=importlib.util.spec_from_file_location(name,path)
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def strip():
    X,width=Q(1,5),Q(9,100)
    def hyp(y,power):
        total=sum(y**j/factorial(j) for j in range(power,26,2))
        n=26+power
        return total+y**n/factorial(n)/(1-y*y/((n+1)*(n+2)))
    c2,c6=hyp(2*X,0),hyp(6*X,0)
    v=A*c2+B*c6
    d=2*A*c2+6*B*c6
    dd=4*A*c2+36*B*c6
    ddd=8*A*c2+216*B*c6
    c,h=hyp(v,0),hyp(v,1)
    p=h*h+d*d
    k=1+A*A+9*B*B
    wlow=Q('.58')
    if not (p<Q('.653') and 1-p>wlow*wlow and 1+p<4):
        raise ArithmeticError('Complex speed enclosure')
    # For the principal root Re(w)>=sqrt(1-p). Consequently
    # |w-1|=|w^2-1|/|1+w|<=p/(1+wlow).
    contraction=p/(1+wlow)+k-1
    if not (contraction<Q('.51') and width+X*contraction<X):
        raise ArithmeticError('True material inverse strip')
    lamlo,lamhi=Q('.360'),Q('.362')
    T=max(c*hyp(X,0),h)
    N=max((c+d*h)*hyp(X,0),d*c)/wlow
    binormal=2*T*N
    e=N+lamhi*binormal
    normal=2*e*T
    U=(c*c+2*d*d)*h+c*dd
    Up=c*d*(c*c+2*h*h+2*d*d)+3*h*d*dd+c*ddd
    logw=d*(dd+c*h)/(wlow*wlow)
    om=k*U/wlow**3
    beta=om/lamlo
    bu=(k/wlow)**2*(Up+3*U*logw)/(wlow**2*lamlo)
    aa=lamhi*beta**2/Q('1.02')
    au=2*lamhi*beta*bu/Q('1.02')
    Acc,eu=aa*normal,T+om*normal
    Au=au*normal+aa*(om*e+lamhi*T)
    native=max(e+Acc/10,Q('1.02')*T+eu/10+Au/200)
    if native>10000:
        raise ArithmeticError('Complex native tangents')
    # The componentwise coefficient cap .9, width>1/2500 and kmax<=72
    # are checked per archive below. exp(.09*72)<1000; use its rational series.
    z=width*72
    expo=sum(z**j/factorial(j) for j in range(50))+z**50/factorial(50)/(1-z/51)
    if expo>=1000:
        raise ArithmeticError('Complex Fourier correction')
    tangent=native+145*6*Q('.9')*128*2500*expo
    if 3*tangent*tangent+2>=10**54:
        raise ArithmeticError('Complex complete Gram majorant')
    return {'material_strip':str(width),'inverse_contraction_upper':float(contraction),
            'native_tangent_cap':float(native)}


def make():
    meta=strip()
    large=frozen('3f95_r262_waist_twofold_large_whole',SOURCE_LARGE)
    parent=frozen('3f95_r262_waist_twofold_whole_gram_recovered',SOURCE_KERNEL)
    actual=parent.numerical
    # Reuse the exact same directed 256-point cosine rule and its uniform
    # coefficient/tail proof. Speed is even and periodic in z=4xi.
    src=parent.alter(inspect.getsource(large.real_moments),[
        ('a = I(alpha)','a,b = I(A),I(B)'),
        ('ell = a*iv.sin(iv.pi*j/N)',
         'ell = a*iv.sin(iv.pi*j/N) + b*iv.sin(3*iv.pi*j/N)'),
        ('d = 2*a*iv.cos(iv.pi*j/N)',
         'd = 2*a*iv.cos(iv.pi*j/N) + 6*b*iv.cos(3*iv.pi*j/N)'),
        ('1.054 and .08<float(lam.a) and float(lam.b)<.34',
         '1.064 and .360<float(lam.a) and float(lam.b)<.362'),
        ("(1-alpha**2/2)/(1+alpha**2)<=Q('.90')",
         "(1-(A+B)**2/2)/(1+A*A+9*B*B)<=Q('.87')")])
    scope=dict(vars(large),A=A,B=B)
    exec(compile(src,large.__file__,'exec'),scope)
    moments=scope['real_moments']
    def angular():
        path,s=parent.fixed('3f95_r262_waist_rolled_angular_bounds',SOURCE_ANGULAR)
        s=parent.alter(s,[
          ('for _ in range(5):xi=u-', 'for _ in range(32):xi=u-'),
          ('np.sin(6*j*xi)','np.sin(4*j*xi)'),('iv.sin(6*j*x)','iv.sin(4*j*x)'),
          ('float(abs(residual).b)/.998','float(abs(residual).b)/.87'),
          ('v=iv.sin(3*x)/64;d=3*iv.cos(3*x)/64',
           'a,b=as_iv(A0),as_iv(B0)\n        v=a*iv.sin(2*x)+b*iv.sin(6*x)\n        d=2*a*iv.cos(2*x)+6*b*iv.cos(6*x)\n        dd=-4*a*iv.sin(2*x)-36*b*iv.sin(6*x)\n        ddd=-8*a*iv.cos(2*x)-216*b*iv.cos(6*x)'),
          ('U=(c*c+2*d*d)*h-9*c*v','U=(c*c+2*d*d)*h+c*dd'),
          ('Up=c*d*(c*c-2*h*h+2*d*d-9)-27*h*d*v',
           'Up=c*d*(c*c-2*h*h+2*d*d)+3*h*d*dd+c*ddd'),
          ('logw=(-c*h*d-9*d*v)/(w*w)','logw=d*(dd-c*h)/(w*w)')])
        obj=actual('dual_harmonic_seam',path,s,dict(A0=A,B0=B))
        m=moments(A,obj)
        obj.primitive=lambda:m
        return obj
    def build_module(name,path,s,g=None):
        if name=='true_twofold_gram':
            s=parent.alter(s,[
              ('BUDGET = Q(2,10**12)','BUDGET = Q(1,2500000000)'),
              ('[4e-14]*5','[3e-12]*5'),
              ('(1.01,1.01,1.,1.2,5.)','(1.1,1.1,4.,3.,35.)'),
              ('kmax > 324','kmax > 72'),
              ('max(amplitude)>=.2 or max(roundoff)>=2e-15',
               'max(amplitude)>=1.5 or max(roundoff)>=1e-14'),
              ('max(max_correction)>.08 or max_frame_velocity>1.2',
               'max(max_correction)>.4 or max_frame_velocity>1.8'),
              ('K=1536','K=2048'),
              ('    if 2*iv.mpf(10)**54*iv.exp(-I(Q(3,25))*(K+1))/(1-iv.exp(-I(Q(3,25))))>=I(tail):',
               '    if 2*iv.mpf(10)**54*iv.exp(-I(Q(9,100))*(K+1))/(1-iv.exp(-I(Q(9,100))))>=I(tail):')])
        return actual(name,path,s,g)
    parent.angular=angular
    parent.numerical=build_module
    src=parent.alter(inspect.getsource(parent.build),[
        ('float(k.b)<1.002 and .037<float(lam.a) and float(lam.b)<.041',
         'float(k.b)<1.064 and .360<float(lam.a) and float(lam.b)<.362')])
    scope=dict(vars(parent))
    exec(compile(src,parent.__file__,'exec'),scope)
    gram=scope['build']()
    return gram,meta,large.scalar_budget()


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('field',type=Path)
    args=ap.parse_args()
    gram,meta,budget=make()
    frame=gram.ang.angular(8192)
    result=gram.check(args.field,frame,gram.base.samples(20))
    print(json.dumps(dict(**meta,derived_point_budget=budget,
                          frame_errors=list(map(float,frame[2])),**result)),flush=True)
