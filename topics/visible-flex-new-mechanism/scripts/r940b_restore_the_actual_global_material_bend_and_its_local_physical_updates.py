"""Read the actual B0 bend and its stored whole-surface Hermite updates on new material labels."""
import numpy as np
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import (
    Source,MaterialBend,Labels,key,restore,MomentProjection,DeformedSurface,Fields,actual,source,ID)
from r940b_physical_curvature_and_contact_jet_updates_with_free_terminal_tangents import Update
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import native_labels
from r940b_continue_each_physical_quaternion_return_by_a_global_energy_preserving_angular_velocity import checkpoint_io


read_report=checkpoint_io(source)
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


@checkpoint_io
def load_arrays(path):
    with np.load(path,allow_pickle=False) as data:return {k:data[k] for k in data.files}


class ReturnedBend:
    def __init__(self,src,summary,arrays,index):
        self.src=src;self.index=index;self.updates=[];self.bend=None;self.co=None
        self.cache={}
        if index is None:return
        if index>=0:
            rec=next(v for v in summary['designs'] if v['index']==index)
            self.bend=MaterialBend(src.surface,src.path,[key(a) for a in summary['two_material_points']],
                                   summary['restored_actual_large_chord'],*rec['parameters'])
            self.co=np.asarray(rec['co'],float)
        if index not in (-2,-1) and self.bend is None:raise ValueError('unknown actual bent parent')
        hist=next(row for row in summary['recoveries'] if row['index']==index)
        for n,row in enumerate(hist['rounds']):
            if 'accepted' not in row:continue
            spec=row['accepted'];tag=f'{index}_{n}'
            op=Update(arrays['sites_'+tag],arrays['times_'+tag],spec['width'],spec['time_width'],
                      arrays['co_'+tag],arrays['anchors_'+tag])
            self.updates.append((op,spec['gain']))
        if len(self.updates)!=hist['steps']:raise ValueError('incomplete saved physical correction chain')
    def __call__(self,g,t):
        tag=g,float(t)
        if tag not in self.cache:
            y=self.src.original_large(g,t) if self.index==-1 else self.src.base(g,t)
            if self.bend is not None:y=self.bend.apply(y,g.sphere,t,self.co)
            for op,gain in self.updates:y=y+gain*op.value(g,t)
            self.cache[tag]=y
        return self.cache[tag]


def receive(donor,energy,joint,large,beam):
    ep,eb=read_report(energy,'two-unitary-exact-position-arcs.npz')
    jp,jb=read_report(joint,'joint-material-time-xyz-rotations.npz')
    lp,lb=read_report(large,'large-material-and-cartesian-state.npz')
    bp,bb=read_report(beam,'material-bend-and-Hermite.npz')
    if (not bb['complete'] or bb['source_run']!=46586296460 or bb['source_fixed_metric']!=ID
        or not lb['complete'] or lb['branch_index']!=0 or lb['fixed_metric']!=ID or not jb['complete']
        or eb['complete'] or len(eb['branches'])!=1):
        raise ValueError('unexpected B0 source trajectory or incomplete material bend receipt')
    e,j,l,b=map(load_arrays,(ep,jp,lp,bp))
    world,_=actual(donor);f=Fields();surface=DeformedSurface(world,f,e)
    path,old=restore(MomentProjection(world,e),e,eb,j,jb)
    src=Source(surface,path,lb,l)
    accepted=bb.get('accepted')
    if bool(accepted)!=bool(bb['new_physical']):raise ValueError('invalid state of the physical return')
    normal=ReturnedBend(src,bb,b,accepted['index'] if accepted else None)
    large_result=bb.get('measured_large_recovery')
    diagnostic=ReturnedBend(src,bb,b,large_result['index']) if large_result else None
    return surface,f,lb,bb,normal,diagnostic


def carried(bb):
    tags={key(v) for v in bb['labels_in_every_rule']}
    contacts={(key(a),key(b),int(s)) for a,b,s in bb['all_carried_ordered_contacts']}
    def walk(record):
        if isinstance(record,list):
            for value in record:walk(value)
        elif isinstance(record,dict):
            if 'metric_label' in record and 'curvature_label' in record:
                tags.update((key(record['metric_label']),key(record['curvature_label'])))
                for b in record['all_eight_ordered_and_signed_contact_extrema']:
                    a,q=key(b['source']),key(b['target']);tags.update((a,q))
                    if a!=q:contacts.add((a,q,int(b['sign'])))
            else:
                for v in record.values():walk(v)
    walk(bb['stable_on_new_rules']);walk(bb['previous_large_on_training']);walk(bb['designs']);walk(bb['recoveries'])
    return tags,contacts


def section_reader(surface,fields,parent,extra):
    def read(points):
        names,native=native_labels(points)
        seq=[key((k,x,p)) for k,(x,p) in zip(names,native,strict=True)]
        labels=Labels(surface,fields,(4,6,.17),list(dict.fromkeys([*extra,*seq])),[],[],1)
        return parent(labels,1.)[[labels.index[i] for i in seq],0]
    return read
