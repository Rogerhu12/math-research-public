"""Joint free positions on a full marked complementary disk; discrete diagnostics."""
import argparse
import hashlib
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.sparse import coo_matrix, vstack
from scipy.sparse.linalg import lsmr
from scipy.spatial import cKDTree

V_MAX = 1.025
RADIUS = 0.201
CLOCKS = (1.0, 0.83, 0.66)


def seam(theta):
    """Angle on a great circle from -e_x to the first hard point."""
    k = np.abs(np.sin(theta))
    lo = np.full_like(theta, 0.5)
    hi = np.full_like(theta, np.pi)
    for _ in range(64):
        mid = (lo + hi) / 2
        entered = ((-np.cos(mid) >= -0.157 + 0.29 * k * np.sin(mid))
                   & (k * np.sin(mid) <= np.sin(V_MAX)))
        hi = np.where(entered, mid, hi)
        lo = np.where(entered, lo, mid)
    return (lo + hi) / 2


def parameters(nr, nt):
    theta = np.arange(nt) * (2 * np.pi / nt)
    end = seam(theta)
    reference = [[-1.0, 0.0, 0.0]]
    domain = [[0.0, 0.0]]
    for j in range(1, nr + 3):
        a = (j / nr) * end if j <= nr else end + (j - nr) * 0.025
        reference.extend(np.column_stack((-np.cos(a), np.sin(a) * np.cos(theta),
                                          np.sin(a) * np.sin(theta))))
        domain.extend(np.column_stack(((j / nr) * np.cos(theta),
                                       (j / nr) * np.sin(theta))))
    ref = np.asarray(reference)
    domain = np.asarray(domain)
    s = np.arctan2(ref[:, 1], ref[:, 0])
    v = np.arcsin(np.clip(ref[:, 2], -1, 1))
    idx = lambda j, k: 1 + (j - 1) * nt + k % nt
    triangles = [[0, idx(1, k + 1), idx(1, k)] for k in range(nt)]
    cross_edges = []
    for j in range(1, nr + 2):
        for k in range(nt):
            a, b, c, d = idx(j, k), idx(j + 1, k), idx(j + 1, k + 1), idx(j, k + 1)
            if (j + k) % 2:
                triangles.extend(((a, d, b), (b, d, c)))
                cross_edges.append((a, c))
            else:
                triangles.extend(((a, c, b), (a, d, c)))
                cross_edges.append((b, d))
    triangles = np.asarray(triangles, int)
    edges = np.concatenate((triangles[:, :2], triangles[:, 1:], triangles[:, (2, 0)],
                            np.asarray(cross_edges, int)))
    edges = np.unique(np.sort(edges, axis=1), axis=0)
    nf = idx(nr, 0)
    edges = edges[np.any(edges < nf, axis=1)]
    return ref, domain, s, v, triangles, edges, nf


def spindle(a, s, v, exact):
    """Exact hard chart through v=1.03, a rounded starting guess elsewhere."""
    v0 = 1.03
    lat = np.clip(v, -v0, v0)
    nodes, weights = leggauss(32)
    u = (nodes[None, :] + 1) * lat[:, None] / 2
    height = lat * (np.sqrt(1 - a*a * np.sin(u)**2) @ weights) / 2
    radius = a * np.cos(lat)
    nz = a * np.sin(lat)
    nr = np.sqrt(1 - nz*nz)
    cap = np.abs(v) > v0
    if np.any(cap):
        beta0 = np.arcsin(a * np.sin(v0))
        beta = beta0 + (np.abs(v[cap]) - v0) * ((np.pi/2 - beta0) / (np.pi/2 - v0))
        cap_radius = a * np.cos(v0) / np.sqrt(1 - (a*np.sin(v0))**2)
        height[cap] += np.sign(v[cap]) * cap_radius * (np.sin(beta) - np.sin(beta0))
        radius[cap] = cap_radius * np.cos(beta)
        nz[cap] = np.sign(v[cap]) * np.sin(beta)
        nr[cap] = np.cos(beta)
    sv = np.arccos(np.clip((-0.157 + 0.29*np.abs(np.sin(lat))) / np.cos(lat), -1, 1))
    end = np.abs(s)
    mapped = sv / a + (np.pi - sv/a) * (end - sv) / (np.pi - sv)
    phi = np.sign(s) * np.where(exact | (end <= sv), end / a, mapped)
    n = np.column_stack((nr * np.cos(phi), nr * np.sin(phi), nz))
    x = np.column_stack((radius * np.cos(phi), radius * np.sin(phi), height))
    return x, n


def normal_map(x, triangles, pinned, normals):
    aa, bb, cc = triangles.T
    two_area = np.cross(x[bb] - x[aa], x[cc] - x[aa])
    n = np.zeros_like(x)
    for idx in (aa, bb, cc):
        np.add.at(n, idx, two_area)
    n /= np.maximum(np.linalg.norm(n, axis=1), 1e-15)[:, None]
    n[pinned] = normals[pinned]
    return n


class Disk:
    def __init__(self, nr, nt, seed):
        ref, domain, s, v, self.tri, self.edges, self.free = parameters(nr, nt)
        rows = len(v)
        hard_s, hard_v = [], []
        for a in np.linspace(-V_MAX, V_MAX, 17):
            lim = np.arccos((-0.157 + 0.29 * abs(np.sin(a))) / np.cos(a))
            line = np.linspace(-lim, lim, 35)
            hard_s.extend(line)
            hard_v.extend(np.full(len(line), a))
        self.surface_rows = rows
        self.s = np.r_[s, hard_s]
        self.v = np.r_[v, hard_v]
        self.poses = len(CLOCKS)
        self.pinned = np.arange(len(self.s)) >= self.free
        data = [spindle(a, self.s, self.v, self.pinned) for a in CLOCKS]
        self.base = np.array([pair[0] for pair in data])
        self.normals = np.array([pair[1] for pair in data])
        self.x = self.base.copy()
        u, w = domain[:self.free].T
        bump = (1-u*u-w*w)**2 * (0.25 + u*u - w*w + 0.4*u*w)
        for k, a in enumerate(CLOCKS):
            self.x[k, :self.free] += seed * ((a-.78)/.22) * bump[:, None] * self.normals[k, :self.free]
        self.d2ref = np.sum((ref[self.edges[:, 0]] - ref[self.edges[:, 1]])**2, axis=1)
        self.neighbors = [[] for _ in range(self.free)]
        for i, j in self.edges:
            if i < self.free:
                self.neighbors[i].append(j)
            if j < self.free:
                self.neighbors[j].append(i)
        self.ncol = self.poses * self.free * 3
        self.x[:,-len(hard_s):] = self.base[:,-len(hard_s):]

    def normals_and_pairs(self):
        result = []
        for k, x in enumerate(self.x):
            n = normal_map(x, self.tri, self.pinned, self.normals[k])
            pairs = np.array(list(cKDTree(x).query_pairs(0.46)), dtype=int).reshape((-1, 2))
            i, j = pairs.T
            use = ((i < self.free) | (j < self.free))
            pairs = pairs[use]
            i, j = pairs.T
            d = x[j] - x[i]
            d2 = np.einsum("ij,ij->i", d, d)
            use = d2 > 1e-12
            d, d2, i, j = d[use], d2[use], i[use], j[use]
            rate = 2 * np.maximum(np.abs((n[i]*d).sum(1)), np.abs((n[j]*d).sum(1))) / d2
            result.append((n, i, j, rate))
        return result

    def diagnostics(self):
        i, j = self.edges.T
        d = self.x[:, j] - self.x[:, i]
        dd = np.sum(d*d, axis=2)
        edge = np.max(np.abs(dd[1:] / dd[0] - 1), axis=1)
        aa, bb, cc = self.tri.T
        use = (aa < self.free) | (bb < self.free) | (cc < self.free)
        close = self.x[:, self.tri[use]]
        frame = close[:, :, 1:] - close[:, :, 0, None]
        g = frame @ np.swapaxes(frame, -2, -1)
        root = np.linalg.cholesky(g.mean(axis=0))
        ri = np.linalg.inv(root)
        rel = ri @ g @ np.swapaxes(ri, -2, -1)
        eigen = np.linalg.eigvalsh(rel)
        strain = np.max(np.abs(eigen-1), axis=(1, 2))
        pair = self.normals_and_pairs()
        f = self.free
        diameter = max(np.max(np.linalg.norm(y-self.x[0], axis=1)) for y in self.x[0])
        base_tris = self.base[:, self.tri[use]]
        bn = np.cross(base_tris[:, :, 1]-base_tris[:, :, 0], base_tris[:, :, 2]-base_tris[:, :, 0])
        cn = np.cross(frame[:, :, 0], frame[:, :, 1])
        signed = (cn*bn).sum(2) / np.maximum(np.linalg.norm(bn,axis=2)*np.linalg.norm(cn,axis=2),1e-20)
        return dict(max_edge=edge.tolist(), peak_triangle=strain.tolist(),
                    median_triangle=np.median(np.max(np.abs(eigen-1),axis=2),axis=1).tolist(),
                    sampled_minimum_rolling_radius=[float(1/max(x[3].max(), 1e-10)) for x in pair],
                    min_reference_normal_dot=np.min(signed,axis=1).tolist(),
                    max_initial_norm=float(np.max(np.linalg.norm(self.x[0],axis=1))),
                    sampled_initial_diameter=float(diameter), free_vertices=int(f))

    def system(self, lagged, smooth, wall):
        i, j = self.edges.T
        val, entries = [], []
        row0 = 0

        def add(res, terms):
            nonlocal row0
            res = np.asarray(res, dtype=float).ravel()
            rows = row0 + np.arange(len(res))
            val.append(res)
            for k, vertex, factors in terms:
                vertex = np.asarray(vertex)
                take = vertex < self.free
                if not np.any(take):
                    continue
                col = ((k*self.free + vertex[take])*3)[:, None] + np.arange(3)
                entries.append((np.repeat(rows[take],3), col.ravel(),
                                np.asarray(factors)[take].ravel()))
            row0 += len(res)

        d = self.x[:, j] - self.x[:, i]
        dd = np.sum(d*d, axis=2)
        inv = 1/self.d2ref
        # Eliminating an independent positive common tensor by least squares
        # gives the arithmetic mean of the three induced affine Grams.
        mean_d2 = dd.mean(axis=0)
        for k in range(self.poses):
            terms = []
            for m in range(self.poses):
                grad = 2*((1.0 if k == m else 0.0) - 1/self.poses)*d[m]*inv[:,None]
                terms.extend(((m,i,-grad),(m,j,grad)))
            add((dd[k]-mean_d2)*inv,terms)
        aa,bb,cc = self.tri.T
        use = (aa < self.free) | (bb < self.free) | (cc < self.free)
        aa,bb,cc = aa[use],bb[use],cc[use]
        rb = self.base[0,bb] - self.base[0,aa]
        rc = self.base[0,cc] - self.base[0,aa]
        area0 = np.linalg.norm(np.cross(rb,rc),axis=1)
        for k in range(self.poses):
            vb = self.x[k,bb] - self.x[k,aa]
            vc = self.x[k,cc] - self.x[k,aa]
            ar = np.cross(vb,vc)
            size = np.linalg.norm(ar,axis=1)
            low = size < 0.32*area0
            un = ar[low] / np.maximum(size[low,None],1e-20)
            gb = np.cross(vc[low],un) / area0[low,None]
            gc = np.cross(un,vb[low]) / area0[low,None]
            add(size[low]/area0[low]-0.32,[(k,aa[low],-gb-gc),
                                               (k,bb[low],gb),(k,cc[low],gc)])

        # Lag the normals for this step. Each accepted energy is re-evaluated.
        for k, (n, u, v, rate) in enumerate(lagged):
            hot = rate > 0.94 / RADIUS
            ii, jj = u[hot], v[hot]
            delta = self.x[k,jj] - self.x[k,ii]
            length2 = (delta*delta).sum(1)
            lo = np.maximum(length2, 0.0004)
            for ends in (ii, jj):
                project = (n[ends]*delta).sum(1)
                defect = 2*RADIUS*abs(project)-length2
                active = defect > 0
                f = wall/lo[active]
                deriv = (2*RADIUS*np.sign(project[active])[:,None]*n[ends[active]]
                         -2*delta[active])*f[:,None]
                add(defect[active]*f, [(k,ii[active],-deriv),(k,jj[active],deriv)])
        x0 = self.x[0, :self.free]
        radius = np.linalg.norm(x0,axis=1)
        iv = np.flatnonzero(radius>1.0005)
        add(10*(radius[iv]-1.0005), [(0, iv, 10*x0[iv]/radius[iv,None])])

        # A discrete second derivative of the position change regularizes the
        # high frequencies. Reserve the pinned rows when building this operator.
        return self.finish_system(val, entries, row0, smooth)

    def finish_system(self, val, entries, row0, smooth):
        r = np.concatenate(val)
        row,col,data = (np.concatenate([block[k] for block in entries]) for k in range(3))
        mat = coo_matrix((data,(row,col)),shape=(row0,self.ncol)).tocsr()
        if not hasattr(self,"penalty"):
            rr, cc, vv = [], [], []
            for k in range(self.poses):
                for i, nb in enumerate(self.neighbors):
                    h = max(np.mean(np.linalg.norm(self.base[0,nb]-self.base[0,i],axis=1)),0.02)
                    for axis in range(3):
                        t = (k*self.free+i)*3+axis
                        rr.append(t); cc.append(t); vv.append(1/h)
                        for j in nb:
                            if j < self.free:
                                rr.append(t); cc.append((k*self.free+j)*3+axis)
                                vv.append(-1/(len(nb)*h))
            self.penalty = coo_matrix((vv,(rr,cc)),shape=(self.ncol,self.ncol)).tocsr()
        pen = smooth * self.penalty
        drift = (self.x[:,:self.free]-self.base[:,:self.free]).ravel()
        return np.concatenate([r,pen@drift]), vstack([mat,pen]).tocsr()

    def merit(self, smooth, wall):
        r,_=self.system(self.normals_and_pairs(),smooth,wall)
        return np.dot(r,r)

    def solve(self, steps, wall):
        records = [dict(stage="start", **self.diagnostics())]
        for stage, smooth in enumerate((0.04,0.018,0.008)):
            for step in range(steps):
                r, j = self.system(self.normals_and_pairs(), smooth, wall)
                norm2 = np.dot(r,r)
                diag = np.maximum(np.sqrt(j.power(2).sum(axis=0)).A1, 1)
                from scipy.sparse import diags
                tau = 0.06 if step < 3 else 0.025
                aug = vstack([j, tau*diags(diag)]).tocsr()
                result = lsmr(aug,np.r_[-r,np.zeros(self.ncol)],maxiter=130,atol=1e-5,btol=1e-5)
                delta = result[0].reshape(self.poses,self.free,3)
                cap = np.max(np.linalg.norm(delta,axis=2))
                delta *= min(1.0,0.065/max(cap,1e-20))
                old = self.x.copy()
                accepted = False
                for mult in (1,0.5,0.25,0.125,0.0625,0.03125):
                    self.x[:, :self.free] = old[:, :self.free] + mult*delta
                    if self.merit(smooth,wall) < norm2:
                        accepted = True
                        break
                if not accepted:
                    self.x=old
                    break
            rec = dict(stage=stage, **self.diagnostics())
            records.append(rec)
            print(json.dumps(rec),flush=True)
        return records


if __name__ == "__main__":
    par=argparse.ArgumentParser(description=__doc__)
    par.add_argument("--radial",type=int,default=8)
    par.add_argument("--angular",type=int,default=32)
    par.add_argument("--seed",type=float,default=0.07)
    par.add_argument("--steps",type=int,default=8)
    par.add_argument("--wall",type=float,default=0.018)
    args=par.parse_args()
    disk=Disk(args.radial,args.angular,args.seed)
    records=disk.solve(args.steps,args.wall)
    np.savez_compressed("return-disk.npz",xyz=disk.x[:,:disk.surface_rows],
                        faces=disk.tri, parameters=np.column_stack((disk.s,disk.v))[:disk.surface_rows],
                        clocks=CLOCKS,free=disk.free)
    sha=hashlib.sha256(open("return-disk.npz","rb").read()).hexdigest()
    with open("return-summary.json","w") as f:
        json.dump(dict(args=vars(args),clocks=CLOCKS,stages=records,mesh_sha256=sha,
                       validation="three-pose piecewise affine diagnostic only"),f,indent=2)
