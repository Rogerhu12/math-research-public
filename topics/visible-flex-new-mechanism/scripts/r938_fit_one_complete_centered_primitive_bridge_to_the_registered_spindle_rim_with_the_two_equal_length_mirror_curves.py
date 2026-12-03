"""Restore the .55 material rim and fit one clamped complete position to a curvature-screened fixed metric."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np

import r938_register_the_exact_spindle_taper_and_wide_ruled_receiver_to_the_paid_relief_shoulder as prior
import r938_construct_the_registered_spindle_bridge_from_one_centered_latitude_tangent_primitive as prim
import r938_fix_the_whole_meridian_clock_and_test_its_intrinsic_curvature_before_varying_the_spindle_bridge as metric
import r938_place_two_equal_length_bounded_curvature_mirror_meridians_inside_the_wide_spindle_bridge as axes
import r938_separate_fixed_metric_and_rolling_constraints_for_a_two_angle_primitive_spindle_bridge as work

prev=prior.prev
tap=prior.wide.tap


def verify(folder,ref):
    f=folder/ref['name']
    with f.open('rb') as h:
        if f.stat().st_size!=ref['bytes'] or hashlib.file_digest(h,'sha256').hexdigest()!=ref['sha256']:
            raise ValueError('Wrong parent member '+ref['name'])
    return f


class Ports:
    def __init__(self,data,wa,R,H,p):
        self.wa,self.cf,self.R,self.H,self.p=wa,data,R,H,p
        self.span=(p-R.c.P)/R.c.v;self.memo={}
    def traces(self,u):
        u=np.ascontiguousarray(u);key=u.tobytes()
        if key not in self.memo:
            left=[];right=[]
            for s in range(0,len(u),96):
                angles=u[s:s+96];r=prior.geom.AngleRead(self.wa,angles,32768)
                left.append(r.all(self.cf));right.append(self.R.jet(self.span,angles,arrival=True)[0])
            self.memo[key]=(None,np.concatenate(left,axis=2),np.concatenate(right,axis=2))
        return self.memo[key]


def restore(caps,config):
    c=tap.Taper.__new__(tap.Taper);c.H=float(caps['height']);c.delta=float(caps['delta'])
    c.cap=tap.physical.Spindle(.35,.21,.94);c.p0,c.v0=c.cap.P,c.cap.v
    c.u=caps['angular_nodes'].copy();c.n=len(c.u);c.state=caps['final_scaled_evolution'].copy()
    c.jets=caps['scaled_position_coeffs_tau_twojets'].copy()
    c.glast=c.jets[-1,0];c.tlast=c.jets[-1,1];c.blast=tap.fourier(c.state[1])
    c.P=c.p0+c.delta*c.state[2,0];c.v=c.v0+c.delta*c.state[3,0]
    if c.n!=256 or c.delta!=2.**-38 or c.H!=config['height']:raise ValueError('Different stored wide development')
    return c,prior.wide.Ruled(c)


def select_cost(rows,op):
    a=prev.debt(rows)
    return float(np.dot(a,op['weights']))


def main():
    pa=argparse.ArgumentParser()
    for key in ('config','parent','out'):pa.add_argument('--'+key,required=True,type=Path)
    args=pa.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['primitive'];out=args.out
    out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='entered',section_radius=op['radius'],physical_length=op['length'],restored_inputs=cfg['files'],
             repeated_shoulder_evolutions=0,repeated_tapers=0,repeated_small_or_wide_bridge_optimizations=0,
             branch_seeds=[],directions=[],independent=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;f=out/'summary.tmp'
        f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    save()
    try:
        shoulder_path,wide_path=[verify(args.parent,r) for r in cfg['files']]
        with np.load(shoulder_path,allow_pickle=False) as z:
            cf=z['shoulder_primary_coefficients'][-1].copy();Ljets=z['meridian'][-1,:3].copy()
            lower=z['six_at_labels'].transpose(1,0,2,3).copy();u=z['material_labels'].copy()
            if cf.shape!=(3,16385,3) or lower.shape[:3]!=(6,181,512):raise ValueError('Different fixed shoulder')
        with np.load(wide_path,allow_pickle=False) as z:
            c,rule=restore(z,op);px=op['radius'];ii=np.flatnonzero(z['selected_p']==px)
            if len(ii)!=1 or not np.array_equal(u,z['material_u']):raise ValueError('Missing the selected original-label rim')
            target=z['all_nine_at_selected_radii'][ii[0]].copy()
            source=z['full_shoulder_nine'].copy();coverage=z['physical_covered_cap_six'].copy()
        if coverage.shape!=(6,47,256,3):raise ValueError('Different original cap/taper/ruling coverage')
        wa=prev.relief.Waist(cfg['design'],160);ports=Ports(cf,wa,rule,c.H,px)
        _,a,b=ports.traces(u)
        replay=[np.max(np.linalg.norm(a-source,axis=-1),axis=2).tolist(),np.max(np.linalg.norm(b-target,axis=-1),axis=2).tolist()]
        if np.max(replay)>3e-10:raise ArithmeticError('The paid .55 and shoulder rims did not replay')
        # The right donor ends at .55. Retain only the earlier recorded part of the .75 physical cloud.
        used=np.linspace(c.P,.75,19)<px
        cap=np.concatenate((coverage[:,:28],coverage[:,28:][:,used],prior.six(target)[:,None,::2]),axis=1)
        Rjets=np.array([px,-c.v,0.]);definition=np.stack((Ljets,Rjets))
        model=prim.Template(ports,op['length'],op['angular_nodes'],op['radial_fields'],op['angular_fields'],
                            op['angle_jet_widths'],op['seam_width'],definition)
        reference=metric.Reference(model,2.5)
        props=reference.record(np.linspace(0,1,301))
        props.update(physical_donor_radius_jets=definition.tolist(),angle_sampled_radius_jets=model.source_radius.tolist(),
                     hard_port_replay=replay,representative_diameter_upper=2.5)
        doc['reference']=props
        doc['frozen_reference']=prev.archive(out/'one-complete-arclength-reference.npz',radius_degree_five=props['radius_bernstein_exact'],
             L=model.L,w2_cubic=reference.coeff,w2_knots=model.knots,section_radius=px,donor_radius_twojets=definition)
        save()
        def spaces(specs,step):
            pieces=(lower[:,:,::step],cap[:,:,::max(1,step//2)])
            bound=max(prior.geom.measures(y,.25)['curvature_peak'] for y in pieces)
            bound=max(bound,1/(c.cap.S*c.cap.h))
            return [work.Space(model,reference,s,pieces,bound) for s in specs]
        selection=spaces(cfg['selection'],op['cloud_stride'])
        states,doc['axis_fit']=axes.prepare(model,op);save()
        best=None;score=np.inf
        for seed,x in enumerate(states):
            branch=dict(iteration=seed);doc['branch_seeds'].append(branch)
            try:
                rows=[q.report(x,op) for q in selection]
                value=select_cost(rows,op);branch.update(complete=rows,score=value)
                if value<score:score=value;best=(x,rows,seed)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:branch['exception']=repr(exc)
            save()
        if best is None:raise ArithmeticError('No regular primitive seed on both work grids')
        x,current,selected=best;doc['selected_seed']=selected
        def checkpoint():
            doc['candidate']=prev.archive(out/'one-complete-primitive-position.npz',controls=x,section_radius=px,
                both_input_sha256=[r['sha256'] for r in cfg['files']],reference_sha256=doc['frozen_reference']['sha256'],
                initial_profile=definition,L=model.L,lowest_ring_speed=1.,configuration=args.config.read_bytes().decode())
            save()
        checkpoint()
        for policy in cfg['policies']:
            stage=dict(active=policy['active'],weights=policy['weights'],trials=[],accepted=0.)
            doc['directions'].append(stage);stage['differential_checks']=[S.linearize(x) for S in selection];save()
            dx,record=work.direction(selection,x,op,policy['weights'],policy['active']);stage['exchanges']=record;save()
            if dx is None:continue
            stage['file']=prev.archive(out/f'primitive-direction-{len(doc["directions"])}.npz',x=x,dx=dx);save()
            best=None;gain=0.
            for f in op['fractions']:
                trial=x+f*dx
                try:
                    rows=[S.report(trial,op) for S in selection];g=prev.compare(current,rows)
                    stage['trials'].append(dict(f=f,complete=rows,improvement=g))
                    if g is not None and g>gain:gain=g;best=(trial,rows,f)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    stage['trials'].append(dict(f=f,exception=repr(exc)))
                save()
            if best is not None:x,current,stage['accepted']=best;checkpoint()
        for j,S in enumerate(spaces(cfg['held'],1)):
            report,fields=S.report(x,op,True);_,l,r=ports.traces(S.u);Z=fields['six']
            report['six_seams']=[np.linalg.norm(Z[:,i]-prior.six(a),axis=-1).max(axis=-1).tolist() for i,a in ((0,l),(-1,r))]
            if np.max(report['six_seams'])>5e-8:raise ArithmeticError('One physical endpoint lost its second trace')
            report['archive']=prev.archive(out/f'one-primitive-complete-hold-{j}.npz',**fields,
                controls=x,reference_sha256=doc['frozen_reference']['sha256'])
            doc['independent'].append(report);save()
        doc['scope']='A single common meridian with unit physical speed was fixed before spatial fitting. All accepted shapes and both full holdouts use it. Dyadic curvature bounds concern the recorded meridian coefficients. Actual nonlinear spatial geometry and signed balls are sampled. The two analytic donor jets and their finite data still have distinct accuracy requirements.'
        doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',exception=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
