"""Encode and replay the small controls of a full Sobolev physical-position update."""
import hashlib
import inspect
from pathlib import Path

import numpy as np


KERNEL = "d73536eca14d37fc568f3fd13a71840427b1598a6875babb66af00386b9a455d"


def array_sha(a):
    return hashlib.sha256(np.ascontiguousarray(a, dtype="<f8").tobytes()).hexdigest()


def pack(cuts, lam, smoothing, base, scale, trust, alpha, P):
    nz = np.flatnonzero(lam)
    return dict(version=1, kernel=KERNEL, smoothing=float(smoothing).hex(),
                base=float(base).hex(), scale=float(scale).hex(), trust=float(trust).hex(),
                alpha=float(alpha).hex(), direction_SHA256=array_sha(alpha*P),
                cuts=[[int(i), int(sign), float(c).hex(), float(s).hex()] for i, sign, c, s in cuts],
                dual=[[int(i), float(lam[i]).hex()] for i in nz])


def recorded(kernel):
    if hashlib.sha256(Path(kernel.__file__).read_bytes()).hexdigest() != KERNEL:
        raise ValueError("Unexpected Sobolev position solver")
    source = inspect.getsource(kernel.coordinated)
    old = "def coordinated(D,q,base,emit,limit=240,probes=18000):"
    line = "                (peak,alpha),lin=evaluate(D,q,ix,P)"
    if source.count(old) != 1 or source.count(line) != 1:
        raise ValueError("The numerical Sobolev selection has changed")
    source = source.replace(old, "def coordinated(D,q,base,emit,limit,probes,packets):")
    source = source.replace(line, line + "\n                packets[ell,ex,trust] = pack(current,lam,ell,base,scale,trust,alpha,P)")
    scope = dict(kernel.__dict__, pack=pack)
    exec(compile(source, __file__, "exec"), scope)
    return scope["coordinated"]


def recover(kernel, D, q, packet):
    """D is the observer at the original level's physical origin and actual parent V,U."""
    if packet["kernel"] != KERNEL or packet["version"] != 1:
        raise ValueError("Invalid physical Sobolev control identity")
    cuts = [(i,sg,float.fromhex(c),float.fromhex(s)) for i,sg,c,s in packet["cuts"]]
    if not cuts or any(i<0 or i>=len(q) or sg not in {-1,1} or
                       abs(c*c+s*s-1)>5e-14 for i,sg,c,s in cuts):
        raise ValueError("Invalid recorded physical support")
    lam = np.zeros(len(cuts))
    for i, val in packet["dual"]:
        x = float.fromhex(val)
        if not 0<=i<len(cuts) or not x>0 or lam[i]!=0:
            raise ValueError("Invalid physical simplex control")
        lam[i] = x
    if abs(lam.sum()-1)>2e-11:
        raise ValueError("Incomplete physical simplex controls")
    ell,base,scale,trust,a = [float.fromhex(packet[k]) for k in ("smoothing","base","scale","trust","alpha")]
    G,_ = kernel.rows(D,q,cuts)
    Z = kernel.RadialRiesz(D.F,ell).inverse_rows(G)
    P = -(trust*base/scale)*np.tensordot(lam,Z,axes=1)
    mag = float(abs(P).max())
    if mag>2e-4:
        P *= 2e-4/mag
    P = a*P
    if array_sha(P) != packet["direction_SHA256"]:
        raise ArithmeticError("The recovered physical direction differs byte-for-byte")
    return P


def recover_chain(solver, D, initial, records, directory, nest_parent=None):
    """Replay a single accepted W96 or W192 chain with no global search or LP."""
    F = D.F
    W = F.W.copy()
    parent = Path(initial)
    directory = Path(directory)
    directory.mkdir(parents=True,exist_ok=True)
    for index,row in enumerate(records,1):
        if (row["level"]!=index or row["previous"]!=solver.digest(parent) or
                row["frozen"]!=F.ids[2] or row["chart"]!=F.ids[-1] or
                row["basis_source"]!=KERNEL or
                row["exact_nest_parent"]!=(solver.digest(nest_parent) if nest_parent is not None else None)):
            raise ArithmeticError("The controls belong to another physical origin")
        q = solver.legacy.components(D.V,D.U)
        P = recover(solver.kernel,D,q,row["full_space_controls"])
        W = W + float.fromhex(row["external_alpha_hex"])*P
        path = directory / f"green-replay-{index}.npz"
        if "frozenSpatialCorrectionSHA" in F.meta:
            if row.get("frozen_spatial_group")!=str(F.meta["frozenSpatialCorrectionSHA"]):
                raise ArithmeticError("Different frozen physical background in the controls")
            solver.full.save_child(F,path,W,row["previous"],row["source"],nest_parent,solver.nest)
        elif nest_parent is None:
            solver.read.history.save_exact(F,path,W,row["previous"],row["source"])
        else:
            solver.nest.save_child(F,path,W,row["previous"],row["source"],nest_parent)
        if solver.digest(path)!=row["position"]:
            raise ArithmeticError("The reconstructed physical child is different")
        dv,du = D.delta(W-F.W)
        D.V,D.U = D.V0+dv,D.U0+du
        parent = path
    return parent


def fixture(solver):
    """Use the actual radial basis, actual Cartesian derivatives, observer and complete solver."""
    from types import SimpleNamespace

    br = solver.module("3f95_short_bridge")
    nr = 7
    desc = [(axis,3*j) for j in range(4) for axis in range(3) if j or axis!=1]
    model = SimpleNamespace(nw=nr, L=1., cap=1., br=br, desc=desc, W=np.zeros((nr-1,len(desc))))
    D = object.__new__(solver.legacy.Observer)
    D.F = model
    t,u = np.meshgrid((np.arange(15)+.33)/15, (np.arange(23)+.17)*np.pi/(3*23), indexing="ij")
    D.t,D.u = t.ravel(),u.ravel()
    n = D.t.size
    D.bounds = np.array([0, n-3, n])
    D.bins = (np.floor(11*D.t)*32+np.floor(17*D.u)).astype(int)
    D.ph = D.u
    D.J = np.tile([1.,0.,0.,1.], (n,1))
    D.lo = np.zeros(n,dtype=int)
    D.r = br.radial(D.t,nr,0)
    D.dr = br.radial(D.t,nr,1)
    C = 2e-4*np.sin(np.arange(model.W.size).reshape(model.W.shape)*.43+.11)
    D.V,D.U = D.delta(C)
    D.V[:,2] += 1.
    D.U[:,1] += 1.
    q = solver.legacy.components(D.V,D.U)
    packets = {}
    emit = lambda stage,**kwargs: None
    proposals = recorded(solver.kernel)(D,q,float(solver.kernel.wall(q).max()),emit,30,85,packets)
    hashes = []
    for desc, P in proposals:
        packet = packets[desc["smoothing"],desc["exchange"],desc["trust"]]
        check = recover(solver.kernel,D,q,packet)
        if array_sha(check)!=array_sha(P):
            raise ArithmeticError("The real Green control fixture failed")
        hashes.append(packet["direction_SHA256"])
    if not hashes:
        raise ArithmeticError("Empty Green fixture")
    return dict(real_free_shape=list(C.shape), directions=len(hashes), SHA256=hashes)
