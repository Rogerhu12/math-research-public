"""Use positive TOTAL block proposals for unrecorded H040 return-105 directions only.

This class does not evaluate a trial or change the line search. Retained
directions are consumed through their actual recorded method. Stored TOTAL
gradients and accepted coordinate steps are the sole secant data.
"""
from hashlib import sha256
from io import BytesIO
import inspect
import json
from pathlib import Path
import textwrap

import propose_from_positive_measured_TOTAL_blocks_in_a_reduced_trust_ball_4f20805d as block

HERE=Path(__file__).resolve()
ROOT=HERE.parents[1]
ALGORITHM=["scripts/propose_from_positive_measured_TOTAL_blocks_in_a_reduced_trust_ball_4f20805d.py","c0787d8c99b34d3f985ca874e7391efd1914f14b52cef601882637031393e04b"]
OBSERVATIONS=["results/runs/48502768133/extension-1-read-H040-return105-stored-positive-block-model-on-70-steps/output/H040_positive_block_total_secants_held_out_actual_audit.json","9acbe6d6d7b1b496358b3d9d1c12f5880385c75fef7e946d377e0ade7ab173a7"]
SCHEMA='q151-return105-measured-positive-total-block-v1'
MODE='positive block TOTAL trust step, 40 prior steps, complement 16'
MODEL='positive_block_total_'
TRIAL='measured_block_trial_'
CONFIG=dict(history_window=40,seed=16.,rel_cut=1.e-6,positive_cut=1.e-9)
check=block.check


def contract(helper,quality,anchor):
    check((ROOT/ALGORITHM[0]).resolve()==Path(block.__file__).resolve() and
          helper.digest(ROOT/ALGORITHM[0])==ALGORITHM[1] and
          helper.digest(ROOT/OBSERVATIONS[0])==OBSERVATIONS[1],
          'Different positive-block method or actual observations')
    observed=json.loads((ROOT/OBSERVATIONS[0]).read_bytes())
    r,=[r for r in observed['results'] if r['key']=='40/16']
    check(r['held_out_completed']==r['prediction_better_than_constant']==14 and
          r['other_models']['positive_predicted_decrease']==11 and
          r['terminal_candidate']['step']=='8495e3d1c7b72a0e83f1fa2193d9995a9d7e7664193d73c26a9bb14798a8cbed',
          'Different measured candidate evidence')
    quality.policy()
    return dict(schema=SCHEMA,proposal=[HERE.relative_to(ROOT).as_posix(),helper.digest(HERE)],
                algorithm=ALGORITHM,observations=OBSERVATIONS,mode=MODE,config=CONFIG,
                anchor=anchor,source_integrations_per_direction=0,old_directions_changed=False,
                original_acceptance_changed=False,stored_shell_secant_y_used=False)


def select(np,steps,changes,g,radius):
    model=block.BlockSecants(steps,changes,**{k:v for k,v in CONFIG.items() if k!='history_window'})
    p,info=model.trust(g,radius)
    return p,info,model


def bank(helper,folder,out,meta,arrays,raw,np):
    body=BytesIO()
    doc=dict(meta,payload={k:raw(v) for k,v in arrays.items()})
    np.savez_compressed(body,metadata=np.array(helper.encoded(doc).decode()),**arrays)
    data=body.getvalue()
    name=folder/(MODEL+sha256(data).hexdigest()+'.npz')
    check(len(data)<5000000,'Large block certificate')
    if name.exists():check(name.read_bytes()==data,'Changed saved block')
    else:
        name.parent.mkdir(parents=True,exist_ok=True)
        tmp=name.with_suffix('.tmp');tmp.write_bytes(data);tmp.replace(name)
    return helper.reference(name,out)


def validate(np,raw,m,a,epoch,owner,direction):
    check(m['epoch']==epoch and m['owner']==owner and
          set(a)=={'S','Y','Q','B','gradient','delta'} and
          a['S'].shape==a['Y'].shape==(40,650) and a['B'].shape==a['Q'].shape==
          (650,m['fit']['retained_positive_rank']) and 1<=a['Q'].shape[1]<=40 and
          a['gradient'].shape==a['delta'].shape==(650,) and
          all(v.dtype==np.float64 and np.isfinite(v).all() for v in a.values()) and
          m['payload']=={k:raw(v) for k,v in a.items()},'Different model owner or arrays')
    fit,t=m['fit'],m['candidate']
    p,g,Q,B=(a[k] for k in ('delta','gradient','Q','B'))
    check(fit['steps']==raw(a['S']) and fit['total_changes']==raw(a['Y']) and
          raw(p)==t['step']==direction['delta'] and raw(g)==owner['gradient'] and
          t['slope_Nmm']==direction['slope_Nmm']<0 and t['shift']==direction['shift']>=0 and
          t['radius']==direction['radius']==owner['radius'] and
          direction['mode']==MODE and t['curvature_Nmm']>0 and t['predicted_decrease_Nmm']>0 and
          fit['seed']==CONFIG['seed'] and fit['positive_cut']==CONFIG['positive_cut'] and
          fit['rel_cut']==CONFIG['rel_cut'] and fit['width']==len(m['sources'])==40,
          'Different block direction, curvature or numerical policy')
    action=B@(B.T@p)+CONFIG['seed']*(p-Q@(Q.T@p))
    n=block.norm(p)
    check(0<n<=owner['radius']*(1+1.e-12) and
          block.norm(action+g+t['shift']*p)<1.e-5*block.norm(g) and
          abs(t['shift']*(owner['radius']-n))<1.e-8*block.norm(g) and
          block.norm(Q.T@Q-np.eye(Q.shape[1]))<1.e-9 and
          abs(t['curvature_Nmm']-float(action@p))<1.e-8*n*block.norm(g),
          'Saved block proposal fails its own trust-model checks')
    return t


def search_class(base,legacy,helper,quality,epoch):
    np,raw=legacy.np,legacy.raw
    src=inspect.getsource(helper.recent_samples)
    check(src.count("policy()['history_window']")==1,'Unexpected total history selector')
    env=dict(helper.recent_samples.__globals__,policy=lambda:CONFIG)
    exec(compile(src,str(HERE)+'::actual_recent_steps','exec'),env)
    history=env['recent_samples']
    choose=textwrap.dedent(inspect.getsource(legacy.MaterialSearch.choose))
    old="mode='updated material secants after an accepted field'"
    tag="    write_arrays(filename,meta,x=x,d=d,gradient=v[1],delta=step)"
    check(choose.count(old)==choose.count(tag)==1,'Different original direction writer')
    src=choose.replace(old,'mode=BLOCK_MODE').replace(tag,
        "    meta['positive_block_model']=self.block_reference\n"+tag)
    env=dict(legacy.MaterialSearch.choose.__globals__,BLOCK_MODE=MODE)
    exec(compile(src,str(HERE)+'::original_commit','exec'),env)
    original=env['choose']

    class BlockSearch(base):
        def choose(self,ctrl,x,d,v,h,radius,i,direction):
            self.block=None;self.block_accepted=None
            folder=self.folder/str(i);path=folder/'direction.npz'
            if path.exists():
                saved,_=legacy.read_arrays(path,{})
                if saved['mode']!=MODE:
                    return super().choose(ctrl,x,d,v,h,radius,i,direction)
            check(i>=71,'Block proposal before the retained 70th direction')
            parent=dict(i=i,x=raw(x),d=raw(d),gradient=raw(v[1]),radius=radius,
                        operator=ctrl.operator_identity,W=raw(ctrl.W),A=raw(ctrl.A),H0=raw(ctrl.shell._reference))
            if not path.exists():
                rows,missing=history(self,ctrl,x,d,v,radius,i,legacy)
                if missing or len(rows)!=40:
                    return super().choose(ctrl,x,d,v,h,radius,i,direction)
                S,Y=(np.stack([r[j] for r in rows]) for j in (0,1))
                try:
                    p,t,fit=select(np,S,Y,v[1],radius)
                except (np.linalg.LinAlgError,FloatingPointError,ValueError):
                    return super().choose(ctrl,x,d,v,h,radius,i,direction)
                meta=dict(epoch=epoch,owner=parent,sources=[r[2] for r in rows],fit=fit.info,candidate=t)
                arrays=dict(S=S,Y=Y,gradient=v[1],delta=p,Q=fit.Q,B=fit.B)
                self.block_reference=bank(helper,folder,self.out,meta,arrays,raw,np)
                def selected(_h,_g,_radius):
                    check(raw(_g)==parent['gradient'] and _radius==radius,'Changed current gradient or radius')
                    return p.copy(),t['shift']
                result=original(self,ctrl,x,d,v,h,radius,i,selected)
            else:
                result=original(self,ctrl,x,d,v,h,radius,i,direction)
            ref=self.record['positive_block_model']
            model=folder/(MODEL+ref['sha256']+'.npz')
            check(helper.reference(model,self.out)==ref,'Different retained block model')
            with np.load(model,allow_pickle=False) as f:
                m=json.loads(f['metadata'].item())
                a={k:f[k].copy() for k in f.files if k!='metadata'}
            self.block=validate(np,raw,m,a,epoch,parent,self.record)
            return result

        def decision(self,i,alpha,nx,nd,trial,other,v,slope,ok):
            if self.block is None:
                return super().decision(i,alpha,nx,nd,trial,other,v,slope,ok)
            legacy.MaterialSearch.decision(self,i,alpha,nx,nd,trial,other,v,slope,ok)
            model=quality.scalar_model(alpha,float(slope),self.block['curvature_Nmm'],float(v[0]),float(other[0]))
            r=dict(i=i,alpha=float(alpha),x=raw(nx),d=raw(nd),source=self.record['positive_block_model'],
                   slope_Nmm=float(slope),parent_Nmm=float(v[0]),trial_Nmm=float(other[0]),
                   model=model,accepted=bool(ok),radius=self.record['radius'],next_radius=None)
            path=self.folder/str(i)/(TRIAL+float(alpha).hex()+'.json')
            helper.save(path,r)
            if ok:self.block_accepted=(path,r)

        def updated_radius(self,i,alpha,delta,radius):
            if self.block is None:return super().updated_radius(i,alpha,delta,radius)
            check(self.block_accepted is not None and self.record['i']==i and
                  raw(delta)==self.record['delta'] and self.record['radius']==radius,
                  'Different accepted positive block')
            path,r=self.block_accepted
            check(r['accepted'] and r['alpha']==alpha,'Changed actual trial acceptance')
            n=float(np.linalg.norm(delta))
            value,reason=quality.quality_radius(quality.policy(),MODE,alpha,n,radius,r['model'])
            r.update(next_radius=float(value),reason=reason,step_norm=n)
            helper.save(path,r)
            return value

    return BlockSearch
