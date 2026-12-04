"""Append the actual W2-minus-canonical displacement to the canonical five-degree shell."""
from copy import copy
from types import SimpleNamespace
import time

import numpy as np
import amplitude_H010_common_field_chord_work_4f20805d as chord
import amplitude_joint_material_half_space_4f20805d as union
import amplitude_measured_natural_frame_extension_4f20805d as natural
import amplitude_radial_finish_4f20805d as pieces

radial,require=chord.radial,chord.require


class ChordShell(union.JoinedShell):
    def uncached_sample(self,chart,q,u,side):
        left=copy(self.legacy.sample(chart,q,u,side))
        right=self.endpoint.sample(chart,q,u,side)
        denominator=np.maximum(1.,np.max(abs(left.grid.y0),axis=(1,2,3)))
        require(np.max(np.max(abs(left.grid.y0-right.grid.y0),axis=(1,2,3))/denominator)<=1e-9,
                'The two endpoints use different natural geometry at these material coordinates')
        added=right.basis.apply(self.end_x)-left.basis.apply(self.parent_x)+left.basis.apply(self.correction)
        left.basis=copy(left.basis)
        left.basis.extra=[*left.basis.extra,added]
        left.size=self.size
        return left


def build(c,w,correction,held):
    old=c['shell']; end=w['shell']
    added=end.basis.apply(w['x'])-old.basis.apply(c['x'])+old.basis.apply(correction)
    new=copy(old);new.__class__=ChordShell
    new.__dict__.pop('whitener',None)
    new.legacy,new.endpoint=old,end
    new.parent_x,new.end_x,new.correction=c['x'],w['x'],correction
    new.parent_indices=np.arange(old.size)
    new.size=old.size+1
    new.basis=copy(old.basis)
    new.basis.extra=[*old.basis.extra,added]
    new.s=copy(old.s)
    new.s.basis,new.s.size=new.basis,new.size+2
    new.s.xrest=np.zeros(new.s.size)
    new.s._last=new._reference=new.whitening=new.sample_cache=None
    new.gauge=new.pose_rows(new.registration_weights,new.grid.yr[0])
    new.observables=union.angular.material_rows(new)
    off,rows=new.projected_equator(np.deg2rad(5))
    expect=np.array(held['actual_variation_pose_C_S'])
    actual=np.r_[new.gauge[:,-1],rows[:,-1]]
    require(new.size==3010 and np.max(abs(new.gauge[:,:-1]-old.gauge))<1e-8 and
            np.max(abs(new.observables[:,:-1]-old.observables))<1e-8 and np.max(abs(actual-expect))<1e-8 and
            np.max(abs(actual[[0,1,2,3,4,5,7]]))<1e-8,'Changed parent rows or a nonadmissible physical chord')
    probes=np.unique(np.linspace(0,len(old.grid.u)-1,11,dtype=int))
    errors=np.zeros(6)
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            group=np.flatnonzero((old.grid.side==side)&((old.grid.dq<0)==(chart=='shoulder')))
            sel=group[np.linspace(0,len(group)-1,5,dtype=int)]
            sampled=new.uncached_sample(chart,old.grid.q[sel],old.grid.u[probes],side)
            field=sampled.basis.extra[-1];target=added[:,sel][:,:,probes]
            delta=np.max(abs(field-target),axis=(1,2,3))/np.maximum(1.,np.max(abs(target),axis=(1,2,3)))
            errors=np.maximum(errors,delta)
    require(errors.max()<=1e-7,'Measured physical chord did not reproduce its six native jets')
    return new,dict(chord_pose_C_S=actual.tolist(),native_reconstruction_relative=errors.tolist(),
                    sampled_parent_and_W2_positions=True,source_control_deg=5,natural_C_mm=float(off[0]))


def reference(a,model,c,parent_g3,point,rule,identity,reported):
    old=model.legacy
    old_H=old._reference
    require(old_H is not None and old_H.shape==(3009,3009) and
            radial.digest(old_H)==old.target_thickness_references['full']['assessment']['complete_natural_reference_sha256'],
            'Different previously accepted canonical .1-mm source natural matrix')
    file=a.out/'natural_border.npz'
    n=model.size;zero=np.zeros(n);e=np.zeros(n);e[-1]=1.
    vectors=np.column_stack([np.sin((j+.22)*np.arange(1,n+1)) for j in (1,2,3)])
    vectors/=np.linalg.norm(vectors,axis=0)
    arrays=dict(column=np.zeros(n),actions=np.zeros((n,3)),initial_chord_work=np.zeros(1),
                parent_test_work=np.zeros(3),initial_components=np.zeros(2))
    def step(entry,s):
        chart,side,first,last=entry
        (b,_,_),=radial.SplitQuadrature(model,pieces.ChartBlock(rule,chart,side,slice(first,last)),False).blocks()
        fn=b.hessian_action(zero)
        s['column']+=fn(e)
        for j,v in enumerate(vectors.T):
            s['actions'][:,j]+=fn(v)
        _,force,em,eb,_=chord.forces(b,np.r_[c['x'],0.])
        s['initial_chord_work'][0]+=np.vdot(force,b.basis.extra[-1][1:]).real
        for j,v in enumerate(vectors.T):
            u=v.copy();u[-1]=0.
            s['parent_test_work'][j]+=np.vdot(force,b.basis.apply(u)[1:]).real
        s['initial_components']+=(em.sum(),eb.sum())
    evidence=chord.durable(a,file,identity,rule,arrays,step)
    A=np.empty((n,n))
    A[:-1,:-1]=old_H
    A[:,-1]=arrays['column'];A[-1,:]=arrays['column']
    denom=lambda v: max(np.linalg.norm(v),1e-15)
    errors=[float(np.linalg.norm(A@v-measured)/denom(measured)) for v,measured in zip(vectors.T,arrays['actions'].T,strict=True)]
    norm=reported['natural_norm']
    work_error=np.max(abs(parent_g3@vectors[:-1,:]-arrays['parent_test_work']))
    require(max(errors)<=2e-8 and abs(A[-1,-1]-norm**2)<=2e-8*norm**2 and
            np.allclose(arrays['initial_components']/1000,[point['G3']['membrane_J'],point['G3']['bending_J']],rtol=2e-8,atol=1e-12) and
            work_error<=1e-10+2e-8*np.max(abs(arrays['parent_test_work'])),
            'Accepted H0/gradient or the measured physical source border failed its independent actions')
    return A,np.r_[parent_g3,arrays['initial_chord_work'][0]],dict(archive=evidence,complete_source_HVP_relative=errors,
                retained_force_probe_abs=float(work_error),retained_natural_sha256=radial.digest(old_H),
                measured_chord_natural_squared=float(A[-1,-1]),retained_natural_integrals_recomputed=0)


class Source(radial.SplitQuadrature):
    def __init__(self,model,rule,args,contract):
        super().__init__(model,rule,False)
        self.args,self.contract=args,contract

    def energy_gradient(self,x):
        en=0.;force=np.zeros_like(x)
        for b,_,_ in self.blocks():
            if time.monotonic()>=self.args.deadline:raise TimeoutError('Stored iterate before incomplete line-search trial')
            e,g=b.energy_gradient(x);en+=e;force+=g
        return en,force

    def evaluate(self,x,probes=()):
        require(len(probes)==0,'This measurement is limited to the first variation')
        ident={'source':self.contract,'x':radial.digest(x)}
        name='G'+str(self.rule.meta['order'])+'-'+str(self.rule.meta['nt'])+'-'+ident['x']+'.npz'
        prefix=self.args.out/'sources';prefix.mkdir(exist_ok=True)
        data=dict(energy=np.zeros(2),peak=np.zeros(3),gradient=np.zeros(self.shell.size),minarea=np.full(1,np.finfo(float).max))
        def step(entry,s):
            chart,side,lo,hi=entry
            tile=pieces.ChartBlock(self.rule,chart,side,slice(lo,hi))
            obs,g,_=radial.SplitQuadrature(self.shell,tile,False).evaluate(x)
            s['energy']+=(obs['membrane_J'],obs['bending_J'])
            s['gradient']+=g
            s['peak']=np.maximum(s['peak'],[obs[k] for k in ('quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')])
            s['minarea'][0]=min(s['minarea'][0],obs['min_area_ratio'])
        proof=chord.durable(self.args,prefix/name,ident,self.rule,data,step)
        m,b=data['energy'];mid,out,inside=data['peak']
        obs=dict(membrane_J=m,bending_J=b,total_J=m+b,quadrature_mid_abs=mid,quadrature_exterior_abs=out,
                 quadrature_interior_abs=inside,maximum_surface_abs=max(out,inside),min_area_ratio=data['minarea'][0])
        self.latest=dict(member=str((prefix/name).relative_to(self.args.out)),sha256=proof['sha256'],
                         gradient_sha256=radial.digest(data['gradient']),coverage=proof)
        return obs,data['gradient'],[]
