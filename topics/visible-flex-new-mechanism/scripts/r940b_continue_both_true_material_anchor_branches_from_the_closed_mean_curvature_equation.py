"""Select compatible whole-sphere mean-curvature fields and test their integrated physical paths."""
import argparse,json
from pathlib import Path
import numpy as np
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import actual,Fields,Samples,ID
from r940b_compensated_full_sphere_motion_on_refinable_quadratic_time_keyframes import Atlas,carried
from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import phase_zero_diameter
from r940b_advance_the_actual_refinable_motion_by_two_material_frame_rates_and_one_position_solve import ok
from r940b_recover_the_two_frame_proposals_with_exact_material_anchors_and_spatial_polar_correction import read_rule,reduced
from r940b_integrate_the_selected_closed_mean_field_and_fit_both_derivatives_of_the_full_position import Integrate
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,measured,listify


@measured('B11_true_endpoint_and_interior_mean_tensor_recovery_for_each_saved_branch')
def seeds(G,nodes):
    m=G.mean;c=[m.actual_increment(q) for q in nodes]
    # A second signed spatial direction, phased away from the zero initial configuration.
    # Its coefficients are projected on the observed material field space, including its
    # weak conformal compatibility. The numerical six fields are measured separately.
    x=G.a.Y[:,0];X=x-m.mass@x;v=np.linalg.eigh((X*m.mass[:,None]).T@X)[1]
    sig=(m.n@v[:,-1])*np.tanh(3.4*X@v[:,0]/G.a.D)
    z=m.F.T@(m.mass*sig);h=m.F@z
    z/=max(1.e-9,np.sqrt(m.mass@(h*h)));return np.stack(c),z


@measured('B11_correct_the_nonlinear_mean_field_at_every_time_node_and_integrate_all_edges')
def path(G,source,co,other,gain,drive,width,blend,D):
    curve=[source[0]];reports=[];total=len(source)-1
    if np.any(source[0]):raise ValueError('the frozen physical first image changed')
    for j in range(1,total+1):
        t=j/total;s=t*t*(3-2*t)
        init=co[j]+drive*s*other/D
        c,gauss=G.mean.correct(init,gain,1/(.1*D),6)
        q,graph=G.reconstruct(c,width,source[j],.3)
        curve.append(source[j]+blend*(q-source[j]))
        reports.append(dict(node=j,gauss=gauss,pose=graph,mean_coefficients=c))
    return np.stack(curve),reports


def active_front(rows,limit):
    chosen=[]
    for bound in (.008,.025,.08,.25,.75,2.):
        avail=[v for v in rows if v[2]['time_envelope']<=bound and v[2]['curvature']<=1.18]
        if avail:
            v=max(avail,key=lambda k:k[2]['lower'])
            if v[0] not in chosen:chosen.append(v[0])
    if rows:
        v=min(rows,key=lambda z:z[2]['time_envelope']+max(0,z[2]['curvature']-1.)*3)
        if v[0] not in chosen:chosen.insert(0,v[0])
    return chosen[:limit]


def main(donor,returned,out):
    out.mkdir(parents=True,exist_ok=True);arrays={};st=dict(parent=46522027566,complete=False,fixed_metric=ID,
        branches=[],whole_material_metric=False,whole_reach_verified=False,strict_delta_E=False)
    def save():
        st['scientific_calls']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        f=out/'summary.tmp';f.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        a=out/'fields.tmp.npz';np.savez_compressed(a,**arrays);a.replace(out/'mean-curvature-paths.npz')
    try:
        uuid=next(returned.rglob('pinned-frames.npz'));old=json.loads(uuid.with_name('summary.json').read_text())
        if not old['complete'] or old['fixed_metric']!=ID or old['parent']!=46514037929 or len(old['branches'])!=2:
            raise ValueError('the complete two-branch material-anchor return is required')
        with np.load(uuid,allow_pickle=False) as f:previous={k:f[k] for k in f.files}
        for k in ('ambient_centres','ambient_widths','coordinate_origin','scale','fit_indices','retained_136_indices'):
            arrays[k]=previous[k]
        w,_=actual(donor);space=Fields();G=Integrate(w,space,previous,32)
        g=Samples(w,space,59,104,.681);h=Samples(w,space,69,136,.391);hold=Samples(w,space,83,160,.537)
        grids=[Atlas(grid,previous,np.arange(grid.n)) for grid in (g,h,hold)]
        fit=Atlas(g,previous,previous['fit_indices']);D=max(old['D'],phase_zero_diameter(hold))
        cp=carried(g,old['original_material_partners']);st.update(D=D,earlier_sampled_D=old['D'],conformal_projection=G.mean.info,
            actual_position_graph=dict(nodes=G.n,edges=len(G.i),meridians=32),original_material_partners=old['original_material_partners'])
        save()
        for no,branch0 in enumerate(old['branches']):
            count=int(branch0['accepted_spatial_corrections']);key=('accepted_' if count else 'baseline_')+str(no);nodes=previous[key]
            branch=dict(index=no,parent_array=key,retained_material_anchor_corrections=count,new_spatial=0,new_maps=0,proposals=[],full=[])
            st['branches'].append(branch);arrays['origin_'+str(no)]=nodes
            if abs(D-old['D'])<=1.e-13:
                parent=branch0['accepted_rules'] if count else branch0['baseline_in_the_new_eight_time_sections']
            else:parent=[reduced(read_rule(a,nodes,D,cp if j==0 else (),True)) for j,a in enumerate(grids[:2])]
            parent=list(parent)+[reduced(read_rule(grids[2],nodes,D,(),True))]
            branch['parent_rules']=parent;co,other=seeds(G,nodes);arrays['mean_source_'+str(no)]=co
            rows=[]
            for no_op,(gain,drive,width,blend) in enumerate(((1.,0.,.028,.28),(1.,0.,.052,1.),
                    (2.6,0.,.028,.55),(10.,0.,.042,.6),(1.,.34,.032,.75),(1.,-.34,.032,.75),
                    (2.,.65,.055,1.),(2.,-.65,.055,1.),(20.,0.,.07,1.))):
                try:
                    new,tr=path(G,nodes,co,other,gain,drive,width,blend,D);r=reduced(read_rule(fit,new,D,(),False))
                    if not np.isfinite([r['time_envelope'],r['curvature'],r['lower']]).all():raise ValueError('nonfinite trial')
                    branch['proposals'].append(dict(index=no_op,parameters=[gain,drive,width,blend],coarse=r,connection=tr))
                    rows.append((no_op,new,r))
                except (ArithmeticError,ValueError,np.linalg.LinAlgError,RuntimeError) as exc:
                    branch['proposals'].append(dict(index=no_op,error=type(exc).__name__+': '+str(exc)))
                save()
            best=None;selected=active_front(rows,5)
            for which,new,r in rows:
                if which not in selected:continue
                obs=[reduced(read_rule(a,new,D,cp if j==0 else (),True)) for j,a in enumerate(grids)]
                branch['full'].append(dict(index=which,rules=obs))
                safe=all(ok(v) for v in obs)
                good=all((a['time_envelope']<.97*b['time_envelope'] and a['lower']>=.98*b['lower']) or
                         (a['time_envelope']<=1.05*b['time_envelope'] and a['lower']>1.08*b['lower'])
                         for a,b in zip(obs,parent,strict=True))
                score=max(a['time_envelope']/max(.001,b['time_envelope'])-.4*a['lower']/max(.001,b['lower'])
                          for a,b in zip(obs,parent,strict=True))
                if safe and good and (best is None or score<best[0]):best=(score,which,new,obs)
                save()
            if best is not None:
                _,which,new,obs=best;branch.update(new_spatial=1,selected=which,final=obs)
                arrays['accepted_'+str(no)]=new
            else:branch['final']=parent
            save()
        st['complete']=True
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();report=[dict(index=b['index'],parent=b['parent_array'],new_spatial=b['new_spatial'],final=b.get('final'),
                           selected=b.get('selected'),finite_cases=len(b['full'])) for b in st['branches']]
        print(json.dumps(dict(complete=st['complete'],error=st.get('error'),branches=report,exclusive_scientific_ns=st['exclusive_scientific_ns']),
                         default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('donor','source','out'):p.add_argument(k,type=Path)
    arg=p.parse_args();main(arg.donor,arg.source,arg.out)
