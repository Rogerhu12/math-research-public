"""Read one persisted C trajectory and evaluate the same closed material charts on a requested rule."""
import json
from pathlib import Path
import numpy as np
from r940c_continue_the_actual_strong_force_return_with_timed_cartesian_hermite_corrections import (
    ID,current,Meridian,BaseRules,GreenReturn,ForceParent,StrongReturn,Correction,site,keys,RegisteredReference)
from r940c_space_time_hermite_corrections_on_the_marked_material_sphere import PeriodicHermite,tangent_frame
from r940c_periodic_whole_position_corrections_from_measured_asymptotic_directions import ValueKernel
from r940c_finite_transverse_world_shears_for_ordered_normal_balls_and_two_jet_repair import Layer,Transverse


def receive(partial):
    path=next(Path(partial).rglob('timed-hermite-positions.npz'))
    state=json.loads(path.with_name('summary.json').read_text())
    if (state.get('fixed_metric')!=ID or state.get('complete') or state.get('previous_partial_run')!=46578465338
        or state.get('parent')!=46558820235):
        raise ValueError('expected the actual interrupted 255-minute marked-kernel continuation')
    with np.load(path,allow_pickle=False) as z:arrays={k:z[k] for k in z.files}
    return state,arrays


class World:
    def __init__(self,orig,child,screw,disk,shoulder,boost,green,force,strong,st,work):
        self.mer=Meridian()
        w,*_=current(orig,child,screw,disk,self.mer)
        self.hot=[keys(v) for v in st['material_sites']]
        self.pairs=[(keys(a),keys(b),int(c)) for a,b,c in st['ordered_pairs']]
        self.dp=[keys(v) for v in st['diameter_labels']];self.d=float(st['old_D'])
        hp=next(strong.rglob('true-tangential-force.npz'));self.hs=json.loads(hp.with_name('summary.json').read_text())
        if not self.hs['complete'] or self.hs['parent']!=46532535492 or self.hs['fixed_metric']!=ID:
            raise ValueError('completed strong physical parent mismatch')
        with np.load(hp,allow_pickle=False) as z:self.qold=z['accepted'] if self.hs['updates'] else None
        fp=next(force.rglob('normal-force-position.npz'));self.fr=json.loads(fp.with_name('summary.json').read_text())
        gp=next(green.rglob('whole-sphere-green.npz'));self.gr=json.loads(gp.with_name('summary.json').read_text())
        if not self.fr['complete'] or not self.gr['complete'] or self.gr['updates'] or self.fr['fixed_metric']!=ID:
            raise ValueError('mismatched returned Green or force branch')
        self.retained=None;self.gain=0.
        if self.fr['updates']:
            v=self.fr['updates'][0];self.gain=v['step']
            with np.load(fp,allow_pickle=False) as z:self.retained=z[f"profile_{v['index']}"]
        base=json.loads(next(shoulder.rglob('summary.json')).read_text())
        with np.load(next(boost.rglob('boosts.npz')),allow_pickle=False) as z:previous={k:z[k] for k in z.files}
        self.raw=BaseRules(w,self.hot,base,previous,work)
    def mesh(self,rule):
        n,k,off,_=rule
        b=ForceParent(GreenReturn(self.raw.build(n,k,off),self.mer,self.gr['basis_degree'],None,0.),
                      self.mer,self.fr['basis_degree'],self.retained,self.gain)
        d=Correction(StrongReturn(b,self.mer,self.hs['centres'],self.qold),self.mer)
        d.hot=np.asarray([site(d.names,d.material,v) for v in self.hot],int)
        d.oldpair=np.asarray([site(d.names,d.material,v) for v in self.dp],int)
        d.contact=[(site(d.names,d.material,i),site(d.names,d.material,j),s) for i,j,s in self.pairs]
        d.old_d=float(np.linalg.norm(np.diff(d.base(d.oldpair,0)[:,0],axis=0)))
        if abs(d.old_d-self.d)>1.e-8:raise ArithmeticError('saved initial diameter labels changed')
        d.located=True
        return d


def kernel(i,st,arrays):
    rows={int(v['index']):v['interpolation'] for v in st['proposals']}
    info=rows[i];coef=arrays[f'field_{i}']
    if f'transverse_world_layers_{i}' in arrays:
        layers=[Layer(v[:3],v[3:6],v[6],v[7],v[8],v[9],v[10:13],v[13:22].reshape(3,3)) for v in arrays[f'transverse_world_layers_{i}']]
        op=Transverse(layers,info['material_neighborhood_width'],info['periodic_width'])
    elif f'broad_repair_for_reference_{i}' in arrays:
        broad,_=kernel(2,st,arrays)
        op=RegisteredReference(*(arrays[k] for k in ('reference_pose_angles','reference_pose_rotations','reference_pose_translations','reference_pose_log_increments')),
                               info['exactly_fixed_initial_body'],broad,arrays[f'broad_repair_for_reference_{i}'])
    else:
        points=arrays[f'kernel_sphere_{i}'];phase=arrays[f'kernel_phase_{i}']
        typ=ValueKernel if 'kind' in info else PeriodicHermite
        if typ is ValueKernel and np.any(coef[:,1:]):raise ValueError('serialized value kernel uses a derivative coefficient')
        op=object.__new__(typ)
        op.centres=[(p,tangent_frame(p)) for p in points];op.phases=phase
        op.width=float(info['spatial_width']);op.clock=float(info['periodic_time_width'])
        op.fixed_initial=bool(info['exactly_fixed_initial_body'])
        if len(points)!=len(phase) or coef.shape!=(len(points),6,3):raise ValueError('saved physical field is incomplete')
        # Evaluation of the saved coefficients only uses centres, tangent frames and the clock;
        # rebuilding their fitting matrix would repeat a completed interpolation.
    return op,coef
