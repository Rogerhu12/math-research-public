"""Read the retained return-105 scientific work and the actual synchronous-frame delivery."""
import argparse
import json
from pathlib import Path

import contact_H040_return105_continue_with_the_verified_identical_synchronous_frame_4f20805d as worker
import read_H040_return105_actual_future_radius_policy_and_original_total_models_4f20805d as prior

HERE=Path(__file__).resolve()
WORKER=["scripts/contact_H040_return105_continue_with_the_verified_identical_synchronous_frame_4f20805d.py","92ff30a8977a450d9c481db1144af7ba5d00fde57b9853ba10dc6c55fae2876b"]
PRIOR=["scripts/read_H040_return105_actual_future_radius_policy_and_original_total_models_4f20805d.py","69a1e5bfda7ee448febe018e28608b76d38e6dca92092a2fb77449af6e45add0"]
COARSE_TERMINAL={"path":"results/runs/47452515898/extension-1-contact-H040-fixed-sync-return105-current-632-after-measured-Newton-budget/output/field/terminal.json","ref":"c743a8edbe26bfa804cedbe8be24911f1c68590b","bytes":25334,"sha256":"96b9eb480effdfffd3a1020c046b4ee398073a0c29360911ac356c16d7284f88","git_blob":"d5838b65cf403ea5a7f81d27005297c77e3e18c3"}
SCHEMA=prior.SCHEMA
check=prior.check


def entry():
    return [HERE.relative_to(worker.BASE).as_posix(),worker.parent.digest(HERE)]


def producer_class():
    check(Path(prior.__file__).resolve()==worker.parent.fixed(PRIOR),'Different original complete material reader')
    parent=worker.scoped(prior.producer_class,HERE=HERE,WORKER=WORKER,worker=worker,entry=entry)()
    class FrameProducer(parent):
        def opened(self,z,result):
            super().opened(z,result)
            access=worker.access
            self.report.update(fixed_frame_input_verified=False,fixed_frame_delivery=None)
            if access.DELIVERY not in z.namelist():return
            d,ref=self.doc(z,access.DELIVERY)
            cfg,manifest,docs,_=access.records()
            t=json.loads(access.native.exact_git_member(COARSE_TERMINAL)[0])
            coarse=access.signed(cfg['coarse_registration'])['parent']
            check(coarse['members']['field/terminal.json']==COARSE_TERMINAL['sha256'] and
                  t['stage']=='complete' and t['full_allowed']==632 and
                  self.report['actual_outer_marker']['record']['fixed_frame_source']==access.REQUEST,
                  'Different original accepted fixed source')
            check(d['schema']=='q151-H040-return105-identical-synchronous-frame-delivery-v1' and
                  d['entry']==access.REQUEST and d['historical_manifest']==cfg['old_manifest'] and
                  d['fixed_pointer']==cfg['history']['pointer'] and d['old_field_document']==docs['pointer']['state_sha256'] and
                  d['original_frame_inventory']==cfg['history']['frame'] and d['original_material_inventory']==cfg['history']['capture'] and
                  d['frame']=={k:docs['frame']['files'][k]['raw_sha256'] for k in ('A_sync','W_sync','H0')} and
                  d['material_arrays_verified']==84 and [d['donor'],d['accepted_coarse_source']]==access.originals(cfg) and
                  d['preserved_backup']==self.q['preserved_input'] and d['accepted_coarse_endpoint']==t['endpoint_sha256'] and
                  d['accepted_coarse_gradients']=={k:v['raw_sha256'] for k,v in t['gradient_arrays'].items()} and
                  d['original_fixed_shape']==[639] and d['original_coarse_d_shape']==[2] and
                  type(d['calls']) is int and d['calls']>0 and d['old_budget_zip_recovered'] is False and
                  d['old_field_and_gradient_arrays_reopened'] is False and d['new_material_integrations_in_delivery']==0,
                  'Different recorded frame delivery, native source or historical-field access')
            self.report.update(fixed_frame_input_verified=True,fixed_frame_delivery=dict(source=ref,record=d))

        def summary(self,ref):
            value=super().summary(ref)
            value.update(fixed_frame_input_verified=self.report.get('fixed_frame_input_verified',False),
                         fixed_frame_delivery=self.report.get('fixed_frame_delivery'))
            return value
    return FrameProducer


def run(a):
    return worker.scoped(prior.run,HERE=HERE,WORKER=WORKER,worker=worker,entry=entry,
                         producer_class=producer_class)(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
