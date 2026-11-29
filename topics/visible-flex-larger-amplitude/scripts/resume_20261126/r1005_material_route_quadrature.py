"""Supply the actual R1005 primitive and true quadrature data to the full angular-pair integrator."""
import ctypes as C
import os
from pathlib import Path
import subprocess
import numpy as np
from numpy.polynomial.legendre import leggauss
import r945_signed_return_and_moving_island_geometry as src
import r945_true_island_frontier_turns_and_material_routes as routes

D=C.POINTER(C.c_double)
I=C.POINTER(C.c_int)

class Curve(C.Structure):
    _fields_=[("knots",D),("coefficients",D),("count",C.c_int),
              ("lo",C.c_double),("hi",C.c_double),
              ("adjust_x",C.c_double),("adjust_z",C.c_double)]


class Clock(C.Structure):
    _fields_=[(x,C.c_double) for x in ("start","end","rate","length","ease")]


def build():
    srcfile=Path(__file__).with_name("r1005_complete_material_paths.cpp")
    library=Path(os.environ["RUNNER_TEMP"])/"r1005-full-fixed-route-integrator.so"
    # There is one scientific mode per job. Only its actual root process builds
    # the checked-in scientific source. Its replay processes inherit this handle.
    subprocess.run(["c++","-std=c++17","-O3","-fno-fast-math","-ffp-contract=off","-fPIC",
                    "-shared","-fopenmp",str(srcfile),"-o",str(library)],check=True)
    lib=C.CDLL(str(library))
    entry=lib.r1005_paths
    entry.restype=None
    entry.argtypes=[D,C.c_int,I,C.c_int,D,D,D,D,D,C.c_int,D,C.c_double,C.c_double,
                    C.c_double,D,C.POINTER(Clock),C.POINTER(Curve),D,C.c_int]
    return lib


def common_quadrature(sf,grid,first,nquad):
    u=sf.rad.x[sf.rad.x>=first-2e-11]
    v,w=leggauss(nquad)
    intervals=np.diff(u)
    uq=(u[:-1,None]+intervals[:,None]*(v+1)/2).ravel()
    ww=(intervals[:,None]*w[None,:]/2).ravel()
    return uq,ww


def compute(lib,sf,grid,first,nquad,nthreads):
    s=grid.s
    origins=np.arange(len(s),dtype=np.intc) if first==0 else routes.positive_stations(sf,s).astype(np.intc)
    uq,ww=common_quadrature(sf,grid,first,nquad)
    radial=sf.g.fixed_radial(uq)
    native=sf.g
    keep=[]
    def contiguous(x):
        y=np.ascontiguousarray(x,dtype=np.float64)
        keep.append(y)
        return y.ctypes.data_as(D)
    cv=(Curve*3)()
    for k,c in enumerate((native.fixed_arms[1],native.fixed_arms[-1],native.fixed_end)):
        cv[k]=Curve(contiguous(c.grid),contiguous(c.c.view(np.float64)),len(c.h),
                    *c.window,c.adjust.real,c.adjust.imag)
    cc=(Clock*5)(*(Clock(z.start,z.end,z.rate,z.length,z.e)
                  for z in (*src.SCURVES,src.TAIL,src.END)))
    result=np.zeros((2,len(s),len(s)))
    lib.r1005_paths(contiguous(s),len(s),origins.ctypes.data_as(I),len(origins),
        contiguous(uq),contiguous(ww),contiguous(radial[:,0].real),contiguous(radial[:,1].real),
        contiguous(radial[:,1].imag),len(uq),contiguous(sf.cuts),src.SE,first,src.L,
        contiguous(src.SCUT),cc,cv,result.ctypes.data_as(D),nthreads)
    return result


def audit_winning(sf,grid,report,nquad,first):
    # R945's actual all-direction winner is independently re-integrated from
    # the Python field at exactly the same composite Gauss nodes. This is a
    # readout on the physical trajectory, including both start families.
    q=report["worst_actual_pair"]
    x=q["from_s"];y=q["to_s"]
    stride=(y-x)%sf.period
    if q["angular_direction"] and stride!=0:stride-=sf.period
    step=stride/(src.L-first)
    uq,ww=common_quadrature(sf,grid,first,nquad)
    phase=(x+step*(uq-first))%sf.period
    a=sf.sec(phase);ap=sf.sec(phase,1)
    rad=sf.g.fixed_radial(uq)
    d=rad[:,0].real;dp=rad[:,1].real;yp=rad[:,1].imag
    vx=(ap[:,0]+d*ap[:,2])*step+dp*a[:,2]
    vz=(ap[:,1]+d*ap[:,3])*step+dp*a[:,3]
    direct=float(np.sum(ww*np.sqrt(vx*vx+vz*vz+yp*yp)))
    return dict(python_cartesian_material_length=direct,compiled_material_length=q["material_path"],
                difference=direct-q["material_path"],quadrature_nodes=len(ww))
