"""Price the measured load after the signed force and compact-control refinements."""
import argparse
import json
from pathlib import Path
import numpy as np
from material_terminal_refined_source import one, sha
from material_terminal_weighted_force import diagonal

ORDERS = np.arange(355)
MASS = np.where(ORDERS, .5, 1.)
SIGMA = 46957 / 200000000000000
RESERVE = 4.79154174e-10
CONTROL = float(2.171e-7)
SHIFTS = (-CONTROL, 0., CONTROL)


def upper(x):
    return np.asarray(x) * (1 + 1e-9) + 1e-135


def read_measurements(root):
    q2 = np.empty((4119, 355))
    grid = None
    for name, lo, hi in (("low", 0, 25), ("middle", 25, 47), ("high", 47, 355)):
        p = one(root, "signed-q-integrals-" + name + ".npz")
        if name == "high" and sha(p) != "1b9ab1c8900618bf1c0ee4a8307c0dc2ce6cdde5b7cfe541ec7758ab96de2af7":
            raise ValueError("obsolete high force")
        with np.load(p, allow_pickle=False) as a:
            if not np.array_equal(a["order"], ORDERS[lo:hi]):
                raise ValueError("source Fourier normalization")
            if grid is not None and not np.array_equal(grid, a["nodes"]):
                raise ValueError("different radial cells")
            grid = a["nodes"]
            q2[:, lo:hi] = a["q2"]
    if len(grid) != 4120 or np.min(np.diff(grid)) <= 0 or not np.isfinite(q2).all() or np.min(q2) < 0:
        raise ValueError("invalid force enclosure")
    return grid, q2


def common_weights(root, grid):
    weights = []
    for filename, digest in (
        ("new.ndjson", "e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848"),
        ("posterior.ndjson", "fcca04d56dea6bef5cc1e339709f36c147fc336091e7616230bdd19dbf64b0ff"),
    ):
        path = one(root, filename)
        if sha(path) != digest:
            raise ValueError("different material comparison")
        rows = np.array([json.loads(t) for t in path.read_text().splitlines()])
        k = np.stack([np.max(rows[(rows[:, 0] < b) & (rows[:, 1] > a)][:, [2, 4, 5]], axis=0)
                      for a, b in zip(grid[:-1], grid[1:])])
        weights.append((.05*k + [1e-10, 1e-10, 1e-9]) * (1-1e-10))
    return (np.minimum(*weights)/34 + RESERVE)*(1-1e-10)


def shape_dual(data, rounding, h, weights):
    # Legendre endpoint mass and derivative-orthogonal bubble stiffness.
    den = MASS*(weights[:, 2, None]+weights[:, 1, None]*(3*ORDERS)**2)
    mass = h[:, None]*den/56
    ends = np.zeros((4120, 355))
    er = np.zeros_like(ends)
    both = np.zeros_like(ends)
    ends[1:] = data[:, 1]; ends[:-1] += data[:, 0]
    er[1:] = rounding[:, 1] + 4e-15*abs(data[:, 1])
    er[:-1] += rounding[:, 0] + 4e-15*abs(data[:, 0])
    both[1:] = mass; both[:-1] += mass
    # The retained linear part of the radial derivative is orthogonal to
    # every internal Legendre derivative. Keep all its interelement edges.
    stiffness=(MASS*weights[:, 0, None]/h[:, None])*(1-2e-12)
    both*=1-2e-12
    ground=both.copy()
    rhs=ends.copy()
    for i in range(len(h)):
        r=stiffness[i]/(ground[i]+stiffness[i])
        ground[i+1]+=r*ground[i]
        rhs[i+1]+=r*rhs[i]
    x=np.zeros_like(rhs)
    x[-1]=rhs[-1]/ground[-1]
    for i in range(len(h)-1, -1, -1):
        x[i]=(rhs[i]+stiffness[i]*x[i+1])/(ground[i]+stiffness[i])
    # Certify this numerical candidate as a trial for the dyadic chain.
    X=x.astype(np.longdouble)
    jumps=X[:-1]-X[1:]
    flow=stiffness.astype(np.longdouble)*jumps
    ax=both.astype(np.longdouble)*X
    scale=abs(ax)+abs(ends)+er
    ax[:-1]+=flow;ax[1:]-=flow
    scale[:-1]+=abs(flow);scale[1:]+=abs(flow)
    defect=abs(ends.astype(np.longdouble)-ax)+er+2e-14*scale+1e-145
    field_energy=np.sum(both*X**2)+np.sum(stiffness*jumps**2)
    nodal=(np.sqrt(field_energy)+np.sqrt(np.sum(defect**2/both)))*(1+2e-10)
    price=min(float(nodal)**2,np.sum((abs(ends)+er)**2/both))
    for k in range(2, 7):
        price += np.sum((abs(data[:, k])+rounding[:, k])**2*
                        h[:, None]*(2*k-1)/(4*MASS*weights[:, 0, None]))
    return float(upper(np.sqrt(price)))


def run(root):
    grid, q2 = read_measurements(root)
    h = np.diff(grid)
    weights = common_weights(root, grid)
    measure = float(upper(np.sqrt(diagonal(q2, h, ORDERS, weights)[0].sum())))
    hc = one(root, "delta-physical-high-body.npy")
    if sha(hc) != "a8a2c032ad2ed54707dc0619ce092431d7687693b0ca4f8ffe3d19ef99507782":
        raise ValueError("different signed high coefficients")
    base = np.zeros((4119, 7, 355)); base[:, :, 47:] = np.load(hc, allow_pickle=False)
    low = list(root.rglob("delta-physical-low-body.npy"))
    extra = 0.
    if low:
        (lp,) = low
        base[:, :, :25] = np.load(lp, allow_pickle=False)
        r = json.loads((lp.parent/"refined-load-summary.json").read_text())
        if r["deltaBody"] != sha(lp) or r["q2"] != sha(one(root, "signed-q-integrals-low.npz")):
            raise ValueError("mixed low center and radius")
        extra = r["retainedArithmetic"]
    cp = one(root, "refined-d1-control.npz")
    if sha(cp) != "ceb6c3fe742ed7cbfa800e9a22244ccdabfe9505d17c5d25f24aaf6d5b024e35":
        raise ValueError("different compact-control update")
    with np.load(cp, allow_pickle=False) as a:
        ids = slice(int(a["first"]), int(a["end"]))
        if ids != slice(3142, 3159) or not np.array_equal(a["nodes"], grid[3142:3160]) or not np.array_equal(a["order"], ORDERS):
            raise ValueError("different control support or frequencies")
        control, numeric = a["delta"], a["numeric"]
        prof, coef = a["profile2"], a["coefficient2"]
    w = weights[ids]
    profile = np.sqrt(np.sum(prof/(w[:, :, None]*MASS)))
    coefficient = np.sqrt(np.sum(coef/w))
    control_error = float(upper(profile+coefficient))
    bs = json.loads(one(root, "matched-source-field-change.json").read_text())["encodedResidualBudgets"]
    ordinary = np.array([
        4.388462e-19+4.439256e-20+6.944839e-19+2.879489e-18+9.112074e-21,
        3.750403e-19+5.322638e-20+8.326813e-19+2.898344e-18+8.626966e-21,
        4.388500e-19+6.206019e-20+9.708789e-19+2.917199e-18+1.002851e-20,
    ]) + 1.147e-21+1e-24+3.014e-28+extra
    # The proven arithmetic fee on the original control table is independent
    # of the new signed difference. Add it once for the two nonzero controls.
    ordinary += np.abs(SHIFTS)*1.518e-13
    radial = (np.array(bs["zeroInverseEnergy"])+1.533/np.sqrt(.0998)*
              np.array([2.021587e-15,1.276904e-15,2.023105e-15]))
    result = []
    for k, x in enumerate(SHIFTS):
        d = base.copy()
        d[ids] += x*control
        r = np.zeros_like(d)
        r[ids] = abs(x)*numeric+6e-15*(abs(base[ids])+abs(x)*abs(control))
        change = shape_dual(d, r, h, weights)
        retained = (np.hypot(np.sqrt(34)*bs["retainedWeighted"][k],
                             (bs["retainedOrdinary"][k]+ordinary[k])/np.sqrt(RESERVE)) +
                    measure+change+abs(x)*control_error)
        error = np.hypot(retained, np.sqrt(306)*radial[k])/np.sqrt(SIGMA)
        result.append(dict(control=x, signedChange=change, ordinaryRemainder=ordinary[k],
                           retained=retained, zeroInverseEnergy=radial[k],
                           referenceResponseError=float(upper(error))))
    print(json.dumps(dict(measuredSource=measure, controlModelPerUnit=control_error,
                          signedLow=bool(low), ordinaryReserve=RESERVE, sigma=SIGMA, result=result)), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("data", type=Path)
    run(parser.parse_args().data)
