"""Two whole northern P4 lifts of the literal remote and unit incident heights.

The low part of the remote datum is lifted with the 355 previously archived
material columns. New solves are confined to the complementary input orders.
The signed conormal and continuous energy error are separate measurements.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import solve

from r607_south_physical_dtn import digest
from r623_native_reference_material_defects import only
from r623_north_material_turn_basis import element, mesh, VALUES
from r623_remote_positive_trials import CAP, INPUT

MOMENT_SHA = "9a9b6113d836ee86a6c0a4b9572c9e8e8e5a6eaae53ba039b56497887fec317f"
MOTHER_RUN = 48275196914
COUNT = 2049
WIDTH = 96
MARGIN = 48
HIGH_BLOCKS = (COUNT - 355 + WIDTH - 1) // WIDTH


def prepare(base, out):
    raw = only(base, "two-negative-material-loads.npz", INPUT)
    with np.load(raw, allow_pickle=False) as f:
        remote = f["sn_n"][:, 0]
    if remote.shape != (COUNT,) or not np.isfinite(remote).all():
        raise ValueError("incomplete northern physical turning datum")
    out.mkdir(parents=True, exist_ok=True)
    p = out / "north-actual-high-heights.npz"
    np.savez_compressed(p, remote=remote, incidentOrder=355, squaredIncidentScale=1134226)
    report = dict(inputSHA=INPUT, sha256=digest(p), remoteCount=len(remote),
                  remoteL2=float(np.linalg.norm(remote)), incident="bare e355")
    (out / "north-actual-high-heights.json").write_text(json.dumps(report))


def read_heights(base):
    report = json.loads(only(base, "north-actual-high-heights.json").read_text())
    if report["inputSHA"] != INPUT:
        raise ValueError("changed physical endpoint")
    with np.load(only(base, "north-actual-high-heights.npz", report["sha256"]),
                 allow_pickle=False) as f:
        if int(f["incidentOrder"]) != 355 or int(f["squaredIncidentScale"]) != 1134226:
            raise ValueError("incompatible normalization")
        return f["remote"].copy()


def save_piece(out, family, tag, modes, y, start, stop):
    if not np.isfinite(y).all():
        raise ArithmeticError("nonfinite trial")
    out.mkdir(parents=True, exist_ok=True)
    p = out / f"north-p4-{family}-{tag:02d}.npz"
    np.savez_compressed(p, modes=modes, template=y, start=start, stop=stop)
    report = dict(sha256=digest(p), start=int(start), stop=int(stop), source=family,
                  nodes=len(mesh()), momentSHA=MOMENT_SHA)
    (out / p.with_suffix(".json").name).write_text(json.dumps(report))
    print("NORTH_HIGH_P4_BLOCK", json.dumps(report), flush=True)


def low_piece(base, out, packet):
    trace = read_heights(base / "heights")
    receipt = json.loads(only(base / "basis", "north-material-turn-trials.json").read_text())
    if receipt["mother"]["sha256"] != MOMENT_SHA:
        raise ValueError("incompatible low trials")
    first = 3 * packet
    parts = []
    for number in range(first, min(first + 3, 23)):
        row = receipt["bands"][number]
        p = only(base / "fields", f"north-material-turn-trials-{number:02d}.npz", row["sha256"])
        with np.load(p, allow_pickle=False) as f:
            modes, ids, y = f["modes"], f["launches"], f["coefficients"]
            if not np.array_equal(f["nodes"], mesh()):
                raise ValueError("incorrect low radial mesh")
            parts.append((modes, ids, np.einsum("eajk,k->eaj", y, trace[ids], optimize=True)))
    modes = np.arange(parts[0][0][0], parts[-1][0][-1] + 1)
    y = np.zeros((len(mesh()) - 1, 5, len(modes), 1))
    for m, ids, v in parts:
        y[:, :, m-modes[0], 0] += v
    save_piece(out, "low", packet, modes, y, parts[0][1][0], parts[-1][1][-1] + 1)


def high_piece(base, out, number):
    trace = read_heights(base / "heights")
    if not 0 <= number < HIGH_BLOCKS:
        raise ValueError("invalid complementary group")
    with np.load(only(base / "moments", "north-physical-legendre-moments.npz", MOMENT_SHA),
                 allow_pickle=False) as f:
        nodes, moments = f["nodes"], f["moments"]
    if not np.array_equal(nodes, mesh()):
        raise ValueError("incorrect moment mesh")
    start = 355 + WIDTH * number
    stop = min(COUNT, start + WIDTH)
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
    diag[-1] += np.diag(3 * CAP["north"] * modes)
    for e in range(count-1, -1, -1):
        cross = coupling[e].copy()
        coupling[e] = -solve(diag[e+1], cross.T, assume_a="sym")
        reduce = cross @ coupling[e]
        diag[e] += .5 * (reduce + reduce.T)
    cols = 2 if number == 0 else 1
    v = np.zeros((n,cols))
    v[start-modes[0]:stop-modes[0],0] = trace[start:stop]
    if number == 0:
        v[355-modes[0],1] = 1.
    y = np.empty((count,5,n,cols))
    for e in range(count):
        right = coupling[e] @ v
        y[e,0] = v
        y[e,1] = right
        y[e,2:] = (bubble[e] @ np.concatenate((v,right))).reshape(3,n,cols)
        v = right
    save_piece(out, "high", number, modes, y, start, stop)


def join(base, out):
    trace = read_heights(base / "heights")
    top = COUNT+MARGIN
    nodes = mesh()
    y = np.zeros((len(nodes)-1,5,top,2))
    covered = np.zeros(COUNT, dtype=int)
    members = {}
    for family, number in (("low",8),("high",HIGH_BLOCKS)):
        for k in range(number):
            name = f"north-p4-{family}-{k:02d}"
            info = json.loads(only(base / "pieces",name+".json").read_text())
            p = only(base / "pieces",name+".npz",info["sha256"])
            with np.load(p,allow_pickle=False) as f:
                a, b = int(f["start"]), int(f["stop"])
                ms, v = f["modes"], f["template"]
            if info["momentSHA"] != MOMENT_SHA or not np.array_equal(ms,np.arange(ms[0],ms[-1]+1)):
                raise ValueError("different polynomial convention")
            covered[a:b] += 1
            y[:,:,ms[0]:ms[-1]+1,:v.shape[-1]] += v
            members[name] = info["sha256"]
    if not np.all(covered==1):
        raise ValueError("repeated or missing input heights")
    target = np.zeros((top,2))
    target[:COUNT,0] = trace
    target[355,1] = 1.
    # These are the definitions of the dyadic trial at the material face
    # and shared element endpoints. They make height continuity literal.
    pre_jump = float(np.max(np.abs(y[1:,0] - y[:-1,1])))
    pre_face = float(np.max(np.abs(y[0,0] - target)))
    y[0,0] = target
    y[:-1,1] = y[1:,0]
    if not np.array_equal(y[:-1,1],y[1:,0]) or not np.array_equal(y[0,0],target):
        raise ValueError("height conformity failed")
    out.mkdir(parents=True,exist_ok=True)
    dest = out / "north-two-complete-high-trials.npz"
    np.savez_compressed(dest,nodes=nodes,modes=np.arange(top),coefficients=y,
                        root=target,outerTrace=y[-1,1],basis=VALUES,
                        squaredScale=[1,1134226],fields=["remote forward","bare incident reverse"])
    receipt = dict(inputSHA=INPUT,momentSHA=MOMENT_SHA,originalLowRun=MOTHER_RUN,
                   rootCount=COUNT,maximumTrialOrder=top-1,shape=list(y.shape),
                   preCanonicalJump=pre_jump,preCanonicalFace=pre_face,jump=0,
                   fixedFace=float(nodes[0]),lastCut=float(nodes[-1]),
                   sha256=digest(dest),pieces=members,
                   scope="new conforming P4 trial fields, complete high-root inputs")
    (out/"north-two-complete-high-trials.json").write_text(json.dumps(receipt,sort_keys=True))
    print("NORTH_TWO_HIGH_TRIALS",json.dumps(receipt,sort_keys=True),flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("task", choices=("prepare","low","high","join"))
    p.add_argument("base", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("number", nargs="?", type=int)
    a = p.parse_args()
    if a.task in ("prepare","join"):
        {"prepare":prepare,"join":join}[a.task](a.base,a.out)
    else:
        {"low":low_piece,"high":high_piece}[a.task](a.base,a.out,a.number)
