"""Fit the complete R942 and R950 physical field with the existing global metric and tube objectives."""
import numpy as np

import symmetric_extreme_gram_inverse as parent
import continuous_dwell_rotating_inverse as original
import strong_end_affine_shoulder_torus as field
from strong_end_vector_gram_response import ValidationMetric
from continuous_dwell_lip_system import control,stencil

rotation=original.rotation


class Problem(parent.Problem):
    def __init__(self, world, sp):
        self.w = world
        self.sp = sp
        self.cut=sp["inverse_radius"]
        self.ts = np.linspace(0., 1., sp["intervals"]+1)
        count = sp["angular_train"] + sp["exterior_angles"]
        donor = world.donor
        fixed = []
        for lo, hi in ((.027,.083),(.117,.243)):
            for offset in (0.,):
                fixed.extend(donor.psi_at_longitude(np.linspace(lo, hi, 7)+offset, 0.))
        nodes = np.sort(np.r_[2*np.pi*(np.arange(count)+.233)/count, fixed, .009,
                              donor.center, donor.center+donor.shift, donor.psi_at_longitude(1.98-1.46,0.),
                              donor.psi_at_longitude(1.98+1.46,0.)])
        self.q = nodes[np.r_[True, np.diff(nodes)>.00015]]
        self.v = np.unique(np.r_[np.linspace(0,control.L,sp["radial_train"]),.003,.008,.012,
                                 control.L-.012,control.L-.008,control.L-.003])
        sleeve=world.edge*np.array([.125,.25,.5,.75,.875,1.,1.05])
        self.v=np.unique(np.r_[self.v,sleeve,control.L-sleeve,world.width,control.L-world.width])
        D = (stencil.differential(self.q,1,2*np.pi),stencil.differential(self.q,2,2*np.pi),
             stencil.differential(self.v,1))
        self.angular_D=D[0]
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
                 witness_distance=1.02)
        if world.family == "long-gc":
            self.ls["curvature_weight"] *= 1.4
        self.lip_tangents=original.PositionTangents()
        self.core_tangents=original.PositionTangents()
        self.validation=ValidationMetric(world,sp)
        # New word rows have the same angular/time regularization as the first two true shape words.
        self.pen[:,-field.CURVE_WORDS-field.EXTRA-3:-field.CURVE_WORDS-field.EXTRA]=self.pen[:,:3]
        self.pen[:,-field.CURVE_WORDS-field.EXTRA:]=self.pen[:,:1]


    def response(self,z,c,ref,cref):
        residual=self.prepare_joint(z,c,ref,cref)
        grad,_=self.split(self.joint_adj(2*residual))
        n=5*self.sp["symmetric_modes_per_turn"]
        m=5*self.sp["normal_modes_per_turn"]
        strong=grad[:,-field.EXTRA:]
        new=grad[:,-field.CURVE_WORDS-field.EXTRA:-field.EXTRA]
        original_gradient=grad[:,:-field.extra(self.sp)]
        grad=grad[:,:-field.CURVE_WORDS-field.EXTRA]
        turn=grad[:,-3-n:-3]
        return dict(objective=float(residual@residual),
                    strong_end_gradient_by_lip_and_end=np.linalg.norm(strong.reshape(2,2,-1),axis=-1).tolist(),
                    physical_vector_targets=self.validation.facts()["strong_end_physical_vector_targets"],
                    curved_dwell_word_gradient_by_lip_dwell=np.linalg.norm(new.reshape(2,6,-1),axis=-1).tolist(),
                    validation_extreme_by_lip=self.validation.facts()["worst_by_lip"],
                    common_roll_word_gradient_by_lip=np.linalg.norm(grad[:,-1].reshape(2,-1),axis=-1).tolist(),
                    optional_straight_word_gradient_by_lip=np.linalg.norm(grad[:,-3:-1].reshape(2,2,-1),axis=-1).tolist(),
                    symmetric_word_gradient_norm=float(np.linalg.norm(turn)),
                    old_R932_turn_gradient_norm=float(np.linalg.norm(grad[:,-3-m-n:-3-n])),
                    original_word_gradient_norm=float(np.linalg.norm(original_gradient)),
                    nonplanar_word_gradient_norm=float(np.linalg.norm(grad[:,-3-m-n:-3])),
                    by_lip_and_turn=np.linalg.norm(turn.reshape(2,5,-1),axis=-1).tolist())

    def optimize(self,z,c):
        start=z.copy()
        flow_start=c.copy()
        def gradient(x,y):
            try:
                return self.response(x,y,start,flow_start)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                return dict(error=dict(type=type(e).__name__,message=str(e)))
        before=gradient(z,c)
        z,c,report=self.optimize_all(z,c)
        after=gradient(z,c)
        whole_change=z-start
        strong=whole_change[:,-field.EXTRA:]
        new=whole_change[:,-field.CURVE_WORDS-field.EXTRA:-field.EXTRA]
        original_change=whole_change[:,:-field.extra(self.sp)]
        change=whole_change[:,:-field.CURVE_WORDS-field.EXTRA]
        n=5*self.sp["symmetric_modes_per_turn"]
        m=5*self.sp["normal_modes_per_turn"]
        symmetric=np.linalg.norm(change[:,-3-n:-3].reshape(2,5,-1),axis=-1).tolist()
        report["physical_shape_response"]=dict(first=before,last=after,
            strong_end_word_change_by_lip_end=np.linalg.norm(strong.reshape(2,2,-1),axis=-1).tolist(),
            original_word_change_by_lip=np.linalg.norm(original_change.reshape(2,-1),axis=1).tolist(),
            curved_dwell_word_change_by_lip_dwell=np.linalg.norm(new.reshape(2,6,-1),axis=-1).tolist(),
            curved_dwell_word_change_by_dwell_profile_and_normal=np.linalg.norm(new.reshape(2,6,8,2,-1),axis=-1).tolist(),
            nonplanar_word_change_by_lip_and_turn=symmetric,new_symmetric_change_by_lip_turn=symmetric,
            old_R932_change_by_lip_turn=np.linalg.norm(change[:,-3-m-n:-3-n].reshape(2,5,-1),axis=-1).tolist(),
            common_roll_word_change_by_lip=np.linalg.norm(change[:,-1].reshape(2,-1),axis=-1).tolist(),
            optional_straight_word_change_by_lip=np.linalg.norm(change[:,-3:-1].reshape(2,2,-1),axis=-1).tolist(),
            accepted_steps=sum(row["accepted"]>0 for row in report["iterations"]),
            completed_iterations=len(report["iterations"]))
        return z,c,report
