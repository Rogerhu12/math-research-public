"""Test the one missing physical F5 direction and start genuine other-thickness phase histories."""
import argparse
from copy import copy
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace
import numpy as np

import amplitude_L2_true_phase_carrier_4f20805d as carrier
import amplitude_stepwise_positive_fixed_curves_4f20805d as fixed
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

previous=fixed.previous
inputs,shared,paths,corrector=fixed.inputs,fixed.shared,fixed.paths,fixed.corrector
radial,geom,sweeps,nested=fixed.radial,fixed.geom,fixed.sweeps,fixed.nested
fields=fixed.fields
require=geom.require


class RememberedMaterialRule(sweeps.MaterialRule):
    def energy_gradient(self,x):
        energy,g=super().energy_gradient(x)
        self.last=(radial.digest(x),g)
        return energy,g

    def evaluate(self,x,probes=()):
        out=super().evaluate(x,probes)
        self.last=(radial.digest(x),out[1])
        return out


def actual_h060(a,p,model,tmp):
    spec=p['actual_H060_phase5']
    run,att,case,_,_=spec['producer'].split('/')
    manifest=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    require(radial.sha(manifest)==spec['manifest_sha256'],'Different actual A-to-5 producer')
    mf=json.loads(manifest.read_bytes())
    docname=spec['document']
    names=[docname,spec['field']['member']]
    root,proof=previous.spectrum.fetch_members(a,spec['producer'],names,tmp)
    require(proof['receipt_sha256']==spec['manifest_sha256'] and
            proof['members'][docname]==spec['document_sha256'] and
            proof['members'][names[1]]==spec['field']['npz_sha256'],'Different source point or coefficient archive')
    doc=json.loads((root/docname).read_bytes())
    require(doc['degree']==5 and doc['h_mm']==.6 and doc['target_mm'] is None and
            doc['L2_dimension']==2985 and doc['material_ring_q']==model.grid.q[model.rings].tolist() and
            doc['L2_source_qualified'] and doc['field']==spec['field'] and
            mf['outputs'][names[1]]['npy_raw_payload_sha256']['x.npy']==spec['field']['x_sha256'] and
            doc['actual_previous_parent']['record']['exact_model_identity']=='X=A',
            'The source field is not the signed actual first step from natural A')
    x=nested.checked_x(root/names[1],spec['field']['x_sha256'],doc['node_contract'])
    return x,doc


def prior_carrier(a,tmp):
    if not a.resume:return None
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different saved phase producer')
    root,proof=previous.spectrum.fetch_members(a,a.resume,['source.json'],tmp)
    doc=json.loads((root/'source.json').read_bytes())
    require(doc['parameter_sha256']==a.plan_sha and doc['old_dimension']==2985 and doc['new_dimension']==2986,
            'Different physical phase carrier or saved input plan')
    return float(doc['analytic_F5_chart_audit']['new_coordinate_norm'])


def restore(a,signature,tmp):
    if not a.resume:return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different physical-phase pilot producer')
    names=[n for n in mf['outputs'] if n in ('source.json','pilot_summary.json') or
           n.startswith(('points/','G3_predictors/','G5_corrected/','phase_reference_actions/','phase_reference_h'))]
    root,proof=previous.spectrum.fetch_members(a,a.resume,names,tmp)
    require(json.loads((root/'source.json').read_bytes())['contract']==signature,'Different physical-phase task')
    for name in names:
        target=a.out/name
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(root/name,target)
    radial.save(a.out/'restoration.json',dict(contract=signature,manifest_sha256=proof['receipt_sha256'],members=len(names)))


def gradient_record(a,folder,label,x,g,contract):
    path=folder/(label+'_force.npz')
    sweeps.write_npz(path,g=g)
    rec=dict(member=str(path.relative_to(a.out)),npz_sha256=radial.sha(path),g_payload_sha256=radial.digest(g),
             x_sha256=radial.digest(x),contract=contract)
    radial.save(folder/(label+'_force.json'),rec)
    return rec


def run(a,p,tmp):
    require(p['degree']==5 and p['stationarity_gate']==radial.GATE and p['new_physical_phase_columns']==1,
            'Wrong physical phase control or acceptance gate')
    for name,digest in p['operators'].items():
        require(radial.sha(a.base/'scripts'/name)==digest,'Different phase operator '+name)
    anchor=geom.load_signed(a.base,p['original_anchor_plan'],p['original_anchor_plan_sha256'])
    _,_,old0,basis=fixed.geom.hierarchy(a,anchor)
    old_rules=[radial.RadialRule(old0._geom,*v) for v in radial.RULES]
    numeric,outline=previous.axes(old0,basis,old_rules)
    all_h=sorted(c['h_mm'] for c in anchor['cases'])
    require(len(all_h)==len(set(all_h)),'Ambiguous saved natural material components')
    cases=p['cases']
    require(len(cases)==len({c['label'] for c in cases}) and cases and
            all(c['scale']==old0.scale and c['h_mm'] in (.2,.4,.6,.8) for c in cases) and
            all(c['kind'] in ('actual_L2_5_source_extension','natural_A_forward_first_step') for c in cases) and
            all((c['h_mm']==.6 and c['size']=='H150') == (c['kind']=='actual_L2_5_source_extension') for c in cases),
            'Unexpected body, repeated H010 phase axis or unsupported phase history')
    saved_normalization=prior_carrier(a,tmp)
    proto=carrier.build(old0,normalization=saved_normalization)
    embedded_A,true_F5,audit_A=carrier.audit(proto,np.zeros(old0.size))
    module_list=[carrier,carrier.single,fields,corrector,corrector.base,shared,geom,sweeps,sweeps.bank,
                 sweeps.registration,paths,radial,nested,previous]
    operators={Path(m.__file__).name:radial.sha(Path(m.__file__)) for m in module_list}
    sig=nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),operators=operators,
        old_material=outline,old_dimension=2985,new_dimension=2986,
        physical_carrier='analytic material F5 minus retained L2 phase_seed(5) with its signed scalar normalization'))
    restore(a,sig,tmp)
    source=dict(contract=sig,parameter_sha256=a.plan_sha,operators=operators,
        old_material_ring_q=old0.grid.q[old0.rings].tolist(),old_dimension=2985,new_dimension=2986,
        old_trial_columns_unchanged=True,analytic_F5_chart_audit=audit_A,
        current_numeric_layout=sweeps.bank.layout(proto),current_native_normalization=proto.current_native_F5_norm,
        restored_original_normalization=saved_normalization,
        cases=cases,accepted_H010_F1p875_axis_repeated=False,
        scope='The existing H060 point is a displacement-space successor of its actual first step. Other bodies start at analytic A in the new space. A lower competitor alone is not a test of local stability.')
    radial.save(a.out/'source.json',source)
    coarse_old=radial.SplitQuadrature(old0,old_rules[0],False)
    cm,cb,metric=inputs.saved_metric(a,p,p['original_anchor_plan_sha256'],old0,coarse_old,numeric,outline,all_h,tmp)
    radial.save(a.out/'retained_natural_metric.json',metric)
    # Each per-h source action below uses its own material receiver and no cached material bank.
    # The following shared bank is used only through MaterialRule or coefficients, which reset h.
    coarse=radial.SplitQuadrature(proto,old_rules[0],not a.stream)
    stage={}
    status={}
    errors={}
    def record():
        radial.save(a.out/'pilot_summary.json',dict(contract=sig,requested=len(cases),states=status,
            errors=errors,complete=len(status)==len(cases) and not errors and
                all(v['source_stationarity_both'] for v in status.values()),
            complete_means_source_stationarity_only=True,per_point_physical_quadrature_gates_recorded_separately=True,
            full_phase_histories_complete=False,new_phase_density_axis_converged=False))
    for case in cases:
        name=case['label']
        folder=a.out/'points'/name
        folder.mkdir(parents=True,exist_ok=True)
        try:
            old,oldsolver,unused=shared.make_solvers(old0,case['h_mm'],cm,cb)
            del unused
            shell=geom.material(proto,case['h_mm'])
            shell.parent=old
            shell.whitening=None
            natural_cache=None
            if coarse.cached is not None:
                natural_cache=radial.SplitQuadrature(shell,old_rules[0],False)
                natural_cache.cached=list(sweeps.MaterialRule(coarse,shell).blocks())
                require(len(natural_cache.cached)==328 and all(
                    b.h==shell.h and b.Cm==shell.Cm and b.Cb==shell.Cb for b,_,_ in natural_cache.cached),
                    'A cached natural source block retained another thickness')
            reference=carrier.qualify_reference(a,shell,oldsolver,old_rules[0],sig,prepared=natural_cache)
            del natural_cache
            opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
            solver=radial.PathSolver(shell,opts)
            row=dict(degree=5.,target_mm=None)
            if case['kind']=='actual_L2_5_source_extension':
                parent,previous_doc=actual_h060(a,p,old,tmp)
                parent_record=dict(kind=case['kind'],field=previous_doc['field'],
                    original_A_parent=previous_doc['actual_previous_parent'],
                    source_document_sha256=p['actual_H060_phase5']['document_sha256'])
            else:
                parent=np.zeros(old.size)
                previous_doc=None
                parent_record=dict(kind=case['kind'],field=dict(x_sha256=radial.digest(parent),
                    analytic_undeformed_A=True,h_mm=case['h_mm'],size=case['size'],natural_energy_J=0.))
            y,true,physical=carrier.audit(shell,parent)
            start=corrector.seed(shell,solver,row,y)
            node=nested.signature(dict(task=sig,case=case,actual_parent=parent_record,
                                       actual_embedded_parent=radial.digest(y),degree=5))
            existing=folder/'point_result.json'
            if existing.is_file():
                z=json.loads(existing.read_bytes())
                require(z['node_contract']==node and z['contract']==sig,'Wrong physical source history on resume')
                if z['G3_status']!='G3_iteration_budget':
                    f=z['field']
                    require(radial.sha(a.out/f['member'])==f['npz_sha256'],'Different restored source field')
                    status[name]=dict(result=str(existing.relative_to(a.out)),result_sha256=radial.sha(existing),
                        source_stationarity_both=z['source_stationarity_both'],field=f)
                    record()
                    continue
            original=dict(physical_degree=5.,kind=case['kind'],parent=parent_record,
                          original_ring_q=old.grid.q[old.rings].tolist())
            rec=dict(contract=node,original=original,actual_previous_parent=parent_record,
                     initial_projected_start_sha256=radial.digest(start),history=[])
            stage[name]=dict(x=start,h=case['h_mm'],row=row,case=case,folder=folder,model=shell,solver=solver,
                old=oldsolver,q=RememberedMaterialRule(coarse,shell),parent=y,previous_doc=previous_doc,
                physical=physical,reference=reference,record=rec,node=node)
        except TimeoutError:
            record()
            raise
        except Exception as exc:
            errors[name]=dict(stage='reference_or_parent',exception=type(exc).__name__,reason=str(exc))
            record()
    first={n:v for n,v in stage.items() if not (v['folder']/'progress.json').is_file()}
    raw=fields.physical(a,a.out/'G3_predictors',proto,old_rules[0],sig,first,prepared=coarse)
    for name,v in stage.items():
        try:
            a.current_G3_layout=nested.signature(dict(rule=old_rules[0].meta,layout=sweeps.bank.layout(v['model']),h=v['h']))
            pre=raw.get(name)
            native=None
            if pre is not None:
                observation,valid=shared.row_status(v['model'],v['old'],v['solver'],v,v['x'],pre)
                v['record'].update(projected_predictor_G3=observation,projected_predictor_G3_valid=valid)
            else:valid=False
            if not valid:
                native=cartesian_tangent(v['model'],np.zeros(v['model'].size))
                native=(native+native.T)*.5
            x,rec=corrector.correct(a,v['folder'],v['record'],v['x'],v['row'],v['solver'],v['old'],v['q'],native,pre)
            if pre is not None and radial.digest(x)==pre['identity']:
                low_force=pre['gradient']
            elif getattr(v['q'],'last',(None,None))[0]==radial.digest(x):
                low_force=v['q'].last[1]
            else:
                _,low_force,_=v['q'].evaluate(x)
            low=gradient_record(a,v['folder'],'G3',x,low_force,v['node'])
            fine=fields.physical(a,a.out/'G5_corrected',proto,old_rules[1],sig,{name:dict(x=x,h=v['h'])})[name]
            high,good=shared.row_status(v['model'],v['old'],v['solver'],v,x,fine)
            high_force=gradient_record(a,v['folder'],'G5',x,fine['gradient'],v['node'])
            comparison=None
            if v['previous_doc'] is not None:
                comparison=paths.separate(v['previous_doc']['G5'],high,v['row'])
            data=dict(schema='q151-L2-plus-one-actual-F5-v1',contract=sig,node_contract=v['node'],label=name,
                size=v['case']['size'],scale=v['case']['scale'],h_mm=v['h'],degree=5.,control=v['row'],
                material_ring_q=v['model'].grid.q[v['model'].rings].tolist(),n_coeff=v['model'].size,
                C0_mm=v['model'].natural_C,actual_previous_parent=rec['actual_previous_parent'],field=rec['field'],
                retained_physical_field_audit=v['physical'],new_source_natural_direction=v['reference'],
                G3=rec['G3'],G5=high,G3_force=low,G5_force=high_force,G3_status=rec['status'],
                source_stationarity_both=bool(rec['G3_valid'] and good),
                source_quadrature=paths.separate(rec['G3'],high,v['row']),
                displacement_F15_to_one_exact_F5=comparison,
                source_history_kind=v['case']['kind'],new_control_step_started_at_A=v['previous_doc'] is None,
                full_phase_cycle_complete=False,phase_density_convergence_complete=False,
                complete_deformed_stability_classification=False)
            dest=v['folder']/'point_result.json'
            radial.save(dest,data)
            status[name]=dict(result=str(dest.relative_to(a.out)),result_sha256=radial.sha(dest),
                source_stationarity_both=data['source_stationarity_both'],field=rec['field'])
            record()
        except TimeoutError:
            record()
            raise
        except Exception as exc:
            errors[name]=dict(stage='source_correction_or_readback',exception=type(exc).__name__,reason=str(exc))
            record()
    record()
    if errors:
        raise RuntimeError('Independent phase cases preserved; hard failures: '+','.join(sorted(errors)))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+name,required=True,type=Path)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--max-steps',type=int,default=65)
    p.add_argument('--stream',action='store_true')
    p.add_argument('--resume')
    a=p.parse_args()
    if not a.plan.is_absolute():a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and a.max_steps>0 and np.isfinite(a.minutes) and a.minutes>0,
            'Invalid signed physical-phase request')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as scratch:
            run(a,json.loads(a.plan.read_bytes()),Path(scratch))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':
    main()
