"""Open the true meridian and angular charts again, and continue the retained world by finite compositions."""
import argparse,hashlib,json,time,traceback
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
import r938_fit_the_actual_wide_sphere_to_its_repaired_metric_by_full_ball_diffeomorphisms_fixing_both_donors as parent
import r938_compose_the_registered_ambient_ball_steps_on_the_actual_wide_world_at_new_spatial_labels as moving
sphere=parent.sphere;fit=parent.fit


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='enter',old_spatial_lps=0,old_profile_solves=0,old_trials=0,stages=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;f=out/'partial.tmp';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    def read(group,key):
        p=cfg[group][key];f=a.input/group/p['name'];s=f.read_bytes()
        if len(s)!=p['bytes'] or hashlib.sha256(s).hexdigest()!=p['sha256']:raise ValueError('Changed input '+key)
        if f.suffix=='.json':return json.loads(s)
        with np.load(f,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def dump(name,state):
        f=out/name;f.write_text(json.dumps(state,separators=(',',':'),allow_nan=False)+'\n')
        v=f.read_bytes();return dict(name=name,bytes=len(v),sha256=hashlib.sha256(v).hexdigest())
    def codecfg(name):
        pin=cfg[name];f=Path(__file__).resolve().parents[1]/pin['path'];s=f.read_bytes()
        if hashlib.sha256(s).hexdigest()!=pin['sha256']:raise ValueError('Different historical basis definition')
        return json.loads(s)
    def axis(N,lower,upper,phase,extra):
        return np.unique(np.clip(np.r_[lower,upper,lower+(upper-lower)*(np.arange(N)+phase)/N,extra],lower,upper))
    def kappa(X):
        u=X[1,:,0];v=X[2,:,0];cross=np.cross(v,u);n=cross/sphere.norm(cross)[:,None]
        I=fit.matrix(fit.dot(u,u),fit.dot(u,v),fit.dot(v,v));II=fit.matrix(*(fit.dot(n,X[k,:,0]) for k in (3,4,5)))
        w,_=fit.spectra(I,II);return float(abs(w).max())
    try:
        save();prior=read('ambient','summary');frozen=read('new_metric','selected');proof=read('new_metric','summary')
        origin=read('world','summary');geo=read('ambient','selected');raw=read('ambient','last_direction')
        if (prior['retained_controls']!=cfg['ambient']['selected'] or geo['metric']!=cfg['new_metric']['selected'] or
            proof['metric']!=geo['metric'] or geo['parent']!=origin['selected'] or len(geo['stages'])!=3 or
            prior['steps'][-1]['direction_file']!=cfg['ambient']['last_direction'] or prior['status']!='complete'):
            raise ValueError('Wrong accepted diffeomorphisms or reference')
        doc.update(source=dict(world=cfg['world']['selected'],metric=geo['metric'],ambient=cfg['ambient']['selected'],
               last_generator=cfg['ambient']['last_direction']));save()
        data=[read('ambient','coarse'),read('ambient','fine')]
        if [p['file'] for p in prior['held']]!=[cfg['ambient']['coarse'],cfg['ambient']['fine']]:raise ValueError('Wrong six jets')
        Rq=F(prior['regime']['radius']);R=float(Rq);height=prior['regime']['pole_height'];b=R/5
        hard,guards,directed=parent.endpoints(read('chart','definition'),height,o['boundary_samples'])
        ref=lambda x:parent.model(frozen,proof,np.asarray(x))
        obj,z=moving.restore_world(codecfg('original_config'),codecfg('basis_config'),read,lambda x:np.sqrt(ref(x)[1]))
        peaks=origin['retained_continuous_searches'];seedcheck=[]
        for p in peaks:
            x,u=p['location'];W=obj.fields(np.array([x]),np.array([u]),z,True)[0]
            seedcheck.append(dict(x=x,u=u,err=abs(kappa(W)-p['value'])))
        if max(w['err'] for w in seedcheck)>2e-7:raise ValueError('The reconstructed world does not recover the paid five pointwise curvature witnesses')
        for k,v in enumerate(data):
            sx=[0,len(v['x'])//2,-1];su=[1,len(v['u'])//2,-2]
            for world in (False,True):
                W=obj.fields(v['x'][sx],v['u'][su],z,world)[0]
                for st in geo['stages']:W=moving.BallStep(st['controls'],st['coefficients'],R)(W)
                rawW=v['world' if world else 'material'][:,sx][:,:,su]
                if abs(rawW-W).max()>2e-7:raise ValueError('Three genuine transformations did not recover the new registered position')
        x=axis(o['new_grid'][0],0,1,.379,[p['location'][0]+d for p in peaks for d in (-.011,0,.011)]+[.993])
        u=axis(o['new_grid'][1],0,np.pi/2,.717,[p['location'][1]+d for p in peaks for d in (-.019,0,.019)])
        fine=dict(x=x,u=u)
        for world in (False,True):
            W=obj.fields(x,u,z,world)[0]
            for st in geo['stages']:W=moving.BallStep(st['controls'],st['coefficients'],R)(W)
            fine['world' if world else 'material']=W
        data.append(fine);re=[ref(v['x']) for v in data]
        gs=parent.metrics(data,re,hard,b);base=parent.merit(gs,b,o);sc=np.maximum(o['objective_floor'],base)
        doc.update(status='new_full_grid',new_grid=[len(x),len(u)],five_parent_witnesses=seedcheck,initial=[fit.summary(g) for g in gs],
            initial_peaks=base.tolist(),directed_original_rims=directed,donor_guards=guards);save()
        extra=[];weight=np.array(o['objective_weights']);solve=0
        def storage():
            doc['retained_controls']=dump('continued-ambient-world-on-the-fixed-wide-reference.json',
                dict(parent=cfg['ambient']['selected'],metric=geo['metric'],stages=extra,meaning='Apply each saved dyadic map consecutively repeats times at the physical location after the preceding map.'))
            save()
        storage()
        for i in range(o['new_generator_stages']+1):
            prev=parent.merit(gs,b,o);best=float(weight@(prev/sc));keep=None;diag=None
            if i==0:
                ctl=raw['controls'];vec=np.array(geo['stages'][-1]['coefficients'])
                if ctl!=geo['stages'][-1]['controls'] or not np.array_equal(vec,np.asarray(raw['direction'])*prior['steps'][-1]['accepted']):
                    raise ValueError('The accepted last generator differs from its raw direction')
            else:
                # Current newly drawn sites enter the new solve. Retained coarse
                # arrays still take part in the full nonlinear guard at every stop.
                work=[gs[j] for j in (0,1,4,5)]
                ctl=sphere.candidates(work,o,R,height,guards);direction,diag=fit.choose(work,ctl,R,b,o)
                step,_=sphere.cap_size(ctl,direction,Rq,height,guards)
                vec=step*direction;solve+=1
            cert=sphere.certificate(ctl,vec,Rq,height,guards)
            if not cert['passed']:raise ValueError('The finite microstep lacks a ball diffeomorphism certificate')
            plan=dict(controls=ctl,coefficients=vec.tolist(),certificate=cert)
            row=dict(stage=i,new_lp=diag,generator=dump('physical-ball-generator-%d.json'%i,plan),stops=[],selected=0)
            doc['stages'].append(row);save();step=moving.BallStep(ctl,vec,R);now=data
            stops=o['reuse_stops'] if i==0 else o['new_stops']
            for n in range(1,max(stops)+1):
                now=moving.applied(now,step)
                if n not in stops:continue
                g=parent.metrics(now,re,hard,b);p=parent.merit(g,b,o);cost=float(weight@(p/sc))
                sh=[fit.summary(t) for t in g]
                ballmax=[max(w['penetration'] for t in sh for w in t['ball_witnesses'] if w['kind']=='hard' and w['sign']==sg) for sg in (-1,1)]
                row['stops'].append(dict(repeats=n,peaks=p.tolist(),merit=cost,hard_only=ballmax,full_six_layouts=sh));save()
                if cost<best-o['improvement'] and np.all(p<=np.maximum(o['objective_floor'],prev)*np.asarray(o['allowed_factors'])):
                    keep=(n,now,g);best=cost
            if keep is not None:
                n,data,gs=keep;row['selected']=n;extra.append(dict(**plan,repeats=n))
            storage()
        doc['held']=[]
        for i,(block,p) in enumerate(zip(data,re,strict=True)):
            doc['held'].append(dict(material=fit.summary(gs[2*i]),world=fit.summary(gs[2*i+1]),file=parent.save_npz(
                out,'physical-wide-world-after-finite-flow-%d.npz'%i,x=block['x'],u=block['u'],world=block['world'],material=block['material'],A=p[0],Q=p[1],K=p[2])))
        doc.update(new_linear_programs=solve,retained_peaks=parent.merit(gs,b,o).tolist(),stationary_flow_stages=[v['repeats'] for v in extra],peak_searches=[]);save()
        all_steps=[(moving.BallStep(st['controls'],st['coefficients'],R),st.get('repeats',1)) for st in geo['stages']+extra]
        for world in (False,True):
            g=gs[4+int(world)];p=int(np.argmax(g['curvature']));j,l=np.unravel_index(p,g['shape']);pt=np.array([x[j],u[l]])
            def value(at):
                W=obj.fields(np.array([at[0]]),np.array([at[1]]),z,world)[0]
                for one,n in all_steps:
                    for _ in range(n):W=one(W)
                return kappa(W)
            init=value(pt);sx,sy=o['peak_box'];box=[(max(0,pt[0]-sx),min(1,pt[0]+sx)),(max(0,pt[1]-sy),min(np.pi/2,pt[1]+sy))]
            res=minimize(lambda v:-value(v),pt,method='Powell',bounds=box,options={'maxfev':o['peak_evaluations'],'xtol':1e-5,'ftol':1e-7})
            spot=pt.tolist() if init>=-res.fun else res.x.tolist()
            doc['peak_searches'].append(dict(chart='world' if world else 'material',start=pt.tolist(),incoming=init,site=spot,
                  sampled_max=float(max(init,-res.fun)),evaluations=int(res.nfev)+1));save()
        doc.update(status='complete',scope='The multiply-composed fields are actual diffeomorphisms of the same enclosing ball with both protected donors fixed. Previous physical six jets are used as data. The new held mesh and two local searches evaluate the original true physical construction at fresh coordinates; the latter are lower witnesses for the global curvature peak. The search targets one frozen analytic metric and directly measures each requested finite contact cloud. It is not a whole-surface reach or accuracy certificate.');save()
    except Exception as err:
        doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
