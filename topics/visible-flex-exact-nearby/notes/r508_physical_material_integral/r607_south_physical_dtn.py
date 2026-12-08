"""Compute compactly supported trial lifts of seventeen physical turning data."""
import argparse
import hashlib
import json
import mmap
import struct
from pathlib import Path

import numpy as np
from numpy.polynomial import Polynomial
from scipy.linalg import solve

ROOT = 4.67141821484540  # Extend the final height as a constant up to the true turn.
RADIUS = 1.0 / 16.0
CELLS = 128
DEGREE = 4
MODES = np.arange(319, 392)
LAUNCHES = np.arange(347, 364)


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


class CollarBank:
    def __init__(self, archives, left, right):
        self.maps = []
        self.rows = []
        self.files = {}
        for f in sorted(archives.rglob("rows.bin")):
            with f.open("rb") as body:
                data = mmap.mmap(body.fileno(), 0, access=mmap.ACCESS_READ)
            if data[:10] != b"MTERM001\x08\x04":
                raise ValueError("incompatible original angular bank")
            k = len(self.maps)
            self.maps.append(data)
            self.files[f.parent.name] = digest(f)
            pos = 10
            while pos < len(data):
                header = struct.unpack_from("<10d", data, pos)
                pos += 80
                pieces = []
                for _ in range(32):
                    n = struct.unpack_from("<H", data, pos)[0]
                    pos += 2
                    if n > 709:
                        raise ValueError("unknown Fourier normalization")
                    pieces.append((pos, n))
                    pos += 8*n
                if header[0] < right and header[1] > left:
                    self.rows.append((header, k, pieces))
            if pos != len(data):
                raise ValueError("truncated physical tape")
        self.rows.sort(key=lambda row: row[0][0])
        if not self.rows or self.rows[0][0][0] > left or self.rows[-1][0][1] < right:
            raise ValueError("missing collar")
        if any(a[0][1] != b[0][0] for a,b in zip(self.rows,self.rows[1:])):
            raise ValueError("missing or duplicate meridian slab")
        self.starts = np.array([r[0][0] for r in self.rows])
        self.current = None

    def coeff(self, i):
        if self.current != i:
            header, k, offsets = self.rows[i]
            b = np.zeros((4, 4, 2*MODES[-1]+1))
            for j, (pos,n) in enumerate(offsets[:16]):
                b[j//4,j%4,:n] = np.frombuffer(self.maps[k], "<f8", n, pos)
            self.current = i
            self.data = b
        return self.data


def shapes():
    local = 0.5*(1-np.cos(np.pi*np.arange(DEGREE+1)/DEGREE))
    eye = np.eye(DEGREE+1)
    basis = [Polynomial.fit(local, row, deg=DEGREE, domain=[0.,1.]).convert()
             for row in eye]
    return local, basis


def element(bank, lo, hi, basis):
    # Root incidence is sqrt(2) cos(3 j theta); angular pairing is dtheta/(2 pi).
    i, j = MODES[:, None], MODES[None, :]
    difference, total = np.abs(i-j), i+j
    count = DEGREE+1
    result = np.zeros((count, len(MODES), count, len(MODES)))
    xi, weights = np.polynomial.legendre.leggauss(DEGREE+3)
    h = hi-lo
    s = lo
    cell = max(0, np.searchsorted(bank.starts, s, side="right")-1)
    while s < hi:
        a, b = bank.rows[cell][0][:2]
        r = min(b, hi)
        if r <= s:
            raise ValueError("invalid integration overlap")
        u = ((s-lo)+(r-lo)+(r-s)*xi)/(2*h)
        v = ((s-a)+(r-b)+(r-s)*xi)/(b-a)
        powers = np.column_stack((np.ones_like(v),v,v*v,v**3))
        center = np.einsum("tv,cvj->tcj",powers,bank.coeff(cell))
        d, m, g, v0 = center.transpose(1,0,2)
        d = -(d[:,difference]+d[:,total])
        m = 3*j*(m[:,total]+np.sign(j-i)*m[:,difference])
        g = -9*i*j*(g[:,difference]-g[:,total])-(v0[:,difference]+v0[:,total])
        height = np.stack([p(u) for p in basis],axis=1)
        slope = np.stack([p.deriv()(u)/h for p in basis],axis=1)
        w = weights*(r-s)/2
        def integrated(f, first, second):
            time = (w[:,None,None]*first[:,:,None]*second[:,None,:]).reshape(len(w),-1)
            x = time.T@f.reshape(len(w),-1)
            return x.reshape(count,count,len(MODES),len(MODES)).transpose(0,2,1,3)
        cross = integrated(m,slope,height)
        result += integrated(d,slope,slope)+cross+cross.transpose(2,3,0,1)+integrated(g,height,height)
        cell += 1
        s = r
    size = count*len(MODES)
    block = result.reshape(size,size)
    return (block+block.T)/2


def design(archive, out):
    nodes = np.linspace(ROOT-RADIUS, ROOT, CELLS+1)
    bank = CollarBank(archive, nodes[0], nodes[-1])
    local, basis = shapes()
    nm = len(MODES)
    source = np.eye(nm)[:, LAUNCHES-MODES[0]]
    port = np.r_[np.arange(nm),np.arange(DEGREE*nm, (DEGREE+1)*nm)]
    inner = np.arange(nm,DEGREE*nm)
    bubbles = []
    links = []
    diagonal = np.zeros((len(nodes),nm,nm))
    for k,(left,right) in enumerate(zip(nodes,nodes[1:])):
        block = element(bank,left,right,basis)
        inner_to_port = solve(block[np.ix_(inner,inner)],block[np.ix_(inner,port)],assume_a="sym")
        bubbles.append(-inner_to_port)
        schur = block[np.ix_(port,port)]-block[np.ix_(port,inner)]@inner_to_port
        diagonal[k] += schur[:nm,:nm]
        diagonal[k+1] += schur[nm:,nm:]
        links.append(schur[:nm,nm:])
    back = np.zeros((CELLS,nm,nm))
    for k in range(1,CELLS):
        back[k] = solve(diagonal[k],links[k],assume_a="sym")
        diagonal[k+1] -= links[k].T@back[k]
    y = np.zeros((len(nodes),nm,len(LAUNCHES)))
    y[-1] = source
    for k in range(CELLS-1,0,-1):
        y[k] = -back[k]@y[k+1]
    trials = np.zeros((CELLS,DEGREE+1,nm,len(LAUNCHES)))
    trials[:,0] = y[:-1]
    trials[:,-1] = y[1:]
    for k,z in enumerate(bubbles):
        trials[k,1:-1] = (z@np.vstack(y[k:k+2])).reshape(DEGREE-1,nm,len(LAUNCHES))
    incidence = diagonal[-1]@source
    if not np.all(np.isfinite(trials)) or np.max(np.abs(trials[-1,-1]-source)) != 0:
        raise ValueError("invalid lift")
    out.mkdir(exist_ok=True,parents=True)
    file = out/"south-turn-trial-fields.npz"
    np.savez_compressed(file,nodes=nodes,local=local,modes=MODES,launches=LAUNCHES,trial=trials,
                        schur=incidence,bank=json.dumps(bank.files,sort_keys=True))
    detail = {"orientation":"forward physical tau, southern outward","input":355,
              "reads":LAUNCHES.tolist(),"candidate":incidence[LAUNCHES-MODES[0],8].tolist(),
              "mesh":[nodes[0],nodes[-1],CELLS,DEGREE],"overlappingOriginalSlabs":len(bank.rows),
              "maxAbsTrial":float(np.max(np.abs(trials))),"memberSHA256":digest(file)}
    (out/"south-turn-trial.json").write_text(json.dumps(detail,sort_keys=True))
    print("CANDIDATE_SOUTH_TURN",json.dumps(detail),flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("archive",type=Path)
    ap.add_argument("output",type=Path)
    args=ap.parse_args()
    design(args.archive,args.output)
