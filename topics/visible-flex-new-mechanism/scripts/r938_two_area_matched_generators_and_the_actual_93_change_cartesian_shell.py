"""Recover long material curves, the full area and a positive least stretch on the original strong metric."""
import numpy as np
from r938_whole_curvature_measure_and_mobile_caps_from_the_true_58_update_shear import EqualAreaStrong
from r938_the_supersemicircular_primitive_and_full_tip_to_tip_meridians import curved_base,broad,Meridians,EDGE,RAMP
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import W,R,SIGMA,canonical

class LongShell(EqualAreaStrong):
    def __init__(self,size,hot,independent=False):
        marked=set(hot)
        fractions=(0.,.13,.47,.86,1.) if independent else (0.,.21,.50,.79,1.)
        for side in (-1,1):
            for f in fractions:
                u=side*(EDGE-f*RAMP)
                for z in (1,-1):
                    for y in (-.7*W,0.,.7*W):
                        marked.add(canonical((u,y,z*R)))
                    for a in (.22,.69,1.12):
                        h=z*R*np.cos(a)
                        y=W+SIGMA/2+np.sqrt((R*np.sin(a))**2-SIGMA**2/28)
                        for sign in (-1,1):marked.add(canonical((u,sign*y,h)))
        super().__init__(size,marked,independent)
        self.original93=self.b.shape[2]
        self.fixed=np.concatenate((self.b,broad(self.material)),axis=2)
        self.nvar=self.fixed.shape[2]+3
        self.turns={};self.paths=Meridians(independent)
        self.cap_chord=float(np.linalg.norm(self.f[self.ids[0],0]-self.f[self.ids[1],0]))
    def select(self,t):
        if self.phase==float(t):return
        super().select(t)
        if self.phase not in self.turns:
            self.turns[self.phase]=curved_base(self.material,self.phase,self.f)-self.primitives[self.phase]
        self.b=np.concatenate((self.fixed,self.turns[self.phase]),axis=2)
    def sample(self,q,dummy,tau):
        row,packet=super().sample(q,dummy,tau)
        key=(self.phase,q[0].tobytes())
        if getattr(self,'long_key',None)==key:return self.long_pair
        row=dict(row);length,J=self.paths.read(self.phase,q[0]);self.path_jac=J
        i=int(np.argmin(length))
        ratio=float(length[i]/self.cap_chord)
        row['sampled_tip_to_tip_paths']=length.tolist()
        row['shortest_sampled_meridian']=[float(length[i]),self.cap_chord,float(self.paths.angles[i]),ratio]
        row['whole_area_reach_diameter_debit_before_vertex_transfer']=float(max(0.,.46-row['D']))
        row['merit']+=3.2*max(0.,1.-ratio)+5.*max(0.,.465-row['D'])
        row['merit']+=1.8*max(0.,-.2-np.log(max(row['minimum'][1],1.e-14)))
        self.long_key=key;self.long_pair=(row,packet)
        return self.long_pair
