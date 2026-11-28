"""First finite-amplitude run from the actual two-valley modes. Every independent column, QR and trial is durable."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import time
import numpy as np
import scipy
from scipy.interpolate import BPoly
from r689_continuous_native_field_balls_20261128 import public_only
from r669_true_finite_tilt_reach_continuation_20261128 import trust_step
from r728_closed_spinor_continuation_20261128 import PaidBook,PaidPause
from r773_original_profile_modes import checked,OriginalProfiles
from r773_true_double_valley_height_space import Space,common_profile
from r773_finite_height_physical_rows import Field,peak

FP759='a4536b05d48634bca1a1ae01458b3c5d000c8bc5a6718b8d6e5eb0e1c3868b5e'


def dump(z):
    return json.dumps(z,sort_keys=True,separators=(',',':'),allow_nan=False,
             default=lambda a:a.tolist() if isinstance(a,np.ndarray) else a.item()).encode()


def print_event(k,**v):
    print('R773_'+k.upper(),dump(v).decode(),flush=True)


class Book(PaidBook):
    def __init__(self,req,opt,limit,elapsed,count):
        self.hashlib,self.os,self.counts,self.elapsed=hashlib,os,count,elapsed
        self.limit,self.reserve=limit,opt['reserve_seconds']
        self.root=Path(os.environ['RUNNER_TEMP'])/'r773-paid';self.root.mkdir(exist_ok=True)
        self.ledger_file=self.root/'ledger.json'
        semantic=dict(schema='r773-height-double-valley-v1',sources=req['source_sha256'],
                      parameters=opt,originals=req['completed_sources'],runtime=[np.__version__,scipy.__version__])
        fingerprint=hashlib.sha256(dump(semantic)).hexdigest()
        if self.ledger_file.exists():
            self.ledger=json.loads(self.ledger_file.read_bytes())
            if fingerprint!=self.ledger['fingerprint']:raise ValueError('Material, source or complete solver changed.')
            count.update(self.ledger['counts'])
        else:
            self.ledger=dict(fingerprint=fingerprint,semantic=semantic,kept={},retired={},counts={},
                unit_max_seconds={},runs=[],cumulative_seconds=0.,latest_state=None,pending=None,context={})
        self.prior_seconds=self.ledger['cumulative_seconds']
        self.ledger['runs'].append([os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_SHA']]);self.flush()
    def retire_accepted_model(self,prefix):
        # Original Jacobian columns and every augmented Householder leaf remain in kept.
        return

    def native(self,key,fn):
        name='native_'+hashlib.sha256(key.encode()).hexdigest()
        def compute():
            value=fn();self.counts['new_native_source_units']+=1
            return dict(key=key,value=value)
        row=self.once(name,'native',compute)
        if row['key']!=key:raise ValueError('Bad inclusive native source unit.')
        return row['value']


def source(root,book,opt):
    strict=checked(root,'r759-final.json',32569,'104d3ed8a19d85516db61960971b62d940e7e84db609e9b667079671d9ac89e3')
    box=strict['certified_projective_double_kernel']
    if strict['fingerprint']!=FP759 or strict['retained_units']!=17775 or not box['strict_interior']:
        raise ValueError('Only the completed R759 box can seed this work.')
    cfg=Path(__file__).resolve().parent.parent/'computations'/'r745-three-broad-valleys-20261128.json'
    prof=OriginalProfiles(root,json.loads(cfg.read_bytes()),book.native)
    raw=(root/'r738'/'r738-negative-and-deep.jsonl').read_bytes()
    if (len(raw),hashlib.sha256(raw).hexdigest())!=(37193443,'fd817bd16ec54d06d70094186c5432b0696c48d48c0375faa3a1725873f392f4'):
        raise ValueError('Wrong 41,186-unit completed material journal.')
    old={}
    for l in raw.splitlines():
        z=json.loads(l)
        if z['identity']!='970a9c01047f9317c9716c86637ab53342d8a0730fdc3f698d35652bcaa87158' or z['key'] in old:
            raise ValueError('Bad completed material unit.')
        old[z['key']]=z['value']
    class Donor:
        def once(self,key,fn):
            if key in old:return old[key]['data']
            if key in prof.native.original:return prof.native.original[key]['data']
            return book.native(key,fn)
    def prep():
        p=common_profile(prof,opt['source_spline_spans'],0,opt['source_spline_split'])
        return dict(c={str(j):b.c for j,b in p['body'].items()},r=p['body'][2].x,
                    seam={str(s)+'_'+str(j):v for (s,j),v in p['seam'].items()},
                    central_discrepancy=p['central_left_minus_scaled_right'],
                    actual_curvature_scales=prof.peak,actual_outer_multipliers=prof.ratios,
                    original_R759_interval=box['physical_valley_box'],R759_units=strict['retained_units'],
                    R759_seconds=strict['retained_exclusive_unit_seconds'],
                    source_R745=checked(root,'r745-final.json',30183,
                        'e9ec284cc041db1649576ad6ef8e0fe97247ac2717bc8b1a857658b54bb5b21b')['counts'])
    p=book.once('genuine_R745_original_source_and_common_seed','source',prep)
    bound=dict(body={j:BPoly(p['c'][str(j)],p['r']) for j in (2,3)},
               seam={(s,j):p['seam'][str(s)+'_'+str(j)] for s in (-1,1) for j in (2,3)})
    return prof,Donor(),bound,{k:v for k,v in p.items() if k not in ('c','r','seam')}


def hard(o):
    return bool(o['shell_pass'] and o['depth_pass'] and o['true_pose_length_margin_estimate']>=0
                and o['curvature']<100/3 and max(max(z) for z in o['rim_six'])<5e-8)


def strict(read,config):
    return bool(hard(read) and read['eta']<=config['metric_goal']
          and read['complete_Darboux_peak']<=config['Darboux_goal']
          and max(read['physical_rotation_and_position_raw'])<=config['pose_goal']
          and peak(read['first_angle_moment_mismatch'])<=config['angle_goal'])


def affine_start(book,tl,x,work,fine,fields):
    # The two literal samples determine this grid's exact affine polynomial in sin(theta).
    # The sine row and every unprojected physical gate are retained.
    def line(i):
        z0=book.once(tl+f'_angle0_{i}','moment',lambda:fields[i].scalar_angle_moment(x,0.))
        z1=book.once(tl+f'_angle1_{i}','moment',lambda:fields[i].scalar_angle_moment(x,.25))
        slope=(z1-z0)*4
        if abs(slope[0])<=1e-11:return dict(regular=False,zero=z0,slope=slope)
        root=-z0[0]/slope[0]
        return dict(regular=True,zero=z0,slope=slope,root=root,sine_at_root=z0[1]+slope[1]*root)
    lines=[line(i) for i in range(2)];opts=[]
    for i,row in enumerate(lines):
        if not row['regular'] or abs(row['root'])>=.28:continue
        z=x.copy();z[0]=np.arcsin(row['root'])
        state=[]
        for j,parent in enumerate((work,fine)):
            def observe():
                try:return dict(actual=fields[j].read(z))
                except FloatingPointError as exc:return dict(reason=str(exc))
            ob=book.once(tl+f'_affine_trial_{i}_{j}','trial',observe)
            if 'actual' not in ob or not hard(ob['actual']['read']) or ob['actual']['norm']>=parent['norm']:break
            state.append(ob['actual'])
        if len(state)==2:opts.append((state[1]['norm'],i,z,state))
    if not opts:return dict(x=x,work=work,fine=fine,lines=lines,selected=None)
    _,i,z,st=min(opts,key=lambda y:y[0])
    return dict(x=z,work=st[0],fine=st[1],lines=lines,selected=i)


def compressed_model(book,tag,x,active,scales,work,opt,field,count):
    v=work['rows'];rows=len(v);n=len(active);step=opt['column_block']
    if book.has(tag+'_full_QR_SVD'):return book.load(tag+'_full_QR_SVD')
    keys=[]
    for i in range(0,n,step):
        stop=min(i+step,n);key=tag+f'_col_{i}_{stop}';keys.append(key)
        def columns():
            J=np.empty((rows,stop-i));eps=2e-25
            for j in range(i,stop):
                y=x.astype(complex);y[active[j]]+=1j*eps*scales[j]
                J[:,j-i]=field.read(y,False).imag/eps;count['all_new_nonlocal_columns']+=1
            return J
        book.once(key,'columns',columns)
    def joint():
        count['complete_untruncated_J']+=1;return dict(shape=[rows,n],columns=active,scales=scales)
    book.once(tag+'_complete_J','metadata',joint)
    # Each paid leaf contains all columns and the residual; no normal matrix is formed.
    leaves=[]
    for start in range(0,rows,opt['row_chunk']):
        stop=min(start+opt['row_chunk'],rows);key=tag+f'_leaf_{start}_{stop}';leaves.append(key)
        def leaf():
            h=np.empty((stop-start,n+1));h[:,-1]=v[start:stop]
            for i,colkey in enumerate(keys):
                first=step*i;end=min(first+step,n);h[:,first:end]=book.load(colkey)[start:stop]
            count['new_Householder_leaves']+=1
            return np.linalg.qr(h,mode='r')
        book.once(key,'tsqr_leaf',leaf)
    def qr():
        R=book.load(leaves[0])
        for key in leaves[1:]:R=np.linalg.qr(np.vstack((R,book.load(key))),mode='r')
        A=R[:n,:n];b=R[:n,-1];u,s,vt=np.linalg.svd(A,full_matrices=False)
        if len(s)!=n or not np.isfinite(s).all():raise ArithmeticError('Invalid untruncated root QR/SVD.')
        count['new_complete_all_singular_QR_SVD']+=1
        return dict(R=A,rhs=b,s=s,vt=vt,force=-(u.T@b),least=max(1e-22,float(s[0])**2*1e-14))
    return book.once(tag+'_full_QR_SVD','qr',qr)


def iteration(book,tag,x,active,scales,work,fine,fields,trust,opt,count,fd):
    def model_header():
        return dict(x=x,active=active,scales=scales,trust=trust,work=work['norm'],fine=fine['norm'])
    book.once(tag+'_header','metadata',model_header)
    book.checkpoint_state(tag+'_header',trust=trust,active_columns=len(active))
    m=compressed_model(book,tag,x,active,scales,work,opt,fields[0],count)
    if fd:
        def independent():
            v=np.cos(.903*np.arange(len(active))+1);v/=np.linalg.norm(v);ans=[]
            # Full double-sided derivative test compares the complete physical output in row space,
            # including effects of both material valleys and all actual orientation/height derivatives.
            z=np.zeros_like(work['rows']);step=opt['column_block']
            for i in range(0,len(active),step):
                end=min(i+step,len(active));z+=book.load(tag+f'_col_{i}_{end}')@v[i:end]
            for h in (2e-6,4e-7,8e-8):
                a=x.copy();b=x.copy();a[active]+=h*scales*v;b[active]-=h*scales*v
                try:d=(fields[0].read(a,False)-fields[0].read(b,False))/(2*h)
                except FloatingPointError:ans.append(None);continue
                ans.append(float(np.linalg.norm(z-d)/max(1e-16,np.linalg.norm(z))))
                if len([q for q in ans if q is not None])==2:break
            return ans
        errors=book.once(tag+'_complete_fd','fd',independent)
        valid=[q for q in errors if q is not None]
        if not valid or min(valid)>opt['fd_tolerance']:
            return dict(ok=False,reason='unclosed_independent_derivative',actual_errors=errors,trust=trust)
    for i in range(opt['trials']):
        threshold=trust*(.45**i);k=tag+f'_proposal_{i}'
        def prop():
            dx,_,mu=trust_step(m['s'],m['vt'],m['force'],threshold,m['least']);y=x.copy()
            y[active]+=scales*dx;a=m['R']@dx;prediction=-2*m['rhs']@a-a@a
            return dict(y=y,actual_delta=y-x,prediction=float(prediction),radius=threshold,damping=mu)
        p=book.once(k,'proposal',prop)
        if p['prediction']<=0:continue
        ans=[]
        for ix,prev in enumerate((work,fine)):
            def trial():
                try:
                    d=fields[ix].read(p['y']);count['actual_trials']+=1
                    ok=hard(d['read']) and d['norm']<prev['norm']
                    return dict(ok=ok,d=d if ok else dict(norm=d['norm'],read=d['read']))
                except FloatingPointError as exc:return dict(ok=False,reason=str(exc))
            o=book.once(k+f'_physical{ix}','trial',trial)
            if not o['ok']:break
            ans.append(o['d'])
        if len(ans)==2:
            ratio=(work['norm']**2-ans[0]['norm']**2)/p['prediction']
            count['accepted_actual_physical_steps']+=1
            return dict(ok=True,x=p['y'],work=ans[0],fine=ans[1],
                        trust=min(opt['maximum_trust'],threshold*(1.5 if ratio>.7 else .6 if ratio<.2 else 1.)))
    return dict(ok=False,reason='all_actual_trials_unaccepted',trust=threshold)


def solve(root,book,opt,count):
    prof,donor,seed,source_info=source(root,book,opt);history=[];x=None;prev=None
    tindex=0;frozen=None;trust=opt['initial_trust']
    for st,stage in enumerate(opt['stages']):
        if stage.get('fixed_only',False) and frozen is None:continue
        sp=Space(stage['spans'],stage['degree']);label=f's{st:02d}'
        if book.has(label+'_done'):
            d=book.load(label+'_done');x,trust,frozen,tindex,history=(d[k] for k in ('x','trust','frozen','tindex','history'))
            prev=sp
            if d['final_goal']:break
            continue
        if x is None:x=np.r_[0.,0.,0.,0.,prof.eta,0.,0.,np.zeros(sp.size-8)]
        elif prev is not None:
            x=book.once(label+'_nested','prolong',lambda:sp.prolong(prev,x))
            trust=max(trust,opt['initial_trust']*.35)
        prev=sp;fields=[Field(prof,sp,seed,stage,opt,i,book,donor) for i in range(3)]
        final_goal=False
        while tindex<len(opt['stations']):
            station=opt['stations'][tindex];x=x.copy();x[6:8]=station
            isfixed=frozen is not None
            if isfixed and not np.array_equal(frozen['pose_and_markers'],x[:8]):raise ArithmeticError('Frozen valley metric was modified.')
            scope='fixed' if isfixed else 'design';tl=label+f'_q{tindex}_{scope}'
            if book.has(tl+'_result'):
                d=book.load(tl+'_result');x,trust,frozen,tindex,history=(d[k] for k in ('x','trust','frozen','tindex','history'))
                final_goal=d['final_goal']
                if d['stop_stage'] or final_goal:break
                continue
            active=np.arange(8,sp.size) if isfixed else np.array([k for k in range(sp.size) if k not in (6,7)])
            targets=opt if not isfixed else dict(opt,**opt['fixed_targets'])
            scale=np.r_[.08,.003,.003,.003,.45,.45,1.,1.,np.full(sp.size-8,.0003*(8/sp.spans)**2)]
            a,b=[book.once(tl+'_base'+str(k),'read',lambda k=k:fields[k].read(x)) for k in (0,1)]
            if not isfixed:
                astart=book.once(tl+'_completed_affine_pose','metadata',lambda:affine_start(book,tl,x,a,b,fields))
                x,a,b=astart['x'],astart['work'],astart['fine']
                print_event('finite_angle_moments',station=station,stage=st,lines=astart['lines'],selected=astart['selected'])
            accepted=0;reason='iteration_limit'
            for it in range(stage['iterations']):
                tag=tl+f'_i{it:03d}';key=tag+'_successor'
                if book.has(key):rr=book.load(key)
                else:
                    if strict(a['read'],targets) and strict(b['read'],targets):
                        reason='work_fine_gate';break
                    rr=iteration(book,tag,x,active,scale[active],a,b,fields,trust,opt,count,it==0)
                    book.save(key,rr);book.checkpoint_state(key,stage=st,station=station,accepted=accepted+int(rr['ok']))
                    if rr['ok']:book.retire_accepted_model(tag+'_col_');book.retire_accepted_model(tag+'_leaf_')
                trust=rr['trust']
                if not rr['ok']:reason=rr['reason'];break
                accepted+=1;x,a,b=rr['x'],rr['work'],rr['fine']
                print_event('accepted',stage=st,station=station,iteration=it,sin_theta=a['read']['sin_theta'],
                            work=a['read']['eta'],fine=b['read']['eta'],trust=trust,parameters=x)
            cross=book.once(tl+'_cross','read',lambda:fields[2].read(x))
            def same_entity():
                cs=fields[2];half=dict(stage);half['splits']=stage['splits'].copy();half['splits'][2]*=2
                finegrid=Field(prof,sp,seed,half,opt,2,book,donor)
                base=cs.shape(x)[1];c=finegrid.p.evaluate(x,finegrid.phi);one=base.read(finegrid.r,c['u'],c['E'],c['Ep'])
                high=finegrid.shape(x);two=high[2]
                return dict(interknot_true_old_surface=finegrid.read(x,assembled=(c,base,one))['read'],
                    independently_redeveloped=finegrid.read(x,assembled=high)['read'],
                    six_reconstruction_discrepancy=[peak(o-t) for o,t in zip(one['actual_six'],two['actual_six'])])
            cmp=book.once(tl+'_same_entity_plus_reintegration','read',same_entity)
            seen=[s['read'] for s in (a,b,cross)]+[cmp['interknot_true_old_surface'],cmp['independently_redeveloped']]
            passed=all(strict(s,targets) for s in seen) and max(cmp['six_reconstruction_discrepancy'])<targets['reconstruction_goal']
            macro=all(z['shell_pass'] and z['macro_margin']>=0 for z in seen)
            stop=True
            if passed and macro and not isfixed:
                frozen=dict(logit_valleys=x[4:6].copy(),pose_and_markers=x[:8].copy(),stage=st,station=station,
                            actual_parameters=x.copy(),qualification='three grids and two actual Hermite entities');stop=True
            elif passed and macro and isfixed and st>frozen['stage']:
                previous_fixed=[h for h in history if h['scope']=='fixed']
                final_goal=bool(previous_fixed and max(z['eta'] for z in seen)<=
                    max(previous_fixed[-1]['cross']['eta'],targets['metric_goal']))
            elif passed and not isfixed and tindex+1<len(opt['stations']):
                tindex+=1;stop=False
            history.append(dict(stage=st,station=station,scope=scope,accepted=accepted,outcome=reason,all_grid_gate=passed,
                                macro=macro,parameters=x.tolist(),cross=cross['read'],reconstruction=cmp))
            d=dict(x=x,trust=trust,frozen=frozen,tindex=tindex,history=history,final_goal=final_goal,stop_stage=stop)
            book.save(tl+'_result',d);book.checkpoint_state(tl+'_result',stage=st,station=station)
            print_event('station',stage=st,station=station,scope=scope,accepted=accepted,reason=reason,
                         eta=cross['read']['eta'],curvature=cross['read']['curvature'],sin_theta=cross['read']['sin_theta'],
                         all_grid_gate=passed,macro=macro,frozen=frozen)
            if stop or final_goal:break
        book.save(label+'_done',dict(x=x,trust=trust,frozen=frozen,tindex=tindex,history=history,final_goal=final_goal))
        if final_goal:break
    return dict(kind='terminal',x=x,trust=trust,frozen=frozen,history=history,source=source_info,
                exact_continuous_nonlinear_solution=None,global_continuous_reach_certificate=None)


def main():
    public_only();p=argparse.ArgumentParser()
    p.add_argument('--source-dir',type=Path,required=True);p.add_argument('--configuration',type=Path,required=True)
    p.add_argument('--max-seconds',type=float,required=True);args=p.parse_args()
    req=json.loads(Path(os.environ['R773_REQUEST']).read_bytes());opt=json.loads(args.configuration.read_bytes())
    start=time.monotonic();count=Counter();b=Book(req,opt,args.max_seconds,lambda:time.monotonic()-start,count)
    try:final=solve(args.source_dir,b,opt,count)
    except PaidPause as exc:final=dict(kind='paid_partial',next_unpaid=str(exc),last=b.ledger['latest_state'],pending=b.ledger['pending'])
    except (FloatingPointError,ArithmeticError) as exc:
        final=dict(kind='unclosed_numerical_domain',first_error=str(exc),last=b.ledger['latest_state'],pending=b.ledger['pending'])
    b.flush();final.update(fingerprint=b.ledger['fingerprint'],counts=dict(count),cumulative_seconds=b.ledger['cumulative_seconds'])
    (b.root/'final.json').write_bytes(dump(final));print_event('final',**final)


if __name__=='__main__':main()
