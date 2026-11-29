"""Public full-column nonzero-angle R847 solve from the actual paid d4 field on two d5 grids."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import time

import numpy as np
from scipy.interpolate import BPoly,BSpline

from r726_closed_spinor_fourier import public
from r785_actual_nonlinear_cap_continuation_20261128 import Journal,Pause,pack
from r785_actual_matched_pose_search import arrays,finite_json
from r825_paid_cap_and_material_carrier import token
from r825_full_physical_householder import complete_model
from r847_marked_physical_source_and_radial_design import Source,Height
from r847_full_scalar_material_surface_and_two_shells import Field,qualifies


def string(v):return np.frombuffer(str(v).encode(),np.uint8)


def sha(b):return hashlib.sha256(b).hexdigest()


def readnp(path):
    with np.load(path,allow_pickle=False) as n:return {k:n[k] for k in n.files}


def parsed(q):
    if not bool(q['regular']):return dict(regular=False,reason=bytes(q['reason']).decode())
    return dict(regular=True,**{k:json.loads(bytes(q[k])) for k in ('work','independent')})


class Book(Journal):
    def __init__(self,directory,fingerprint,seconds):
        self.root=directory;self.root.mkdir(parents=True,exist_ok=True);self.identity=fingerprint
        self.start=time.monotonic();self.limit=seconds;self.next=None
        self.data={};self.costs={};self.path=directory/'units.jsonl'
        if self.path.exists():
            for line in self.path.read_bytes().splitlines():
                d=json.loads(line);k=d['key']
                if d['fingerprint']!=fingerprint or k in self.data:raise ValueError('different existing scientific unit')
                self.data[k]=d['data'];self.costs[k]=d['seconds']
        self.opening=len(self.data);self.file=self.path.open('a',buffering=1)
    def once(self,key,fn):
        if key not in self.data and shutil.disk_usage(self.root).free<2*1024**3:
            self.next=key;raise Pause(key)
        return super().once(key,fn)


def make_source(directory,book,cfg):
    rec=json.loads((directory/'receipt.json').read_bytes());provider=json.loads((directory/'source-provider.json').read_bytes())
    final=json.loads((directory/'final.json').read_bytes())
    if not (final['accepted']==0 and provider['identity']==final['fingerprint'] and len(final['actual']['history'])==8):
        raise ValueError('source is not the declared naturally completed R836 zero-acceptance state')
    st=final['actual']['history'][5]
    if [st['stage'],st['depth'],st['level'],st['height_dimension']]!=[0,4,1.,44] or st['accepted']:
        raise ValueError('not the measured d4 fixed-target actual initial field')
    prior=st['initial']['independent']
    if prior['actual_primary_cap_twist']!=0.:raise ValueError('different actual native material cap spin')
    rims=json.loads((directory/'native-rims.json').read_bytes())
    source_data={}
    for k,v in rec['source_files'].items():
        path=directory/(k+'.npz');raw=path.read_bytes()
        if len(raw)!=v['bytes'] or sha(raw)!=v['sha256']:raise ValueError('changed source arrays '+k)
        source_data[k]=readnp(path)
    master=readnp(directory/'original-r792-master.npz')
    if not abs(float(np.sin(prior['theta']))+.275)<1.e-13:raise ValueError('missing original finite-angle cap pose')
    from fractions import Fraction as Q
    old_seams=np.array([float((Q(15,44) if s==-1 else Q(1))*(Q(11,50)-s*Q(1,512*16))) for s in (-1,1)])
    info=dict(center=prior['center'],caps=prior['cap_sectors'],theta=prior['theta'],
              amplitudes=np.asarray(prior['absolute_cap_amplitudes']),
              hard_radii=np.asarray(master['r'])[[0,-1]].tolist(),zerr=float(master['zerr']),S=float(master['target_length']),
              old_seams=old_seams,rim=[rims[str(s)]['data'] for s in (-1,1)])
    def build():
        a=Source(source_data['transfer-independent'],source_data['material-independent'],source_data['transfer-work'],
                 source_data['material-work'],old_seams,cfg['reference_knot_spacing'],cfg['reference_degree'],
                 info['rim'],info['amplitudes'],info['theta'],info['center'])
        out=dict(knots=a.knots,modes=a.modes,real=a.real.c,imag=a.imag.c,rim_coeff=a.rim_coeff)
        for k in a.records:
            out[k+'_all_six_differences']=a.debits[k]['diff']
            out[k+'_six_peaks']=a.debits[k]['maximum']
            out[k+'_cap_differences']=a.debits[k]['cap_maximum']
        return out
    old=arrays(book,'r847_original_d4_at_d5_actual_six_to_one_new_tensor',build)
    src=Source.__new__(Source);src.records={}
    for l in ('work','independent'):
        v=source_data['transfer-'+l];m=source_data['material-'+l]
        if not np.array_equal(v['old'],m['parent']):raise ValueError('changed paid donor position')
        src.records[l]=(v['r'],v['phi'],v['old'],m['E'],m['Er'])
    src.knots,src.modes,src.rim_coeff=old['knots'],old['modes'],old['rim_coeff'];src.theta=info['theta']
    src.real=BPoly.construct_fast(old['real'],src.knots,extrapolate=False)
    src.imag=BPoly.construct_fast(old['imag'],src.knots,extrapolate=False)
    return src,info


DOMAIN=('the actual horizontal metric is outside the positive chart','the actual world height leaves the positive projection domain',
    'finite physical immersion has a singular material tangent','different source or target positive branch',
    'a physical trace leaves the exterior regular branch','the declared graphical source rims and positive separation do not pass',
    'missing exterior separation or one-step argument-sector guard','source cap has a different actual material winding',
    'ordinary Joukowski field leaves its positive material exterior','the designed radial speed lost positivity')


def admissible(fn):
    try:return fn()
    except (ArithmeticError,np.linalg.LinAlgError) as ex:return dict(regular=np.array(False),reason=string(ex))
    except ValueError as ex:
        if str(ex) not in DOMAIN:raise
        return dict(regular=np.array(False),reason=string(ex))


class Station:
    def __init__(self,book,field,tag,offset,mu,cfg,frozen):
        self.b,self.f,self.tag,self.offset,self.mu,self.cfg=book,field,tag,offset,mu,cfg
        self.active=np.arange(field.space.dim);self.frozen=frozen
        if frozen is not None:self.active=np.delete(self.active,3)
    def expand(self,active):
        v=np.zeros(self.f.space.dim);v[self.active]=active
        if self.frozen is not None:v[3]=self.frozen/self.f.space.scales[3]
        return v
    def state(self,x):
        return arrays(self.b,self.tag.split('_offset_')[0]+'_complete_scalar_'+token(x),
                      lambda:admissible(lambda:self.f.payload(x)))
    def read(self,x,lab):
        def calc():
            state=self.state(x)
            if not bool(state['regular']):return dict(regular=np.array(False),x=x,reason=state['reason'])
            v=admissible(lambda:self.f.observe(state,self.offset,self.mu,self.cfg,[lab]))
            v['x']=x
            return v
        return arrays(self.b,self.tag+'_'+float(self.mu).hex()+'_'+token(x)+'_'+lab,calc)
    def __call__(self,a,mode):
        x=self.expand(a);p=self.read(x,'work')
        if not bool(p['regular']):raise FloatingPointError(bytes(p['reason']).decode())
        return p['work_rows'],None
    def pair(self,x):
        result=dict(x=x,regular=np.array(True))
        for l in ('work','independent'):
            q=self.read(x,l)
            if not bool(q['regular']):return q
            result[l]=q[l];result[l+'_rows']=q[l+'_rows']
        return result


def space_for(source,opt):
    breaks=np.linspace(source.knots[0],source.knots[-1],opt['spans']+1)
    na=2*opt['height_degree']+1;nr=len(breaks)-2
    # nr = number_of_radial_basis_functions minus the six exact endpoint jet constraints.
    size=4+na*nr
    return Height(source,breaks,opt['height_degree'],np.r_[opt['center_scales'],opt['metric_scale'],
                                                         np.full(size-4,opt['height_scale'])])


def prolong(old,new,x):
    C,eta,body=old.components(x)
    full=np.zeros((old.nr+6,old.na));full[3:-3]=body
    ref=BSpline(old.bs.t,full,5)
    for t in np.unique(new.bs.t[6:-6]):
        if not np.any(ref.t==t):ref=ref.insert_knot(t)
    if not np.array_equal(ref.t,new.bs.t) or new.degree<old.degree:
        raise ValueError('new complete height space does not contain the preceding one')
    n,k=old.degree,new.degree;mat=np.zeros((new.nr,2*k+1))
    mat[:,:1+n]=ref.c[3:-3,:1+n];mat[:,1+k:1+k+n]=ref.c[3:-3,1+n:]
    return np.r_[C,eta,mat.ravel()]/new.scales


def improves(a,b,cfg):
    if not b['regular']:return False
    for lab in ('work','independent'):
        p,q=a[lab],b[lab]
        if not q['rms_plus_shape']<p['rms_plus_shape']:return False
        if q['curvature']>max(100/3,p['curvature'])+cfg['curvature_roundoff']:return False
        if p['shell_pass'] and not q['shell_pass']:return False
        if p['registered_entire_deep_physical_pass'] and not q['registered_entire_deep_physical_pass']:return False
        for k in ('macro_margin','both_true_outer_cap_support_margin_estimate','true_pose_length_margin_estimate'):
            if p[k]>=0 and q[k]<0:return False
    return True


def run(b,src,info,cfg):
    previous_space=previous_world=x=None;frozen=None;hist=[]
    for st,opt in enumerate(cfg['stages']):
        space=space_for(src,opt);field=Field(space,info,opt)
        x=np.zeros(space.dim) if st==0 else prolong(previous_space,space,x)
        prefix='r847_s'+str(st)
        init=Station(b,field,prefix+'_offset_raw',{},0.,cfg,frozen)
        source_x=x.copy()
        attempted=[]
        def offsets(base):
            out={'regular':np.array(True)}
            for lab,(r,p,_,_,_) in src.records.items():
                prior=src.read(r,p) if previous_world is None else previous_world[lab]
                out[lab]=prior-field.physical(base,lab)['world']
            return out
        # A failed scalar graph may acquire a positive metric by a true interior radial
        # design move. All actual cap heights and centers remain those of the incoming seam.
        # Once frozen, only the original actual common metric is admissible.
        candidates=[source_x]
        if frozen is None:
            for eta in cfg['domain_recovery_eta']:
                y=source_x.copy();y[3]=eta/space.scales[3]
                if not any(np.array_equal(y,z) for z in candidates):candidates.append(y)
        for y in candidates:
            base=init.state(y)
            name=prefix+'_one_same_label_parent_minus_new_zero_world_'+token(y)
            test=arrays(b,name,lambda:admissible(lambda:offsets(base))) if bool(base['regular']) else base
            if bool(test['regular']):
                x=y;offset=test;break
            attempted.append(dict(x=y.tolist(),reason=bytes(test['reason']).decode()))
        else:
            return dict(history=hist,status='all_declared_positive_chart_sources_unavailable',
                        actual_stage=st,attempts=attempted,previous_complete_q=source_x.tolist(),frozen=frozen)
        last_field=None
        for j,mu in enumerate(opt['offset_levels']):
            tag=prefix+'_offset_'+str(j)
            station=Station(b,field,tag,offset,mu,cfg,frozen)
            pair=station.pair(x);obs=parsed(pair);line=dict(stage=st,offset_fraction=1-mu,
                complete_height_and_design_dimension=space.dim,eliminated_dirichlet_columns=field.basis.columns,
                begin=obs,initial_q=x.tolist(),accepted=[],status='iteration_limit');hist.append(line)
            if not obs['regular']:
                line.update(status='full physical initial unavailable');continue
            if mu==0 and st==0:
                # Three fixed physical seed moves address the measured negative direction-length margin.
                # Each is a true material/pose trial; all inherited physics and actual merit gates apply.
                for k,(xy,eta) in enumerate(cfg['seeds']):
                    y=x.copy();C=np.asarray(info['center']);y[:3]=xy*(-C)/space.scales[:3]
                    y[3]=eta/space.scales[3];p=station.pair(y);v=parsed(p)
                    if improves(obs,v,cfg):
                        b.once(tag+'_real_seed_accept_'+str(k),lambda:dict(x=y.tolist(),obs=v))
                        x,pair,obs=y,p,v;line['accepted'].append(dict(seed=k,eta=eta,obs=v))
            trust=opt['initial_trust']
            for i in range(opt['iterations']):
                if mu==1 and frozen is None and qualifies(obs,cfg['metric_goal'],cfg):
                    frozen=float(space.components(x)[1]);station=Station(b,field,tag,offset,mu,cfg,frozen)
                    b.once(tag+'_actual_frozen_metric',lambda:dict(eta=frozen,theta=info['theta'],x=x.tolist(),observations=obs))
                if mu==1 and frozen is not None and qualifies(obs,cfg['solver_tolerance'],cfg):
                    line['status']='same_material_solver_tolerance';break
                key=tag+f'_i{i}_'+token(x)[:24]+('_same_g' if frozen is not None else '_design')
                if key+'_accepted' in b.data:
                    step=b.data[key+'_accepted'];x=np.asarray(step['x']);trust=step['trust'];pair=station.pair(x);obs=parsed(pair)
                    line['accepted'].append(step);continue
                a=x[station.active]
                model,err=complete_model(b,key,a,station,pair,cfg,cfg['column_steps'])
                if model is None:
                    line.update(status='true_full_material_differential_unverified',detail=err);break
                taken=False
                for h in cfg['fractions']+cfg['recovery_fractions']:
                    for ridge,d in enumerate(model['directions']):
                        da=d*model['scale']*min(1.,trust/max(np.linalg.norm(d),1e-290))
                        y=station.expand(a+h*da);p=station.pair(y);v=parsed(p)
                        if not improves(obs,v,cfg):continue
                        trust=min(cfg['max_trust'],1.3*trust)
                        step=b.once(key+'_accepted',lambda:dict(x=y.tolist(),ridge=ridge,fraction=h,trust=trust,obs=v))
                        x,pair,obs=y,p,v;taken=True;line['accepted'].append(step);break
                    if taken:break
                if not taken:line['status']='all_actual_full_trials_exhausted';break
            line.update(last=obs,last_q=x.tolist())
            last_field=(x.copy(),mu)
            if mu==1 and frozen is None and qualifies(obs,cfg['metric_goal'],cfg):
                frozen=float(space.components(x)[1])
                b.once(tag+'_actual_frozen_metric',lambda:dict(eta=frozen,theta=info['theta'],x=x.tolist(),observations=obs))
        if last_field is None:
            return dict(history=hist,status='no_full_physical_read_on_either_complete_surface',
                        actual_stage=st,source_q=source_x.tolist(),frozen=frozen)
        x,last_mu=last_field
        previous_space=space;end=init.state(x)
        previous_world=arrays(b,prefix+'_actual_complete_new_scalar_world_'+float(last_mu).hex()+'_'+token(x),
            lambda:{lab:field.physical(end,lab)['world']+(1.-last_mu)*offset[lab] for lab in src.records})
    return dict(history=hist,final_q=x.tolist(),frozen=frozen,finite_shell_achieved=bool(frozen is not None and
                qualifies(hist[-1].get('last',{}),cfg['solver_tolerance'],cfg)),ordinary_continuous_enclosure=None)


def main():
    public();p=argparse.ArgumentParser();p.add_argument('--configuration',type=Path,required=True)
    p.add_argument('--source-dir',type=Path,required=True);p.add_argument('--max-seconds',type=float,required=True)
    args=p.parse_args();rq=json.loads(Path(os.environ['R847_REQUEST']).read_bytes());cfg=json.loads(args.configuration.read_bytes())
    inherited=json.loads((args.source_dir/'receipt.json').read_bytes())
    fp=sha(pack(dict(source=rq['source_sha256'],input=inherited['source_files'],cfg=cfg)))
    b=Book(Path(os.environ['RUNNER_TEMP'])/'r847-paid',fp,args.max_seconds)
    kind='terminal';error=actual=None
    try:
        src,info=make_source(args.source_dir,b,cfg);actual=run(b,src,info,cfg)
    except Pause:kind='paid_partial'
    except Exception as ex:kind='scientific_error';error=type(ex).__name__+': '+str(ex);raise
    finally:
        b.file.close();acc=[k for k in b.data if k.endswith('_accepted') or '_real_seed_accept_' in k]
        final=dict(fingerprint=fp,kind=kind,error=error,next=b.next,actual=actual,
            inherited_source=inherited,prior_r836_units=14309,prior_r825_units=7996,failed_962_included=True,
            accepted=len(acc),last_acceptance=b.data[acc[-1]] if acc else None,native_units=len(b.data),
            original_r836_acceptances=0,full_columns=sum(isinstance(v,dict) and v.get('kind')=='accepted_column' for v in b.data.values()),
            complete_outer_spectra=sum(k.endswith('_full_spectrum') for k in b.data),
            new_science_seconds=sum(b.costs.values()),allocation_wall=time.monotonic()-b.start)
        (b.root/'final.json').write_bytes(pack(finite_json(final)))
        print('R847_FINAL',pack(finite_json(final)).decode(),flush=True)


if __name__=='__main__':main()
