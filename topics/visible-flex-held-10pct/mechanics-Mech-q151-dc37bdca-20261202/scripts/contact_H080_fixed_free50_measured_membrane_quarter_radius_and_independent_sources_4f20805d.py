"""Compare independent sources at the 50-degree field and refine its measured membrane maximum."""
import argparse
from copy import copy
import inspect
import json
from pathlib import Path
import re
import traceback
from unittest.mock import patch

import numpy as np

import contact_H080_fixed_free50_half_radius_at_measured_membrane_peak_4f20805d as prior

HERE = Path(__file__).resolve()
BASE, check, digest, raw, save = prior.BASE, prior.check, prior.digest, prior.raw, prior.save
FIELD, REFINE, OBSERVE, NARROW = prior.field, prior.refine, prior.observed_shell, prior.narrow


def translated(fn, name, edits, **updates):
    source = inspect.getsource(fn)
    for old,new in edits:
        check(source.count(old)==1,'Different frozen material interface '+old)
        source=source.replace(old,new)
    scope=dict(fn.__globals__,**updates)
    exec(compile(source,str(HERE)+'::'+name,'exec'),scope)
    return scope[fn.__name__]


def independent(out, control, build, x, d, solution):
    """Two original quadratures read exactly this displacement, contact and six-row operator."""
    from contact_F15_ritz_source_correct_4f20805d import compare_values
    out.mkdir(parents=True,exist_ok=True)
    result={}
    check(solution['x_sha256']==raw(x) and solution['d_sha256']==raw(d) and
          solution['operator_identity']==control.operator_identity,'Different independent-source equilibrium')
    for order,nt,cap in [(3,512,16),(5,256,32)]:
        label='g%dt%d'%(order,nt)
        owner=dict(x=raw(x),d=raw(d),operator=control.operator_identity,rule=label,physical=len(x),allowed=control.W.shape[1])
        target=out/('independent_'+raw(x)+'_'+label+'.json')
        array=target.with_suffix('.npz')
        if target.is_file() and array.is_file():
            value=json.loads(target.read_bytes())
            check(value['owner']==owner and value['npz_sha256']==digest(array),'Different restored source')
            with np.load(array,allow_pickle=False) as f:
                check(raw(f['gradient'])==value['gradient'] and f['gradient'].shape==x.shape,
                      'Different restored independent material gradient')
        else:
            other=build(order,nt,cap,0.)
            try:
                _,projected,actual=control.read(other,x,d)
                _,g,_=other(x)
                check(actual['x_sha256']==owner['x'] and actual['d_sha256']==owner['d'] and
                      actual['source_rule']==label and actual['operator_identity']==owner['operator'] and
                      len(projected)==owner['allowed'] and g.shape==x.shape,'Changed independent source coordinates')
                tmp=array.with_suffix('.part.npz')
                np.savez_compressed(tmp,gradient=g)
                tmp.replace(array)
                value=dict(owner=owner,gradient=raw(g),npz_sha256=digest(array),actual=actual,
                           projected=raw(projected),stationary=control.allowed(actual),comparison=compare_values(solution,actual))
                save(target,value)
            finally:
                other.stream.close()
        result[label]=value
    return result


def new_ring(a,sh,foot,x,t):
    edits=[
        ('rebuilt.shape==(2,1872)','rebuilt.shape==(2,1875)'),('signed.shape==(2,1869)','signed.shape==(2,1872)'),
        ('rows,rebuilt[:,1869:]','rows,rebuilt[:,1872:]'),('rebuilt[:,:1869],signed','rebuilt[:,:1872],signed'),
        ('actual[:,:1869],signed','actual[:,:1872],signed'),('rebuilt[:,:1869]-signed','rebuilt[:,:1872]-signed'),
        ('native_new_rows=rebuilt[:,1869:]','native_new_rows=rebuilt[:,1872:]'),
        ('retained_1869_ring_observables.json','retained_1872_ring_observables.json')]
    return translated(OBSERVE,'retained_observables',edits,HERE=HERE)(a,sh,foot,x,t)


def quarter_window(bulk,joined,face):
    shape=translated(NARROW,'quarter_width',[
        ("('shoulder',-1,.0047696571707992776,.7936362083694267)",
         "('shoulder',-1,.004790525714338622,.799203990488419)"),
        ("label='membrane_half_radius'","label='membrane_quarter_radius'")])
    # The immediately preceding half-radius support defines the next resolution.
    return shape(bulk,joined.added,face)


def current_field(a,p,folder):
    load=translated(FIELD,'signed_1866_field',[
        ("'accepted_1863.zip'","'accepted_1866.zip'"),('[1857,1863]','[1863,1866]'),
        ("'actual_50_membrane_displacement_comparison.json'","'out50_narrow_membrane_comparison.json'"),
        ("t['full_allowed']==1863","t['full_allowed']==1866"),('x.shape==(1869,)','x.shape==(1872,)')])
    return load(a,p,folder)


def next_edits(edits):
    dims={'1863':'1866','1866':'1869','1869':'1872','1872':'1875'}
    amended=[]
    for key,replacement in edits:
        replacement=re.sub(r'\b(1863|1866|1869|1872)\b',lambda m:dims[m.group(0)],replacement)
        replacement=replacement.replace('(1872,36,8,.8,33)','(1872,36,8,.8,36)')
        replacement=replacement.replace('Retained K36 and both accepted membrane windows; added one half-radius support.',
            'Retained K36 and all nine prior coefficients; added one quarter-radius support.')
        replacement=replacement.replace('out50_narrow_membrane_comparison.json','out50_quarter_radius_membrane_comparison.json')
        amended.append((key,replacement))
    return amended


def next_space(a,p,current,control,rule,contract,guard,base_contact,old_axes):
    def with_axes(correct):
        def actual(folder,ctrl,fine,start,seed,origin,co,limit,build,old_face):
            terminal=correct(folder,ctrl,fine,start,seed,origin,co,limit,build,old_face)
            if terminal['stage']=='real source field':
                path=folder/terminal['endpoint']
                check(digest(path)==terminal['endpoint_sha256'],'Different final displacement for independent sources')
                with np.load(path,allow_pickle=False) as data:
                    x,d=data['x'].copy(),data['d'].copy()
                axes=independent(folder,ctrl,build,x,d,terminal['final'])
                terminal['source_axes']={k:dict(stationary=v['stationary'],actual=v['actual'],
                    gradient=v['gradient'],comparison=v['comparison']) for k,v in axes.items()}
                save(folder/'terminal.json',terminal)
            return terminal
        return actual
    fn=translated(REFINE,'quarter_radius_equilibrium',[
        ('broad.size==6','broad.size==9'),('broad.patches==ptr','broad.added.patches==ptr'),
        ("'N==1872 and n==1866 and nf==0'","'N==1875 and n==1869 and nf==0'"),
        ('    for before,after in edits:','    edits=next_edits(edits)\n    for before,after in edits:'),
        ('stream_windows=joined,correct=correction','stream_windows=joined,correct=with_axes(correction)')],
        HERE=HERE,observed_shell=new_ring,narrow=quarter_window,with_axes=with_axes,next_edits=next_edits)
    result=fn(a,p,current,control,rule,contract,guard,base_contact)
    result['previous_field_independent_source_files']={k:'peak_field/independent_'+r['owner']['x']+'_'+k+'.json'
        for k,r in old_axes.items()}
    save(a.out/'out50_quarter_radius_membrane_comparison.json',result)
    return result


def run(a):
    import contact_H040_M16_pressure_footprint_correct_4f20805d as blocks
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
    import contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d as restart
    check(digest(a.plan)==a.plan_sha256,'Different original quarter-radius request')
    p=json.loads(a.plan.read_bytes())
    check(digest(prior.__file__)==p['replay_implementation'],'Different half-radius source')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    child=copy(a);child.out=a.grid_dir/'retained_1866';child.grid_dir=a.grid_dir/'prior_grid'
    child.out.mkdir(parents=True,exist_ok=True);child.grid_dir.mkdir(parents=True,exist_ok=True)
    name,h=p['previous_plan'];child.plan,child.plan_sha256=BASE/name,h
    child.resume=None;child.resume_sha256=None
    current=current_field(a,p,child.out)
    # Restore our own existing source documents before any optional independent source can be evaluated.
    prior.FunctionType(restart.restore.__code__,dict(restart.restore.__globals__,HERE=HERE))(a,p)
    bank=current[1]['model_contract']['parent']
    known=blocks.saved
    result={}
    class CompletedWindow(Exception):
        pass
    def original_block(folder,key,compute):
        if folder in (child.out/'new_material_work',child.out/'new_natural_frame'):
            def absent():raise ValueError('Missing original half-radius material or natural block')
            return known(folder,key,absent)
        return known(folder,key,compute)
    def replay(child_args,old_plan,source,ctrl,high,contract,guard,base_contact):
        def recorded(bulk,broad,face):
            peak=face['coordinates']['middle_min'];patches=bank['material_windows']
            check(len(patches)==1 and patches[0]['label']=='membrane_half_radius' and
                  patches[0]['source_peak']==dict(chart=peak['chart'],side=peak['side'],q=peak['q'],u=peak['u_rad']) and
                  bank['endpoint']==source[0]['endpoint_sha256'] and bank['operator']==ctrl.operator_identity and
                  bank['plan']==child_args.plan_sha256,'Different signed half-radius parent or measured material site')
            return PeakWindows(patches),{}
        def accept(folder,control,rule,start,seed,origin,co,limit,build,old_face):
            t,ptr,x,d,arrays=current
            check(origin==t['origin'] and co==ptr['model_contract'] and control.operator_identity==t['operator'],
                  'Different frozen 1866-direction grip')
            # Rebind the original material state and full gradient before independent contractions.
            f=t['final'];rule.bind_signed(x,1000*f['shell_J'],arrays['shell_gradient'],{k:f[k] for k in prior.owner.PARTS})
            traversals=rule.traversals
            _,g,obs=control.read(rule,x,d)
            check(rule.traversals==traversals and control.allowed(obs) and raw(x)==f['x_sha256'] and
                  np.allclose(g,arrays['projected_total'],rtol=2e-7,atol=2e-8),'Different 1866-direction source field')
            axes=independent(a.out/'peak_field',control,build,x,d,f)
            result['value']=next_space(a,p,current,control,rule,co,limit,base_contact,axes)
            raise CompletedWindow()
        build_parent=translated(REFINE,'replay_signed_half_radius',[
            ('stream_windows=joined,correct=correction','stream_windows=joined,correct=accept')],
            narrow=recorded,accept=accept)
        return build_parent(child_args,old_plan,source,ctrl,high,contract,guard,base_contact)
    try:
        with patch.object(blocks,'saved',original_block),patch.object(prior,'refine',replay):
            prior.run(child)
    except CompletedWindow:
        pass
    return 0 if result['value']['stage']=='adjacent displacement space measured' else 2


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True);cli.add_argument('--resume',type=Path);cli.add_argument('--resume-sha256')
    cli.add_argument('--minutes',type=float,default=268.);cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--kernel-cache-mib',type=float,default=12000.)
    a=cli.parse_args()
    try:raise SystemExit(run(a))
    except Exception as error:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_quarter_radius.json',dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-5500:]))
        raise
