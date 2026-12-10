"""Read all earlier return-105 science and verify separate new block proposals from stored endpoints."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path

import contact_H040_return105_use_positive_measured_blocks_after_the_619_archive_4f20805d as worker
import read_H040_return105_recovered_frame_and_original_material_models_4f20805d as frame_reader

HERE=Path(__file__).resolve()
WORKER=["scripts/contact_H040_return105_use_positive_measured_blocks_after_the_619_archive_4f20805d.py","cd07161edfae0a40fd461f54034a969c1180b15e5d0fc8293e95575ec51e7b09"]
FRAME_READER=["scripts/read_H040_return105_recovered_frame_and_original_material_models_4f20805d.py","7724adae3b4efd8d89bd2f8966a35d07f3b63d89f540aca005ebef8a8b5c5abd"]
method=worker.method
physical=frame_reader.prior.original.physical
np,raw=physical.np,physical.raw
check=worker.check
SCHEMA=frame_reader.SCHEMA


def entry():
    return [HERE.relative_to(worker.BASE).as_posix(),worker.parent.digest(HERE)]


def check_blocks(reader,z,result):
    names=set(z.namelist());prefix=physical.HISTORY
    accepted=result['persisted']['actual_updates']
    epoch=reader.context['block_epoch']
    with np.load(BytesIO(z.read('accepted_material_field.npz')),allow_pickle=False) as f:
        S=f['secant_s'].copy()
    check(S.shape==(len(accepted),650),'Different accepted step coordinates')
    directions={}
    for name in sorted(n for n in names if n.startswith(prefix) and n.endswith('/direction.npz')):
        d,a,ref=physical.bank(z,name,dict(x=(657,),d=(2,),gradient=(650,),delta=(650,)))
        i=d['i']
        check(name==prefix+str(i)+'/direction.npz' and i not in directions and 0<=i<=len(accepted),
              'Unregistered or repeated direction')
        directions[i]=d,a,ref
    records=[];models={};used=set()
    for name in sorted(n for n in names if n.startswith(prefix) and Path(n).name.startswith(method.MODEL)):
        data,ref=physical.blob(z,name)
        i=int(Path(name).parts[-2])
        check(71<=i<=len(accepted) and
              name==prefix+str(i)+'/'+method.MODEL+ref['sha256']+'.npz' and len(data)<5000000,
              'Different positive block record')
        with np.load(BytesIO(data),allow_pickle=False) as f:
            m=json.loads(f['metadata'].item())
            arrays={k:f[k].copy() for k in f.files if k!='metadata'}
        check(m['epoch']==epoch and m['owner']['i']==i and
              m['payload']=={k:raw(v) for k,v in arrays.items()},'Different actual model content')
        models[name]=m,arrays,ref
    trials=set()
    for i,(d,a,ref) in sorted(directions.items()):
        if d['mode']!=method.MODE:
            check('positive_block_model' not in d,'Old direction assigned a new block')
            continue
        base=prefix+str(i)+'/'
        check(i>=71 and not any(base+tag in names for tag in
              ('quality_direction.json',reader.proposal.DIRECTION,worker.RADIUS_DIRECTION)),
              'Another proposal predates this model')
        m,v,source=models[d['positive_block_model']['member']]
        check(d['positive_block_model']==source and raw(a['delta'])==raw(v['delta']) and
              raw(a['gradient'])==raw(v['gradient']),'Different archived vector or projected force')
        owner={k:d[k] for k in ('i','x','d','gradient','radius','operator','W','A','H0')}
        t=method.validate(np,raw,m,v,epoch,owner,d)
        used.add(source['member'])
        for k,j in enumerate(range(i-40,i)):
            left,u,lr=directions[j]
            right,w,rr=directions[j+1]
            row=accepted[j]
            step=row['alpha']*u['delta']
            y=w['gradient']-u['gradient']
            record=m['sources'][k]
            following=(dict(current_direction=True,i=i,x=d['x'],d=d['d'],gradient=d['gradient'])
                       if j+1==i else dict(current_direction=False,source=rr))
            check(raw(S[j])==raw(step)==raw(v['S'][k]) and raw(v['Y'][k])==raw(y) and
                  right['x']==row['x'] and record==dict(i=j,alpha=row['alpha'],accepted_x=row['x'],
                  d=row['d'],parent=lr,following=following,parent_gradient=raw(u['gradient']),
                  following_gradient=raw(w['gradient']),step=raw(step),total_difference=raw(y)),
                  'Different true coordinate step or TOTAL endpoints')
        committed=False
        for name in sorted(n for n in names if n.startswith(base+'decision_') and n.endswith('.json')):
            dec,_=reader.doc(z,name)
            alpha=dec['alpha']
            tag=base+method.TRIAL+float(alpha).hex()+'.json'
            trial,tref=reader.doc(z,tag)
            trials.add(tag)
            check(trial['i']==dec['i']==i and trial['alpha']==alpha and trial['x']==dec['x'] and
                  trial['d']==dec['d'] and dec['parent_x']==d['x'] and dec['delta']==d['delta'] and
                  trial['source']==source and trial['radius']==d['radius'] and dec['mode']==method.MODE and
                  trial['parent_Nmm']==dec['parent_Nmm'] and trial['trial_Nmm']==dec['measured_Nmm'] and
                  trial['accepted'] is dec['accepted'] and trial['slope_Nmm']<0 and
                  dec['armijo_work_Nmm']==1.e-4*alpha*trial['slope_Nmm'] and
                  dec['difference_Nmm']==trial['trial_Nmm']-trial['parent_Nmm'] and
                  (not trial['accepted'] or dec['difference_Nmm']<=dec['armijo_work_Nmm']),
                  'Different physical decision or predicted response used instead')
            scalar=reader.helper.scalar_model(alpha,trial['slope_Nmm'],t['curvature_Nmm'],
                                              trial['parent_Nmm'],trial['trial_Nmm'])
            check(scalar==trial['model'],'Different scalar trust-model feedback')
            applied=i<len(accepted) and all(accepted[i][k]==trial[k] for k in ('x','d','alpha'))
            if trial['next_radius'] is not None:
                norm=trial['step_norm']
                value,reason=reader.helper.quality_radius(reader.helper.policy(),method.MODE,
                                                          alpha,norm,d['radius'],scalar)
                check(trial['accepted'] is True and norm==t['norm'] and
                      (value,reason)==(trial['next_radius'],trial['reason']),
                      'Different actual radius feedback')
            if applied:
                next_radius=(directions[i+1][0]['radius'] if i+1 in directions else
                             result['persisted']['accepted_state_member']['radius'])
                check(not committed and trial['accepted'] is True and next_radius==trial['next_radius'],
                      'Missing or different accepted block radius')
                committed=True
        check(committed==(i<len(accepted)),'Missing true accepted update')
        records.append(dict(i=i,model=source,direction=ref,stored_steps=40,committed=committed,
                            predicted_gradient_inf=t['predicted_gradient_inf']))
    check(trials=={n for n in names if n.startswith(prefix) and Path(n).name.startswith(method.TRIAL)},
          'Unmatched trial')
    members=[models[n][2] for n in sorted(models)]
    before=reader.context['previous'].get('block_members',[])
    check(all(m in members for m in before),'A retained block model changed')
    return dict(block_epoch=epoch,block_verified=True,block_members=members,block_directions=records,
                unused_block_members=sorted(set(models)-used),physical_trial_count=len(trials),
                proposal_algorithm_changed=True,stored_shell_y_used_as_total=False,
                algorithm_reexecuted=False,stored_trust_equation_and_sources_checked=True)


def producer_class():
    check(worker.parent.fixed(FRAME_READER)==Path(frame_reader.__file__).resolve(),'Different base reader')
    parent=worker.scoped(frame_reader.producer_class,HERE=HERE,WORKER=WORKER,worker=worker,entry=entry)()
    class BlockProducer(parent):
        def records(self,z,marker,result):
            super().records(z,marker,result)
            self.report.update(check_blocks(self,z,result))

        def summary(self,ref):
            value=super().summary(ref)
            value.update(block_epoch=self.context['block_epoch'],block_verified=self.report.get('block_verified',False),
                         proposal_algorithm_changed=True)
            return value
    return BlockProducer


def run(a):
    return worker.scoped(frame_reader.prior.run,HERE=HERE,WORKER=WORKER,worker=worker,
                         entry=entry,producer_class=producer_class)(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
