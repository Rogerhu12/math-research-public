"""Compare the exact R399/R405 harmonics and the true negative primitive."""
import ctypes,math
from pathlib import Path
import numpy as np

WEIGHTS=np.array([
  -0.161229027357508, 0.011615877253642482, -0.0046919401661651905,
  -0.013345202504127013, 0.004278625201640941, -0.0031038913024428816,
  -0.004274966785925956, 0.0020721845557442418, -0.002255260639573163,
  -0.0018122378934278577, 0.0012412708514063701, -0.0017519141585891603,
  -0.0007658060201734677, 0.0007458146805150304, -0.0013878184218468533,
  -0.0002454926566964651, 0.0004132565624658895, -0.0010982099005289632,
  0.000029384476048661013, 0.00018094892545209408, -0.0008583093560374126,
  0.00017239489913491586, 0.00001648976744589766, -0.0006557149112637255,
  0.00023753395085639758, -0.0000980226203117792, -0.0004839154448048466,
  0.00025433814589429296, -0.00017381782084884765, -0.00033925365917235404,
  0.00024083279550287263, -0.00021888681951525262, -0.00021935794657591053,
  0.00020896322486313386, -0.00023950510423555806, -0.00012235715807398686,
  0.00016711606371537247, -0.00024095800440509586, -0.00004647587435557265,
  0.00012136951249044717, -0.00022788245542195327, 0.000010167993037151916,
  0.00007615176733119126, -0.00020441143846375797, 0.000049638557539152976,
  0.000034617031953103436, -0.00017421840036023337, 0.00007418392011569616])
def compare(state,F,FE,library,N,wu,wv,fj,vmin,Br,Brr,B,Eu,Eu1,Ev,weights=None,grid_factor=4):
    original=weights is None
    weights=WEIGHTS if original else np.ascontiguousarray(weights,dtype=float)
    modes=len(weights)
    if not (1<=modes<=2048 and grid_factor>=1):raise ValueError("invalid target degree or grid")
    N=grid_factor*N
    f=.65;fm=f-FE[0];step=math.pi/N
    up=lambda x:abs(x)*(1+5e-12)+1e-280
    f0,f1,f2=fj[:3];T=[up(sum(abs(weights)*(2*np.arange(1,modes+1))**j)) for j in range(3)]
    lib=ctypes.CDLL(str(Path(library).resolve()))
    R=lib.astro_compare48 if original else lib.astro_compare_trial
    pd=ctypes.POINTER(ctypes.c_double)
    R.restype=ctypes.c_int;R.argtypes=[pd,pd,pd]+[ctypes.c_int]*(2 if original else 3)+[pd]
    data=np.zeros(7);ptr=lambda a:a.ctypes.data_as(pd)
    count=[] if original else [modes]
    ans=R(ptr(np.ascontiguousarray(state)),ptr(np.ascontiguousarray(F)),ptr(weights),*count,len(state[0])-1,N,ptr(data))
    if ans:raise ArithmeticError('reference angle, Fourier table or denominator '+str(ans))
    deltaTheta=up(math.pi*FE[0])
    numer=1+sum(wu[:2])+sum(wv[:2])+sum(fj[:2])
    eps=np.finfo(np.longdouble).eps
    e=up(81*eps*(np.log2(N)+1)**2*numer)
    vlow=vmin-e
    if vlow<=0 or fm<=e:raise ArithmeticError('floating denominator')
    bu=up(e/vlow+wu[0]*e/(vlow*vmin))
    bru=up(e/vlow+wu[1]*e/(vlow*vmin)+(e*(wv[1]+e)+wu[0]*e)/vlow**2
           +wu[0]*wv[1]*(2*wv[0]+e)*e/(vlow**2*vmin**2))
    btu=up(bru/(fm-e)+Br*e/(fm*(fm-e)))
    # One base rotation costs two clock errors and its principal FFT root.
    # Propagation through at most 48 products and exact-decimal conversion.
    angle=up((modes+2)*(3*e+150*eps*(1+np.log2(N))+2e-18)+3e-16)
    target=up((1+T[0]+T[1])*angle)
    integrand=up((bu+target)*(f0+e)+(B+T[0])*e)
    accum=up(math.pi*((N+20)*eps*(B+T[0]+1)*(f0+1)+integrand))
    rounding=up(2e-10+max(bu+target,btu+target,accum,e))
    mesh1=up((Br+T[1]*f0)*step/2)
    mesh2=up((Brr/f+Br*f1/f**2+T[2]*f0)*step/2)
    e0=up(rounding+T[1]*deltaTheta+mesh1+Eu)
    e1=up(rounding+Br*FE[0]/(f*fm)+T[2]*deltaTheta+mesh2+Eu1)
    G2=up((Brr+T[2]*f0**2+T[1]*f1)*f0+2*(Br+T[1]*f0)*f1+(B+T[0])*f2)
    Gmax=up((data[0]+rounding+mesh1)*f0)
    # Full-period difference between the exact and reconstructed integrands.
    dG=up(Eu*f0+FE[0]*(B+T[0])+T[1]*deltaTheta*f0)
    # The terminal trapezoid can use theta_M(0) instead of theta_M(pi).
    endG=up(T[1]*math.pi*(abs(F[0]-1)+1e-30)*f0)
    oscExtra=up(math.pi*dG+2*(rounding+math.pi*step**2*G2/12+step*Gmax+step*endG/2))
    ax=[]
    for v in data[4:6]:
        rad=up(rounding+Ev)
        if v+rad>=0:raise ArithmeticError('uncertain axis sign')
        ax.append([float((-1/(v-rad))*(1-5e-12)),float(up(-1/(v+rad)))])
    if data[2]+e1<0 or data[1]-e1>0:raise ArithmeticError('one-sided derivative radius requires signed scaling')
    return dict(derivative=up(1.323*(data[0]+e0)),
        secondLower=-up(1.323*(data[2]+e1)),secondUpper=up(1.323*(-data[1]+e1)),
        oscillation=up(1.323*(data[3]+oscExtra)),axisPositiveCircular=ax,
        nodeValues=data.tolist(),rounding=rounding,meshFirst=mesh1,meshSecond=mesh2,
        primitiveAdded=oscExtra)
