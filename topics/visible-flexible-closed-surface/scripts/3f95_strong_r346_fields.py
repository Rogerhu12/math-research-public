"""Material fields used by the R346 long-mouth closed-family search.

The new finite field is defined by its literal binary radial knots and Fourier
PVA, together with the analytic R327 reference curve. The two packets produced
here are independent inputs to all later consumers in this job.
"""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
from types import SimpleNamespace

for variable in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[variable] = "1"

import numpy as np

HERE = Path(__file__).resolve().parent
JOIN = .11
COAST = .31
HEIGHT = 1.55
LENGTH = .94


def module(name):
    path = HERE / (name + ".py")
    spec = importlib.util.spec_from_file_location(name, path)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def digest(path):
    with Path(path).open("rb") as fp:
        return hashlib.file_digest(fp, "sha256").hexdigest()


def bytes_sha(a):
    return hashlib.sha256(np.ascontiguousarray(a).view(np.uint8)).hexdigest()


def warp(y):
    f0 = 1 + 10*JOIN**4
    p0 = 40*JOIN**3
    mu2 = 120*JOIN**2/f0
    mu = np.sqrt(mu2)
    ch, sh = np.cosh(mu*y), np.sinh(mu*y)
    f = f0*ch + p0*sh/mu
    return f, (p0*ch + mu*f0*sh)/f, mu2


def generate(folder, n, spans, substeps):
    if n % 384 or spans < 32 or substeps < 4:
        raise ValueError("Native quartic must have a physical 11/16 knot")
    base = module("3f95_short_collar")
    material = module("2ecf-r262-material-curvature-k617-cut")
    geo = material.NormalCurve()
    old = HERE / "3f95_short_collar.py"
    body = old.read_text()
    if body.count("if j == nr:") != 1 or body.count("return mesh, np.array(coefficients)") != 1:
        raise ValueError("Unrecognized native quartic recorder")
    body = body.replace("if j == nr:", "if j == 11*nr//16:")
    body = body.replace("return mesh, np.array(coefficients)",
                        "return mesh[:j+1], np.array(coefficients), state")
    source = {"__name__":"R346_prefix", "__file__":str(old)}
    exec(compile(body, str(old), "exec"), source)
    mesh, coeff, y = source["reconstructed_flow"](geo, n, n//24, 8)
    if mesh[-1] != JOIN:
        raise ValueError("Actual last quartic knot differs from the specified join")
    integral = folder/"quartic.npy"
    np.save(integral, coeff)
    np.save(folder/"quartic-mesh.npy", mesh)
    previous = coeff[-1].copy()
    del coeff
    u = 2*np.pi*np.arange(n)/n
    P, _, acc, _ = base.prev.own_central(geo, u)
    k = np.arange(n//2+1)
    ik = (1j*k*(k <= n//3))[:,None]

    def rhs(y, v):
        f, a, mu2 = warp(v)
        b,q = y[:,:2].T
        bu,qu = np.fft.irfft(np.fft.rfft(y[:,:2],axis=0)*ik,n=n,axis=0).T
        ell = (b*b-mu2*q*q)/q
        m = b/q
        V,U,N = [y[:,j:j+3] for j in (5,8,11)]
        return np.column_stack(((b*bu-mu2*q*qu)/f-a*b*(1+b*b-mu2*q*q),
                                (b*qu-q*bu)/f+a*q*(1-b*b+mu2*q*q),
                                V,ell[:,None]*N,m[:,None]*N,-ell[:,None]*V-m[:,None]*U))

    def jets(y, v):
        f, a, mu2 = warp(v)
        b,q = y[:,:2].T
        ell = (b*b-mu2*q*q)/q
        V,U,N = [y[:,j:j+3] for j in (5,8,11)]
        j = np.stack((-f*f*a*V+(f*f/q)[:,None]*N-acc,
                      f*a*U+(f*b/q)[:,None]*N,ell[:,None]*N))
        C = np.fft.rfft(j,axis=1,norm="forward")
        C[0,1:] /= -k[1:,None]**2
        C[1,1:] /= 1j*k[1:,None]
        C[0,0] = np.mean(y[:,2:5]-P,axis=0) - [0,0,base.prev.C+JOIN+v]
        C[1,0] = V.mean(axis=0) - [0,0,1]
        C[:2,0,:2] = 0
        return C

    cm = np.linspace(0., COAST, spans+1)
    np.save(folder/"coast-mesh.npy", cm)
    C = np.lib.format.open_memmap(folder/"coast.npy",mode="w+",dtype=np.dtype("<c16"),
                                  shape=(spans+1,3,n//2+1,3))
    C[0] = previous
    startdiff = float(abs(jets(y,0)-previous).max())
    dt = COAST/(spans*substeps)
    for j in range(spans):
        for i in range(substeps):
            v = (j*substeps+i)*dt
            k1 = rhs(y,v)
            k2 = rhs(y+dt*k1/2,v+dt/2)
            k3 = rhs(y+dt*k2/2,v+dt/2)
            k4 = rhs(y+dt*k3,v+dt)
            y += dt*(k1+2*k2+2*k3+k4)/6
        if not np.isfinite(y).all() or np.min(y[:,1]) <= .02:
            raise ArithmeticError(f"Characteristic integration lost positive q in span {j}")
        C[j+1] = jets(y,cm[j+1])
    C.flush()
    port = folder/"terminal.npz"
    np.savez_compressed(port,deltaSpectrum=np.array(C[-2:]),mesh=cm[-2:],nativeAngular=n,
                        referenceOffset=np.array([JOIN,COAST]))
    result = dict(scope="new R346 finite native approximation",n=n,spans=spans,substeps=substeps,
                  quarticSHA=digest(integral),coastSHA=digest(folder/"coast.npy"),
                  joinSHA=bytes_sha(previous),endPVASHA=bytes_sha(C[-1]),
                  terminalSHA=digest(port),initialPrimitiveRoundoff=startdiff)
    print(json.dumps({"stage":"R346-physical-collar",**result}),flush=True)
    return result


def endpoints(folder,port):
    b = module("3f95_short_curvature_bridge")
    mat = module("2ecf-r262-material-curvature-k617-cut")
    class Ends(b.Endpoints):
        def left(self,u):
            out = super().left(u)
            out[0,0,:,2] += JOIN+COAST-b.upper.L
            return out
    obj = Ends.__new__(Ends)
    source = folder/"terminal.npz"
    with np.load(source) as z:
        obj.cs = z["deltaSpectrum"][-1].copy()
        assert np.array_equal(z["referenceOffset"],[JOIN,COAST])
    obj.core = SimpleNamespace(geo=mat.NormalCurve())
    obj.port = json.loads(port.read_text())
    right = np.asarray(obj.port["cylindricalRadialPVA"]).copy()
    if right.shape != (3,3,6) or obj.port["physicalScale"] != .5:
        raise ValueError("Expected a complete real M15 physical radial mouth")
    right[0,2,0] += HEIGHT-obj.port["correctedAxisHeight"]
    obj.rm = [(i,3*j) for i in range(3) for j in range(6) if i!=1 or j]
    obj.rc = np.stack([right[:,i,k//3] for i,k in obj.rm],axis=1)
    obj.state_sha = digest(source)
    obj.port_sha = hashlib.sha256((digest(port)+"/"+HEIGHT.hex()+"/"+digest(__file__)).encode()).hexdigest()
    obj.cache = {}
    return b,obj
