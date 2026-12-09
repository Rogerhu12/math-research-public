"""Install a position-defined common fourth-order curvature trace on an attained physical cap."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from numpy.polynomial import Polynomial
from scipy.linalg import eigvalsh

import r940_register_the_attained_three_dimensional_chiral_cap_by_two_complete_periodic_cubic_shears as chart
import r940_solve_the_complete_chiral_terminal_waist_cap_in_cartesian_space_with_free_polar_paths as model


PI = np.pi
CHIRAL = 6.4 * Polynomial([0, 0, 0, 0, 1, -4, 6, -4, 1])


def step(v):
    x = np.clip(v, 0., 1.)
    inside = (v > 0.) & (v < 1.)
    return x**3*(10-15*x+6*x*x), 30*x*x*(1-x)**2*inside, 60*x*(1-x)*(1-2*x)*inside


def curvature_jets(u):
    tangent, k = model.exact_waist(u)
    phase = np.mod(u, PI)
    half = np.where(phase <= PI/2, 1., -1.)
    v = (np.minimum(phase, PI-phase)-model.LENGTH+model.TRANS/2)/model.TRANS
    _, first, second = step(v)
    e = (phase-.05)/.30
    active = (e > 0.) & (e < 1.)
    e = np.clip(e, 0., 1.)
    diff = model.K_HIGH-model.K_LOW
    k1 = -diff*half*first/model.TRANS + active*CHIRAL.deriv(2)(e)/.30**2
    k2 = -diff*second/model.TRANS**2 + active*CHIRAL.deriv(3)(e)/.30**3
    normal = np.column_stack((tangent[:, 1], -tangent[:, 0]))
    return tangent, normal, k, k1, k2


def angular_data(world, u):
    tangent, normal, k, k1, k2 = curvature_jets(u)
    circle = np.column_stack((np.cos(u), np.sin(u)))
    circle_u = np.column_stack((-circle[:, 1], circle[:, 0]))
    waist = (world.phase(u), tangent, -k[:, None]*normal)
    e = (circle, circle_u, -circle)
    old = np.zeros((3, len(u), 3))
    for j in range(3):
        old[j, :, :2] = 3*e[j] - 3.5*waist[j]
    for _, groups in world.banks:
        for j, sine, control in groups:
            trig = np.sin(j*u) if sine else np.cos(j*u)
            der = j*np.cos(j*u) if sine else -j*np.sin(j*u)
            for l, factor in enumerate((trig, der, -j*j*trig)):
                old[l] += factor[:, None]*control[-1]
    wanted = np.zeros_like(old)
    wanted[0, :, :2] = normal/k[:, None]
    wanted[1, :, :2] = tangent - (k1/k**2)[:, None]*normal
    wanted[2, :, :2] = (-k-k2/k**2+2*k1**2/k**3)[:, None]*normal-(k1/k)[:, None]*tangent
    return old, wanted, k, normal


def radial_factor(t, width):
    y = np.cos(t)
    s = np.sin(t)
    lo, hi = width
    d = hi-lo
    value, first, second = step((y-lo)/d)
    chi = 1-value
    cy = -first/d
    cyy = -second/d**2
    w = y**4*chi
    wy = 4*y**3*chi+y**4*cy
    wyy = 12*y**2*chi+8*y**3*cy+y**4*cyy
    return w, -s*wy, s*s*wyy-y*wy


def install(old, t, angular, strength, width):
    W = strength*angular[1]-angular[0]
    w, wt, wtt = radial_factor(t, width)
    return old + np.stack([f[:, None]*W[d] for f,d in
                           ((w,0),(wt,0),(w,1),(wtt,0),(wt,1),(w,2))])


class Installed:
    def __init__(self, core, strength, width):
        self.core = core
        self.strength = strength
        self.width = width

    def jets(self, t, u):
        return install(self.core.jets(t, u), t, angular_data(self.core, u), self.strength, self.width)


def geometry(F, rho):
    X, U, V, U2, UV, V2 = F
    cross = np.cross(U, V)
    jac = np.linalg.norm(cross, axis=1)
    N = cross/jac[:, None]
    dot = lambda x,y: np.einsum("ij,ij->i",x,y)
    gu, gb, gv = dot(U,U), dot(U,V), dot(V,V)
    bu, bb, bv = dot(U2,N), dot(UV,N), dot(V2,N)
    detG = jac*jac
    K = (bu*bv-bb*bb)/detG
    H2 = (gv*bu+gu*bv-2*gb*bb)/detG
    disc = np.sqrt(np.maximum(H2*H2-4*K, 0.))
    rk = rho*(abs(H2)+disc)/2
    G = np.stack((gu,gb,gb,gv),axis=1).reshape(-1,2,2)
    return rk, dot(X,N)-rho, 2*np.linalg.norm(X,axis=1), K, G


def bank(world,t,u):
    tt = np.repeat(t,len(u))
    uu = np.tile(u,len(t))
    F = world.jets(tt,uu)
    angular = angular_data(world,u)
    au = (np.tile(angular[0],(1,len(t),1)), np.tile(angular[1],(1,len(t),1)))
    return t,u,tt,uu,F,au


def summarize(data, strength, width, rho):
    t,u,tt,uu,F,A = data
    if width is not None:
        F = install(F,tt,A,strength,width)
    rk,support,diameter,K,G = geometry(F,rho)
    rings = G.reshape(len(t),len(u),2,2).mean(axis=1)
    W = np.repeat(np.linalg.inv(np.linalg.cholesky(rings)),len(u),axis=0)
    eig = np.linalg.eigvalsh(W@G@W.swapaxes(1,2))
    i = int(np.argmax(rk))
    return {"rk":float(rk[i]),"focal_y_u":[float(np.cos(tt[i])),float(uu[i])],
            "support":float(support.min()),"diameter":float(diameter.max()),
            "raw_orbit_peak":float(np.max(abs(eig-1))),"raw_orbit_rms":float(np.sqrt(np.mean((eig-1)**2)))}


def evaluate():
    cfg = json.loads(Path(sys.argv[1]).read_text())
    src = next(Path(sys.argv[2]).rglob("minimax-chiral-body.npz"))
    out = Path(sys.argv[3]); out.mkdir(parents=True,exist_ok=True)
    d = np.load(src); base,z = d["base_coefficients"],d["correction"]
    world = chart.PairedWorld(base,z,cfg)
    a = float(-model.reference(np.array([PI/2]))[7][0])
    rho = cfg["radius"]
    ny,nu = cfg["shoulder_grid"]
    # Include both true transition intervals and the chiral knot, independently of the angular lattice.
    knots = world.breaks
    special = np.r_[knots, *(knots+x for x in [-.01,-.004,-.00013,.00013,.004,.01]),
                    np.linspace(model.LENGTH-.021,model.LENGTH+.021,57),
                    np.linspace(.05,.35,47),np.linspace(PI-model.LENGTH-.021,PI-model.LENGTH+.021,57)]
    ur = np.unique(np.mod(np.r_[2*PI*(np.arange(nu)+.26)/nu,special,special+PI],2*PI))
    ys = np.unique(np.r_[np.linspace(0.,.4,ny),.001,.002,.004,.008,.012,
                         np.array(cfg["rims"]).ravel()])
    ri = bank(world,np.arccos(ys),ur)
    n,m = cfg["independent"]
    allcap = bank(world,(np.arange(n)+.39)*PI/(2*n),2*PI*(np.arange(m)+.173)/m)
    parent = [summarize(s,0.,None,rho) for s in (allcap,ri)]
    trials = []
    for rate in cfg["negative_curvature_rates"]:
        c = a**4*rate**2/12
        for width in cfg["rims"]:
            vals = [summarize(s,c,width,rho) for s in (allcap,ri)]
            excess = max(0.,*(v["rk"]-.992 for v in vals),
                         *(10*(.012-v["support"]) for v in vals),
                         *(v["diameter"]-2.835 for v in vals))
            trials.append({"rate":rate,"c":c,"width":width,"banks":vals,"violation":excess})
    selected = min(trials,key=lambda x:(x["violation"],-x["width"][0],-x["rate"]))
    c,width = selected["c"], selected["width"]
    installed = Installed(world,c,width)
    # Re-evaluate on distinct addresses, including a more concentrated pass through real angular transitions.
    uy = np.unique(np.mod(np.r_[2*PI*(np.arange(nu+41)+.781)/(nu+41),special+.00071,special+PI+.00071],2*PI))
    yy = np.unique(np.r_[np.linspace(0.,width[1],117),np.linspace(width[1],.58,47)])
    checking = summarize(bank(world,np.arccos(yy),uy),c,width,rho)
    sh = chart.Shear(cfg)
    compare=chart.grid(111,247,.813)
    for layer in d["old_shear_layers"][:int(d["best_prefix"])]:
        q,J = sh.apply(compare[0],compare[1],layer)
        compare=(q,J,*compare[2:])
    gram = chart.price(installed,sh,compare,False)
    O,W,k,N = angular_data(world,uy)
    orig = -12*k*np.einsum("ij,ij->i",N,O[0,:,:2])/a**4
    new = -12*k*np.einsum("ij,ij->i",N,c*W[0,:,:2])/a**4
    asymptotic = []
    for y in [.02,.01,.004,.002,.001]:
        t = np.full(len(uy),np.arccos(y))
        K = geometry(installed.jets(t,uy),rho)[3]
        asymptotic.append([y,float(K.min()/(a*y)**2),float(K.max()/(a*y)**2)])
    # Audit only the analytic correction at interior locations; use a difference of first jets to check second jets.
    u0=np.array([.136731,.261234,model.LENGTH+.006923,1.15372,4.78321])
    t0=np.arccos(np.linspace(.23*width[1],.83*width[1],len(u0)))
    def delta(t,u):
        return install(np.zeros((6,len(t),3)),t,angular_data(world,u),c,width)
    dd=delta(t0,u0);h=1e-6
    dt=(delta(t0+h,u0)-delta(t0-h,u0))/(2*h)
    du=(delta(t0,u0+h)-delta(t0,u0-h))/(2*h)
    err=max(float(np.max(abs(dd[b]-v))) for b,v in ((1,dt[0]),(2,du[0]),(3,dt[1]),
                                                       (4,du[1]),(4,dt[2]),(5,du[2])))
    if err>3e-6 or np.ptp(new)>1e-10: raise ArithmeticError((err,np.ptp(new)))
    result={"parent_run":cfg["source_run"],"parent_member_sha":hashlib.sha256(src.read_bytes()).hexdigest(),
            "end_height_rate":a,"parent":parent,"trials":trials,"selected":selected,
            "new_independent_rim":checking,"registered_gram":gram,"old_K_coefficient":[float(orig.min()),float(orig.max())],
            "new_K_coefficient":[float(new.min()),float(new.max())],"small_y_actual_K_over_ay_squared":asymptotic,
            "six_jet_finite_difference":err, "foot_counts":[len(ri[2]),len(allcap[2]),len(yy)*len(uy)]}
    np.savez_compressed(out/"installed-nonharmonic-physical-cap.npz",base_coefficients=base,correction=z,
                        strength=c,width=width,rate=selected["rate"],comparison_layers=d["old_shear_layers"][:int(d["best_prefix"])])
    (out/"actual-new-cap-and-fourth-trace.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ("trials","parent")}))


if __name__=="__main__":
    evaluate()
