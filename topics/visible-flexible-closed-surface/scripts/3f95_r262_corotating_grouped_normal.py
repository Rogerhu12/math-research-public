"""Assemble every time coupling before writing each physical radial block."""
import time

import numpy as np


def install(normal, world_class, compare=False, compact_module=None, phase_products=None):
    reference_class = normal.CompleteNormal
    emit = normal.R.emit

    physical_base=compact_module.base(world_class,emit) if compact_module else world_class

    class GroupedNormal(physical_base):
        def add_block(self, p, q, block):
            if q < self.cut or p == q:
                return super().add_block(p, q, block)
            m = self.block_size
            distance = (p-q)*m
            column = (q-self.cut)*m
            height = self.band.shape[0]
            if not (distance >= m and distance+m <= height and column+m <= self.ni):
                raise IndexError('radial block spills beyond literal lower band')
            word = self.band.itemsize
            view = np.ndarray((m, m), dtype=self.band.dtype, buffer=self.band,
                              offset=(distance+column*height)*word,
                              strides=(word, (height-1)*word))
            view += block

        def __init__(self, gs, obs, weights, scale, reg):
            self.shape = gs[0].s.shape
            nt, self.nr, na, nc = self.shape
            if nc != 3:
                raise ValueError('three Cartesian components required')
            count = int(np.prod(self.shape))
            m = self.block_size = nt*na*nc
            self.order = np.moveaxis(np.arange(count).reshape(self.shape), 1, 0).ravel()
            active = [[np.flatnonzero((r != 0) | (dr != 0))
                       for r, dr in zip(g.R[0], g.R[1], strict=True)] for g in gs]
            self.cut = max(len(a)-1 for rows in active for a in rows)
            if not 0 < self.cut < self.nr:
                raise ValueError('empty periodic border or interior')
            self.nb = self.cut*m
            self.ni = count-self.nb
            self.bandwidth = min(self.ni-1, (self.cut+1)*m-1)
            self.border = np.zeros((self.nb, self.nb), order='F')
            if compact_module:
                self.prepare_cross(active)
            else:
                self.cross = np.zeros((self.ni, self.nb), order='F')
            self.band = np.zeros((self.bandwidth+1, self.ni), order='F')
            self.tri = np.tril_indices(m)
            start = time.monotonic()
            writes = 0
            legacy_writes = 0
            for ig, (g, z, w, rows) in enumerate(zip(gs, obs, weights, active, strict=True)):
                rot = np.stack([g.factors_at(h)[1] for h in g.h])
                phi, dphi = [np.stack([g.factors_at(h)[0][i] for h in g.h])
                             for i in (0, 1)]
                times = np.einsum('ht,hs->tsh', g.T, g.T).reshape(nt*nt, len(g.h))
                for x, indices in enumerate(rows):
                    interior = indices[indices >= self.cut]
                    if len(interior) and interior[-1]-interior[0] > self.cut:
                        raise ValueError('periodic support spills outside interior band')
                    v, u = z[2][:, x] @ rot, z[3][:, x] @ rot
                    ll, bb, mm = [a[x][None, :, None] for a in (g.l, g.b, g.m)]
                    root2 = np.sqrt(2.)
                    av = np.stack((ll*v, (ll*u+bb*v)/root2, bb*u), axis=2)
                    au = np.stack((np.zeros_like(v), mm*v/root2, mm*u), axis=2)
                    sw = np.sqrt(w[:, x])[:, :, None, None, None]
                    jv = (phi[:, :, None, :, None]*av[:, :, :, None, :]*sw).reshape(len(g.h), -1, na*nc)
                    ju = (dphi[:, :, None, :, None]*au[:, :, :, None, :]*sw).reshape(len(g.h), -1, na*nc)
                    def lift(left, right):
                        small = left.swapaxes(1, 2) @ right
                        blocks = (times @ small.reshape(len(g.h), -1)).reshape(nt,nt,na*nc,na*nc)
                        return blocks.transpose(0,2,1,3).reshape(m,m)
                    if phase_products is None:
                        vv, vu, uu = lift(jv,jv), lift(jv,ju), lift(ju,ju)
                    else:
                        vv, vu, uu = phase_products.blocks(g,phi,dphi,av,au,sw,jv,ju)
                    r, dr = g.R[0][x], g.R[1][x]
                    for ip, p in enumerate(indices):
                        for q in indices[:ip+1]:
                            block = dr[p]*dr[q]*vv + dr[p]*r[q]*vu + r[p]*dr[q]*vu.T + r[p]*r[q]*uu
                            self.add_block(int(p), int(q), block)
                    n = len(indices)*(len(indices)+1)//2
                    writes += n
                    legacy_writes += n*len(g.h)
                    if (x+1)%40 == 0 or x+1 == len(rows):
                        emit('corotating-phase-products-assembled', grid=ig+1,
                             radial_rows=x+1, radial_total=len(rows), writes=writes,
                             literal_per_phase_writes=legacy_writes, elapsed=time.monotonic()-start)
                g.release_linear(z)
            self.border[np.diag_indices(self.nb)] += reg**2
            self.band[0] += reg**2
            coordinates = np.broadcast_to(scale[...,None],self.shape).ravel()[self.order]
            sb, si = coordinates[:self.nb], coordinates[self.nb:]
            self.border *= sb[:,None]
            self.border *= sb[None,:]
            self.cross *= (si[self.edge_rows] if compact_module else si)[:,None]
            self.cross *= sb[None,:]
            for k in range(self.bandwidth+1):
                self.band[k,:self.ni-k] *= si[k:]*si[:self.ni-k]
            self.bytes = self.border.nbytes+self.cross.nbytes+self.band.nbytes
            emit('corotating-all-phase-products-complete', variables=count, writes=writes,
                 literal_per_phase_writes=legacy_writes, bytes=self.bytes,
                 actual_points=sum(g.npoints for g in gs), elapsed=time.monotonic()-start,
                 compact_border_couplings=bool(compact_module),
                 paired_free_initial_first_forms=phase_products is not None)
            if compare:
                if count > 2100:
                    raise ValueError('reference side-by-side fixture size')
                self.reference = reference_class(gs,obs,weights,scale,reg)
                errors = {}
                for key in ('band','border','cross'):
                    old,new = getattr(self.reference,key),getattr(self,key)
                    if compact_module and key=='cross':
                        errors[key]=self.dense_cross_comparison(old)
                    else:
                        errors[key]=float(np.max(abs(new-old))/max(1.,np.max(abs(old))))
                if max(errors.values()) > 3e-12:
                    raise ArithmeticError(('literal complete matrix changed',errors))
                self.assembly_comparison = errors
                if compact_module and self.nr>=24 and len(self.edge_rows)>=self.ni:
                    raise ArithmeticError('expected actual nonempty omitted interior rows')

        def factor(self):
            super().factor()
            if compare:
                self.reference.factor()
                rng = np.random.default_rng(1201260600)
                rhs = rng.normal(size=(len(self.order),3))
                current, old = self(rhs), self.reference(rhs)
                coupled = float(np.linalg.norm(current-old)/np.linalg.norm(old))
                # The physical material KKT row is checked separately by the fixture.
                e = rhs[:,2]
                target = max(float(e@current[:,0]), float(e@old[:,0]))+.01
                def constrained(solution):
                    return solution[:,0]+solution[:,2]*(target-e@solution[:,0])/(e@solution[:,2])
                ca,cb = constrained(current),constrained(old)
                projected = float(np.linalg.norm(ca-cb)/np.linalg.norm(cb))
                if max(coupled,projected) > 3e-8:
                    raise ArithmeticError(('grouped/reference inverse',coupled,projected))
                emit('literal-grouped-versus-per-phase-reference', matrix=self.assembly_comparison,
                     multiple_RHS_difference=coupled, constrained_difference=projected,
                     three_physical_axes=True, reference_assembly='per-phase literal bordered matrices')
            return self

    normal.CompleteNormal = GroupedNormal
    return GroupedNormal
