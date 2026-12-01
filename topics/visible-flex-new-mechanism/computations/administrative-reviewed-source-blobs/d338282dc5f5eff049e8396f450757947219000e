"""Recover the returned C family and evaluate the same material labels before and after one full Cartesian change."""
import json
from pathlib import Path
import numpy as np
from r940c_restore_the_seventeen_fields_and_their_common_reported_diameters import kernel
from r940c_continue_the_actual_strong_force_return_with_timed_cartesian_hermite_corrections import (
    ID,RULES,NEW,keys,label,site,material_at,registration,diameter,spectra,geometry)
from r940c_registered_whole_reference_sphere_and_a_smooth_time_path_of_rigid_alignments import marked_positions_and_jets
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured
from r940c_true_reference_pose_and_diameter_separation_on_both_moving_spatial_endpoints import ExactWorld,reference_value,chord_reading
from r940c_a_periodic_unit_speed_chord_and_one_hundred_eighty_spatial_material_controls import exact_ambient_and_material


def receive_final(directory):
    p=next(Path(directory).rglob('timed-hermite-positions.npz'))
    st=json.loads(p.with_name('summary.json').read_text())
    if not st['complete'] or st['fixed_metric']!=ID or st['timed_out_run']!=46584717945 or st['geometric_parent_count']!=24:
        raise ValueError('expected the completed decision on seventeen actual C fields and their integer material rotations')
    if len(st['updates'])>1:raise ValueError('unrecognized returned physical path')
    with np.load(p,allow_pickle=False) as z:arrays={k:z[k] for k in z.files}
    return st,arrays


class Received:
    def __init__(self,st,arrays):
        self.world=ExactWorld(st);self.state=st
        update=st['updates'][0] if st['updates'] else None
        self.gain=0. if update is None else float(update['gain'])
        self.op,self.co=(None,None) if update is None else kernel(update['index'],st,arrays)
        self.winding=int(st['chosen_material_winding'])
        weights=np.r_[1.,np.zeros(8)]
        if (update is None or int(update['index'])!=10 or self.gain!=1. or self.winding!=0 or self.op.fixed_initial
            or not np.array_equal(self.co,weights)):
            raise ValueError('expected the selected full reference and its actual proper pose clock')
        choice=None if update is None else (int(update['index']),self.gain)
        d=next(r for r in st['initial_pooled_diameters'] if (None if r['choice'] is None else tuple(r['choice']))==choice)
        self.pair=[keys(v) for v in d['labels']];self.pooled=float(d['D'])
        self.terminal=update['observations'] if update else [v for _,v in sorted(st['measured_parent_on_augmented_grids'])]
        self.terminal=[*self.terminal,st['held_out']]
        if len(self.terminal)!=len(RULES)+1:raise ValueError('incomplete original rule vector')
        # Explicitly preserve both the original storage labels and all output endpoints of the last geometry reads.
        self.extra=list(self.pair)
        self.rows=[]
        for rule,r in zip((*RULES,NEW),self.terminal,strict=True):
            n,k,off,_=rule
            dp=[material_at(n,k,off,self.world.hot,int(i)) for i in r['dp']]
            self.extra.extend(dp)
            if float(r['sampled_D'])>self.pooled:
                self.pair=dp;self.pooled=float(r['sampled_D'])
            p=r['max_pair'];a,b=keys(p['source']),keys(p['target'])
            metric=keys(r['metric_location']);curv=keys(r['curvature_location'])
            if self.winding:
                alt=next(q for q in r['windings'] if int(q['winding'])==self.winding)
                metric=keys(alt['eta_storage_label'])
            self.extra.extend((a,b,metric,curv))
            self.rows.append((rule,metric,curv,a,b,int(p['sign']),int(p['phase'])))
        self.extra=list(dict.fromkeys(self.extra))
        self.world.raw.hot=list(dict.fromkeys([*self.world.raw.hot,*self.extra]))

    def mesh(self,rule):
        return self.world.mesh(rule)

    def coords(self,d,idx,j):
        return d.shift(idx,(1+self.winding)*j)

    def unmap(self,d,idx,j):
        return d.shift(idx,-(1+self.winding)*j)

    def value(self,d,idx,j):
        return reference_value(d,self.op.pose,idx,j)


class Rule:
    def __init__(self,received,rule,active_only=False):
        self.parent=received;self.rule=tuple(rule);self.steps=int(rule[-1]);self.d=received.mesh(rule);self.active_only=active_only
        d=self.d
        if d.angles%8 or d.angles%self.steps:raise ValueError('the polar two-jet and time sampling need compatible angular steps')
        self.times=list(range(0,d.angles,d.angles//self.steps));self.indices=np.arange(d.n)
        self.anchor=np.array([site(d.names,d.material,k) for k in received.pair])
        self.named=np.unique([site(d.names,d.material,k) for k in received.extra])
        self.old_pairs=list(dict.fromkeys([*d.contact,*[(site(d.names,d.material,a),site(d.names,d.material,b),s)
            for _,m,c,a,b,s,j in received.rows]]))
        self.reference=d.reference
        self.pos0=self.base(self.indices,0)[:,0].copy()
        self.sub=np.unique(np.r_[self.anchor,self.named,np.linspace(0,d.n-1,min(d.n,420),dtype=int),
                       np.argmax(self.pos0,axis=0),np.argmin(self.pos0,axis=0)]).astype(int)

    def close(self):
        self.d.discard_tables()

    def base(self,idx,j):
        return self.parent.value(self.d,idx,j)

    def read(self,idx,j,op,model,q):
        mid=self.parent.coords(self.d,idx,j)
        y=self.base(idx,j)
        return exact_ambient_and_material(y,self.d.sphere[mid],2*np.pi*j/self.d.angles,op,model,q)

    def diameter_pair(self,op,model,q):
        z=self.read(self.indices,0,op,model,q)[:,0]
        D,(a,b)=diameter(z)
        return D,[label(self.d,a),label(self.d,b)],z

    def phase(self,j,op,model,q,D,initial,full):
        idx=self.indices;d=self.d
        z=self.read(idx,j,op,model,q)
        E,K,V,L,N=spectra(z,d.target(idx,(1+self.parent.winding)*j,False))
        e=np.max(abs(E),axis=1);k=.1*D*np.max(abs(K),axis=1)
        a=int(e.argmax());b=int(k.argmax())
        rec=dict(j=j,angles=d.angles,eta=float(e[a]),eta_label=label(d,a),eta_material=label(d,int(self.parent.coords(d,np.array([a]),j)[0])),
            curvature=float(k[b]),curvature_label=label(d,b),lower=0.,finite_upper_on_same_labels=0.,ball=None)
        pairs=[]
        if full:
            _,pairs=geometry(d,z,D)
            for i,l,s in self.old_pairs:
                h=z[l,0]-z[i,0];defect=float(.2*D*s*d.orientation[i]*(N[i]@h)-h@h)
                pairs.append(dict(kind='carried',sign=s,source=label(d,i),target=label(d,l),defect=defect))
            worst=max(pairs,key=lambda t:t['defect'])
            rec.update(ball=float(worst['defect']),pair=worst)
            if j:
                image=chord_reading(z[self.sub,0],model,q)
                image['positive_phase_storage_labels']=[label(d,int(self.sub[image[k]])) for k in ('first','second')]
                rec['image_chord']=image
                ids=self.parent.coords(d,self.sub,j)
                align=registration(initial[ids],z[self.sub,0],20)
                rec.update(lower=float(align['lower']),finite_upper_on_same_labels=float(align['finite_upper']),
                    parity_weighted_lower=[(int(v['parity']),float(np.sqrt(max(0.,v['lower_squared'])))) for v in align['components']])
        return rec,e,k,pairs


@measured('C_probe_the_returned_complete_position_and_its_true_reference_on_the_current_space_time_rule')
def inspect_rule(rule,op,model,q,D,z):
    reports=[]
    for j in rule.times:
        rec,*_=rule.phase(j,op,model,q,D,z,True);reports.append(rec)
    return dict(eta=max(x['eta'] for x in reports),curvature=max(x['curvature'] for x in reports),
        ball=max(x['ball'] for x in reports),ratio=max(x['lower'] for x in reports)/D,
        lower=max(x['lower'] for x in reports),D=float(D),phases=reports,rule=rule.rule,
        image_lower=max((x['image_chord']['floating_Hausdorff_lower'] for x in reports if 'image_chord' in x),default=0.))


@measured('C_same_material_refit_probes_of_each_previously_reported_curvature_Gram_and_ordered_pair_at_its_original_phase_count')
def old_witnesses(received,op,model,q,D,stored=None):
    rows=[]
    for n,(rule,metric,curv,a,b,s,j0) in enumerate(received.rows):
        if stored is None:raise ValueError('the sparse same-label physical read requires its actual returned spatial data')
        angle_count,times,base,material,ref,reference_six,orientation=stored[n]
        kn=[];en=[];ball=0.
        for v,j in enumerate(times):
            beta=2*np.pi*j/angle_count
            z=exact_ambient_and_material(base[v],material[v],beta,op,model,q)
            E,K,dirs,L,N=spectra(z,ref[v]);en.append(float(np.max(abs(E[0]))));kn.append(float(np.max(abs(K[1]))*.1*D))
            if j==j0:
                h=z[3,0]-z[2,0];ball=float(.2*D*s*orientation[2]*(N[2]@h)-h@h)
        rows.append(dict(angles=angle_count,eta=max(en),old_metric_label=metric,curvature=max(kn),old_curvature_label=curv,
            ball=ball,old_ordered_pair=(a,b,s),paired_phase_index=j0))
    return rows


@measured('C_restore_only_measured_native_two_jets_of_the_eight_old_peak_and_contact_sites')
def old_native(received):
    rows=[]
    for rule,metric,curv,a,b,s,j0 in received.rows:
        _,k,off,steps=rule
        d=received.mesh((4,k,off,steps))
        idx=np.array([site(d.names,d.material,x) for x in (metric,curv,a,b)])
        times=list(range(0,k,k//steps))
        if j0 not in times:raise ValueError('a stored physical contact phase is missing from its original rule')
        y=[received.value(d,idx,j) for j in times];m=[received.coords(d,idx,j) for j in times]
        g=[d.target(idx,(1+received.winding)*j,False) for j in times]
        reference_six=[marked_positions_and_jets(d.names[ix],d.material[ix]) for ix in m]
        rows.append((d.angles,times,y,[d.sphere[ix].copy() for ix in m],g,reference_six,d.orientation[idx].copy()))
        d.discard_tables()
    return rows
