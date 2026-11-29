"""Actual signed Gram, shape, normal chords and flow for the R858 positive four-window coordinates."""
import numpy as np
import fixed_trace_lip_shape as control
import fixed_trace_lip_inverse as fixed
import four_window_lip_world as field
import travelling_cell_static_system as stencil


class Problem(fixed.Problem):
    def __init__(self, world, sp):
        self.w = world
        self.sp = sp
        self.cut=sp["inverse_radius"]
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
        if world.family == "theta-12":
            self.ls["curvature_weight"] *= 1.4

    def optimize(self,z):
        z,report=super().optimize(z)
        # The shared optimizer obtains these numbers through the original
        # pointwise density interface. Here the matrix and coefficients have
        # their actual four-window meanings instead of entropy dual meanings.
        for i,side in enumerate(report["lips"]):
            side["minimum_physical_window_matrix_singular_value"]=side.pop("minimum_physical_covariance_eigenvalue")
            side["minimum_initial_barycentric_mass"]=side.pop("minimum_remaining_tetrahedral_margin")
            side["maximum_four_window_mass_norm"]=side.pop("maximum_scaled_dual_norm")
            side.pop("finite_entropy_recovery_angles",None)
            beams=[row[i].b for row in self.tiles]
            side["minimum_corrected_window_mass"]=min(b.d.minimum_actual_mass for b in beams)
            side["minimum_background_scale"]=min(float(np.min(b.d.gamma)) for b in beams)
            side["minimum_density_above_full_reservation"]=min(b.d.minimum_density_excess for b in beams)
        report["four_window_moments"]=self.w.window_report()
        return z,report
