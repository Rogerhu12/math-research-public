"""Continue the actual 65 or 270 degree state with the original Newton solver and private geometry transport."""
import argparse
import json
from pathlib import Path
import sys
import traceback
from types import ModuleType

import contact_H020_sync_captured_force_Newton_4f20805d as original
import contact_two_sync_budget_measured_Newton_4f20805d as core
from contact_F15_30deg_fine_4f20805d import BASE, check, digest, raw, save
from contact_held_private_tile_transport_4f20805d import attach


OPERATORS={
    "contact_H020_sync_captured_force_Newton_4f20805d.py": "ea315a7ada34a49f383b5b5db3c87634589e9927398e828dd4ccc7647b807f11",
    "contact_two_sync_budget_measured_Newton_4f20805d.py": "6638d69352f4754997d454262906d53317c5a6ef455312647a89ef284e47306a",
    "contact_held_private_tile_transport_4f20805d.py": "79586ccbe6a657de07e3f136fa43eac46849de46e0a744b96ecf3c4e466299ac",
    "amplitude_stride_preserving_samples_4f20805d.py": "1eb28f898e016cf2a272f23c5921defbfc8fbfe2f2b3153032bc17950c016f38",
    "amplitude_private_mapped_samples_4f20805d.py": "1058c357336a7624dbde3932ab1dbc07bbfa6f883f5831df8f2ade1fdab0358a",
    "amplitude_fixed_sample_disk_cache_4f20805d.py": "f68d1d2c7a76ec5911a9a0f537b7586d754cea77183a5e247e2df61b46af20c2",
    "contact_source_predict_correct_4f20805d.py": "63fde1f4b2b64c24c1277cbde94dffcaf826dcf879f5e51b9025087ae676ce63",
    "contact_parent_stream_rule_4f20805d.py": "20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e"
}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','out','grid-dir','plan','resume'):
        ap.add_argument('--'+name,required=True,type=Path)
    for name in ('plan-sha256','resume-sha256'):
        ap.add_argument('--'+name,required=True)
    ap.add_argument('--minutes',type=float,default=270.)
    ap.add_argument('--kernel-cache-mib',type=float,default=14000.)
    ap.add_argument('--tile-rings',type=int,default=4)
    a=ap.parse_args()
    a.verify_only=a.replay_only=False
    for n,h in OPERATORS.items():
        check(digest(BASE/'scripts'/n)==h,'Changed implementation '+n)
    check(digest(a.resume)==a.resume_sha256,'Different continuation registration')
    q=json.loads(a.resume.read_bytes())
    record=q['registered_physical_resume']
    target=record['x_sha256']
    out=a.out
    out.mkdir(parents=True,exist_ok=True)
    def restore(args):
        rr,archive=original.branch_archive(q,args.grid_dir/'partial')
        with archive as z:
            status=json.loads(original.member(z,rr,'sync_newton_progress.json'))
            ptr=json.loads(original.member(z,rr,'field/progress.json'))
            check(rr['script_sha256'] in (digest(original.__file__),digest(__file__)) and
                  status['producer_sha256']==digest(core.__file__) and
                  rr['job']['args'][rr['job']['args'].index('--plan-sha256')+1]==status['plan_sha256']==args.plan_sha256 and
                  ptr['x_sha256']==target and ptr['d_sha256']==record['d_sha256'] and
                  ptr['state_sha256']==record['state_sha256']==rr['outputs']['field/'+ptr['file']]['sha256'] and
                  status['last']==ptr['observed'] and status['shell_gradient']==record['shell_gradient_raw_sha256'] and
                  rr['outputs'][status['saved_gradient_file']]['npy_raw_payload_sha256']['gradient.npy']==status['shell_gradient'],
                  'Different last physical state, original solve or material gradient')
            for name in rr['outputs']:
                path=Path(name)
                if path.is_absolute() or '..' in path.parts or path.suffix not in ('.json','.npz'):
                    continue
                if name=='sync_newton_progress.json' or path.parts[0]=='field':
                    dest=out/path
                    dest.parent.mkdir(parents=True,exist_ok=True)
                    dest.write_bytes(original.member(z,rr,name))

    # Core imports the transport after freezing/validating its physical modules.
    # Do not import a geometry or quadrature module in the unfrozen process here.
    installed={}
    audit={}
    def for_current(st,folder,budget,context,guard):
        import numpy as np
        from contact_source_predict_correct_4f20805d import ShellRule
        stats=attach(st,folder,budget,context,guard)
        check(not installed,'Unexpected second high-rule cache')
        before=ShellRule.bind_signed
        installed['class']=ShellRule
        installed['before']=before
        def bind(rule,x,u,g,details):
            if rule.name=='g5t512' and raw(x)==target and not audit:
                check(raw(g)==record['shell_gradient_raw_sha256'] and g.shape==x.shape==(639,),
                      'Different real endpoint gradient for the transfer check')
                # Fill only invariant material factors, once. The following full evaluation
                # uses the actual returned private/verified-compressed tiles on the saved x.
                # This is the only extra physical read; it precedes the first new Newton trial.
                if stats['enabled']:
                    for i,(chart,side,qnodes,_) in enumerate(st.schedule):
                        guard()
                        st._data(i,chart,side,qnodes)
                ue,ge,de=rule.stream.evaluate(x)
                differences={k:float(de[k]-details[k]) for k in ('membrane_J','bending_J','shell_J','min_area_ratio')}
                strains={k:float(v-details['quadrature_strain_extrema'][k]) for k,v in de['quadrature_strain_extrema'].items()}
                maxdiff=float(np.max(np.abs(ge-g)))
                passed=bool(np.allclose(ge,g,atol=2e-8,rtol=2e-7) and abs(ue-u)<2e-8 and
                            max(map(abs,differences.values()))<2e-8 and max(map(abs,strains.values()))<2e-8)
                audit.update(x_sha256=target,original_raw_g=raw(g),replayed_raw_g=raw(ge),dimension=len(g),
                    max_abs_delta_material_gradient=maxdiff,energy_delta_Nmm=float(ue-u),
                    material_scalar_delta=differences,quadrature_extrema_delta=strains,
                    accepted_array_tiles=stats.get('mapped_tiles',0),compressed_tiles=stats.get('compressed_tiles',0),
                    transfer_examples=stats.get('examples',[]),passed=passed)
                save(out/'real_gradient_transport_replay.json',audit)
                check(passed,'Full source gradient or potential changed in transport')
            return before(rule,x,u,g,details)
        ShellRule.bind_signed=bind
        return stats
    name='contact_source_fixed_tile_cache_4f20805d'
    previous=sys.modules.get(name)
    module=ModuleType(name)
    module.attach=for_current
    sys.modules[name]=module
    old_read,old_recover=core.read,core.recover
    core.read,core.recover=original.read,restore
    try:
        return core.run(a)
    except Exception as exc:
        save(out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc)[:500],trace=traceback.format_exc()[-2200:]))
        raise
    finally:
        core.read,core.recover=old_read,old_recover
        if installed:
            installed['class'].bind_signed=installed['before']
        if previous is None:
            del sys.modules[name]
        else:
            sys.modules[name]=previous


if __name__=='__main__':
    raise SystemExit(main())
