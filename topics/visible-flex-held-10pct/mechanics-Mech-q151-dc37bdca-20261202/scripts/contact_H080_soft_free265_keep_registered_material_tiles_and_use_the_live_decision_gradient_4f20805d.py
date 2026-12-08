"""Continue a registered free-265 material batch with its original proposals and live Armijo gradient."""
import argparse
import json
import os
from pathlib import Path
import sys
import traceback
from unittest.mock import patch

import contact_H080_soft_free265_use_the_five_registered_proposals_at_the_current_projected_gradient_4f20805d as original

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA=original.SCHEMA
REQUEST_SCHEMA='q151-free265-preserved-material-and-live-decision-v1'
FOLDER=original.FOLDER
ORIGIN, RESTORED, STOP=original.ORIGIN, original.RESTORED, original.STOP
POINTS, PROOF=original.POINTS, original.PROOF
READER='scripts/read_H080_free265_preserved_shared_tiles_and_live_Armijo_source_4f20805d.py'
ORIGINAL_WORKER='700c8a46809a13a58d958be35681ee9bac552c6733607d4699ba9278d83e3b84'
ORIGINAL_PLAN='f916da282834139a752e883caf5e4fe1df3f08cd7d7ed2fa2d7d8687a318effb'
ORIGINAL_READER='9acb0ede57ec3bb2ed412834ae201712d36dd27280171c5d67916252d6ca50ae'
check, sha, signed, document=original.check,original.sha,original.signed,original.document
encoded, ref_for, inventory, put=original.encoded,original.ref_for,original.inventory,original.put
old_verify=original.verify_origin
old_origin=original.origin


def origin(ref):
    p=document(ref)
    check(p['schema']==REQUEST_SCHEMA and p['entry']==[HERE.relative_to(BASE).as_posix(),sha(HERE.read_bytes())] and
          p['epoch_worker']==[Path(original.__file__).resolve().relative_to(BASE).as_posix(),ORIGINAL_WORKER] and
          sha(signed(p['epoch_worker']))==ORIGINAL_WORKER and p['epoch_request'][1]==ORIGINAL_PLAN and
          p['prior_receipt'] and p['continued'],'Different measured resumed-group registration')
    return dict(schema=REQUEST_SCHEMA,entry=p['entry'],request=ref,epoch_worker=p['epoch_worker'],
                epoch_request=p['epoch_request'],inner_origin=old_origin(p['epoch_request']),
                prior_receipt=p['prior_receipt'],continued=p['continued'])


def verify_origin(mark,arc,ref,job):
    p=document(ref)
    if p['schema']==SCHEMA:
        return old_verify(mark,arc,ref,job)
    exe=mark['execution']
    check(mark['registration']==origin(ref) and job['script']==HERE.name and
          job['args']==['--plan','{task}/'+ref[0],'--plan-sha256',ref[1],'--cache','{cache}',
                        '--grid-dir','{grid}','--out','{out}'] and
          [exe['run_id'],exe['source_sha'],exe['case']]==[arc['run_id'],arc['source_commit'],job['name']] and
          arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-'+str(exe['attempt'])+'-'+exe['case'],
          'Different resumed-group physical job or origin')


def page(folder,member):
    name,size,sig=member
    check(Path(name).name==name and 0<size<100000,'Invalid received group page')
    path=folder/name
    body=path.read_bytes()
    check(len(body)==size and sha(body)==sig,'Different received group page')
    return json.loads(body)


def decision_owner(groups,point,gradient):
    matches=[dict(group=row['candidate'],decision=d['member'],candidate=d['candidate'],
                  parent=d['parent'],field=d['point'],trial_gradient=d['trial_gradient'])
             for row in groups for d in row['decisions']
             if d['accepted'] and d['point']==point and d['trial_gradient']==gradient]
    check(len(matches)==1,'Missing original accepted gradient producing the saved proposal owner')
    return matches[0]


class Epoch(original.Epoch):
    def __init__(self,a,ref):
        outer=document(ref)
        self.reg=origin(ref)
        super().__init__(a,outer['epoch_request'])
        # The old optimizer epoch identifies proposal creation, independently of this reader of retained work.
        self.ref,self.reg=ref,origin(ref)
        self.q=dict(self.q,entry=outer['entry'],continued=outer['continued'])
        self.outer=outer
        self.prior=document(outer['prior_receipt'])
        restore=document(outer['continued'])
        pri=self.prior
        path=BASE/outer['continued'][0]
        check(pri['archive_read_complete'] is True and pri['restore_coverage']['verified'] is True and
              pri['continued']==ref_for(path,(BASE/outer['prior_receipt'][0]).parent) and
              restore['schema']==SCHEMA+'/restore' and
              all(pri[k]==restore[k] for k in ('archive','producer_plan','producer_job','optimizer_epoch','inventory','receipt_generator')) and
              self.stable==pri['optimizer_epoch'] and pri['actual']['current'] and
              ((pri['receipt_generator']==[original.READER,ORIGINAL_READER]) or pri['receipt_generator'][0]==READER),
              'Different prior physical archive, field or verified restoration')
        signed(pri['receipt_generator'])
        folder=(BASE/outer['prior_receipt'][0]).parent
        self.groups=[page(folder,source) for source in pri['group_pages']]
        check(len(self.groups)==pri['group_count'],'Different number of archived groups')
        self.parent_point=pri['actual']['current']['point']
        selection=[row for row in self.groups if row['point']==self.parent_point]
        check(len(selection)<=1,'Duplicate archived current group')
        self.retained=selection[0] if selection else None
        self.active=None

    def restore(self,a,p):
        # Original full ZIP verification, inventory, member-copy and restoration proof remain intact.
        gen=self.prior['receipt_generator']
        with patch.object(original,'READER',gen[0]), patch.object(original,'verify_origin',verify_origin):
            return super().restore(a,p)

    def update(self,stage,**fields):
        item=self.active
        item['record'].update(stage=stage,**fields)
        put(item['audit'],item['record'])

    def group(self,folder,key,unpack,packed,x,d,state,raw):
        row=self.retained
        if not row or [key['progress_parent'],key['d']]!=row['point'] or not (row.get('source') or {}).get('cursor'):
            self.active=None
            return super().group(folder,key,unpack,packed)
        import numpy as np
        src=row['source']
        candidate=self.output/row['candidate'][0]
        group=candidate.parent
        check(ref_for(candidate,self.output)==row['candidate'] and group==
              folder/FOLDER/('joint_trials_'+key['progress_parent']),'Different saved proposal group')
        with np.load(candidate,allow_pickle=False) as f:
            saved=json.loads(f['metadata'].item())['identity']
        live=dict(key,optimizer_epoch=self.stable)
        # Record the actual two complete identities before testing any possible discrepancy.
        names=sorted(set(saved)|set(live))
        fields={n:dict(saved=saved.get(n),live=live.get(n),same=(n in live and n in saved and live[n]==saved[n]))
                for n in names}
        changed=[n for n in names if not fields[n]['same']]
        audit=group/'restart_sources'/('run_'+os.environ['GITHUB_RUN_ID']+'_'+os.environ['GITHUB_RUN_ATTEMPT']+'.json')
        self.active=dict(group=group,audit=audit,live=live,
            record=dict(schema=REQUEST_SCHEMA+'/comparison',request=self.ref,prior_receipt=self.outer['prior_receipt'],
                        previous_archive=self.prior['archive'],candidate=row['candidate'],points_member=row['points_member'],
                        previous_cursor=src['cursor'],previous_done=src['done'],total=src['total'],
                        saved_identity=saved,live_identity=live,fields=fields,different_fields=changed,
                        decision_gradient_source=None,material_owner_checked=False))
        self.update('compared original proposal and actual current field')
        check(set(saved)==set(live)=={'helper','progress_parent','d','operator','g','energy_Nmm','W','source','search','optimizer_epoch'} and
              not (set(changed)-{'g'}),'Different resumed source identity: '+', '.join(changed))
        root=decision_owner(self.groups,row['point'],saved['g'])
        check(saved['g']==row['parent_gradient']==src['projected_gradient_sha256'] and
              root['field']==row['point'] and [raw(x),raw(d)]==row['point'] and
              raw(state[1])==live['g'] and state[1].shape==(3023,) and np.isfinite(state[1]).all() and
              (state[2]['x_sha256'],state[2]['d_sha256'],state[2]['source_rule'],state[2]['operator_identity'])==
              (*row['point'],'g5t4096',live['operator']),'Different accepted source for the archived or live gradient')
        vectors,meta=unpack(candidate,saved)
        check(meta['payload']==row['original_payload'] and vectors['parents'].tolist()==src['trial_parents'] and
              vectors['vectors'].shape==(src['trial_count'],3023) and np.isfinite(vectors['vectors']).all(),
              'Different saved proposal vectors or parent indices')
        # The original accumulator belongs to these coordinates and rule. Its group identity stays unchanged.
        cpath=self.output/src['cursor'][0]
        check(ref_for(cpath,self.output)==src['cursor'] and cpath==group/'actual_tiles.npz',
              'Different original partial material array member')
        with np.load(cpath,allow_pickle=False) as f:
            key_material=json.loads(f['metadata'].item())['identity']
        array,m=unpack(cpath,key_material)
        check(key_material['group']==saved and key_material['source']==src['rule'] and
              key_material['state_sha256']==[pt[0] for pt in row['points']] and
              key_material['scalar']==self.q['source_kernel'][1] and
              key_material['schedule_length']==src['total'] and key_material['material_rows_per_tile']==src['material_rows_per_tile'] and
              m['done']==src['done'] and m['payload']==src['accumulator_sha256'] and set(array)=={'G','U','area','lo','hi','valid'},
              'Different signed coordinates, material rule, schedule, cursor or accumulator')
        gpath=audit.with_suffix('.npz')
        gpath.parent.mkdir(parents=True,exist_ok=True)
        tmp=gpath.with_suffix('.tmp')
        with tmp.open('wb') as f:
            np.savez_compressed(f,gradient=state[1],metadata=np.array(json.dumps(dict(
                 field=row['point'],operator=live['operator'],payload=dict(gradient=live['g'])))))
        tmp.replace(gpath)
        self.update('verified original candidate and partial arrays',original_accepted_gradient=root,
                    decision_gradient_source=ref_for(gpath,self.output),actual_parent=state[2],
                    accumulator_identity=key_material,accumulator_payload=m['payload'])
        return saved,group

    def points(self,key,group,points,raw,state,d):
        if self.active is None or self.active['group']!=group:
            return super().points(key,group,points,raw,state,d)
        row=self.retained
        path=group/POINTS
        check(ref_for(path,self.output)==row['points_member'],'Different original candidate-coordinate registration')
        registered=json.loads(path.read_bytes())
        actual=[[raw(px),raw(pd)] for px,pd in points]
        self.update('compared reconstructed trial coordinates',actual_points=actual)
        check(registered['identity']==key and registered['points']==row['points']==actual and
              registered['base_travel']==d.tolist() and raw(d)==key['d'] and
              state[2]['x_sha256']==key['progress_parent'] and
              self.active['record']['accumulator_identity']['state_sha256']==[pair[0] for pair in actual],
              'Different actual trial coordinates or saved material point owner')
        self.update('using original material cursor with live decision gradient',material_owner_checked=True)

    def decision(self,group,j,parent,base,point,v,energy,ob,slope,accepted,raw,g,finite):
        if self.active is None or self.active['group']!=group:
            return super().decision(group,j,parent,base,point,v,energy,ob,slope,accepted,raw,g,finite)
        fp=group/('decision_'+str(j)+'.json')
        check(self.active['record']['material_owner_checked'], 'Missing registered material-point match')
        if parent<0:
            check(raw(base[1])==self.active['live']['g'],'Decision did not use its live parent gradient')
        extra=dict(proposal_parent_gradient=self.retained['parent_gradient'],
                   restart_source=ref_for(self.active['audit'],self.output))
        if fp.exists():
            # An interruption after an original decision must never rewrite that signed observation.
            old=json.loads(fp.read_bytes())
            check(old.get('candidate')==j and old.get('parent')==parent and old.get('point')==[raw(point[0]),raw(point[1])] and
                  old.get('trial_gradient')==raw(g) and old.get('parent_gradient')==raw(base[1]) and
                  old.get('base_Nmm')==float(base[0]) and old.get('trial_Nmm')==float(energy) and
                  old.get('slope_Nmm')==slope and old.get('accepted') is bool(accepted),
                  'Different already signed decision at this restored point')
            return
        def write_with_source(path,doc,immutable=False):
            check(path==fp,'Different original decision destination')
            return put(path,dict(doc,**extra),immutable=immutable)
        with patch.object(original,'put',write_with_source):
            return super().decision(group,j,parent,base,point,v,energy,ob,slope,accepted,raw,g,finite)

    def rewrite(self,fn):
        body=super().rewrite(fn)
        before='key,group=epoch.group(folder,key,unpack,packed)'
        check(body.count(before)==1,'Different original group entry')
        return body.replace(before,'key,group=epoch.group(folder,key,unpack,packed,x,d,state,raw)')


if __name__=='__main__':
    if any(os.environ.get(k)!=v for k,v in original.DISPATCH.items()):
        env=dict(os.environ,**original.DISPATCH)
        os.execve(sys.executable,[sys.executable,str(HERE),*sys.argv[1:]],env)
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    try:
        ref=[args.plan.resolve().relative_to(BASE).as_posix(),args.plan_sha256]
        raise SystemExit(Epoch(args,ref).run())
    except Exception as exc:
        put(args.out/STOP,dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
