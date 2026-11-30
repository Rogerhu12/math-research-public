"""Export a sub-5 MB closed PLY of one exact R140/R141 representative at one time."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

SCRIPTS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SCRIPTS))
from smallcut_c2_representative import SharedJetQuintic
from smallcut_center_lift import H as HERMITE
from regular_tensor_cap import polynomials
from regular_tensor_certificate import convert


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def shoulder(tensor, psi, count):
    with np.load(tensor) as data:
        rep = SharedJetQuintic(data["knots"], data["jets"])
        odd, even = data["odd"], data["even"]
        freq, co = data["core_frequencies"], data["core_coefficients"]
        E0, Epp, width = (float(data[k]) for k in ("chart_E0", "chart_Epp", "lift_width"))
    n = len(odd)
    basis = np.zeros((rep.jets.shape[1], len(psi), 3))
    basis[:n, :, 0] = np.cos(np.outer(odd, psi))
    basis[n:2*n, :, 1] = np.sin(np.outer(odd, psi))
    basis[2*n, :, 2] = 1
    basis[2*n+1:, :, 2] = np.cos(np.outer(even, psi))
    s = np.linspace(0, rep.x[-1], count+1)
    X = np.einsum("ks,kuc->suc", rep(s), basis, optimize=True)
    theta = psi - E0*np.sin(2*psi)/2

    def inverse(target):
        def residual(phi):
            return phi + ((1-freq**2)*co/freq) @ np.sin(freq*phi) - target
        return brentq(residual, target-np.pi, target+np.pi, xtol=4e-15)

    phi = np.asarray([inverse(t) for t in theta])
    a = np.outer(phi, freq)
    h, hp = 1+np.cos(a)@co, -np.sin(a)@(co*freq)
    er = np.stack((np.cos(phi), np.sin(phi), np.zeros_like(phi)), axis=-1)
    et = np.stack((-np.sin(phi), np.cos(phi), np.zeros_like(phi)), axis=-1)
    target = np.zeros((3, len(psi), 3))
    target[0] = h[:, None]*er + hp[:, None]*et
    target[1, :, 2] = 1
    target[2] = (-Epp*np.sin(2*psi)/2)[:, None]*et
    original = np.einsum("jk,kuc->juc", rep.jets[:, :, 0], basis, optimize=True)
    t = np.clip(s/width, 0, 1)
    weights = np.asarray([np.polynomial.polynomial.polyval(t, h)*width**j for j,h in enumerate(HERMITE)]).T
    weights[s>width] = 0
    X += np.einsum("sj,juc->suc", weights, target-original)
    return np.asarray(X, float), target[0]


def cap(polys, psi, count):
    x = np.linspace(0, 1, count+1)
    degree = max(map(len, polys.values()))-1
    X = np.zeros((len(x), len(psi), 3))
    for (axis, m), row in polys.items():
        c, _ = convert(row, m, axis, "position", degree)
        radial = np.polynomial.chebyshev.chebval(2*x-1, c)
        angular = np.sin(m*psi) if axis==1 else np.cos(m*psi)
        X[:, :, axis] += np.outer(radial, angular)
    return X


def topology(rings, north, south):
    k, n, _ = rings.shape
    coords = np.vstack([north, rings.reshape(-1, 3), south])
    circle = 1+np.arange(k*n, dtype=np.uint32).reshape(k,n)
    nxt = np.roll(circle,-1,axis=1)
    faces = np.concatenate([
        np.stack([np.zeros(n),circle[0],nxt[0]],axis=1),
        np.stack([circle[:-1],circle[1:],nxt[:-1]],axis=-1).reshape(-1,3),
        np.stack([nxt[:-1],circle[1:],nxt[1:]],axis=-1).reshape(-1,3),
        np.stack([nxt[-1],circle[-1],np.full(n,len(coords)-1)],axis=1)]).astype(np.uint32)
    a,b,c = (coords[faces[:,j]] for j in range(3))
    normals = np.cross(b-a,c-a)
    if np.sum(a*normals)<0:
        faces = faces[:,[0,2,1]]
        normals *= -1
    lo = float(np.min(np.einsum("ij,ij->i",a,normals)))
    assert lo>0
    edges = np.stack((faces, np.roll(faces,-1,axis=1)),axis=-1).reshape(-1,2)
    reverse = (edges[:,0]<edges[:,1]).astype(int)
    unique,idx,cnt = np.unique(np.sort(edges,axis=1),axis=0,return_inverse=True,return_counts=True)
    assert np.all(cnt==2) and np.all(np.bincount(idx,reverse)==1)
    assert len(coords)-len(unique)+len(faces)==2 and np.isfinite(coords).all()
    return coords,faces,dict(vertices=len(coords),edges=len(unique),triangles=len(faces),euler=2,
                             minimum_triangle_outward_triple=lo)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("tensor","capstate","basis","out"):p.add_argument("--"+key, type=Path, required=True)
    p.add_argument("--case",choices=["q120","q145"],required=True)
    a=p.parse_args()
    reference = {
        "q120": ("e55a88b006cbad2151355b8c86744fde1715eb0367efa243f09c29c1a902b414","7786c3683b8bd4d0239301bfb96e02361f25985c4426448dd5bbeb6a1ac3d0ce","00a659fa155441bfcaa777e8419d7a7a3144d8c84cad9a0515fb7a781f7a386d"),
        "q145": ("06aa59a8c495d0630ad41a122643952acd6f603021ab7360b808d122ae977aad","590e842aaef0607180e6188e04472c2c213f7f0cf3308480c553e44e635cafb9","7c7ac0ddae0e43b0c1dafaa4d452fa0536b69ad439ce2a99220e044a8453d2a5")}
    inputs=tuple(digest(path) for path in (a.tensor,a.capstate,a.basis))
    assert inputs==reference[a.case]
    polys, definition=polynomials(a.tensor,a.capstate,a.basis)
    assert definition["exact_common_cartesian_twojet"]
    psi=2*np.pi*np.arange(192)/192
    sh,core=shoulder(a.tensor,psi,120)
    disk=cap(polys,psi,32)
    seam=float(np.max(np.linalg.norm(disk[-1]-sh[-1],axis=1)))
    equator=float(np.max(np.linalg.norm(core-sh[0],axis=1)))
    pole=float(np.max(np.linalg.norm(disk[0]-disk[0,0],axis=1)))
    assert max(seam,equator,pole)<2e-12
    upper=np.concatenate([disk[1:-1],sh[:0:-1]])
    reflection=np.asarray([1.,1.,-1.])
    rings=np.concatenate([upper,sh[:1],upper[::-1]*reflection])
    coords,faces,result=topology(rings,disk[0,0],disk[0,0]*reflection)
    a.out.mkdir(exist_ok=True,parents=True);path=a.out/("held10-"+a.case+"-R141.ply")
    # Plain uncompressed PLY uses double coordinates. The smoother underlying exact
    # map, rather than the polyhedral interpolation, carries the R141 bounds.
    header=("ply\nformat binary_little_endian 1.0\ncomment R141 single static representative "+
            a.case+"\nelement vertex "+str(len(coords))+
            "\nproperty double x\nproperty double y\nproperty double z\nelement face "+
            str(len(faces))+"\nproperty list uchar int vertex_indices\nend_header\n")
    typed=np.empty(len(faces),dtype=[("n","u1"),("v","<i4",(3,))]);typed["n"]=3;typed["v"]=faces
    with path.open("wb") as f:
        f.write(header.encode("ascii"));f.write(coords.astype("<f8").tobytes());f.write(typed.tobytes())
    assert path.stat().st_size<5_000_000
    result.update(case=a.case,bytes=path.stat().st_size,sha256=digest(path),tensor_capstate_basis=inputs,
                  seam=seam,core=equator,pole=pole,angular=192,shoulder_rings=120,cap_rings=32,
                  scope="Single static triangle mesh sampling the certified analytic representative.")
    (a.out/"display-mesh.json").write_text(json.dumps(result,indent=2)+"\n");print(json.dumps(result))

if __name__=="__main__":main()
