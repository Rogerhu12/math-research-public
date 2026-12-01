"""Rebuild every strong-sphere first form, cap, meridian and spatial column from its common integral."""
import hashlib
import numpy as np
from r938_bernstein_primitives_and_actual_spatial_jets_of_the_coherent_strong_shell import position,axial_displacement,spine,equal_base as finite_base
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import (
    L,W,R,START,constant,prod,chart,ideal_metric,rule)
from r938_the_supersemicircular_primitive_and_full_tip_to_tip_meridians import basis,smooth
from r938_registered_material_support_and_two_unlocked_polar_chords_of_the_strong_surface import supported_fields
from r938_actual_closed_material_loops_of_the_gauss_map_on_the_registered_strong_sphere import NormalLoops,spherical_area,disk_columns
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import ball_table
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import functions
from r938_local_spatial_jets_and_their_complete_position_on_the_strong_sphere import frames

def cap_fields(material,reference):
    u,y,h=np.moveaxis(material,-1,0)
    one=constant(np.ones(len(material)));upper=smooth((y+constant(.018))/.036)
    fields=[]
    for sx in (-1,1):
        axial=smooth((sx*u-constant(L/2-.14))/.14)
        for sy in (-1,1):
            win=prod(axial,upper if sy>0 else one-upper)
            anchor=np.zeros((1,6,3));anchor[0,0]=(sx*L/2,sy*W,0.)
            center=position(anchor,0.)[0,0]
            fields.append(win)
            fields.extend(prod(win,(reference[:,:,j]-constant(center[j]))/R) for j in range(3))
    return np.stack(fields,axis=2)

def static_fields(material,reference,donor):
    anchors=chart(donor['registration_basis_labels'])[:,0]
    disks=donor['normal_disk_centers']+donor['mobile_support_labels']
    frame=frames(donor['localized_cartesian_jet_centers'])
    return np.concatenate((basis(material),cap_fields(material,reference),supported_fields(material,anchors),
        disk_columns(material,chart(disks)[:,0]),functions(material,frame,donor['jet_radius'])),axis=2)

def reference_meridians(mesh,donor):
    p=mesh.paths;p.f=position(p.M,0.);p.ax=axial_displacement(p.M)
    field=static_fields(p.M,p.f,donor);p.B=field[:,1].copy();p.blocks.clear()
    return field

class CoherentLoops(NormalLoops):
    def rebuild(self,donor):
        material=self.material;old=self.f.copy();old_g=self.g.copy();old_fixed=self.fixed
        self.f=position(material,0.)
        self.g=self.f[:,1:3]@self.f[:,1:3].transpose(0,2,1)
        self.W=np.linalg.inv(np.linalg.cholesky(self.g))
        ideal=ideal_metric(material,START)
        self.reference_discrepancy=float(abs(np.linalg.eigvalsh(self.W@ideal@self.W.transpose(0,2,1))-1).max())
        self.D0=ball_table(self.f[:,0],np.zeros_like(self.f[:,0]),0.,1)[1]
        self.longitudinal=axial_displacement(material)
        self.refdensity,area,_,_=self.density(self.f);self.ref_area=float(area@self.weights)
        self.cap_chord=float(np.linalg.norm(self.f[self.ids[0],0]-self.f[self.ids[1],0]))
        n=np.cross(self.f[:,1],self.f[:,2]);n/=np.linalg.norm(n,axis=1)[:,None]
        self.reference_loops=[(spherical_area(n[i]),spherical_area(n[i[::2]])) for i in self.loops]
        self.fixed=static_fields(material,self.f,donor)
        if old_fixed.shape!=self.fixed.shape:raise ValueError('transferred shape basis lost a column')
        self.complete_meridian_basis=reference_meridians(self,donor)
        # Old face curves stay straight in material y at constant height. The new metric uses the
        # actual polynomial velocity and the rotating normal. This length is a numerical quadrature.
        nodes,weights=rule();updated=[];cache={}
        for i,j,left,right,y,h,unused in self.pairs:
            key=(left,right,h)
            if key not in cache:
                from r938_bernstein_primitives_and_actual_spatial_jets_of_the_coherent_strong_shell import partition
                cuts=sorted({float(a) for a,b,*_ in partition() if left<float(a)<right}|{left,right})
                val=0.
                for lo,hi in zip(cuts,cuts[1:]):
                    x=lo+(hi-lo)*(nodes+1)/2
                    c,v,d,angle,k,kp=spine(x,0.)
                    # N=i exp(-i angle), hence N'=k exp(-i angle).
                    val+=(hi-lo)*float(weights@abs(v+h*k*np.exp(-1j*angle)))/2
                cache[key]=val
            updated.append((i,j,left,right,y,h,cache[key]))
        self.pairs=updated;self.turns={};self.primitive_cache={0.:self.f}
        self.primitives={0.:self.f};self.original={0.:self.f}
        self.phase=None;self.cache=None;self.area_cache=None
        self.long_key=None;self.pose_key=None;self.registered_key=None;self.loop_key=None
        raw=np.ascontiguousarray(self.g,dtype='<f8').tobytes()
        self.coherent_reference=dict(fixed_metric='pullback of the true mild polynomial integral and its exact director',
            finite_observations_sha256=hashlib.sha256(raw).hexdigest(),
            maximum_initial_six_slot_differences_from_native=np.max(abs(old-self.f),axis=(0,2)).tolist(),
            maximum_initial_gram_component_difference=float(np.max(abs(old_g-self.g))),
            maximum_initial_per_scalar_basis_differences=np.max(abs(old_fixed-self.fixed),axis=(0,2)).tolist(),
            reference_meridian_finite_length_range=[min(cache.values()),max(cache.values())])
        return self.coherent_reference

    def select(self,t):
        t=float(t)
        if self.phase==t:return
        if t not in self.primitive_cache:
            self.primitive_cache[t]=finite_base(self.f,self.longitudinal,self.lateral,t)
        if t not in self.turns:
            self.turns[t]=position(self.material,t)-self.primitive_cache[t]
        self.b=np.concatenate((self.fixed,self.turns[t]),axis=2)
        self.primitives={t:self.primitive_cache[t]};self.original={t:self.primitive_cache[t]}
        p=self.paths
        if t not in p.blocks:
            base=finite_base(p.f,p.ax,p.lat,t)
            new=position(p.M,t)
            p.blocks[t]=(base[:,1],np.column_stack((p.B,(new-base)[:,1])))
        self.phase=t;self.cache=None
