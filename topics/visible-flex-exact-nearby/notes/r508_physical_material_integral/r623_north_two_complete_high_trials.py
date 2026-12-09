"""Whole-interval P4 lifts of the literal remote and unit incident heights.

The low part of the remote datum is lifted with the 355 previously archived
material columns. New solves are confined to the complementary input orders.
The signed conormal and continuous energy error are separate measurements.
"""
import argparse
from dataclasses import dataclass
import json
from pathlib import Path

import numpy as np
from scipy.linalg import solve

from r607_south_physical_dtn import digest
from r623_native_reference_material_defects import only
from r623_north_material_turn_basis import element, mesh as north_mesh, VALUES
from r623_south_material_turn_basis import mesh as south_mesh
from r623_remote_positive_trials import CAP, INPUT

WIDTH=96
MARGIN=48


@dataclass(frozen=True)
class Wing:
    name:str
    moment_sha:str
    mother_run:int
    count:int
    root_input:str

    def mesh(self):
        return north_mesh() if self.name=="north" else south_mesh()

    @property
    def high_blocks(self):
        return (self.count-355+WIDTH-1)//WIDTH


NORTH=Wing("north","9a9b6113d836ee86a6c0a4b9572c9e8e8e5a6eaae53ba039b56497887fec317f",48275196914,2049,"sn_n")
SOUTH=Wing("south","6422be762e4c7a698214097f0c20b979de065a9dbc38304a542e98d2685ceb48",48284810513,4097,"ns_s")


def prepare(base, out, wing=NORTH):
    raw = only(base, "two-negative-material-loads.npz", INPUT)
    with np.load(raw, allow_pickle=False) as f:
        remote = f[wing.root_input][:, 0]
    if remote.shape != (wing.count,) or not np.isfinite(remote).all():
        raise ValueError("incomplete physical turning datum")
    out.mkdir(parents=True, exist_ok=True)
    p = out / f"{wing.name}-actual-high-heights.npz"
    np.savez_compressed(p, remote=remote, incidentOrder=355, squaredIncidentScale=1134226)
    report = dict(side=wing.name, inputSHA=INPUT, sha256=digest(p), remoteCount=len(remote),
                  remoteL2=float(np.linalg.norm(remote)), incident="bare e355")
    (out / f"{wing.name}-actual-high-heights.json").write_text(json.dumps(report))


def read_heights(base, wing):
    report = json.loads(only(base, f"{wing.name}-actual-high-heights.json").read_text())
    if report["inputSHA"] != INPUT or report.get("side","north") != wing.name:
        raise ValueError("changed physical endpoint")
    with np.load(only(base, f"{wing.name}-actual-high-heights.npz", report["sha256"]),
                 allow_pickle=False) as f:
        if int(f["incidentOrder"]) != 355 or int(f["squaredIncidentScale"]) != 1134226:
            raise ValueError("incompatible normalization")
        return f["remote"].copy()


def save_piece(out, family, tag, modes, y, start, stop, wing):
    if not np.isfinite(y).all():
        raise ArithmeticError("nonfinite trial")
    out.mkdir(parents=True, exist_ok=True)
    p = out / f"{wing.name}-p4-{family}-{tag:02d}.npz"
    np.savez_compressed(p, modes=modes, template=y, start=start, stop=stop)
    report = dict(sha256=digest(p), start=int(start), stop=int(stop), source=family,
                  nodes=len(wing.mesh()), momentSHA=wing.moment_sha)
    (out / p.with_suffix(".json").name).write_text(json.dumps(report))
    print("NORTH_HIGH_P4_BLOCK", json.dumps(report), flush=True)


def low_piece(base, out, packet, wing=NORTH):
    trace = read_heights(base / "heights",wing)
    receipt = json.loads(only(base / "basis", f"{wing.name}-material-turn-trials.json").read_text())
    if receipt["mother"]["sha256"] != wing.moment_sha:
        raise ValueError("incompatible low trials")
    first = 3 * packet
    parts = []
    for number in range(first, min(first + 3, 23)):
        row = receipt["bands"][number]
        p = only(base / "fields", f"{wing.name}-material-turn-trials-{number:02d}.npz", row["sha256"])
        with np.load(p, allow_pickle=False) as f:
            modes, ids, y = f["modes"], f["launches"], f["coefficients"]
            if not np.array_equal(f["nodes"], wing.mesh()):
                raise ValueError("incorrect low radial mesh")
            parts.append((modes, ids, np.einsum("eajk,k->eaj", y, trace[ids], optimize=True)))
    modes = np.arange(parts[0][0][0], parts[-1][0][-1] + 1)
    y = np.zeros((len(wing.mesh()) - 1, 5, len(modes), 1))
    for m, ids, v in parts:
        y[:, :, m-modes[0], 0] += v
    save_piece(out, "low", packet, modes, y, parts[0][1][0], parts[-1][1][-1] + 1, wing)


def high_piece(base, out, number, wing=NORTH):
    trace = read_heights(base / "heights",wing)
    if not 0 <= number < wing.high_blocks:
        raise ValueError("invalid complementary group")
    with np.load(only(base / "moments", f"{wing.name}-physical-legendre-moments.npz", wing.moment_sha),
                 allow_pickle=False) as f:
        nodes, moments = f["nodes"], f["moments"]
    if not np.array_equal(nodes, wing.mesh()):
        raise ValueError("incorrect moment mesh")
    start = 355 + WIDTH * number
    stop = min(wing.count, start + WIDTH)
    modes = np.arange(start - MARGIN, stop + MARGIN)
    n = len(modes)
    count = len(nodes)-1
    diag = np.zeros((count+1, n, n))
    coupling = np.empty((count, n, n))
    bubble = np.empty((count, 3*n, 2*n))
    for e, width in enumerate(np.diff(nodes)):
        a = element(moments[e], width, modes)
        bubble[e] = -solve(a[2*n:,2*n:], a[2*n:,:2*n], assume_a="sym")
        front = a[:2*n,:2*n] + a[:2*n,2*n:] @ bubble[e]
        front = .5 * (front + front.T)
        diag[e] += front[:n,:n]
        diag[e+1] += front[n:,n:]
        coupling[e] = front[:n,n:]
    north=wing.name=="north"
    diag[-1 if north else 0] += np.diag(3*CAP[wing.name]*modes)
    for e in (range(count-1,-1,-1) if north else range(count)):
        cut_end=e+1 if north else e
        root_end=e if north else e+1
        cross=coupling[e].T.copy() if north else coupling[e].copy()
        coupling[e]=-solve(diag[cut_end],cross,assume_a="sym")
        reduced=cross.T@coupling[e]
        diag[root_end]+=.5*(reduced+reduced.T)
    cols = 2 if number == 0 else 1
    v = np.zeros((n,cols))
    v[start-modes[0]:stop-modes[0],0] = trace[start:stop]
    if number == 0:
        v[355-modes[0],1] = 1.
    y = np.empty((count,5,n,cols))
    for e in (range(count) if north else range(count-1,-1,-1)):
        other=coupling[e]@v
        left,right=(v,other) if north else (other,v)
        y[e,0]=left
        y[e,1]=right
        y[e,2:]=(bubble[e]@np.concatenate((left,right))).reshape(3,n,cols)
        v=other
    save_piece(out, "high", number, modes, y, start, stop, wing)


def join(base, out, wing=NORTH):
    trace = read_heights(base / "heights",wing)
    top = wing.count+MARGIN
    nodes = wing.mesh()
    y = np.zeros((len(nodes)-1,5,top,2))
    covered = np.zeros(wing.count, dtype=int)
    members = {}
    for family, number in (("low",8),("high",wing.high_blocks)):
        for k in range(number):
            name = f"{wing.name}-p4-{family}-{k:02d}"
            info = json.loads(only(base / "pieces",name+".json").read_text())
            p = only(base / "pieces",name+".npz",info["sha256"])
            with np.load(p,allow_pickle=False) as f:
                a, b = int(f["start"]), int(f["stop"])
                ms, v = f["modes"], f["template"]
            if info["momentSHA"] != wing.moment_sha or not np.array_equal(ms,np.arange(ms[0],ms[-1]+1)):
                raise ValueError("different polynomial convention")
            covered[a:b] += 1
            y[:,:,ms[0]:ms[-1]+1,:v.shape[-1]] += v
            members[name] = info["sha256"]
    if not np.all(covered==1):
        raise ValueError("repeated or missing input heights")
    target = np.zeros((top,2))
    target[:wing.count,0] = trace
    target[355,1] = 1.
    # These are the definitions of the dyadic trial at the material face
    # and shared element endpoints. They make height continuity literal.
    pre_jump = float(np.max(np.abs(y[1:,0] - y[:-1,1])))
    north=wing.name=="north"
    face=(0,0) if north else (-1,1)
    outer=(-1,1) if north else (0,0)
    pre_face=float(np.max(np.abs(y[face]-target)))
    y[face]=target
    y[:-1,1] = y[1:,0]
    if not np.array_equal(y[:-1,1],y[1:,0]) or not np.array_equal(y[face],target):
        raise ValueError("height conformity failed")
    out.mkdir(parents=True,exist_ok=True)
    dest = out / f"{wing.name}-two-complete-high-trials.npz"
    np.savez_compressed(dest,nodes=nodes,modes=np.arange(top),coefficients=y,
                        root=target,outerTrace=y[outer],basis=VALUES,
                        squaredScale=[1,1134226],fields=(["remote forward","bare incident reverse"] if north else ["remote reverse","bare incident forward"]))
    receipt = dict(inputSHA=INPUT,momentSHA=wing.moment_sha,originalLowRun=wing.mother_run,
                   rootCount=wing.count,maximumTrialOrder=top-1,shape=list(y.shape),
                   preCanonicalJump=pre_jump,preCanonicalFace=pre_face,jump=0,
                   fixedFace=float(nodes[0 if north else -1]),lastCut=float(nodes[-1 if north else 0]),
                   sha256=digest(dest),pieces=members,
                   scope="new conforming P4 trial fields, complete high-root inputs")
    (out/f"{wing.name}-two-complete-high-trials.json").write_text(json.dumps(receipt,sort_keys=True))
    print("NORTH_TWO_HIGH_TRIALS",json.dumps(receipt,sort_keys=True),flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("task", choices=("prepare","low","high","join"))
    p.add_argument("base", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("number", nargs="?", type=int)
    p.add_argument("--side",choices=("north","south"),default="north")
    a = p.parse_args()
    wing = NORTH if a.side=="north" else SOUTH
    if a.task in ("prepare","join"):
        {"prepare":prepare,"join":join}[a.task](a.base,a.out,wing)
    else:
        {"low":low_piece,"high":high_piece}[a.task](a.base,a.out,a.number,wing)
