"""R872 actual nonunit initial Gram, two rotating meridian primitives, full shape and ordered chords."""
import numpy as np
import density_lip_inverse as original
import periodic_tail_lip_inverse as inherited
import central_height_lip_shape as control
import rotating_gram_physical_world as field
import wide_density_lip_contacts as near
import rotating_gram_central_transport as charts
import feedback_sleeve_lip_flow as flow
import travelling_cell_static_system as stencil

PeakMetric=original.PeakMetric

class Problem(original.Problem):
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
        sleeve=control.SLEEVE*np.array([.125,.25,.5,.75,.875,1.,1.05])
        self.v=np.unique(np.r_[self.v,sleeve,control.L-sleeve])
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
        if world.family == "high-yaw":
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
            loc = [charts.Local(j,self.js[0][i],self.ls,self.scale,self.tiles[k][i].guide,self.old,
                                  float(k==len(self.ts)-1),self.sp["full_II_weight"],1-2*i,self.ts[k],self.w.height,self.sp["signed_flow_weight"],self.v,self.sp["angular_transport_weight"]) for i,j in enumerate(row)]
            chord = near.Chords([*row,*self.cores[k]],self.cut,self.scale*self.sp["chord_weight"],self.scale*self.sp["incident_pair_weight"],self.tiles[k][0].b.t,self.q,self.v,self.ts[k])
            self.metrics.append(met)
            self.locals.append(loc)
            self.chords.append(chord)
            for i in range(2):
                parts.extend((met[i].r.ravel(),loc[i].r.ravel()))
            parts.append(chord.r)
        parts.extend(((self.sp["regularizer"]*self.pen*z).ravel(),self.sp["predictor"]*(z-ref).ravel()))
        return np.concatenate(parts)

    def optimize(self,z):
        # Use the same parent optimizer. Its density-only report wrapper reads
        # the unit-trace Beam.A used before the moment representation.
        z,report=inherited.Problem.optimize(self,z)
        report["unpaid_normal_pairs"]=[max((ch.extra.facts[k] for ch in self.chords),
                  key=lambda fact:fact["maximum_inverse_normal_chord"]) for k in range(4)]
        for i,side in enumerate(report["lips"]):
            beams=[row[i].b for row in self.tiles]
            ideal=[]
            physical=[]
            for k,b in enumerate(beams):
                unit,derivative,*_=field.curve.trace_data(b.sg,b.theta)
                ideal.append(float(np.max(np.linalg.norm(derivative,axis=-1)/b.d.p)))
                speed,_,_,_,tl,_,_=charts.frame(self.js[k][i])
                physical.append(float(np.max(np.linalg.norm(tl,axis=-1)/speed)))
            side.update(minimum_physical_covariance_eigenvalue=min(b.d.physical_minimum_singular for b in beams),
                minimum_remaining_tetrahedral_margin=min(float(np.min(b.d.remaining_margin)) for b in beams),
                minimum_curvature_reserve_factor=min(float(np.min(b.d.lam)) for b in beams),
                maximum_true_transverse_curvature=max(physical),
                maximum_nodal_ideal_trace_speed_over_allocated_density=max(ideal),
                maximum_scaled_dual_norm=max(float(np.max(np.linalg.norm(b.d.c,axis=1))) for b in beams))
            shapes=[loc[i].shape.facts for loc in self.locals]
            side["full_second_form"]={k:np.max([s[k] for s in shapes],axis=0).tolist() for k in shapes[0]}
            side["minimum_normalized_sampled_signed_flow"]=min(row[i].flow_min for row in self.locals)
            side["minimum_normalized_sampled_signed_flow_unit_weight"]=min(row[i].flow_min_unit for row in self.locals)
            side["optimized_primary_ambient_flow_weight"]=16.
            side["rotating_gram_training_by_phase"]=[dict(phase=float(self.ts[k]),**row[i].transport.facts) for k,row in enumerate(self.locals)]
            side["fixed_preallocation_factor"]=1.
            side["finite_entropy_recovery_angles"]=sum(row[i].b.d.recovered_angles for row in self.tiles)
        return z,report
