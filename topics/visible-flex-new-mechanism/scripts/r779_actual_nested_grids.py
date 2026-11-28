"""Original R775 tensor plus the refined, nested R779 incremental tensor and physical four-point readout."""
import numpy as np

import r732_disk_solver as engine
import r775_periodic_material_controls as controls
import r775_same_position_primitive as old
import r775_true_annulus_data as material
import r779_monotone_axis_and_U_controls as axes
import r779_same_nested_position as pos


def idarray(x):
    return engine.array_id(np.ascontiguousarray(x))


def retain_original_knots(base,extra):
    kept=list(base)
    for v in np.sort(extra):
        if min(abs(np.asarray(kept)-v))>32*np.finfo(float).eps*max(1.,abs(v)):
            kept.append(v)
    return np.sort(kept)


def needed(mesh):
    return {n:mesh[n] for n in ('source','h','a','b','ell','sigma','perimeter',
            'sleeve_weight','sleeve_weight_s','sleeve_weight_ss')}


class Grids:
    def __init__(self,job):
        self.job=job;self.p=job.p;self.build=job.build
        self.nodes={};self.samples={}
        self.LU=self.build.ring.LU

    def layer(self,e,s):
        return self.p.get('r775_fixed_physical_material',[idarray(e),idarray(s)],
                          lambda:material.fixed_layer(self.build,e,s))

    def native(self,phase,e,s):
        layer=self.layer(e,s);key=[phase,idarray(e),idarray(s)]
        def reference():
            whole=material.native(self.build,phase,e,s,layer)
            return dict(ref=whole['ref'],angular_gap=whole['angular_gap'])
        data=self.p.get('r775_actual_prescribed_reference_and_speed_gap',key,reference)
        return {**needed(layer),**data},layer

    def controls(self,phase,e,s,layer):
        rk=[phase,idarray(e)]
        radial=self.p.get('r779_actual_two_axis_radial_factors',rk,
                          lambda:axes.radial_amplitudes(layer,phase,self.LU))
        # This is a separable evaluation at fixed, previously paid physical nodes. The
        # complete numerical two-column field is retained under its own pair of label sets.
        return self.p.get('r779_actual_two_axis_control_jets',rk+[idarray(s)],
                          lambda:axes.axes(radial,s,self.LU))

    def source_matrices(self,r,s,degree,ref,phase):
        level=self.job.level
        k=[degree,level,ref]
        nr,ns=self.p.get('r775_fixed_representation_knots',k,
                         lambda:controls.meshes(self.build,degree,level*ref,'representative'))
        er,es=axes.extra_material_cuts(self.LU)
        off=np.array([0.,.25,.5,.75,1.])
        # The original tensor is kept exactly. Only the nonlinear correction sees extra knots.
        ss=self.LU*.04
        shoulders=np.r_[es[0]+ss*off,es[-1]-ss*off]
        r1=retain_original_knots(nr,er);s1=retain_original_knots(ns,np.r_[es,shoulders])
        matrices=[]
        for idx,(rbase,sbase) in enumerate(((nr,ns),(r1,s1))):
            rr,R=self.p.get('r775_same_radial_primitive_derivatives',[idarray(rbase),idarray(r)],
                            lambda rbase=rbase:old.radial_matrices(rbase,r))
            A=self.p.get('r775_same_angular_primitive_derivatives',[idarray(sbase),idarray(s)],
                         lambda sbase=sbase:old.angular_matrices(sbase,s))
            key=(phase,degree,ref,idx)
            if key not in self.nodes:
                data,layer=self.native(phase,rr,sbase[:-1])
                point=dict(ell=rr,sigma=sbase[:-1],source=data)
                if idx:
                    point['axes']=self.controls(phase,rr,sbase[:-1],layer)
                self.nodes[key]=point
            matrices.append((self.nodes[key],R,A))
        return matrices

    def at(self,phase,degree,r,s,ref):
        k=(phase,degree,ref,idarray(r)['sha256'],idarray(s)['sha256'])
        if k in self.samples:
            return self.samples[k]
        (n0,R,A),(n1,R1,A1)=self.source_matrices(r,s,degree,ref,phase)
        data,layer=self.native(phase,r,s)
        node=dict(original=n0,refined=n1)
        sample=dict(ell=r,sigma=s,source=data,R=R,A=A,R1=R1,A1=A1,
                    axes=self.controls(phase,r,s,layer))
        self.samples[k]=node,sample
        return node,sample

    def witness(self,phase,degree,q,ref):
        e=np.array([.325])
        _,tags=axes.extra_material_cuts(self.LU)
        # These four signed volume labels occur in paper order and the second U is
        # the actual half-turn with its own positions, with the same determinant.
        s=tags[[1,2,4,5]]
        node,sample=self.at(phase,degree,e,s,ref)
        j,_=pos.evaluate(node,sample,degree,q,True)
        pts=j[0][0];other=pts.copy()
        other[:,1:]=2*self.build.target(phase).origin-other[:,1:]
        def volume(p):
            return float(np.linalg.det(p[1:]-p[0]))
        return dict(ell=e,sigma=s,other_sigma=s+self.build.ring.length/2,
                    jets=np.asarray(j),actual_points=pts,opposite_points=other,
                    right_triple=volume(pts),opposite_triple=volume(other),
                    mixed=material.dot(j[1],j[2])/sample['source']['h'])
