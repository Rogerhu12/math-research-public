"""The complete original R358 inlet, with no unrelated receiving-cap file dependency."""
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np

HERE=Path(__file__).resolve().parent
def load():
    sp=importlib.util.spec_from_file_location("actual_ascending_inlet",HERE/"3f95_short_arc_incoming_cut.py")
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
inc=load()

class Family(inc.IncomingCuts):
    """Use the original full-jet evaluator, knot restriction and phase registration."""
    def __init__(self,manifest):
        digest=inc.core.arc.hashfile
        if digest(manifest)!="7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e":
            raise ValueError("The complete original R358 radial mesh and profile are required")
        rec=json.loads(manifest.read_text());path=manifest.parent/rec["payload_file"]
        expected="5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90"
        if rec["payload_sha256"]!=expected or digest(path)!=expected or tuple(rec["shape"])!=(385,3,3,961):
            raise ValueError("The complete original R358 position, first and second arrays are required")
        self.rows=np.memmap(path,mode="r",dtype="<f8",shape=tuple(rec["shape"]))
        self.mesh=np.asarray(rec["s"]);self.end=float(self.mesh[-1]);self.lo=.65
        obj=inc.core.GentlePorts.__new__(inc.core.GentlePorts)
        obj.manifest_sha,obj.payload_sha,obj.analytic=digest(manifest),expected,rec
        obj.actual=self.rows[-1].copy()
        obj.u0,obj.w,obj.amp,obj.A=rec["physical_start"],rec["ramp"],rec["amplitude"],rec["axis"]
        obj.qn,obj.qw=np.polynomial.legendre.leggauss(32);obj.qn=(obj.qn+1)/2;obj.qw=obj.qw/2
        raw=SimpleNamespace(ring_sha=expected)
        s0,h,eps,c=.4,.018,.0001,.49
        f0,p0,t0=1+eps*s0**4,4*eps*s0**3,12*eps*s0**2
        j=(c-t0)/h;f1=f0+p0*h+t0*h*h/2+j*h**3/6;p1=p0+t0*h+j*h*h/2
        mu=np.sqrt(c/f1);v=mu*(self.end-s0-h)
        raw.f=f1*np.cosh(v)+p1*np.sinh(v)/mu
        raw.p=f1*mu*np.sinh(v)+p1*np.cosh(v)
        raw.mu2=mu*mu
        raw.modes=[(axis,3*m) for m in range(961) for axis in range(3) if axis!=1 or m]
        raw.left_coef=np.stack([obj.actual[:,axis,freq//3] for axis,freq in raw.modes],axis=1)
        iz=raw.modes.index((2,0));raw.left_coef[0,iz]+=self.end;raw.left_coef[1,iz]+=1.
        inc.design.Ports.__init__(obj,raw)
        obj._full_left,obj._full_lift={},{}
        q=obj.left(np.array([0.,np.pi/3]))[:,0].transpose(1,0,2)
        if np.max(abs(q-np.asarray(rec["axes"])))>2e-11:
            raise ArithmeticError("The retained producer's physical axial PVA disagree")
        self.original=obj
