"""Evaluate finite changes of one C2 sphere and its two native labels against a fixed induced reference."""
import json,sys
from pathlib import Path
import numpy as np
import r939_form_all_five_integrable_strain_components_and_separate_extremal_bands_on_the_explicit_spindle_sphere as coupled

prev=coupled.prior


def changes(c,plan):
    return [float(np.linalg.norm(np.einsum('k,knj->nj',coupled.time_coefficients(t,plan),c[:,:,2:]),axis=1).max())
            for t in (0.,1.)]


def read_field(old,X,z,plan,c,indices,r):
    records=[];data=[];peaks=[]
    for i in indices:
        t=float(z['times'][i])
        j=coupled.full_jet_fields(old,X,plan,c,t,z['s'],z['u'])
        metric=prev.mod.read(j[None],z['reference'])[0]['max']
        k=float(abs(prev.shape.principal(j)[0]).max())
        opposed=prev.prev.pair_gap(j,z['poles'][i],z['pole_normals'][i],r)
        rec=[metric,k,opposed]
        records.append(rec);data.append(j);peaks.append(metric)
    return np.max(records,axis=0).tolist(),data,peaks


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2])
    prev.mod.native.fit.f.wide.setup(.048)
    X=prev.shape.base.Movie.load('input/movie-0.npz')
    rr=prev.loadz('repaired/normal-fields.npz');oldc=prev.loadz('repaired/used-labels.npz')['coefficients']
    src=[prev.loadz(f'repaired/final-six-{k}.npz') for k in range(4)]
    def baseline(t,s,u):
        return prev.label.evaluate(X,s,u,t,rr['rows'],rr['coefficients'],oldc,cfg['label_plan'])
    prevfields=[];report=dict(parent=cfg['source_run'],stages=[],final=[])
    def save():
        (out/'summary.json').write_text(json.dumps(report,indent=2,default=lambda x:x.item())+'\n')
    save()
    for step,plan in enumerate(cfg['joint_steps']):
        def old(t,s,u):
            field=baseline
            for pl,c in prevfields:
                last=field
                field=lambda ti,si,ui,previous=last,pp=pl,cc=c: coupled.full_jet_fields(previous,X,pp,cc,ti,si,ui)
            return field(t,s,u)
        blocks=src[:2]
        choices,rec=coupled.step(X,blocks,plan)
        rec.update(plan=plan,tests=[],selected=None)
        report['stages'].append(rec);save()
        for name,c in choices:
            np.savez_compressed(out/f'proposed-{step}-{name}.npz',coefficients=c)
        idx=[np.unique(np.r_[np.arange(0,len(z['times']),plan['trial_stride']),len(z['times'])-1]) for z in blocks]
        before=max(prev.mod.read(z['world'][ids],z['reference'])[0]['max'] for z,ids in zip(blocks,idx))
        best=before;winner=None
        for name,c in choices:
            if np.max(abs(c))<1e-10:continue
            for amp in plan['trial_amplitudes']:
                a=amp*c;g=prev.label.guarded(a[:,:,:2],plan,X);endpoint=changes(a,plan)
                test=dict(name=name,amplitude=amp,chart=g,boundary=endpoint)
                rec['tests'].append(test)
                if min(1-g['max_radial_derivative'],1-g['max_angular_derivative'])<.12:
                    test['reject']='coordinate_derivative';continue
                values=[read_field(old,X,z,plan,a,ids,cfg['target_reach'])[0] for z,ids in zip(blocks,idx)]
                e,k,opposed=np.max(values,axis=0)
                test['work']=values
                if k>plan['finite_k'] or opposed>plan['ball_tolerance']:
                    test['reject']='physical_geometry'
                elif e<best-1e-7:
                    best=e;winner=(name,amp,a)
                save()
                print('FIVE_TRIAL',step,name,amp,json.dumps(values),flush=True)
        if winner is not None:
            name,amp,c=winner
            rec['selected']=dict(name=name,amplitude=amp,true_work_peak=best)
            np.savez_compressed(out/f'used-{step}.npz',coefficients=c)
            # Evaluate the old function before appending the new layer to its recursive definition.
            for z in src:
                value,J,_=read_field(old,X,z,plan,c,range(len(z['times'])),cfg['target_reach'])
                z['world']=np.stack(J)
            prevfields.append((plan,c))
        save()
        print('FIVE_STAGE',step,json.dumps([rec['history'],before,rec['selected']]),flush=True)
    for k,z in enumerate(src):
        b=prev.prev.field.Block(z,cfg,1)
        res=b.evaluate((z['world'],z['poles'],z['pole_normals']),.5)
        res['opposed']=prev.prev.all_gaps((z['world'],z['poles'],z['pole_normals']),cfg['target_reach'])
        i=np.flatnonzero(z['times']==.5)[0]
        res['midpoint_transfer']=float(abs(prev.mod.metrics(z['world'][i:i+1])[0]-z['reference']).max())
        res['reference_sha_match']=res['midpoint_transfer']<1e-11
        report['final'].append(res)
        np.savez_compressed(out/f'final-six-{k}.npz',**z)
        save();print('FIVE_HELD',k,json.dumps(res),flush=True)


if __name__=='__main__':
    main()
