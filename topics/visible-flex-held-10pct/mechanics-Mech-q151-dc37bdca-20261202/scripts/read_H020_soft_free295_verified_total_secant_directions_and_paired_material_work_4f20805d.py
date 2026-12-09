"""Read measured H020 total-force secants and the original paired-work results."""
import argparse
from functools import partial
import inspect
import math
from pathlib import Path
import re
from textwrap import dedent
from types import FunctionType

import contact_H020_soft_free295_new_directions_from_verified_accepted_and_rejected_total_secants_4f20805d as adapter
import read_H020_soft_free295_saved_candidates_and_live_decision_gradients_4f20805d as original

HERE=Path(__file__).resolve()
ORIGINAL=['scripts/read_H020_soft_free295_saved_candidates_and_live_decision_gradients_4f20805d.py',
          '2eabcb539fdf2ecced73210e0e234046c79e945548d7bafb9407d4b0117ab94c']
check=adapter.check
rays=adapter.rays


class MeasuredRayAudit:
    def __init__(self, physical, plan, legacy, previous, namespace, destination, creator):
        self.p, self.q, self.legacy = physical, plan, legacy
        self.namespace, self.destination, self.creator = namespace, destination, creator
        prior=previous.get('measured_ray_evidence', {})
        self.prior={m[0]:m for m in prior.get('members', [])}
        self.previous_uses=set()
        for row in previous['paired_search']:
            choice=row.get('choice',{}).get('stored',{})
            if choice.get('mode') in (rays.MODE,rays.FALLBACK):
                self.previous_uses.add(choice['inputs'][0])
            for trial in row['trials']:
                for item in trial.get('decisions',[]):
                    attachment=item['observation'].get('measured_ray_trial_total')
                    if attachment:
                        self.previous_uses.add(attachment[0])
        self.uses=set()
        self.inventory={}
        self.observations={}
        self.raw=legacy.prior.raw

    def npz(self, book, item):
        meta,values,hashes,actual=self.legacy.array_file(book,item[0])
        check(actual==item,'Different measured-ray archive member '+item[0])
        return meta,values,hashes

    def doc(self, book, item):
        value,actual=book.doc(item[0])
        check(actual==item,'Different original measured-ray record '+item[0])
        return value

    def attachment(self, book, item, folder, i):
        meta,values,hashes=self.npz(book,item)
        owner=meta['owner']
        check(item[0]==folder+'/%03d_%s.npz'%(i,item[2]) and owner['iteration']==i and i>11 and
              owner['producer']==self.p['entry'] and all(rays.field_vector(a,1931) for a in values.values()),
              'Different measured-ray content address, dimension or producer')
        if item[0] in self.prior:
            check(item==self.prior[item[0]],'Changed inherited measured-ray attachment')
        else:
            check(owner['creator']==self.creator,'Different measured-ray execution')
        self.inventory[item[0]]=item
        return owner,values,hashes

    def rejected(self, book, i, accepted, delta, source, samples, frame):
        n=source['index']
        parent,endpoint=samples['parent_'+str(i)],samples['endpoint_'+str(i)]
        rec=self.doc(book,source['decision'])
        result=self.doc(book,source['selection'])
        dm,dv,dh=self.npz(book,source['direction'])
        pm,points,_=self.npz(book,source['points'])
        wm,work,_=self.npz(book,source['work'])
        sm,standard,_=self.npz(book,source['standard'])
        expected=self.namespace+'/%d/'%i
        group=Path(source['points'][0]).parent.as_posix()+'/'
        anchor=pm['owner']
        check(group.startswith(expected) and source['direction'][0]==expected+'direction.npz' and
              source['points'][0]==group+'points.npz' and source['decision'][0]==group+'decision_%d.json'%n and
              source['selection'][0]==group+'selection_result.json' and result['points_member']==source['points'] and
              result['native_work']==source['work'] and result['completed_material_group']==source['standard'] and
              result['selected_index'] is None and n in (0,1) and
              sum(c['index']==n and c['observation']==rec for c in result['candidates'])==1 and
              rec['accepted'] is False and rec['selected'] is False and rec['armijo_eligible'] is False and
              rec['selection_criteria']['projected_finite'] is True,'Unverified completed rejected trial')
        key=anchor['trial']
        check(anchor['parent']==dm['owner'] and dm['owner']['iteration']==i and
              dm['owner']['frame']==frame==key['frame'] and key['parent']==accepted['parent'] and
              key['direction']==dh['delta']==self.raw(delta) and
              key['points'][n]==source['endpoint']==[rec['x'],rec['d']] and
              [self.raw(points['x'+str(n)]),self.raw(points['d'+str(n)])]==key['points'][n] and
              [rec['parent_x'],rec['parent_d']]==accepted['parent'] and
              source['alpha']==key['alphas'][n]==rec['alpha'] and
              source['original_parent_slope']==rec['slope_Nmm'] and
              source['original_endpoint_slope']==rec['directional_derivative_Nmm'],
              'Different rejected search direction, parent or endpoint')
        check(wm['identity']['paired']==anchor and wm['identity']['group']==key and
              sm['identity']=={k:v for k,v in wm['identity'].items() if k!='paired'} and
              wm['done']==sm['done']==wm['identity']['schedule_length']==2218 and bool(work['valid'][n]) and
              work['G'].shape==standard['G'].shape==(2,1935) and self.raw(work['G'])==self.raw(standard['G']) and
              self.raw(work['G'][n])==rec['shell_gradient_sha256']==source['shell_hash'],
              'Different registered complete material gradients')
        parent_meta,parent_values,parent_hashes=self.npz(book,source['parent_gradient'])
        if rec.get('decision_gradient_binding'):
            check(source['parent_gradient']==rec['decision_gradient_binding'] and
                  parent_meta['owner']['candidate_direction']==source['direction'] and
                  parent_meta['owner']['live_owner']['projected']==source['parent_total']==
                  rec['decision_parent_projected_sha256'],'Different live rejection parent')
        else:
            choice,_=book.doc(expected+'choice.json')
            check(choice['inputs']==source['parent_gradient'] and
                  choice['projected_sha256']==dm['owner']['projected']==source['parent_total'] and
                  parent_meta['owner']['frame']==frame and parent_meta['owner']['parent']==accepted['parent'] and
                  parent_hashes['delta']==dh['delta'],'Different recorded rejection parent')
        attached=rec.get('measured_ray_trial_total') or rec.get('decision_trial_gradient')
        check(attached==source['endpoint_attachment'] and source['parent_total']==parent_hashes['g']==
              self.raw(parent) and source['trial_total']==rec['projected_sha256']==self.raw(endpoint),
              'Different signed total-force arrays for the rejected trial')
        if attached:
            em,_,eh=self.npz(book,attached)
            check(em['owner']['iteration']==i and em['owner']['point']==source['endpoint'] and
                  em['owner']['alpha']==source['alpha'] and em['owner']['projected']==eh['g']==source['trial_total'] and
                  source['delivery']=='signed total-gradient array',
                  'Different recorded rejected endpoint total')
        else:
            check(source['delivery']=='saved shell gradient with the original live contact and spring projection',
                  'Different rejected endpoint calculation source')
        return source['alpha']*delta,endpoint-parent

    def samples(self, book, i, history, values, accepted, owner):
        # The acknowledged original acceptance and two material endpoints remain the scientific records.
        moves=[self.doc(book,r['record']) for r in accepted[:i]]
        wanted=rays.recent(moves)
        check([j for j,_ in wanted]==[item['iteration'] for item in history],
              'Different eight-ray selection or history order')
        payload={'g','delta'}
        for (j,move),item in zip(wanted,history,strict=True):
            key=move['group_key']
            check(item['parent']==move['parent'] and item['delta']==key['direction'],
                  'Different signed parent-direction ray')
            if item['action']=='skip':
                check(isinstance(item['reason'],str),'Missing skipped-pair reason')
                continue
            source=item['source']
            check(item['action']=='considered' and key['frame']==owner['frame'] and
                  move['source']=='g5t4096' and move['operator']==key['frame']['operator'],
                  'Different secant frame or source')
            vm,vector,vhash=self.npz(book,accepted[j]['vector'])
            check(vm['identity']==move['step_key'] and vhash['delta']==item['delta'] and
                  all(rays.field_vector(vector[k],1931) for k in ('s','y','delta')),
                  'Different original physical direction and step vector')
            if source['kind']=='complete rejected trial':
                s,y=self.rejected(book,j,move,vector['delta'],source,values,owner['frame'])
                payload.update(('parent_'+str(j),'endpoint_'+str(j)))
            else:
                check(source['kind']=='accepted' and source['step_key']==vm['identity'] and
                      source['vector']==accepted[j]['vector'] and source['endpoint']==move['endpoint'] and
                      source['alpha']==move['group_alphas'][move['index']] and
                      self.raw(source['alpha']*vector['delta'])==vhash['s'],
                      'Different accepted total secant')
                s,y=vector['s'],vector['y']
            check(self.raw(s)==item['s'] and self.raw(y)==item['y'],'Different signed s or total y')
            method=item['method']
            if method in ('BFGS','positive rank-one'):
                sy,sbs,limit=item['sTy'],item['sBs'],item['threshold']
                check(all(math.isfinite(v) for v in (sy,sbs,limit)) and sy>limit>=0 and
                      ((sbs>0)==(method=='BFGS')),'Different recorded model update')
            else:
                check(method in ('skip insufficient positive measured curvature',
                                 'skip unusable rank-one denominator','skip nonfinite update'),
                      'Unknown recorded model update')
        check(set(values)==payload,'Unexpected or missing measured-ray model vectors')

    def choice(self, book, row, choice, accepted):
        i=row['iteration']
        item=choice['inputs']
        owner,values,hashes=self.attachment(book,item,rays.MODEL_DIR,i)
        check(owner['schema']=='q151-H020-measured-total-ray-model-v1' and owner['policy']==rays.POLICY and
              owner['implementation']==choice['policy']==self.p['ray_implementation'] and
              owner['boundary']==choice['source']==self.p['ray_boundary'] and
              choice['producer']==self.p['entry'] and choice['epoch']==self.namespace and choice['radius']==2 and
              choice['original_direction']==self.p['full_direction'] and choice['new_material_integrations']==0,
              'Different measured-ray proposal source')
        dm,_,dh=self.npz(book,row['direction'])
        parent=dm['owner']
        check(parent['parent']==owner['parent']==row['parent'] and parent['frame']==owner['frame'] and
              parent['projected']==owner['projected']==hashes['g']==choice['projected_sha256'] and
              row['delta']==choice['delta']==hashes['delta']==dh['delta'] and
              all(re.fullmatch(r'[0-9a-f]{64}',owner[k]) and owner[k]==choice[k]
                  for k in ('base_matrix_sha256','matrix_sha256')) and
              math.isfinite(choice['actual_slope_Nmm']) and choice['actual_slope_Nmm']<0 and
              math.isfinite(choice['actual_direction_norm']) and choice['actual_direction_norm']>0,
              'Different measured direction or matrix record')
        check((choice['mode']==rays.MODE and choice['numerical_fallback'] is None and
               isinstance(choice['shift'],(int,float)) and math.isfinite(choice['shift']) and choice['shift']>=0)
              or (choice['mode']==rays.FALLBACK and choice['shift'] is None and
                  isinstance(choice['numerical_fallback'],dict)),'Different original direction solve result')
        self.samples(book,i,owner['history'],values,accepted,owner)
        updates=[]
        for pair in owner['history']:
            source=pair.get('source',{})
            record={k:pair[k] for k in ('iteration','delta','action','method','reason','s','y',
                                        'sTy','sBs','threshold','rank_one_denominator') if k in pair}
            record.update({k:source[k] for k in ('kind','alpha','endpoint','parent_total','trial_total') if k in source})
            updates.append(record)
        self.observations[item[0]]=dict(iteration=i,model=item,updates=updates)
        self.uses.add(item[0])

    def finish(self, book, out):
        for row in out['paired_search']:
            choice=row.get('choice',{}).get('stored',{})
            for trial in row['trials']:
                for item in trial.get('decisions',[]):
                    rec=item['observation']
                    attachment=rec.get('measured_ray_trial_total')
                    if attachment:
                        owner,values,h=self.attachment(book,attachment,rays.TOTAL_DIR,row['iteration'])
                        check(set(values)=={'g'} and owner['kind']=='actual measured trial total' and
                              rec['accepted'] is False and owner['alpha']==rec['alpha'] and
                              owner['point']==[rec['x'],rec['d']] and owner['choice']==choice['inputs'] and
                              h['g']==owner['projected']==rec['projected_sha256'],
                              'Different recorded rejected endpoint total')
                        self.uses.add(attachment[0])
        for name in sorted(book.names):
            for directory in (rays.MODEL_DIR,rays.TOTAL_DIR):
                if not name.startswith(directory+'/') or name in self.inventory:
                    continue
                match=re.fullmatch(re.escape(directory)+r'/(\d+)_([0-9a-f]{64})\.npz',name)
                check(match is not None,'Unexpected measured-ray evidence name')
                _,item=book.read(name)
                owner,values,_=self.attachment(book,item,directory,int(match[1]))
                check(('delta' in values and owner.get('policy')==rays.POLICY) if directory==rays.MODEL_DIR
                      else set(values)=={'g'} and owner.get('kind')=='actual measured trial total',
                      'Different uncommitted measured-ray attachment')
        check(all(self.inventory.get(n)==v for n,v in self.prior.items()) and self.previous_uses<=self.uses,
              'Inherited measured-ray inputs changed or lost their committed references')
        members=[self.inventory[n] for n in sorted(self.inventory)]
        out['measured_ray_evidence']=dict(rays.write_pages(self.destination,members,self.observations),
              linked_members=len(self.uses),uncommitted_members=len(members)-len(self.uses),
              stored_total_endpoints_checked=True,extra_material_integrations=0,
              matrix_check='Actual producer hashes and signed update observations; no matrix reassembly or dot-product replay')



def original_choice():
    method=original.DirectionAudit.choice
    body=dedent(inspect.getsource(method))
    before="choice['producer'] == self.p['entry']"
    check(body.count(before)==1,'Changed original full-direction producer check')
    scope=dict(method.__globals__,adapter=adapter)
    exec(compile(body.replace(before,"choice['producer'] == adapter.ORIGINAL_MODEL_OWNER"),
                 str(HERE)+'::original_full_direction','exec'),scope)
    return scope['choice']


class DirectionAudit(original.DirectionAudit):
    def __init__(self,q,p,inner,core,c,previous,destination,retained_choice):
        method=original.DirectionAudit.__init__
        initialize=FunctionType(method.__code__,dict(method.__globals__,adapter=adapter),
                                method.__name__,method.__defaults__,method.__closure__)
        initialize(self,q,p,inner,core,c,previous)
        self.retained_choice=retained_choice
        self.rays=MeasuredRayAudit(p,q,c['legacy'],previous,inner.EPOCH,destination,self.creator)

    def choice(self,book,row,choice,c,accepted):
        if choice.get('mode') not in (rays.MODE,rays.FALLBACK):
            return self.retained_choice(self,book,row,choice,c,accepted)
        self.rays.choice(book,row,choice,accepted)
        for trial in row['trials']:
            for item in trial.get('decisions',[]):
                rec=item['observation']
                if rec.get('decision_gradient_binding'):
                    self.decision_gradients.decision(book,row,trial,rec)
                else:
                    check(rec['slope_Nmm']==choice['actual_slope_Nmm'],
                          'Different actual slope on the stored measured direction')

    def finish(self,book,out):
        super().finish(book,out)
        self.rays.finish(book,out)


def run(a):
    check(Path(original.__file__).resolve()==adapter.local(ORIGINAL),
          'Different original paired-work and decision-gradient reader')
    method=original.run
    audit=partial(DirectionAudit,destination=a.out,retained_choice=original_choice())
    scope=dict(method.__globals__,HERE=HERE,adapter=adapter,DirectionAudit=audit)
    read=FunctionType(method.__code__,scope,method.__name__,method.__defaults__,method.__closure__)
    read(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
