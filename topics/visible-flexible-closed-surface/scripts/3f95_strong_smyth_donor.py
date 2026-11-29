"""Exact CMC Smyth donor and numerical physical PVA for the R350 early cut.

The mathematical donor is the regular radial Gauss solution with Q=q z dz^2,
together with its SO(3) radial frame. A finite DCT is a numerical mouth
representation. The pilot does not upgrade that DCT to an analytic two-jet.
"""
from pathlib import Path
from types import SimpleNamespace
from fractions import Fraction as Q
import hashlib
import importlib.util

import numpy as np
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parent
ETA = -1.86
XI = .0645
RADIUS = 1.994
POLE = 1.86
LENGTH = .23
CUT = 162
SPANS = 256
Y = .31 * CUT / SPANS
QUARTIC = "924dccf1e8fd76c5eabaa426d679238937d6532fc4c012adfa6aea2b8a4c220d"
COAST = "03ac2d5f50933a758c7fbfc271c4ba270e0b6430a23011f8f06cc4f745c3b399"


def module(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / (name + ".py"))
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def scalar_rhs(r, y):
    v,p = y
    return [p, -p/r - ETA**2*np.exp(2*v) + 4*XI**2*r*r*np.exp(-2*v)]


def disk(nu=256, harmonics=80, tol=2e-13):
    eps = 2**-26
    ys = [-ETA**2*eps**2/4, -ETA**2*eps/2]
    sol = solve_ivp(scalar_rhs, (eps, 1.001), ys, method="DOP853",
                    rtol=tol, atol=tol*.1, dense_output=True)
    if not sol.success:
        raise ArithmeticError(sol.message)
    def warp(r):
        return -ETA**2*r*r/4 if r < eps else sol.sol(r)[0]
    u = np.arange(nu+1)*np.pi/(3*nu)
    c,s = np.cos(3*u),np.sin(3*u)
    y0 = np.broadcast_to(np.r_[np.zeros(3),np.eye(3).ravel()],(len(u),12)).copy()

    def rhs(r, y):
        y = y.reshape(-1,4,3)
        v,u_,n = y[:,1],y[:,2],y[:,3]
        a = np.exp(warp(r))
        ell,m = (ETA*a + 2*XI*r*c/a)[:,None],(-2*XI*r*s/a)[:,None]
        return np.stack((a*v,ell*n,m*n,-ell*v-m*u_),axis=1).ravel()

    step = solve_ivp(rhs,(0.,1.),y0.ravel(),method="DOP853",rtol=tol,atol=tol*.1)
    if not step.success:
        raise ArithmeticError(step.message)
    xyz = step.y[:,-1].reshape(-1,4,3)
    p = RADIUS*xyz[:,0]
    p[:,2] += POLE
    jets = np.stack((p,xyz[:,1],xyz[:,3]*(ETA+2*XI*c*np.exp(-2*warp(1)))[:,None]/RADIUS))
    modes = [(a,3*m) for m in range(harmonics+1) for a in range(3) if a!=1 or m]
    coeff = []
    for a,k in modes:
        w = np.sin(k*u) if a==1 else np.cos(k*u)
        w[[0,-1]] *= .5
        coeff.append((2 if k else 1)*(jets[:,:,a]@w)/nu)
    def orbit(g):
        # g is signed outward physical arclength measured from the rim.
        # Only called in the 1e-4 material seam window.
        g = np.asarray(g,float)
        if np.any((g < 0) | (g > LENGTH*1.001e-4)):
            raise ValueError("Smyth analytic orbit germ used outside its window")
        if not np.any(g):return np.full(g.shape,RADIUS*np.exp(warp(1)))
        def advance(_,r):return [np.exp(-warp(float(r[0])))/RADIUS]
        z = solve_ivp(advance,(0.,float(np.max(g))),[1.],method="DOP853",
                      rtol=tol,atol=tol*.1,dense_output=True)
        if not z.success:raise ArithmeticError(z.message)
        r = z.sol(g.ravel())[0]
        return (RADIUS*r*np.exp(sol.sol(r)[0])).reshape(g.shape)
    return SimpleNamespace(modes=modes,coeff=np.stack(coeff,axis=1),orbit=orbit,
                           rimWarp=RADIUS*np.exp(warp(1)),k0=1+sol.sol(1)[1],
                           meanHeight=float(jets[0,:,2]@np.r_[.5,np.ones(nu-1),.5]/nu))


def fields(folder, reuse=False, new_candidate=False):
    physical = module("3f95_strong_r346_fields")
    if not reuse:physical.generate(folder,3072,256,12)
    identity=(physical.digest(folder/"quartic.npy"),physical.digest(folder/"coast.npy"))
    if not new_candidate and identity != (QUARTIC,COAST):
        raise ArithmeticError("Different finite source from the R350 continuous coverage")
    b = module("3f95_short_curvature_bridge")
    mat = module("2ecf-r262-material-curvature-k617-cut")
    class Ends(b.Endpoints):
        def left(self,u):
            out = super().left(u)
            out[0,0,:,2] += physical.JOIN+Y-b.upper.L
            return out
        def incoming_modes(self,order):
            if order in self.cache:return self.cache[order]
            n = 8192
            theta = np.arange(n)*2*np.pi/n
            # Original endpoint Nyquist is a single real-frequency term.
            cs = self.cs.copy()
            cs[:,-1] *= .5
            q = np.fft.irfft(cs,n=n,axis=1,norm="forward")
            pvang = b.upper.own_central(self.core.geo,theta)[0]
            q[0] += pvang
            q[0,:,2] += b.upper.C+physical.JOIN+Y
            q[1,:,2] += 1.
            cyl = b.rotate_to_cyl(q,theta)
            c = np.fft.rfft(cyl,axis=1,norm="forward")
            modes = [(a,3*m) for m in range(order+1) for a in range(3) if a!=1 or m]
            table = np.stack([(-2*c[:,k,a].imag if a==1 else (2 if k else 1)*c[:,k,a].real)
                              for a,k in modes],axis=1)
            self.cache[order] = modes,table
            return self.cache[order]
    co = np.load(folder/"coast.npy",mmap_mode="r")
    mesh = np.load(folder/"coast-mesh.npy")
    if not np.isclose(mesh[CUT],Y,rtol=0,atol=1e-16):
        raise ArithmeticError("Requested cut absent")
    ends = Ends.__new__(Ends)
    ends.cs = np.asarray(co[CUT]).copy()
    ends.core = SimpleNamespace(geo=mat.NormalCurve())
    ends.cache = {}
    ends.source_pair=identity
    ends.state_sha = physical.bytes_sha(ends.cs)
    ends.donor = disk()
    ends.rm,ends.rc = ends.donor.modes,ends.donor.coeff
    ends.port_sha = physical.bytes_sha(ends.rc)
    return b,ends,physical


def whole_disk_bounds():
    """Rational verification of the separated scalar/frame comparison in the note."""
    eta=Q("1.88");eta0=Q("1.84");xi=Q(".07");Rlo=Q("1.97");Rhi=Q("2.02")
    hlo=Q("1.84");hhi=Q("1.865");ep=Q(".007");un=1+eta**2/4
    exp1=1/(1-ep);exp2=1/(1-2*ep)
    scalar=xi**2*un**2*exp2/4+2*eta**2*exp2*ep/36
    frame=eta*exp1*ep/5+xi*un*exp1
    pos=exp1*ep/5+eta*exp1*ep/30+xi*un*exp1/3
    slo,shi=Rlo/eta,Rhi/eta0
    clo,chi=hlo-shi,hhi-slo
    cost=(1-eta**2/4)/un
    assert scalar<ep and frame<Q(".136") and pos<Q(".047")
    assert clo*eta0/un>Q(".72")
    assert Rhi*pos+hhi*frame<Q(".35")
    assert clo+slo*cost-Rhi*pos>Q(".71")
    assert chi>Q(".79") and clo<Q(".79")
    centers=max(chi-Q(".79"),Q(".79")-clo)
    assert slo-centers-(shi+centers)*frame-Rhi*pos-Q(".08")>Q(".66")
    assert (eta+2*xi*un**2*exp2)/Rlo<Q("1.22")
    assert Q("3.632")-shi-Rhi*pos>0
    assert (Q("3.632")-shi-Rhi*pos)**2>Q("2.197")**2+(chi+Q(".233"))**2
    return dict(scope="whole analytic Smyth disk comparison",parameterBox=True,maxNorm=1.865,
                maxMixed=3.632,minW=.66,maxAbsK=1.22,Gram="exact rotational conformal metric")
