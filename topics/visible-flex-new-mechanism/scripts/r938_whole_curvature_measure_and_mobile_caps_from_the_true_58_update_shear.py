"""Full fixed-reference fitting on the axial compression and the two freely mobile caps."""
import numpy as np
from r938_shear_the_complete_strong_turn_and_measure_signed_curvature_area import ShearedStrong
from r938_axial_compression_and_transverse_area_recovery_on_the_original_strong_turn import (
    axial_displacement, changed_width, dimensions, finite_base, free_columns, perimeter)
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import L,W,R,canonical,S

class EqualAreaStrong(ShearedStrong):
    def __init__(self,size,hot,independent=False):
        warm=set(tuple(k) for k in hot)
        rows=[]
        for u in np.linspace(-.38,.38,17 if independent else 13):
            for h in (-R,R):
                for f in ((.27,.53,.79,1.) if independent else (.23,.49,.71,1.)):
                    a=canonical([u,-W*f,h]);b=canonical([u,W*f,h])
                    warm.update((a,b));rows.append((a,b,2*W*f))
        super().__init__(size,warm,independent)
        self.parent_n=self.b.shape[2]
        self.b=np.concatenate((self.b,free_columns(self.material)),axis=2)
        self.nvar=self.b.shape[2]
        self.w=[self.ids[0],self.ids[1],self.ids[2]]
        self.longitudinal=axial_displacement(self.material);self.lateral=changed_width(self.material)
        self.primitive_cache={0.:self.f}
        self.ref_area=self.density(self.f)[1]@self.weights
        loc={v:i for i,v in enumerate(self.labels)}
        self.lookup=loc
        self.transverse=[(loc[a],loc[b],length) for a,b,length in rows]
        self.selected_seed='new analytic geometry'
    def select(self,t):
        t=float(t)
        if self.phase==t:return
        if t not in self.primitive_cache:
            self.primitive_cache[t]=finite_base(self.f,self.longitudinal,self.lateral,t)
        self.primitives={t:self.primitive_cache[t]}
        self.original={t:self.primitive_cache[t]}
        self.phase=t;self.cache=None
    def sample(self,q,dummy,tau):
        key=(self.phase,q[0].tobytes())
        if getattr(self,'area_cache',None) is not None and self.area_cache[0]==key:
            return self.area_cache[1]
        row,packet=super().sample(q,dummy,tau)
        row=dict(row)
        row['actual_position_departure_from_equal_area_base']=row.pop('real_total_motion_from_strong_mother')
        row['measured_material_chord_lower_bounds']=row.pop('both_preserved_pairs')
        # Overlapping broad basis functions require the actual amplitude, not the largest single coefficient.
        row.pop('uniform_correction_norm_bound',None)
        row['free_tip_displacements']=row.pop('retained_witness_displacement')
        _,l,w=dimensions(self.phase);Y=packet[0];P=packet[8]
        area=self.density(Y)[1]@self.weights
        row['quadrature_area_and_initial']=[float(area),float(self.ref_area)]
        row['analytic_mother_dimensions_and_finite_perimeter']=[l,w,float(perimeter())]
        excess=[np.linalg.norm(P[j]-P[i])/d-1 for i,j,d in self.transverse]
        ix=int(np.argmax(excess));i,j,d=self.transverse[ix]
        row['flat_face_material_chord']=[float(excess[ix]),self.label(i),self.label(j),float(d)]
        finite_drop=(self.D0-row['D'])/2
        row['terminal_image_diameter_signal']=float(finite_drop)
        row['merit']+=1.8*abs(area/self.ref_area-1)+1.6*np.log1p(max(0.,excess[ix]))
        if self.phase==1.:
            row['merit']+=35*max(0.,.299-row['genuine_material_pair_lower'])+7*max(0.,.01-finite_drop)
        self.area_cache=key,(row,packet)
        return row,packet
