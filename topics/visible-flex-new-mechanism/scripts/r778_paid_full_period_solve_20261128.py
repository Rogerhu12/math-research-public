"""Continue the naturally completed R773 height. Save every new physical sample and full QR factor."""
import argparse
from collections import Counter
import hashlib
import json
import os
import shutil
from pathlib import Path
import time
import numpy as np
import scipy
from r689_continuous_native_field_balls_20261128 import public_only
from r669_true_finite_tilt_reach_continuation_20261128 import trust_step
from r728_closed_spinor_continuation_20261128 import PaidPause,PaidBook
from r745_completed_source_and_paid_units import Donor
from r773_paid_full_height_solve_20261128 import dump,source,hard,strict
from r773_true_double_valley_height_space import Space
from r778_all_gram_three_period_observer import PeriodField


def signature(x):
    return hashlib.sha256(np.ascontiguousarray(x,dtype='<f8').tobytes()).hexdigest()


class Book(PaidBook):
    def __init__(self,req,opt,limit,elapsed,counts,directory):
        self.hashlib,self.os,self.elapsed,self.counts=hashlib,os,elapsed,counts
        self.limit,self.reserve=limit,opt['reserve_seconds']
        self.root=Path(os.environ['RUNNER_TEMP'])/'r778-paid';self.root.mkdir(exist_ok=True)
        self.ledger_file=self.root/'ledger.json'
        original=req['completed_sources']['r773']
        raw=(directory/'ledger.json').read_bytes();literal=(directory/'final.json').read_bytes()
        if (hashlib.sha256(raw).hexdigest()!=original['ledger_sha256'] or
                hashlib.sha256(literal).hexdigest()!=original['literal_sha256']):
            raise ValueError('Wrong paid original terminal or ledger.')
        self.parent=Donor(directory,json.loads(raw));self.terminal=json.loads(literal)
        if self.terminal['fingerprint']!=self.parent.ledger['fingerprint'] or self.terminal.get('kind')!='terminal':
            raise ValueError('Expected a naturally completed R773 field.')
        if signature(self.terminal['x'])!=original['parameters_sha256'] or len(self.terminal['x'])!=501:
            raise ValueError('The 501 actual accepted parameters changed.')
        self.parent_keys=set()
        semantic=dict(schema='r778-three-latitude-periods-v2',sources=req['source_sha256'],parameters=opt,
                      originals=req['completed_sources'],runtime=[np.__version__,scipy.__version__])
        identity=hashlib.sha256(dump(semantic)).hexdigest()
        if self.ledger_file.exists():
            self.ledger=json.loads(self.ledger_file.read_bytes())
            if self.ledger['fingerprint']!=identity:raise ValueError('Genuine material/representation or solver changed.')
            counts.update(self.ledger['counts'])
        else:
            self.ledger=dict(fingerprint=identity,semantic=semantic,kept={},retired={},counts={},unit_max_seconds={},
                             runs=[],cumulative_seconds=0.,latest_state=None,pending=None,context={},
                             original_counts=self.parent.ledger['counts'],original_seconds=self.parent.ledger['cumulative_seconds'])
        self.prior_seconds=self.ledger['cumulative_seconds']
        self.ledger['runs'].append([os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_SHA']])
        (self.root/'original-final.json').write_bytes(literal)
        self.flush()
    def once(self,key,unit,fn):
        if (key.startswith(('prepared_','deep_modes_','native_')) or key=='genuine_R745_original_source_and_common_seed') and self.parent.has(key):
            self.parent_keys.add(key)
            return self.parent.load(key)
        return super().once(key,unit,fn)
    def native(self,key,fn):
        def compute():
            value=fn();self.counts['new_native_source_units']+=1
            return dict(key=key,value=value)
        row=self.once('native_'+hashlib.sha256(key.encode()).hexdigest(),'native',compute)
        if row['key']!=key:raise ValueError('Original native key/data disagree.')
        return row['value']
    def retire_accepted_model(self,prefix):
        return


def observe(field,x,target,options,detail=True,existing=None):
    try:
        state=field.read(x,detail,existing=existing)
    except (FloatingPointError,np.linalg.LinAlgError) as exc:
        return dict(ok=False,error=str(exc))
    # sin(theta) is a physical cap pose. The two independent native amplitudes
    # are design variables and both are measured at their original material cut.
    residual=options['tilt_weight']*(np.sin(x[0])-target)
    if detail:
        state['rows']=np.r_[state['rows'],residual]
        state['norm']=float(np.linalg.norm(state['rows']))
        state['read']['local_norm']=state['norm'];state['read']['target_sin_theta']=target
        state['read']['real_pose_error']=float(np.sin(x[0])-target)
        state.update(ok=True)
    else:
        rows,branch=state
        state=dict(ok=True,rows=np.r_[rows,residual],branch=branch)
    return state


def sampled_pass(st,opt):
    return (st['ok'] and strict(st['read'],opt) and
            max(st['read']['three_period_peaks'])<=opt['period_goal'] and
            abs(st['read']['real_pose_error'])<=opt['pose_goal'])


def paid_side(book,key,field,x,target,opt,base_rows,kind):
    if book.has(key):return book.load(key)
    estimate=base_rows.nbytes+x.nbytes+16384
    if shutil.disk_usage(book.root).free<estimate+opt['checkpoint_free_reserve_bytes']:
        book.ledger['pending']=dict(key=key,unit=kind,reason='full_actual_side_storage',required_bytes=estimate)
        book.flush()
        raise PaidPause(key)
    def compute():
        z=observe(field,x,target,opt,False)
        z.update(parameters=x,parameter_sha=signature(x),target_sin=target)
        book.counts[kind+'_evaluated']+=1
        return z
    return book.once(key,kind,compute)


def model(book,tag,x,active,scale,work,field,target,opt):
    n=len(active);rows=len(work['rows']);width=opt['column_block'];keys=[]
    if book.has(tag+'_svd'):return book.load(tag+'_svd')
    for lo in range(0,n,width):
        hi=min(lo+width,n);key=tag+f'_col_{lo}_{hi}';keys.append(key)
        def column_block():
            out=np.empty((rows,hi-lo));chosen=[]
            for j in range(lo,hi):
                def one_column():
                    for hi_step,h in enumerate(opt['column_steps']):
                        plus=x.copy();minus=x.copy()
                        plus[active[j]]+=h*scale[j];minus[active[j]]-=h*scale[j]
                        prefix=tag+f'_c{j}_h{hi_step}'
                        p=paid_side(book,prefix+'_p',field,plus,target,opt,work['rows'],'column_side')
                        q=paid_side(book,prefix+'_m',field,minus,target,opt,work['rows'],'column_side')
                        if not (p['ok'] and q['ok'] and p['branch']==q['branch']==work['branch']):continue
                        book.counts['new_full_physical_columns']+=1
                        return dict(ok=True,column=int(active[j]),step=h,values=(p['rows']-q['rows'])/(2*h))
                    return dict(ok=False,column=int(active[j]),reason='two-sided local branch or reference switch changed')
                saved=book.once(tag+f'_completed_col{j}','single_column',one_column)
                if not saved['ok']:
                    return dict(ok=False,column=saved['column'],accepted_steps=chosen,completed_columns=out[:,:j-lo].copy(),
                                reason=saved['reason'])
                out[:,j-lo]=saved['values'];chosen.append(saved['step'])
            return dict(ok=True,values=out,accepted_steps=chosen)
        z=book.once(key,'columns',column_block)
        if not z['ok']:return dict(ok=False,column=z['column'],reason=z['reason'])
    def joint():
        book.counts['complete_new_J']+=1
        return dict(rows=rows,active=active,scales=scale,branch=work['branch'])
    book.once(tag+'_J','metadata',joint)
    leaves=[]
    for i in range(0,rows,opt['row_chunk']):
        end=min(i+opt['row_chunk'],rows);key=tag+f'_leaf_{i}_{end}';leaves.append(key)
        def leaf():
            h=np.empty((end-i,n+1));h[:,-1]=work['rows'][i:end]
            for off,name in enumerate(keys):
                a=off*width;b=min(a+width,n)
                h[:,a:b]=book.load(name)['values'][i:end]
            book.counts['all_column_QR_leaves']+=1
            return np.linalg.qr(h,mode='r')
        book.once(key,'tsqr_leaf',leaf)
    while len(leaves)>1:
        nxt=[]
        for i in range(0,len(leaves),2):
            if i+1==len(leaves):nxt.append(leaves[i]);continue
            left,right=leaves[i:i+2];key=tag+'_merge_'+hashlib.sha256((left+'|'+right).encode()).hexdigest()[:16]
            book.once(key,'tsqr_merge',lambda:np.linalg.qr(np.vstack((book.load(left),book.load(right))),mode='r'))
            nxt.append(key)
        leaves=nxt
    def root():
        R=book.load(leaves[0]);A=R[:n,:n];rhs=R[:n,-1]
        u,s,vt=np.linalg.svd(A,full_matrices=False)
        if len(s)!=n or not np.isfinite(s).all():raise ArithmeticError('Incomplete singular system.')
        book.counts['complete_new_SVD']+=1
        return dict(ok=True,R=A,rhs=rhs,s=s,vt=vt,force=-(u.T@rhs),least=max(1e-22,s[0]**2*1e-14))
    return book.once(tag+'_svd','qr',root)


def independent(book,field,x,active,scale,target,opt,work,tag,m):
    v=np.cos(.903*np.arange(len(active))+1);v/=np.linalg.norm(v)
    def expected_direction():
        expected=np.zeros_like(work['rows']);W=opt['column_block']
        for lo in range(0,len(active),W):
            hi=min(lo+W,len(active));expected+=book.load(tag+f'_col_{lo}_{hi}')['values']@v[lo:hi]
        return dict(expected=expected,direction=v,active=active,scales=scale,base_parameters=x,
                    base_parameter_sha=signature(x),base_branch=work['branch'])
    expected=book.once(tag+'_direction_full_Jd','direction_Jd',expected_direction)['expected']
    gaps=[]
    for i,h in enumerate(opt['direction_steps']):
        a=x.copy();b=x.copy();a[active]+=h*scale*v;b[active]-=h*scale*v
        plus=paid_side(book,tag+f'_dir{i}_p',field,a,target,opt,work['rows'],'full_direction_side')
        minus=paid_side(book,tag+f'_dir{i}_m',field,b,target,opt,work['rows'],'full_direction_side')
        if not (plus['ok'] and minus['ok'] and plus['branch']==minus['branch']==work['branch']):gaps.append(None);continue
        delta=(plus['rows']-minus['rows'])/(2*h)
        gaps.append(float(np.linalg.norm(delta-expected)/max(1e-16,np.linalg.norm(expected))))
    return gaps


def iterate(book,tag,x,active,scale,states,fs,target,opt,trust,check):
    header=tag+'_header';book.once(header,'metadata',lambda:dict(x=x,active=active,trust=trust,target=target))
    book.checkpoint_state(header,trust=trust)
    m=model(book,tag,x,active,scale,states[0],fs[0],target,opt)
    if not m['ok']:return dict(ok=False,reason=m['reason'],trust=trust)
    if check:
        gaps=book.once(tag+'_direction','fd',lambda:independent(book,fs[0],x,active,scale,target,opt,states[0],tag,m))
        finite=[q for q in gaps if q is not None]
        if not finite or min(finite)>opt['fd_tolerance']:
            return dict(ok=False,reason='independent_full_direction_unclosed',gaps=gaps,trust=trust)
    for i in range(opt['trials']):
        radius=trust*.45**i
        def proposal():
            dx,_,mu=trust_step(m['s'],m['vt'],m['force'],radius,m['least']);y=x.copy();y[active]+=scale*dx
            p=m['R']@dx
            return dict(y=y,actual_delta=y-x,lambda_value=mu,predicted=float(-2*m['rhs']@p-p@p))
        p=book.once(tag+f'_proposal{i}','proposal',proposal);seen=[]
        if not p['predicted']>0:continue
        for j in range(2):
            def trial():
                obs=observe(fs[j],p['y'],target,opt);book.counts['new_physical_trials']+=1
                return obs
            t=book.once(tag+f'_trial{i}_{j}','trial',trial)
            if not t['ok'] or not hard(t['read']) or not t['norm']<states[j]['norm']:break
            seen.append(t)
        if len(seen)==2:
            ratio=(states[0]['norm']**2-seen[0]['norm']**2)/p['predicted']
            book.counts['new_accepted']+=1
            return dict(ok=True,x=p['y'],states=seen,trust=min(opt['maximum_trust'],radius*(1.5 if ratio>.7 else .6 if ratio<.2 else 1.)))
    return dict(ok=False,reason='all_true_trials_declined',trust=radius)


def choose_sign(book,x,fields,angle,opt):
    results=[]
    for sign in (1,-1):
        target=sign*angle;y=x.copy();y[0]=np.arcsin(target)
        reads=[]
        for j in range(2):
            z=book.once(f'first_signed_pose_{sign}_{j}','trial',lambda:observe(fields[j],y,target,opt))
            if not z['ok'] or not hard(z['read']):break
            reads.append(z)
        if len(reads)==2:results.append((reads[-1]['norm'],sign,reads))
    if results:
        _,sign,reads=min(results,key=lambda v:v[0])
        base=[book.once(f'parent_on_target_{sign}_{j}','read',lambda j=j:observe(fields[j],x,sign*angle,opt)) for j in range(2)]
        if all(b['ok'] and d['norm']<b['norm'] for d,b in zip(reads,base)):
            y=x.copy();y[0]=np.arcsin(sign*angle)
            return dict(sign=sign,x=y,used=True,reason='physical_signed_pose_passed_both_grids')
        return dict(sign=sign,x=x,used=False,reason='retained_parent_signed_station_from_actual_reads')
    return dict(sign=1,x=x,used=False,reason='retained_parent_both_finite_proposals_failed')


def solve(book,root,cfg):
    parent=book.parent.ledger['semantic']['parameters'];opt=dict(parent,**cfg)
    prof,donor,seed,source_info=source(root,book,opt)
    old_stage=parent['stages'][2];old=Space(old_stage['spans'],old_stage['degree'])
    x=np.asarray(book.terminal['x']);trust=book.terminal['trust'];history=[];frozen=None;si=0;sgn=1
    for st,info in enumerate(opt['stages']):
        if info.get('fixed_only') and frozen is None:continue
        if any(int(n)%2!=1 for n in info['angles']+info['latitude_angles']):raise ValueError('Odd complete Fourier grids required.')
        sp=Space(info['spans'],info['degree']);key=f's{st:02d}'
        if book.has(key+'_end'):
            z=book.load(key+'_end');x,trust,sgn,si,history,frozen=(z[n] for n in ('x','trust','sign','station','history','frozen'));old=sp
            if z['goal']:break
            continue
        if (old.spans,old.k)!=(sp.spans,sp.k):x=book.once(key+'_exact_prolong','prolong',lambda:sp.prolong(old,x))
        old=sp
        fs=[PeriodField(prof,sp,seed,info,opt,i,book,donor) for i in range(3)]
        if st==0:
            sign_result=book.once('genuine_two_finite_signs','metadata',lambda:choose_sign(book,x,fs,opt['target_sines'][0],opt))
            x,sgn=sign_result['x'],sign_result['sign']
        goal=False
        while si<len(opt['target_sines']):
            target=sgn*opt['target_sines'][si];tag=key+f'_t{si}';fixed=frozen is not None
            if book.has(tag+'_end'):
                z=book.load(tag+'_end');x,trust,sgn,si,history,frozen=(z[n] for n in ('x','trust','sign','station','history','frozen'))
                goal=z['goal']
                if z['end_stage'] or goal:break
                continue
            if fixed and not np.array_equal(x[:8],frozen['first8']):raise ArithmeticError('Fixed material and pose changed.')
            active=np.arange(8 if fixed else 0,sp.size)
            scales=np.r_[.08,.003,.003,.003,.45,.45,.05,.05,np.full(sp.size-8,.0003*(8/sp.spans)**2)][active]
            targets=dict(opt,**opt['fixed_targets']) if fixed else opt
            states=[book.once(tag+f'_base{j}','read',lambda j=j:observe(fs[j],x,target,opt)) for j in (0,1)]
            if not all(s['ok'] for s in states):reason='entering_actual_chart_unavailable';accepted=0
            else:
                accepted=0;reason='iteration_limit'
                for k in range(info['iterations']):
                    t=tag+f'_i{k}';succ=t+'_successor'
                    if book.has(succ):z=book.load(succ)
                    else:
                        if all(sampled_pass(d,targets) for d in states):reason='two_grid_gate';break
                        z=iterate(book,t,x,active,scales,states,fs,target,opt,trust,k==0)
                        book.save(succ,z);book.checkpoint_state(succ,stage=st,station=si)
                    trust=z['trust']
                    if not z['ok']:reason=z['reason'];break
                    x,states=z['x'],z['states'];accepted+=1
                    print('R778_ACCEPTED',st,si,k,signature(x),states[1]['read']['sin_theta'],states[1]['read']['eta'],flush=True)
            cross=book.once(tag+'_cross','read',lambda:observe(fs[2],x,target,opt))
            def compare():
                if not cross['ok']:return dict(ok=False,error=cross['error'])
                half=dict(info);half['splits']=list(info['splits']);half['splits'][2]*=2
                extra=PeriodField(prof,sp,seed,half,opt,2,book,donor)
                _,existing=fs[2].assemble(x)
                v=observe(extra,x,target,opt,True,existing);q=observe(extra,x,target,opt)
                if not v['ok'] or not q['ok']:return dict(ok=False,error='interknot_actual_chart_unavailable')
                (_,_,first),_=extra.assemble(x,existing);(_,_,second),_=extra.assemble(x)
                gap=[float(np.max(abs(a-b))) for a,b in zip(first['actual_six'],second['actual_six'])]
                return dict(ok=True,old_entity=v['read'],new_entity=q['read'],six_gap=gap,
                            comparator_height_primitive_uses_stated_original_error_bound=True)
            cmp=book.once(tag+'_same_entity','read',compare)
            seen=list(states)+[cross]
            if cmp['ok']:seen.extend([dict(ok=True,read=cmp[p]) for p in ('old_entity','new_entity')])
            passed=(len(seen)==5 and all(sampled_pass(v,targets) for v in seen)
                    and max(cmp['six_gap'])<=targets['reconstruction_goal'] and info['period_fraction']==1.)
            macro=bool(len(seen)==5 and all(v['ok'] and v['read'].get('macro_margin',-1)>=0 and hard(v['read']) for v in seen))
            end_stage=True
            if passed and macro and not fixed:
                frozen=dict(first8=x[:8].copy(),stage=st,station=si,material_logit_pair=x[4:6].copy(),x=x.copy())
            elif passed and macro and fixed:
                goal=any(h['fixed'] and h['passed'] and h['macro'] for h in history)
            elif passed and not fixed and si+1<len(opt['target_sines']):
                si+=1;end_stage=False
            history.append(dict(stage=st,target=target,accepted=accepted,outcome=reason,fixed=fixed,passed=passed,macro=macro,
                                x=x,cross=cross.get('read'),cross_error=cross.get('error'),cmp=cmp))
            z=dict(x=x,trust=trust,sign=sgn,station=si,history=history,frozen=frozen,goal=goal,end_stage=end_stage)
            book.save(tag+'_end',z);book.checkpoint_state(tag+'_end',stage=st,target=target)
            if end_stage or goal:break
        book.save(key+'_end',dict(x=x,trust=trust,sign=sgn,station=si,history=history,frozen=frozen,goal=goal))
        if goal:break
    return dict(kind='terminal',x=x,trust=trust,history=history,frozen=frozen,original_source=source_info,
                original_501_sha=signature(book.terminal['x']),continuous_same_metric=None,continuous_full_reach=None)


def main():
    public_only();parser=argparse.ArgumentParser()
    for name in ('source-dir','original-r773-dir','configuration'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--max-seconds',type=float,required=True);a=parser.parse_args()
    req=json.loads(Path(os.environ['R778_REQUEST']).read_bytes());cfg=json.loads(a.configuration.read_bytes())
    started=time.monotonic();counts=Counter();book=Book(req,cfg,a.max_seconds,lambda:time.monotonic()-started,counts,a.original_r773_dir)
    try:answer=solve(book,a.source_dir,cfg)
    except PaidPause as exc:answer=dict(kind='paid_partial',pending=book.ledger['pending'],last=book.ledger['latest_state'],next_unpaid=str(exc))
    except (FloatingPointError,np.linalg.LinAlgError,ArithmeticError) as exc:
        answer=dict(kind='unclosed_numerical_domain',pending=book.ledger['pending'],last=book.ledger['latest_state'],first_error=str(exc))
    book.flush()
    answer.update(fingerprint=book.ledger['fingerprint'],counts=book.ledger['counts'],seconds=book.ledger['cumulative_seconds'],
                  restored_original_keys=len(book.parent_keys),previous_counts=book.parent.ledger['counts'],
                  previous_seconds=book.parent.ledger['cumulative_seconds'])
    raw=dump(answer);(book.root/'final.json').write_bytes(raw);print('R778_FINAL',raw.decode(),flush=True)


if __name__=='__main__':main()
