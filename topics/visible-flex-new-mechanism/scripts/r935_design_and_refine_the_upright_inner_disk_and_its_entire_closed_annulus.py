"""Start at two separated hard pieces in an actual connected annulus; freeze and refine one radial metric."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from r935_freeze_the_selected_static_rotor_metric_and_refine_the_complete_physical_family import Ledger,save,solve,merit,weld,write_mesh
from r935_free_rotational_profile_on_an_annulus_between_two_actual_planar_ports import signature
from r935_static_annulus_physical_shell_and_all_relative_cap_angles import Closed,measure
from r935_displacement_for_two_cartesian_endpoint_arrays_and_the_davenport_pencils import farthest
from r935_separated_upright_disk_and_swept_circular_annulus import Rotor,hard
from r935_shared_material_chords_across_all_observed_rotations import extremal


def main(cfg,out,*,surface=None,sampler=Closed,seed_info=None,seed_radius=2.85):
    book=Ledger();R=Rotor(cfg['body']) if surface is None else surface;initial=R.seed(cfg['seed']);q=initial.copy()
    meshes=[sampler(R,g) for g in cfg['training']];hold=sampler(R,cfg['validation'])
    phases=np.pi*np.array(cfg['phases']);hp=np.pi*np.array(cfg['validation_phases'])
    doc=dict(identity=cfg['identity'],seed=q.tolist(),bounds_at_seed=(dict(D_upper=5.70,material_lower=1.71,
              inner_outer_collar_separation_lower=1.14,closed_embedding=True,positive_image_discrepancy=True) if seed_info is None else seed_info),
              design=[],fixed=[],reference=None,qualified=False,continuous_qualification=False)
    out.mkdir(parents=True,exist_ok=True)
    def cp():
        doc.update(controls=q.tolist(),calls=book.counts,exclusive_ns=book.ns);save(out/'summary.json',doc)
    def read(q,g,ref,ph,der=False):
        key=(q.tobytes(),id(g),None if ref is None else ref.tobytes(),tuple(ph),der)
        if key in book.cached:return book.cached[key]
        def one():
            v,rows=measure(g,q,ref,ph,cfg,der)
            H=hard(R,q);lb=H['hard_registered_absolute_lower'];D=v['D']
            dl=None if seed_radius is None else seed_radius+np.linalg.norm(q[1:4]-initial[1:4])+R.b*abs(q[0]-initial[0])+np.linalg.norm(q[4:].reshape(-1,3),axis=1).sum()
            v['hard_pair']=H;v['actual_continuous_diameter_upper_model']=None if dl is None else float(2*dl)
            v['hard_lower_over_diameter_upper_model']=None if dl is None else float(lb/(2*dl))
            v['original_finite_sweep_lower_over_sampled_D']=v['registered_lower_over_sampled_D']
            if lb/D>v['registered_lower_over_sampled_D']:
                v['registered_lower_over_sampled_D']=lb/D
                v['selected_material_bound']='the two complete rigid disks at the half turn'
                if der:
                    rows=[r for r in rows if r[0]!='material']
                    Y=g.evaluate(q)[:,0];d,i,j=farthest(Y);_,J=g.evaluate(q,ids=[i,j],der=True)
                    dD=(Y[i]-Y[j])@(J[0,0]-J[1,0])/np.sqrt(d)
                    grad=np.zeros(len(q));a,b=R.a,R.b
                    if H['proper_lower']<=H['improper_lower']:
                        ang=q[0];v0=a*a+b*b+2*a*b*np.cos(ang)
                        grad[0]=2*a*b*(np.cos(ang)/np.sqrt(v0)+a*b*np.sin(ang)**2/v0**1.5)
                    elif H['improper_lower']<b:grad[3]=1
                    rows.append(('material',1-lb/(.3*D),-grad/(.3*D)+lb*dD/(.3*D**2)))
            else:v['selected_material_bound']='two-handed numerical lower from the sampled phases'
            ch,rr=extremal(g,q,ph,D,cfg,der)
            v['shared_chord']=ch
            # Both normalized distance deficits enter this model; the true sphere and cross-time chord are saved separately.
            rows.extend(('ball',r[1],r[2]) for r in rr)
            return v,rows
        val=book.call('complete spatial metric, ordered spheres, same label chords and half-turn stiff ports',one)
        if len(book.cached)>18:book.cached.clear()
        book.cached[key]=val
        return val
    def score(v,w):
        return merit(v,w)+cfg['chord_weight']*max(0.,v['shared_chord']['peak'])
    def advance(q,ref,name,epochs):
        for k in range(epochs):
            if time.monotonic()-book.origin>cfg['seconds']-cfg['final_reserve']:break
            old=[read(q,g,ref,phases,True) for g in meshes];w=cfg['objectives'][k%len(cfg['objectives'])]
            start=[score(e[0],w) for e in old]
            directions,details=book.call('full polar pose and Cartesian directions',lambda:solve(q,[e[1] for e in old],R,cfg,w,k))
            rec=dict(base=[e[0] for e in old],linear=details,trials=[]);doc[name].append(rec);ok=False
            for mode,d in directions:
                for scale in cfg['steps']:
                    x=q+scale*d
                    if np.max(abs(x-q))<1e-12:continue
                    try:v=[read(x,g,ref,phases)[0] for g in meshes]
                    except (ValueError,np.linalg.LinAlgError,FloatingPointError) as ex:
                        rec['trials'].append(dict(method=mode,scale=scale,error=repr(ex)));continue
                    ms=[score(t,w) for t in v]
                    ok=bool(all(m<n-1e-6 for m,n in zip(ms,start)) and all(t['duplicates']==0 for t in v))
                    if ref is not None:ok=ok and all(t['eta']<=s[0]['eta']+.005 for t,s in zip(v,old))
                    rec['trials'].append(dict(method=mode,scale=scale,score=ms,actual=v,accepted=ok))
                    if ok:q=x;rec['accepted_controls']=q.tolist();break
                if ok:break
            doc['current_controls']=q.tolist();cp()
            print('UPRIGHT_STATIC_DISK_STEP',name,k,ok,[x[0]['eta'] for x in old],
                  [x[0]['k_tau'] for x in old],[x[0]['registered_lower_over_sampled_D'] for x in old],flush=True)
            if not ok:break
        return q
    q=advance(q,None,'design',cfg['design_steps']);fixed=q.copy()
    desc=dict(body=cfg['body'],definition=cfg.get('material_definition','angular tangent Gram mean of the retained swept-circle and Cartesian field'),
              coefficients_hex=[float(x).hex() for x in fixed])
    doc['reference']=dict(descriptor=desc,sha256=signature(desc));cp()
    q=advance(q,fixed,'fixed',cfg['refinement_steps'])
    v=read(q,hold,fixed,hp)[0];doc['independent']=v;doc['seams']=book.call('two fixed open collar seam readings',lambda:weld(R,q))
    for j,ph in enumerate([0.,np.pi/2,np.pi]):
        book.call('save retained complete phase mesh',lambda j=j,ph=ph:write_mesh(out/('phase-'+str(j)+'.ply'),hold,q,ph))
    cp();print('UPRIGHT_STATIC_DISK_FINAL',doc['reference']['sha256'],
             [sum('accepted_controls' in x for x in doc[n]) for n in ('design','fixed')],
             sum(book.counts.values()),sum(book.ns.values()),{k:v[k] for k in ['eta','D','k_tau','k_at','all_angle_squared_ball_min',
             'ball_pair','registered_lower_over_sampled_D','hard_pair','hard_lower_over_diameter_upper_model']},
             v['shared_chord']['witnesses'][0],doc['seams'],flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--config',type=Path,required=True);ap.add_argument('--output',type=Path,required=True)
    x=ap.parse_args();main(json.loads(x.config.read_text()),x.output)
