"""All-phase density-family solve with exact endpoint sensitivities and peak-weighted true Gram."""
import numpy as np
import periodic_tail_lip_inverse as inherited
import density_lip_controls as control
import density_lip_world as field
import travelling_cell_static_system as stencil
import ruled_closed_lip_system as physical


class PeakMetric(inherited.Metric):
    def __init__(self,j,base,weight,alpha,mixed):
        super().__init__(j,base,weight)
        self.row_weights=np.array([mixed,1.])
        self.r=self.r*self.row_weights
        self.plain=self.r/weight
        self.alpha=alpha
        self.amp=np.sqrt(1+alpha*np.sum(self.plain*self.plain,axis=-1))
        self.r=self.amp[...,None]*self.r

    def weight_direction(self,v):
        k=(self.alpha/self.amp)*np.sum(self.plain*v,axis=-1)
        return self.amp[...,None]*v+self.plain*k[...,None]

    def mat(self,j,b):
        return self.weight_direction(super().mat(j,b)*self.row_weights)

    def adj(self,y):
        return super().adj(self.weight_direction(y)*self.row_weights)


class Problem(inherited.Problem):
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
        self.v = np.unique(np.r_[np.linspace(0,control.L,sp["radial_train"]),.003,.008,.012,
                                 control.L-.012,control.L-.008,control.L-.003])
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
        if world.family == "warped-reserve":
            self.ls["curvature_weight"] *= 1.4

    def prepare(self, z, ref):
        self.z = z
        self.js = [[tile.words(z[i]) for i,tile in enumerate(pair)] for pair in self.tiles]
        self.locals = []
        self.metrics = []
        self.chords = []
        parts = []
        for k,row in enumerate(self.js):
            met = [PeakMetric(j,self.js[0][i],self.sp["gram_weight"]*self.scale,self.sp["peak_weight"],self.sp["mixed_weight"]) for i,j in enumerate(row)]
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


    def optimize(self,z):
        z,report=super().optimize(z)
        for i,side in enumerate(report["lips"]):
            beams=[row[i].b for row in self.tiles]
            side.update(minimum_physical_covariance_eigenvalue=min(b.d.physical_minimum_singular for b in beams),
                minimum_remaining_tetrahedral_margin=min(float(np.min(b.d.remaining_margin)) for b in beams),
                minimum_curvature_reserve_factor=min(float(np.min(b.d.lam)) for b in beams),
                maximum_true_transverse_curvature=max(float(np.max(np.linalg.norm(b.A.ts,axis=-1)/b.d.p)) for b in beams),
                maximum_scaled_dual_norm=max(float(np.max(np.linalg.norm(b.d.c,axis=1))) for b in beams))
        return z,report
