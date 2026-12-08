"""Pair retained angular force uncertainty with eight physical meridional tests."""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
import numpy as np

ORDERS = np.arange(47, 355)
BANDS = [slice(0, 308), slice(0, 82), slice(82, 210), slice(210, 308)]
WEIGHT_SHA = "3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231"
RHO = (4.79154174e-10, 2.43e-10)
PROFILE_COUNT = 5
CUSHION = 1.0 + 1.0e-9
FLOOR = 1.0e-145


def digest(path):
    algorithm = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            algorithm.update(block)
    return algorithm.hexdigest()


def only(folder, name):
    paths = list(folder.rglob(name))
    if len(paths) != 1:
        raise ValueError(f"expected one {name}, found {paths}")
    return paths[0]


def positive(a):
    return np.all(np.isfinite(a)) and np.all(a >= 0)


def pack(folder, output):
    """Validate the exact support and mass normalization without reading an operator."""
    wpath = only(folder, "installed-weights.npz")
    if digest(wpath) != WEIGHT_SHA:
        raise ValueError("different physical weights")
    with np.load(wpath, allow_pickle=False) as w:
        nodes = w["nodes"]
        principal = w["principal"]
    if nodes.shape != (4120,) or not np.all(np.diff(nodes) > 0):
        raise ValueError("different meridian mesh")
    if principal.shape != (4119, 3) or not positive(principal):
        raise ValueError("different principal form boxes")
    masses = np.zeros((4119, 355, 8))
    seen = np.zeros(4119, dtype=bool)
    named = None
    manifest = {}
    hashes = {(0, 2032): "17d77751805ac85ef09c1c8c79600b829b5378f1b4ad3a8fa1e430e17c965a3b",
              (2032, 4119): "2b46b60bc469bf2b9a52657b5decf86633d6aeb5eb404726f3eab317b794bd5e"}
    for f in sorted(folder.rglob("value-mass-squared.npz")):
        with np.load(f, allow_pickle=False) as piece:
            first, end = int(piece["first"]), int(piece["end"])
            if hashes.get((first, end)) != digest(f) or str(piece["mesh"]) != "83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff":
                raise ValueError("different transposed candidate or physical grid")
            if not np.array_equal(piece["order"], np.arange(355)):
                raise ValueError("different physical cosine order")
            z = piece["valueMassSquared"]
            names = piece["names"].astype(str)
            if not 0 <= first < end <= len(seen) or seen[first:end].any():
                raise ValueError("bad or repeated physical elements")
            if z.shape != (end-first, 355, 8) or not positive(z):
                raise ValueError("invalid signed test normalization")
            if names.shape != (8,) or (named is not None and not np.array_equal(named, names)):
                raise ValueError("changed target order")
            named = names
            masses[first:end] = z
            seen[first:end] = True
        manifest[f"{first}:{end}"] = digest(f)
    if len(manifest) != 2 or not seen.all():
        raise ValueError("complete two-sided angular mass table required")
    q2 = np.empty((4119, 355))
    for tag, lo, hi in (("low", 0, 25), ("middle", 25, 47), ("high", 47, 355)):
        f = only(folder, f"signed-q-integrals-{tag}.npz")
        with np.load(f, allow_pickle=False) as data:
            q = data["q2"]
            if q.shape != (4119, hi-lo) or not positive(q):
                raise ValueError("incomplete angular load")
            if not np.array_equal(data["nodes"], nodes) or not np.array_equal(data["order"].ravel(), np.arange(lo, hi)):
                raise ValueError("different signed load mesh or ordering")
            q2[:, lo:hi] = q
        manifest[tag] = digest(f)
    np.savez(output, nodes=nodes, principal=principal, mass=masses,
             q2=q2, names=named, manifest=json.dumps(manifest, sort_keys=True))
    print("R607_SOURCE_TEST_INPUT", digest(output), json.dumps(manifest, sort_keys=True), flush=True)


def profiles(mass, q2, principal):
    """Only select positive diagonal multipliers. Their choice need not be optimal."""
    z = mass.T
    normalized = z / np.maximum(z.max(axis=1, keepdims=True), FLOOR)
    reference = q2 / max(np.max(q2), FLOOR)
    fitted = np.sqrt((normalized + 1.0e-12)/(reference[None, :] + 1.0e-12))
    fitted /= fitted.max(axis=1, keepdims=True)
    ls = [np.ones_like(z)]
    for rho in RHO:
        w = principal/34+rho
        lam = 1/(w[2]+9*ORDERS**2*w[1])
        ls.append(np.broadcast_to(lam/lam.max(), z.shape))
    return np.stack([*ls, fitted, np.sqrt(fitted)])


def moments(a, b, left, right):
    aa, bb = Fraction(a), Fraction(b)
    low = 2*(Fraction(left)-aa)/(bb-aa)-1
    high = 2*(Fraction(right)-aa)/(bb-aa)-1
    def even_average(n):
        def primitive(x):
            return (1 if x >= 0 else -1)*abs(x)**(n+1)
        return float((primitive(high)-primitive(low))/((n+1)*(high-low)))*(1+1e-14)+1e-160
    return even_average(9), even_average(18)


def expense(weights, old, correction, row, m9, m18):
    """Each entry bounds the squared integral mean against the selected diagonal."""
    wz = weights.reshape((-1, 308))
    bands = [float(q[2]) if q[2] is not None else np.inf for q in row["analyticBands"]]
    ymax = next(q[2] for q in row["angularTime"]["rows"] if q[0] == "y045")
    chosen = np.empty((len(wz), len(BANDS)))
    for bnum, sl in enumerate(BANDS):
        w = wz[:, sl]
        highest = np.sqrt(w.max(axis=1))
        old_sq = (w * (2*old[sl]**2)).sum(axis=1)
        projected = np.sqrt((w*(2*correction[sl]**2)).sum(axis=1))
        node = highest*np.sqrt(row["common2"])+projected
        best = np.minimum(old_sq, node**2)
        if ymax is not None and np.isfinite(bands[max(0, bnum-1)]):
            c = correction[sl]+1.00001e-20*ymax
            intercept = highest*(row["angularTime"]["real"]+np.sqrt(row["selection2"]))
            intercept += np.sqrt((w*(2*c**2)).sum(axis=1))
            tail = highest*bands[max(0, bnum-1)]
            if bnum == 0 and np.all(np.isfinite(bands)):
                separate = sum(wz[:, s].max(axis=1)*v*v for s, v in zip(BANDS[1:], bands))
                tail = np.minimum(tail, np.sqrt(separate))
            best = np.minimum(best, intercept**2 + 2*m9*intercept*tail + m18*tail**2)
        chosen[:, bnum] = best
    if not positive(chosen):
        raise ValueError("nonfinite price component")
    return chosen.reshape(PROFILE_COUNT, 8, len(BANDS))*CUSHION+FLOOR**2


def shard(packfile, data, original, part, output):
    with np.load(packfile, allow_pickle=False) as pack:
        nodes, principal, mass, q2 = (pack[k] for k in ("nodes","principal","mass","q2"))
    price = np.zeros((4119, PROFILE_COUNT, 8, len(BANDS)))
    length = np.zeros(4119)
    refs = json.loads(only(original, f"force-{part}.json").read_text())
    raw = np.fromfile(only(original, f"force-{part}.bin"), dtype="<f8").reshape(-1, 308, 10)
    paths = [only(data, f"shared-{part}-parent.json"), only(data, f"shared-{part}-refined.json"), only(data, f"pilot-{part}.json")]
    ids = set()
    cache = {}
    for path in paths:
        for row in json.loads(path.read_text()):
            idx = row["id"]
            a, b = row["l"], row["r"]
            if idx in ids or tuple(refs[idx][:2]) != (a, b):
                raise ValueError("mismatched retained time leaf")
            ids.add(idx)
            old = raw[idx,:,9]
            c = np.asarray(row["correction"])
            if c.shape != (308,) or not positive(c) or not positive(old):
                raise ValueError("invalid retained signed radius")
            l = max(0, nodes.searchsorted(a, "right")-1)
            r = min(4119, nodes.searchsorted(b, "left"))
            for i in range(l, r):
                left, right = max(float(nodes[i]), a), min(float(nodes[i+1]), b)
                if right <= left:
                    continue
                if i not in cache:
                    cache[i] = profiles(mass[i,47:], q2[i,47:], principal[i])
                m9, m18 = moments(a,b,left,right)
                width = right-left
                price[i] += width*expense(cache[i], old, c, row, m9, m18)
                length[i] += width
    if len(ids) != len(raw) or len(refs) != len(raw):
        raise ValueError("omitted leaf")
    np.savez_compressed(output, price=price*CUSHION, length=length,
                        part=part, leaves=len(ids), packSHA=digest(packfile))
    print("R607_SOURCE_TEST_PIECE", part, len(ids), digest(output), flush=True)


def finish(packfile, pieces, output):
    with np.load(packfile, allow_pickle=False) as pack:
        nodes, principal, mass, q2, names = (pack[k] for k in ("nodes","principal","mass","q2","names"))
    identity = digest(packfile)
    seen = set()
    total = 0
    spans = np.zeros(4119)
    pric = np.zeros((4119, PROFILE_COUNT, 8, len(BANDS)))
    for path in pieces.rglob("pair-cost-*.npz"):
        with np.load(path,allow_pickle=False) as p:
            idx=int(p["part"])
            if idx in seen or str(p["packSHA"]) != identity:
                raise ValueError("incompatible intersection tables")
            seen.add(idx)
            total += int(p["leaves"])
            spans += p["length"]
            pric += p["price"]
    if seen != set(range(16)) or total != 33043 or not np.allclose(spans,np.diff(nodes),rtol=2e-10,atol=1e-17):
        raise ValueError("incomplete source clock")
    low = np.empty((4119, 8))
    high = np.empty_like(low)
    massj = np.where(np.arange(355)==0,1.,.5)
    for i in range(4119):
        independent = np.sqrt(q2[i,:,None]/massj[:,None])*np.sqrt(mass[i])
        low[i] = independent[:47].sum(axis=0)
        w = profiles(mass[i,47:], q2[i,47:], principal[i])
        test = mass[i,47:].T[None,:,:]/w
        dual = np.stack([test[:,:,sl].sum(axis=-1) for sl in BANDS],axis=-1)
        bandwise = np.sqrt(pric[i]*dual).min(axis=0)
        high[i] = np.minimum(independent[47:].sum(axis=0),
                             np.minimum(bandwise[:,0], bandwise[:,1:].sum(axis=-1)))
    expected = (3.4906346455682644e-14, 4.44778580319049e-14)
    for pnum, rho in enumerate(RHO, 1):
        w = principal/34+rho
        wfirst = w[:,2]+9*47**2*w[:,1]
        observed = np.sqrt(np.sum(pric[:,pnum,0,0]/wfirst))
        if not (0.999999*expected[pnum-1] <= observed <= 1.000001*expected[pnum-1]):
            raise ValueError(f"different signed 33043-leaf force: {rho} {observed}")
    lo = low.sum(axis=0)*CUSHION+FLOOR
    hi = high.sum(axis=0)*CUSHION+FLOOR
    result = (lo+hi)*CUSHION
    if not positive(result):
        raise ValueError("nonfinite paired error")
    np.savez_compressed(output, lowByElement=low*CUSHION+FLOOR, highByElement=high*CUSHION+FLOOR,
                        lowerModes=lo, upperModes=hi, entire=result, targetNames=names, packSHA=identity)
    print("R607_EIGHT_FORCE_PAIRS", json.dumps({"targets":names.tolist(),"low":lo.tolist(),
          "high":hi.tolist(),"complete":result.tolist(),"sha256":digest(output)}), flush=True)


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("stage", choices=("pack","shard","finish"))
    for key in ("pack","input","original","output"):
        p.add_argument("--"+key,type=Path)
    p.add_argument("--part",type=int)
    opt=p.parse_args()
    if opt.stage=="pack":
        pack(opt.input,opt.output)
    elif opt.stage=="shard":
        shard(opt.pack,opt.input,opt.original,opt.part,opt.output)
    else:
        finish(opt.pack,opt.input,opt.output)
