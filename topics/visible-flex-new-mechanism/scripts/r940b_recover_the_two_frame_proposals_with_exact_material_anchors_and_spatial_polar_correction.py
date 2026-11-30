"""Correct the two saved finite frame proposals, keeping the four-section accepted parent separately."""
import argparse,json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import actual,Fields,Samples,ID
from r940b_compensated_full_sphere_motion_on_refinable_quadratic_time_keyframes import Atlas,carried
from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import phase_zero_diameter,label
from r940b_true_material_polar_frames_and_noncommuting_time_dependent_Cartesian_projection import Project
from r940b_advance_the_actual_refinable_motion_by_two_material_frame_rates_and_one_position_solve import assess,ok,small
from r940b_prescribed_material_anchor_displacement_and_full_cartesian_metric_correction import Pinned
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,measured,listify


@measured('B11_whole_time_two_tangent_Gram_envelopes_on_every_material_sample_of_each_spatial_segment')
def time_bounds(a,nodes,cuts):
    tangent=a.L@a.Y[:,1:3];D=[a.L@a.delta(q)[:,1:3] for q in nodes];best=-np.inf
    for j,(z1,z2) in enumerate(zip(D[:-1],D[1:],strict=True)):
        T=tangent+z1;delta=z2-z1
        debit=np.linalg.eigvalsh(delta@delta.swapaxes(1,2))[:,1]/(4*cuts**2)
        old=np.linalg.eigvalsh(T@T.swapaxes(1,2))
        for k in range(cuts):
            M=T+(k+1)/cuts*delta;s=np.linalg.eigvalsh(M@M.swapaxes(1,2))
            cap=np.maximum(1-np.minimum(old[:,0],s[:,0])+debit,np.maximum(old[:,1],s[:,1])-1.)
            if not np.all(np.isfinite(cap)):raise ArithmeticError('unresolved whole-segment Gram envelope')
            i=int(np.argmax(cap))
            if cap[i]>best:
                best=float(cap[i]);peak=dict(segment=j,subinterval=k,material=label(a.g,int(a.ids[i])))
            old=s
    return best,peak


def at_fraction(nodes,t):
    s=min(len(nodes)-2,int(t*(len(nodes)-1)));u=t*(len(nodes)-1)-s
    u=u**3*(10.+u*(-15.+6.*u))
    return (1-u)*nodes[s]+u*nodes[s+1]


def read_rule(a,nodes,D,car,full):
    t=np.linspace(0.,1.,2*len(nodes)-1 if full else len(nodes))
    report=assess(a,[at_fraction(nodes,s) for s in t],t,D,car,full)
    result=small(report);result['time_envelope'],result['time_envelope_peak']=time_bounds(a,nodes,8 if full else 3)
    if full:result['phases']=report['phases']
    return result


def reduced(r):return {k:v for k,v in r.items() if k!='phases'}


def main(donor,source,out):
    out.mkdir(parents=True,exist_ok=True);arrays={};st=dict(complete=False,fixed_metric=ID,
        parent=46514037929,accepted_four_section_path_updates=2,accepted_frame_updates=0,branches=[],
        continuous_spatial_metric=False,continuous_reach=False,strict_delta_E=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        f=out/'summary.tmp';f.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        f=out/'pinned.tmp.npz';np.savez_compressed(f,**arrays);f.replace(out/'pinned-frames.npz')
    try:
        path=next(source.rglob('positions-at-all-times.npz'));old=json.loads(path.with_name('summary.json').read_text())
        if not old['complete'] or old['material']!=ID or old['new_updates']!=0 or old['parent_run']!=46511613293:raise ValueError('wrong actual frame return')
        with np.load(path,allow_pickle=False) as zz:f={k:zz[k] for k in zz.files}
        w,_=actual(donor);sp=Fields();g=Samples(w,sp,59,104,.681);h=Samples(w,sp,69,136,.391)
        ix=f['fit_indices'];ii=f['retained_136_indices'];fit=Atlas(g,f,ix);extra=Atlas(h,f,ii)
        for name in ('Y','h','L'):setattr(fit,name,np.concatenate([getattr(fit,name),getattr(extra,name)]))
        fit.B=[np.vstack([u,v]) for u,v in zip(fit.B,extra.B,strict=True)]
        fit.ids=np.arange(len(fit.Y));fit.g=SimpleNamespace(names=np.r_[g.names[ix],h.names[ii]],material=np.vstack([g.material[ix],h.material[ii]]))
        real=[Atlas(g,f,np.arange(g.n)),Atlas(h,f,np.arange(h.n))]
        D=max(old['sampled_phase_zero_D'],phase_zero_diameter(g),phase_zero_diameter(h))
        contacts=carried(g,old['original_material_partners']);st['original_material_partners']=old['original_material_partners'];st['D']=D
        proj=Project(fit,f['reference_nodes'],f['reference_quadratic'])
        # Preserve the saved signed material frame fields and both actual axis directions.
        proj.w=(f['w'],f['dw']);proj.z=(f['z'],f['dz']);proj.axes=f['frame_axes'];proj.meridian=proj.axes[0]
        # Store the complete spatial basis identity along with every new path.
        for k in ('ambient_centres','ambient_widths','coordinate_origin','scale','fit_indices','retained_136_indices'):arrays[k]=f[k]
        seeds=[old['finite_tradeoffs'][k]['parameters'] for k in ('0.03','0.12')]
        for no,p in enumerate(seeds):
            times=np.linspace(0.,1.,9);curves=np.stack([z[0] for z in proj.path(times,p)])
            arrays['baseline_'+str(no)]=curves;save()
            pin=Pinned(proj,curves[-1]);anchors=[label(fit.g,int(i)) for i in pin.ids]
            branch=dict(source_parameters=p,previous_status='real_unaccepted_frame_proposal',anchor_labels=anchors,
                        anchor_weights=pin.weights,anchor_selection=pin.anchor_selection,proposals=[],full=[],accepted_spatial_corrections=0)
            st['branches'].append(branch);arrays['baseline_'+str(no)]=curves
            baseline=[read_rule(a,curves,D,contacts if j==0 else (),True) for j,a in enumerate(real)]
            branch['baseline_in_the_new_eight_time_sections']=[reduced(r) for r in baseline];save()
            options=[]
            for gain in (1.,1.8,4.,10.,24.,48.):
                for width in (.011,.038):
                    try:
                        nodes,obs=pin.path(curves,gain,width,4);r=read_rule(fit,nodes,D,(),False)
                        key=dict(anchor_gain=gain,Hessian_length=width,iterations=4);branch['proposals'].append(dict(parameters=key,coarse=r,anchors=obs))
                        if np.isfinite([r['curvature'],r['time_envelope'],r['lower']]).all() and r['curvature']<1.14:
                            options.append((nodes,key,r,obs))
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:branch['proposals'].append(dict(gain=gain,width=width,error=str(e)))
            chosen=[]
            for limit in (.012,.035,.09,.25,.7):
                band=[z for z in options if z[2]['time_envelope']<=limit]
                if band:
                    k=max(band,key=lambda z:z[2]['lower'])
                    if all(k[1]!=v[1] for v in chosen):chosen.append(k)
            if options:
                k=min(options,key=lambda z:z[2]['time_envelope'])
                if all(k[1]!=v[1] for v in chosen):chosen.append(k)
            best=None;front={}
            for nodes,meta,rough,certificate in chosen:
                obs=[read_rule(a,nodes,D,contacts if j==0 else (),True) for j,a in enumerate(real)]
                branch['full'].append(dict(parameters=meta,rules=[reduced(r) for r in obs],anchor_certificates=certificate))
                if all(ok(r) for r in obs):
                    e=max(r['time_envelope'] for r in obs);a0=min(r['lower'] for r in obs)
                    for limit in (.012,.035,.09,.25,.7):
                        if e<limit and (str(limit) not in front or front[str(limit)]['material_lower']<a0):
                            front[str(limit)]=dict(parameters=meta,material_lower=a0,finite_space_all_time_metric=e)
                    good=all((r['time_envelope']<.96*b['time_envelope'] and r['lower']>=.98*b['lower']) or
                             (r['time_envelope']<=1.025*b['time_envelope'] and r['lower']>1.06*b['lower'])
                             for r,b in zip(obs,baseline,strict=True))
                    score=max(r['time_envelope']/max(b['time_envelope'],1e-12)-.35*r['lower']/max(b['lower'],1.e-8)
                              for r,b in zip(obs,baseline,strict=True))
                    if good and (best is None or score<best[0]):best=(score,nodes,meta,obs)
                save()
            branch['finite_frontier']=front
            if best is not None:
                _,nodes,meta,obs=best;arrays['accepted_'+str(no)]=nodes
                branch.update(accepted_spatial_corrections=1,accepted=meta,accepted_rules=[reduced(r) for r in obs])
            save()
        st['complete']=True
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();brief=[{k:v for k,v in b.items() if k not in ('proposals','full','anchor_labels','anchor_weights')} for b in st['branches']]
        print(json.dumps(dict(complete=st['complete'],error=st.get('error'),branches=brief,exclusive_scientific_ns=st['exclusive_scientific_ns']),default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('donor',type=Path);p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();main(a.donor,a.source,a.output)
