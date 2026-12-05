"""Outward material-moment enclosures for the negative circular curvature."""
import ctypes,hashlib,json,math,sys
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import numpy as np
def run(rim,lib,K):
    if hashlib.sha256(Path(rim).read_bytes()).hexdigest()!='3369677831517a6198f641d8a94821e3070d085e9cd56d88dda7f0604f16687d':
        raise ValueError('different R407 dyadics')
    z=np.load(rim);s=np.ascontiguousarray(z['state'],dtype=np.complex128);F=np.ascontiguousarray(z['F']);fe=z['FE']
    p=Path(__file__).with_name('2026-12-05-a95a6ced-negative-jet-slab-check.py')
    sc=spec_from_file_location('audit',p);a=module_from_spec(sc);sc.loader.exec_module(a)
    M=len(s[0])-1;N=1<<19;up=a.up
    pd=ctypes.POINTER(ctypes.c_double);ptr=lambda x:x.ctypes.data_as(pd)
    dll=ctypes.CDLL(str(Path(lib).resolve()));R=dll.astro_circular
    R.argtypes=[pd,pd,ctypes.c_int,ctypes.c_int,ctypes.c_int,pd];R.restype=ctypes.c_int
    out=np.zeros(K+1)
    if R(ptr(s),ptr(F),M,N,K,ptr(out)):raise ArithmeticError('evaluation failed')
    wv=a.W(s[1],2);Fjet=a.W(F,2)+fe[:3];f0,f1,f2=Fjet
    # R407's final true lower bound is 1.24047084. Pay the separate
    # unscaled donor/finite discrepancy to bound the finite quotient.
    ve=8.807e-7;vmin=1.24047084-ve
    c0=up(1/vmin);c1=up(wv[1]/vmin**2);c2=up(wv[2]/vmin**2+2*wv[1]**2/vmin**3)
    E=np.finfo(np.longdouble).eps;ef=up(81*E*(np.log2(N)+1)**2*(1+wv[0]+f0))
    roundout=up(2e-10+(K+2)*(4*ef+150*E*(np.log2(N)+1)+2e-18)*(1+f0)*(1+c0)**2+
                  (N+30)*E*(1+c0)*(1+f0))
    result=[]
    for j,q in enumerate(out):
        n=2*j
        G2=up((c2+2*n*c1*f0+c0*(n*n*f0*f0+n*f1))*f0+2*(c1+n*c0*f0)*f1+c0*f2)
        periodic=up((math.pi/N)*c0*n*abs(F[0]-1)*f0)
        spatial=up((math.pi/N)**2*G2/12+periodic+roundout)
        field=up(ve/(vmin*1.24047084)+c0*fe[0]+math.pi*fe[0]*n*c0*f0)
        err=up(spatial+field)
        result.append([2*j,float(np.nextafter(q-err,-np.inf)),float(np.nextafter(q+err,np.inf))])
    print(json.dumps(dict(normalizedCircularMoments=result,rawRimSHA256=hashlib.sha256(Path(rim).read_bytes()).hexdigest())))
if __name__=='__main__':run(sys.argv[1],sys.argv[2],int(sys.argv[3]))
