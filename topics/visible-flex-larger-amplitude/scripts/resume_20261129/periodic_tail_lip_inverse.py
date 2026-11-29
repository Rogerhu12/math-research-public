"""Joint exact-exit, whole-period Gauss--Newton against the actual co-designed F0."""
import numpy as np
from scipy.sparse.linalg import LinearOperator, lsmr
import ruled_closed_lip_system as physical
import travelling_cell_static_system as stencil
import travelling_cell_unit_tangent as unit
import periodic_tail_lip_field as field


class Metric:
    def __init__(self, j, base, weight):
        self.j = j
        self.base = base
        self.u, self.v = j[..., 1, :], j[..., 2, :]
        self.u0, self.v0 = base[..., 1, :], base[..., 2, :]
        dot = physical.dot
        f, g = dot(self.u, self.v), dot(self.v, self.v)
        F, G = dot(self.u0, self.v0), dot(self.v0, self.v0)
        W = G - F * F
        if np.min(W) <= 1e-12:
            raise ArithmeticError("initial material metric degenerates on a fitted lip")
        w = np.sqrt(W)
        a = f - F
        s = g - G - 2 * F * a
        self.ca = weight * np.stack((1/w, 0*w, -1/w + a*F/w**3, -.5*a/w**3), axis=-1)
        self.cb = weight * np.stack((-2*F/W, 1/W, (2*F-2*a)/W + 2*s*F/W**2, -1/W-s/W**2), axis=-1)
        self.r = weight * np.stack((a/w, s/W), axis=-1)
        self.relative = .5 * (abs(s/W) + np.sqrt((s/W)**2 + 4*a*a/W))
        self.summary = (float(self.relative.max()), float(np.max(abs(a))), float(np.max(abs(g-G))))

    def mat(self, j, base):
        dot = physical.dot
        p = np.stack((dot(self.v,j[...,1,:])+dot(self.u,j[...,2,:]), 2*dot(self.v,j[...,2,:]),
                      dot(self.v0,base[...,1,:])+dot(self.u0,base[...,2,:]), 2*dot(self.v0,base[...,2,:])), axis=-1)
        return np.stack((dot(p,self.ca),dot(p,self.cb)), axis=-1)

    def adj(self, y):
        c = y[...,0,None]*self.ca + y[...,1,None]*self.cb
        j = np.zeros_like(self.j)
        base = np.zeros_like(self.base)
        j[...,1,:] = c[...,0,None]*self.v
        j[...,2,:] = c[...,0,None]*self.u + 2*c[...,1,None]*self.v
        base[...,1,:] = c[...,2,None]*self.v0
        base[...,2,:] = c[...,2,None]*self.u0 + 2*c[...,3,None]*self.v0
        return j, base


class Problem:
    def __init__(self, world, sp):
        self.w = world
        self.sp = sp
        self.ts = np.linspace(0., 1., sp["intervals"]+1)
        count = sp["angular_train"] + sp["exterior_angles"]
        donor = world.donor
        fixed = []
        for lo, hi in ((.027,.083),(.117,.243)):
            for offset in (0., np.pi):
                fixed.extend(donor.psi_at_longitude(np.linspace(lo, hi, 7)+offset, 0.))
        nodes = np.sort(np.r_[2*np.pi*(np.arange(count)+.233)/count, fixed, .009,
                              donor.center, donor.center+donor.shift, donor.center+np.pi,
                              donor.center+donor.shift+np.pi])
        self.q = nodes[np.r_[True, np.diff(nodes)>.00015]]
        self.v = np.unique(np.r_[np.linspace(0,unit.L,sp["radial_train"]),.003,.008,.012,
                                 unit.L-.012,unit.L-.008,unit.L-.003])
        D = (stencil.differential(self.q,1,2*np.pi),stencil.differential(self.q,2,2*np.pi),
             stencil.differential(self.v,1))
        self.tiles = []
        self.cores = []
        xx, qq = np.meshgrid(np.linspace(.02,.98,7),self.q,indexing="ij")
        for t in self.ts:
            # Every angular row is differentiated, including both sides of
            # the old static cell and the fixed-core grip longitudes.
            self.tiles.append([field.Tile(world,i,self.q,self.v,t,D) for i in range(2)])
            self.cores.append([world.chart(i,xx,qq,t) for i in (0,2)])
        self.old = world.chart(0,np.array([1.]),np.array([donor.center]),0.)[0,0]
        ri, ai, ti = np.indices(world.z.shape[1:4])
        self.pen = (1+(ri/5)**2+((ai+1)//2/7)**2+(ti/4)**2)[None,:,:,:,None]
        self.scale = 1/np.sqrt(2*len(self.ts)*len(self.q)*len(self.v))
        self.ls = dict(inverse_radius=sp["inverse_radius"],gram_weight=0.,
                 curvature_weight=sp["curvature_weight"],placement_weight=sp["placement_weight"],
                 placement_radius=sp["placement_radius"],witness_weight=sp["witness_weight"],
                 witness_distance=.94)
        if world.family == "warped-harmonics":
            self.ls["curvature_weight"] *= 1.4

    def prepare(self, z, ref):
        self.z = z
        self.js = [[tile.words(z[i]) for i,tile in enumerate(pair)] for pair in self.tiles]
        self.locals = []
        self.metrics = []
        self.chords = []
        parts = []
        for k,row in enumerate(self.js):
            met = [Metric(j,self.js[0][i],self.sp["gram_weight"]*self.scale) for i,j in enumerate(row)]
            loc = [physical.Local(j,self.js[0][i],self.ls,self.scale,self.tiles[k][i].guide,self.old,
                                  float(k==len(self.ts)-1)) for i,j in enumerate(row)]
            chord = physical.Chords([*row,*self.cores[k]],self.sp["inverse_radius"],self.scale*self.sp["chord_weight"])
            self.metrics.append(met)
            self.locals.append(loc)
            self.chords.append(chord)
            for i in range(2):
                parts.extend((met[i].r.ravel(),loc[i].r.ravel()))
            parts.append(chord.r)
        parts.extend(((self.sp["regularizer"]*self.pen*z).ravel(),self.sp["predictor"]*(z-ref).ravel()))
        return np.concatenate(parts)

    def mat(self, d):
        x = d.reshape(self.z.shape)
        js = [[tile.mat(x[i]) for i,tile in enumerate(pair)] for pair in self.tiles]
        result = []
        for k,row in enumerate(js):
            for i,j in enumerate(row):
                result.extend((self.metrics[k][i].mat(j,js[0][i]).ravel(),
                               self.locals[k][i].jvp(j,js[0][i]).ravel()))
            flat = np.concatenate([j.reshape(-1,6,3) for j in row] +
                                  [np.zeros_like(j).reshape(-1,6,3) for j in self.cores[k]])
            result.append(self.chords[k].forward(flat))
        result.extend(((self.sp["regularizer"]*self.pen*x).ravel(), self.sp["predictor"]*d.ravel()))
        return np.concatenate(result)

    def adj(self, y):
        off = 0
        result = np.zeros_like(self.z)
        base = [np.zeros_like(j) for j in self.js[0]]
        for k,row in enumerate(self.tiles):
            acc = []
            for i in range(2):
                m = self.metrics[k][i]
                n = m.r.size
                u, b = m.adj(y[off:off+n].reshape(m.r.shape))
                off += n
                local = self.locals[k][i]
                n = local.r.size
                v, c = local.vjp(y[off:off+n].reshape(local.r.shape))
                off += n
                acc.append(u+v)
                base[i] += b+c
            term = self.chords[k]
            data = term.transpose(y[off:off+term.size])
            off += term.size
            cursor = 0
            for i,tile in enumerate(row):
                n = acc[i].size//18
                acc[i] += data[cursor:cursor+n].reshape(acc[i].shape)
                cursor += n
                result[i] += tile.adj(acc[i])
        for i,tile in enumerate(self.tiles[0]):
            result[i] += tile.adj(base[i])
        n = result.size
        result += self.sp["regularizer"]*self.pen*y[off:off+n].reshape(result.shape)
        result += self.sp["predictor"]*y[off+n:off+2*n].reshape(result.shape)
        return result.ravel()

    def optimize(self, z):
        sp = self.sp
        ref = z.copy()
        history = []
        damp = sp["damping"]
        for it in range(sp["iterations"]):
            residual = self.prepare(z,ref)
            cost = float(residual@residual)
            op = LinearOperator((len(residual),z.size), matvec=self.mat, rmatvec=self.adj, dtype=float)
            d = lsmr(op,-residual,damp=damp,atol=3e-5,btol=3e-5,
                     maxiter=sp["linear_iterations"])[0].reshape(z.shape)
            amp = min(1.,sp["step_radius"]/max(np.linalg.norm(d),1e-16))
            accepted = 0.
            for j in range(sp["line_search"]):
                trial = z+amp*d
                try:
                    rr = self.prepare(trial,ref)
                    if np.isfinite(rr).all() and rr@rr < cost:
                        z = trial
                        accepted = amp
                        break
                except (ArithmeticError,ValueError,np.linalg.LinAlgError):
                    pass
                amp *= .5
            history.append(dict(iteration=it,objective=cost,accepted=accepted))
            damp = max(.00002,.75*damp) if accepted else min(3.,3*damp)
        residual = self.prepare(z,ref)
        lips = []
        for i in range(2):
            arr = np.array([r[i].summary for r in self.metrics])
            k = int(np.argmax(arr[:,0]))
            lv,qv = np.unravel_index(np.argmax(self.metrics[k][i].relative),self.metrics[k][i].relative.shape)
            lips.append(dict(piece=1+2*i,maximum_true_initial_operator=float(arr[:,0].max()),
                       maximum_mixed_difference=float(arr[:,1].max()),maximum_angular_difference=float(arr[:,2].max()),
                       physical_l=float(self.v[lv]),material_psi=float(self.q[qv]),alpha=float(self.ts[k]),
                       maximum_vector_exit=max(row[i].b.error for row in self.tiles),
                       minimum_exit_singular=min(row[i].b.minimum_singular for row in self.tiles)))
        return z,dict(objective=float(residual@residual),iterations=history,
                 all_static_and_phase_coefficients=int(z.size),training_phases=self.ts.tolist(),
                 angular_nodes=len(self.q),transverse_nodes=len(self.v),lips=lips,
                 maximum_sampled_inverse_normal_chord=max(c.maximum for c in self.chords))
