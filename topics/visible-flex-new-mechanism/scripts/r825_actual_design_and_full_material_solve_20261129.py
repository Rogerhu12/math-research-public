"""Complete nonzero-angle R819/823/825 design continuation and fixed-target refinement. Public Actions only."""
import argparse,hashlib,json,os,time
from pathlib import Path
import numpy as np
from r726_closed_spinor_fourier import public
from r745_completed_source_and_paid_units import Donor
from r785_actual_nonlinear_cap_continuation_20261128 import Pause,pack,Journal
from r785_actual_matched_pose_search import arrays,finite_json
from r772_paid_true_ray import RATIOS,BASE_LENGTH,REFERENCE,radial_seams
from r825_reconstruct_accepted_world_surface import restore,file
from r825_complete_cartesian_material_surface import Space,PhysicalSurface
from r825_paid_cap_and_material_carrier import MaterialBase,Native,token
from r825_complete_physical_geometry_rows import Reader,qualified,cap_record
from r825_full_physical_householder import complete_model,text


class Book(Journal):
    def __init__(self,request,cfg,limit):
        self.root=Path(os.environ['RUNNER_TEMP'])/'r825-paid';self.root.mkdir(exist_ok=True)
        self.identity=hashlib.sha256(pack(dict(source=request['source_sha256'],actual=request['completed_sources'],cfg=cfg))).hexdigest()
        self.start=time.monotonic();self.limit=limit;self.data={};self.costs={};self.next=None
        self.path=self.root/'units.jsonl'
        if self.path.exists():
            for line in self.path.read_bytes().splitlines():
                row=json.loads(line);k=row['key']
                if row['fingerprint']!=self.identity or k in self.data:raise ValueError('Prior R825 science identity differs.')
                self.data[k]=row['data'];self.costs[k]=row['seconds']
        self.opening=len(self.data);self.file=self.path.open('a',buffering=1)


def unpack(x):
    if not bool(x['regular']):return dict(regular=False,reason=bytes(x['reason']).decode())
    return dict(regular=True,work=json.loads(bytes(x['work'])),independent=json.loads(bytes(x['independent'])))


def grids(info,native,st,depth):
    old=info['material']['r'][1:-1];extra=[];segment=[]
    for side in (-1,1):
        for n in range(2,depth):
            L=BASE_LENGTH/2**n
            for t in radial_seams(L):
                r=RATIOS[side]*(REFERENCE-side*L*t)
                native.labels[float(r)]=r;extra.append(float(r))
        edge=RATIOS[side]*(REFERENCE-side*BASE_LENGTH/2**depth)
        native.labels[float(edge)]=edge;extra.append(float(edge));segment.append(float(edge))
    a,b=segment
    def select(n):
        ids=np.unique(np.rint(np.linspace(0,len(old)-1,min(n,len(old)))).astype(int))
        return np.unique(np.r_[old[ids],extra,a,b])
    # The independent material mesh evaluates the very same Fourier-Hermite physical increments and both positive collars.
    rad=[select(st[k]) for k in ('mother_r','work_r','fine_r')]
    theta=[2*np.pi*np.arange(st[k])/st[k] for k in ('work_phi','fine_phi')]
    spec=[(a,b,st['spans'])]
    if depth>2:
        for aa,bb in ((a,old[0]),(old[-1],b)):
            if aa<bb:spec.append((aa,bb,st['strip_spans']))
    return rad,theta,spec


class Evaluate:
    def __init__(self,b,base,info,space,rad,phi,st,cfg,level,depth,key):
        self.b,self.base,self.info,self.space,self.rad,self.phi,self.st=b,base,info,space,rad,phi,st
        self.level,self.depth,self.key=level,depth,key
        self.reader=Reader(b,info,cfg,depth);self.memory=None
    def state(self,x,retained=True):
        i=token(x)
        statekey=self.key+'_world_spectrum_'+i
        if self.memory is None or self.memory[0]!=i:
            args=(self.base,self.space,self.rad[0],self.st['mother_phi'],x,self.level)
            if statekey in self.b.data:
                data=PhysicalSurface.recovered(arrays(self.b,statekey,lambda:None),*args)
            elif retained:
                def first():return PhysicalSurface(*args).archive()
                data=PhysicalSurface.recovered(arrays(self.b,statekey,first),*args)
            else:data=PhysicalSurface(*args)
            self.memory=(i,data)
        elif retained and statekey not in self.b.data:
            arrays(self.b,statekey,self.memory[1].archive)
        return self.memory[1]
    def __call__(self,x,mode):
        z=self.state(x,retained=False)
        caps=cap_record(self.base,self.info,self.level,self.depth,z.center_delta,z.weights,self.b)
        return self.reader.read(z,self.rad[1],self.phi[0],False,caps)
    def pair(self,x):
        k=self.key+'_q_'+token(x)+'_actual_pair'
        def calc():
            try:
                field=self.state(x)
                cap=cap_record(self.base,self.info,self.level,self.depth,field.center_delta,field.weights,self.b)
                data=dict(regular=np.array(True),x=x)
                for label,r,p in zip(('work','independent'),self.rad[1:],self.phi,strict=True):
                    y,v=self.reader.read(field,r,p,True,cap)
                    data[label+'_rows']=y;data[label]=np.frombuffer(pack(finite_json(v)),np.uint8)
                return data
            except (ArithmeticError,FloatingPointError,np.linalg.LinAlgError) as ex:
                return dict(regular=np.array(False),reason=text(ex),x=x)
        return arrays(self.b,k,calc)


def migration(b,key,ev,x,old,old_domain,strict):
    # Archive every six-vector at the same original material labels. An exposed band has a DIFFERENT
    # actual old evaluator (the R825 analytic cap), which is compared and stored in its own right.
    field=ev.state(x);errors=[]
    for g,(r,phi) in enumerate(zip(ev.rad[1:],ev.phi,strict=True)):
        for lo in range(0,len(r),12):
            sel=r[lo:lo+12]
            def one():
                inside=(sel>=old_domain[0])&(sel<=old_domain[1])
                new=field.read(sel,phi)['unscaled'];prior=np.empty_like(new)
                if np.any(inside):prior[:,inside]=old.read(sel[inside],phi)['unscaled']
                for k,side in enumerate((-1,1)):
                    ids=np.flatnonzero((sel<old_domain[0]) if side==-1 else (sel>old_domain[1]))
                    if not len(ids):continue
                    grid=field.base.native_basis(sel,phi);allrows=grid[f'indices{k}'];where=np.searchsorted(allrows,ids)
                    raw=grid[f'basis{k}'][:,:,where]
                    cap=raw[0]+np.einsum('q,qdrpc->drpc',field.base.base_amp[k].ravel(),raw[1:])
                    if k==0:cap=cap@field.base.axis.T;cap[0]+=field.base.C
                    prior[:,ids]=cap
                diff=new-prior
                return dict(old=prior,new=new,difference=diff,r=sel,phi=phi,old_ordinary=inside,
                            peaks=np.max(np.linalg.norm(diff,axis=-1),axis=(1,2)))
            val=arrays(b,key+f'_same_material_six_{g}_{lo}',one);errors.append(val['peaks'])
    return np.max(errors,axis=0).tolist()


def safe(v):
    return bool(v.get('shell_pass') and v.get('depth_pass') and v.get('registered_entire_deep_physical_pass')
                and v.get('curvature',np.inf)<100/3 and min(v.get('elliptic_shape_bounds',[-1]))>0)


def choose(old,new):
    if not new['regular']:return False
    return all(b['rms_plus_shape']<a['rms_plus_shape'] and (not safe(a) or safe(b))
               for a,b in ((old['work'],new['work']),(old['independent'],new['independent'])))


def solve(b,old,info,native,cfg):
    start=info['material']['r'][1:-1][[0,-1]]
    base=MaterialBase(b,native,old,info['theta'],info['center'],info['spin'],start)
    previous=None;history=[];state=None;last_space=None;x=None;frozen=None
    for s,st in enumerate(cfg['stages']):
        depth=st['depth'];rad,phi,segments=grids(info,native,st,depth)
        if previous is not None:
            ie=previous.r[[0,-1]]
            base=MaterialBase(b,native,previous,info['theta'],info['center'],0.,ie,depth-2,previous)
        space=Space(segments,st['degree'],st['bias_degree'])
        # Each re-centered model starts at the actual preceding geometry. Every old coordinate and its original J/SVD
        # remain in its own journal; derivatives in this new operator are newly charged.
        x=np.zeros(space.size);x[0]=1. if previous is None else 0.
        for level_id,level in enumerate(st['levels']):
            key=f'r825_s{s}_d{depth}_lambda{level_id}_{float(level).hex()}'
            ev=Evaluate(b,base,info,space,rad,phi,st,cfg,level,depth,key)
            note=dict(stage=s,level=level,depth=depth,dimension=space.size,accepted=[],status='iteration_limit')
            history.append(note)
            pair=ev.pair(x);obs=unpack(pair);note['initial']=obs
            if not obs['regular']:
                note['status']='actual_world_chart_unclosed';return dict(history=history,x=x.tolist(),frozen=frozen)
            if level_id==0:
                parent=old if previous is None else previous;domain=start if previous is None else previous.r[[0,-1]]
                note['same_material_all_six_peak']=migration(b,key,ev,x,parent,domain,depth>2)
            if level==0.:
                note['status']='true_same_material_anchor_recorded';note['last']=obs;state=ev.state(x);continue
            def suggest():
                proposal=ev.state(x).bias_predictor()
                return finite_json({k:v for k,v in proposal.items() if k!='chart'})
            recommendation=b.once(key+'_all_true_bias_control_nodes',suggest)
            if recommendation['active']:
                y=x.copy();space.unpack(y)[3][:]=recommendation['actual_nodal_bias']
                proposed=ev.pair(y);brief=unpack(proposed)
                if choose(obs,brief):
                    x,pair,obs=y,proposed,brief
                    b.once(key+'_accepted_bias_chart',lambda:dict(x=x.tolist(),observation=obs))
            trust=st['trust']
            for it in range(st['iterations']):
                if level==1. and qualified(obs,cfg['solver_tolerance'],cfg):note['status']='actual_solver_tolerance';break
                ik=key+f'_it{it}_'+token(x)[:20]
                if ik+'_accepted' in b.data:
                    v=b.data[ik+'_accepted'];x=np.asarray(v['x']);obs=v['observation'];trust=v['trust']
                    pair=ev.pair(x);note['accepted'].append(v['brief']);continue
                model,error=complete_model(b,ik,x,ev,pair,cfg,cfg['column_steps'])
                if model is None:note.update(status='full_actual_differential_unclosed',detail=error);break
                candidates=[]
                for group,factors in enumerate((cfg['fractions'],cfg['recovery_fractions'])):
                    for d,dv in enumerate(model['directions']):
                        step=dv*model['scale']*min(1.,trust/max(np.linalg.norm(dv),1.e-290))
                        for j,h in enumerate(factors):
                            trial=x+step*h;record=ev.pair(trial);v=unpack(record)
                            if choose(obs,v):candidates.append((v['independent']['rms_plus_shape'],trial,record,v,group,d,j))
                    if candidates:break
                if not candidates:note.update(status='all_real_actual_directions_exhausted');break
                _,x,pair,obs,group,ridge,frac=min(candidates,key=lambda z:z[0])
                trust=min(1.25*trust,cfg['max_trust'])
                v=dict(iteration=it,group=group,ridge=ridge,scale=frac,eta=obs['independent']['eta'],
                       curvature=obs['independent']['curvature'],trust=trust)
                b.once(ik+'_accepted',lambda:dict(x=x.tolist(),observation=obs,trust=trust,brief=v))
                note['accepted'].append(v)
                print('R825_ACCEPT',s,level,it,v['eta'],v['curvature'],flush=True)
            note['last']=obs;note['target_goal']=qualified(obs,cfg['metric_goal'],cfg) if level==1. else False
            note['solver_goal']=qualified(obs,cfg['solver_tolerance'],cfg) if level==1. else False
            if note['target_goal'] and frozen is None:
                frozen=b.once(key+'_freeze_same_physical_target',lambda:dict(level=1.,source=info['original_792']['fingerprint'],
                    material_eta=native.eta.tolist(),exact_material_definition='R745 as evaluated by original R773.matter',
                    work=obs['work'],independent=obs['independent'],x=x.tolist()))
            state=ev.state(x)
        previous=state;last_space=space
        if state is None or state.level!=1.:raise ValueError('Deepening requires the same full target at lambda=1.')
    return dict(history=history,x=x.tolist(),frozen=frozen,last_dimension=last_space.size,
       whole_continuous_ordinary_certificate=None,continuous_fixed_metric_time_path=None)


def main():
    public();p=argparse.ArgumentParser();p.add_argument('--configuration',type=Path,required=True)
    p.add_argument('--source-dir',type=Path,required=True);p.add_argument('--max-seconds',type=float,required=True)
    a=p.parse_args();cfg=json.loads(a.configuration.read_bytes());rq=json.loads(Path(os.environ['R825_REQUEST']).read_bytes())
    b=Book(rq,cfg,a.max_seconds);actual=None;info=None;kind='terminal';error=None
    try:
        pins=rq['completed_sources'];old,info=restore(b,a.source_dir,pins)
        journal=file(a.source_dir,pins['original_R799_units']);sector={}
        for line in journal.splitlines():
            q=json.loads(line)
            for s in (-1,1):
                if q['key']==f'new_actual_positive_attachment_{s}':
                    if q['fingerprint']!=pins['r799_fingerprint'] or s in sector:raise ValueError('Cap source identity differs.')
                    sector[s]=q['data']
        if set(sector)!=set((-1,1)):raise ValueError('Missing both original R799 true cap corrections.')
        info['true_original_sectors']=sector
        src=a.source_dir/'r773';ledger=json.loads(file(src,pins['r773_ledger']))
        native=Native(b,a.source_dir/'r734',Donor(src,ledger),info['original_792'])
        actual=solve(b,old,info,native,cfg)
    except Pause:kind='paid_partial'
    except Exception as e:kind='scientific_error';error=type(e).__name__+': '+str(e);raise
    finally:
        b.file.close();accepted=[k for k in b.data if k.endswith(('_accepted','_accepted_bias_chart'))]
        out=dict(kind=kind,error=error,identity=b.identity,next=b.next,actual=actual,
             original_R809={k:rq['completed_sources']['r809'].get(k) for k in ('fingerprint','selected','completed_work')},
             retained_units=len(b.data),new_units=len(b.data)-b.opening,actual_accepts=len(accepted),
             last_accepted=b.data[accepted[-1]] if accepted else None,
             complete_columns=sum(isinstance(v,dict) and v.get('kind')=='accepted_column' for v in b.data.values()),
             complete_spectra=sum(k.endswith('_full_spectrum') for k in b.data),
             exclusive_science_seconds=sum(b.costs.values()),allocation_wall=time.monotonic()-b.start,
             exact_continuous_shell_and_path=None)
        (b.root/'final.json').write_bytes(pack(out));print('R825_FINAL',pack(out).decode(),flush=True)


if __name__=='__main__':main()
