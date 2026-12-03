"""Choose a starting guess from two real feasible predictors, then run the original positive-amplitude corrector."""
import argparse
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import FunctionType,SimpleNamespace
import numpy as np
import amplitude_stepwise_positive_fixed_curves_4f20805d as original

radial=original.radial
require=original.require


def bind(fn,**overrides):
    return FunctionType(fn.__code__,dict(fn.__globals__,**overrides),fn.__name__,fn.__defaults__,fn.__closure__)


def work(a,plan,tmp):
    require(radial.sha(Path(original.__file__))==plan['original_worker_sha256'] and min(plan['indices'])>=3,
            'Different original physical continuation implementation or missing second predecessor')
    saved={}
    external=dict(plan['incoming'],**plan['secant_earlier'])
    def actual(v,index):
        label=f"{v['nm']}-a{v['deg']}-i{index:02d}"
        if label in saved:
            return saved[label]
        if index<plan['indices'][0]:
            spec=external[label]
            run,_,case,_,_=spec['producer'].split('/')
            obj=original.inputs.incoming(a,{'incoming':external},v['c'],dict(degree=v['deg'],indices=[index+1]),tmp,v['ctx']['m'])
            rel=tmp/(run+'-'+case)/spec['document']
            require(radial.sha(rel)==spec['document_sha256'],'Different signed second predecessor document')
            d=json.loads(rel.read_bytes())
            x=obj['x']
            source=spec['producer']
        else:
            folder=a.out/'points'/label
            rel=folder/'point_result.json'
            d=json.loads(rel.read_bytes())
            f=d['field']
            require(radial.sha(a.out/f['member'])==f['npz_sha256'],'Changed prior in-job physical field')
            x=original.nested.checked_x(a.out/f['member'],f['x_sha256'],d['node_contract'])
            source='current_output'
        require(d['label']==label and d['index']==index and d['degree']==v['deg'] and d['h_mm']==v['h'] and
              d['scale']==v['c']['scale'] and d['chain_source_qualified'] and d['source_stationarity_both'] and
              d['material_ring_q']==v['ctx']['m'].grid.q[v['ctx']['m'].rings].tolist() and
              radial.digest(x)==d['field']['x_sha256'],'The two preceding equilibria belong to different histories')
        saved[label]=dict(x=x,document=d,source=source,document_sha256=radial.sha(rel))
        return saved[label]

    def physical(arg,root,shell,rule,origin,jobs,prepared=None):
        if root.name!='G3_predictors' or not jobs:
            return original.fields.physical(arg,root,shell,rule,origin,jobs,prepared=prepared)
        expanded=dict(jobs)
        predecessors={}
        for name,v in jobs.items():
            i=int(name.rsplit('-i',1)[1])
            l=actual(v,i-2);h=actual(v,i-1)
            dl,dh=l['document'],h['document']
            require(dh['field']==v['parent']['field'] and
                    dh['actual_previous_parent']['field']['x_sha256']==dl['field']['x_sha256'],
                    'The second predictor is not on the actual previous branch')
            width=dh['control']['target_mm']-dl['control']['target_mm']
            ratio=(v['row']['target_mm']-dh['control']['target_mm'])/width
            require(abs(ratio-1.)<1e-10,'The secant spans a different original control increment')
            x=h['x']+ratio*(h['x']-l['x'])
            cs,pose=original.corrector.controls(v['ctx']['m'],v['row'],x)
            valid=bool(np.isfinite(x).all() and max(abs(cs-[v['row']['target_mm'],0.]))<=1e-8 and max(abs(pose))<=1e-8)
            if valid:
                local=v['ctx']['m'].strains(x)
                valid=bool(local['registration_min_eigen_mm2']>0 and local['min_area_ratio']>0)
            predecessors[name]=dict(earlier=dl['field']['x_sha256'],last=dh['field']['x_sha256'],
                earlier_source=l['source'],last_source=h['source'],earlier_document_sha256=l['document_sha256'],
                last_document_sha256=h['document_sha256'],step_ratio=ratio,feasible=valid)
            if valid:
                expanded[name+'-secant']=dict(v,x=x)
        computed=original.fields.physical(arg,root,shell,rule,origin,expanded,prepared=prepared)
        result={}
        for name,v in jobs.items():
            options={}
            for label in (name,name+'-secant'):
                if label not in expanded:
                    continue
                c=expanded[label]
                z=c['x']
                cc=c['ctx']
                obs,ok=original.shared.row_status(cc['m'],cc['old'],cc['new'],c,z,computed[label])
                options[label]=dict(x_sha256=radial.digest(z),U_J=obs['total_J'],projected_inf=obs['projected_inf'],
                    retained_inf=obs['old_L1_reference_projected_inf'],actual_G3_equilibrium=ok,
                    physical_G3=bool(obs['constraint_pose_pass'] and obs['registration_min_eigen_mm2']>0 and obs['min_area_ratio']>0))
            chosen=name
            primary=options[name];trial=options.get(name+'-secant')
            if trial is not None and not primary['actual_G3_equilibrium'] and trial['physical_G3']:
                e_tol=5e-12*max(.001,abs(primary['U_J']))
                if trial['U_J']<=primary['U_J']+e_tol and max(trial['projected_inf'],trial['retained_inf'])<max(primary['projected_inf'],primary['retained_inf']):
                    chosen=name+'-secant'
            v['x']=expanded[chosen]['x']
            result[name]=computed[chosen]
            radial.save(v['folder']/'predictor_choice.json',dict(actual_parent=predecessors[name],candidates=options,
                selected=chosen,only_an_initial_condition=True,corrected_field_separately_published=True))
        return result

    def restore(arg,sig,temp):
        bind(original.restore,__file__=__file__)(arg,sig,temp)
        if not arg.resume:
            return
        run,att,case,_,_=arg.resume.split('/')
        m=json.loads((arg.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
        names=[n for n in m['outputs'] if n.startswith('points/') and n.endswith('/predictor_choice.json')]
        if names:
            folder,_=original.previous.spectrum.fetch_members(arg,arg.resume,names,temp)
            for n in names:
                dest=arg.out/n
                dest.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(folder/n,dest)

    api=SimpleNamespace(__file__=original.fields.__file__,controls=original.fields.controls,physical=physical)
    bind(original.work,fields=api,restore=restore,__file__=__file__)(a,plan,tmp)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--base',default=Path(__file__).resolve().parents[1],type=Path)
    p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--max-steps',type=int,default=65)
    p.add_argument('--resume')
    p.add_argument('--stream',action='store_true')
    a=p.parse_args()
    if not a.plan.is_absolute():a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and a.max_steps>0 and np.isfinite(a.minutes) and a.minutes>0,'Invalid curve request')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as t:
            work(a,json.loads(a.plan.read_bytes()),Path(t))
    except TimeoutError as e:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(e)))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(e).__name__,reason=str(e)))
        raise


if __name__=='__main__':
    main()
