"""Resume the stored three-field annulus and move the physical collar controls at both rims."""
import argparse
import json
from pathlib import Path
import time
import traceback
import numpy as np
from scipy.interpolate import BSpline
import r938_continue_the_saved_wide_bridge_in_a_globally_ordered_bounded_cylindrical_chart as parent
import r938_certify_the_released_wide_cylindrical_controls_one_radial_derivative_curve_at_a_time as proof
import r938_relax_the_two_wide_rim_collars_and_fit_the_pointwise_eliminated_horizontal_radius as fit


def restore(z,graph_state,original,hard):
    g=parent.exact.HardControls.__new__(parent.exact.HardControls)
    g.t=z['radial_knots'];g.br=np.unique(g.t);g.fixed=z['inner_baseline'];g.C=g.fixed.copy()
    g.rad=BSpline(g.t,np.eye(g.C.shape[1]),5)
    g.L=float(z['length']);g.radius=float(z['ball_radius']);g.lam=float(z['lam'])
    g.active=z['active'];g.cache={};g.grev=np.mean(np.lib.stride_tricks.sliding_window_view(g.t,5)[1:1+len(g.C[0])],axis=-1)
    g.ports=[]
    for key in ('original_left','original_right'):
        port=parent.cyl.Port.__new__(parent.cyl.Port);port.spec=z[key];g.ports.append(port)
    for key,other in [('meridians','controls'),('source_knots','knots'),('W','W'),('Q','Q'),('gate','gate')]:
        if not np.array_equal(z[key],original[other]):raise ValueError('Original reference mismatch: '+key)
    if g.L!=float(original['length']) or not np.array_equal(g.t,graph_state['t']):raise ValueError('Radial coordinate mismatch')
    shift=z['meridians'][:,-1,1]-hard[1,0,[0,hard.shape[2]//4],2]
    if np.ptp(shift)>3e-8:raise ValueError('Two inconsistent hard-rim disk heights')
    hard[1,0,:,2]+=np.mean(shift)
    return g


def principal_site(W,p,x,u,B):
    I,form,normal,area,_,_,k,_=parent.cart.geometry(W,p[:,None],B)
    branch,i,j=np.unravel_index(np.argmax(abs(k)),k.shape)
    G=fit.matrix(I)[i,j];II=fit.matrix(form)[i,j];inv=np.linalg.inv(np.linalg.cholesky(G))
    ev,vec=np.linalg.eigh(inv@II@inv.T);a,b=inv.T@vec[:,branch]
    parts=[float(a*a*II[0,0]),float(2*a*b*II[0,1]),float(b*b*II[1,1])]
    return dict(physical_parameter=[float(x[i]),float(u[j])],physical_frame_radial_angular=[float(a),float(b/p[i])],
                true_signed_curvature=float(ev[branch]),terms_ss_su_uu=parts,area=float(area[i,j]),
                log_radius=float(np.log(np.linalg.norm(W[0,i,j,:2]))))


def main():
    ap=argparse.ArgumentParser()
    for key in ('config','input','out'):ap.add_argument('--'+key,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());op=cfg['fit'];out=a.out;out.mkdir(exist_ok=True)
    t0=time.perf_counter_ns();doc=dict(status='entered',previous_chart_masters=0,previous_chart_trials=0,
        previous_hard_interval_reconstructions=0,held=[],steps=[],initial_root_reads=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-t0
        f=out/'summary.tmp';f.write_text(json.dumps(parent.plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
    def write(name,**kwargs):
        f=out/name;np.savez_compressed(f,**kwargs);return parent.ident(f)
    def read(group,k):
        item=cfg[group][k];f=a.input/group/item['name']
        if parent.ident(f)!=item:raise ValueError('Different frozen input '+f.name)
        if f.suffix=='.json':return json.loads(f.read_bytes())
        with np.load(f,allow_pickle=False) as inp:return {k:inp[k].copy() for k in inp.files}
    save()
    try:
        doc0=read('chart','summary');definition=read('chart','definition');frozen=read('chart','controls')
        if (doc0['finite_coordinate_definition']!=cfg['chart']['definition'] or doc0['retained_controls']!=cfg['chart']['controls']
                or doc0['status']!='complete' or not doc0['selected_domain']['passed'] or len(doc0['steps'])!=4):
            raise ValueError('Incomplete parent cylindrical certificate')
        H=read('hard','field');ref=read('reference','field')
        hard=np.stack((H['hard_left'],H['hard_right_rotated']))
        g=restore(definition,frozen,ref,hard);C=frozen['C'].copy()
        g.dyadic_source_deviation=max(doc0['source']['source_projection_gap'])
        if cfg['reference']['field']!=doc0['source']['state'] or cfg['hard']['field']!=doc0['source']['radius_input']:
            raise ValueError('The parent references a different pair of physical inputs')
        axes=parent.ref.RadiusAndAxes(definition['meridians'],g.L,ref['physical'][0],definition['source_knots'],
            definition['W'],definition['Q'],definition['gate'],cfg['negative_curvature_blend'],cfg['sign_scale'],*op['reference_quadrature'])
        g.ref=parent.Integral(axes);B=5/g.radius;op['pole_height']=doc0['source']['pole_height']
        old=doc0['attempted_boundary_layouts'][-1]['attempts'][-1]
        if (not old['passed'] or not np.array_equal(g.active,doc0['attempted_boundary_layouts'][-1]['interior_controls']) or
                not np.array_equal(g.br,doc0['attempted_boundary_layouts'][-1]['boundary_knots'])):
            raise ValueError('Source proof belongs to different knots')
        op['direction_check_scale']=float(op['direction_check_scale'])
        directed=proof.RowBounds(g,g.fixed,old,op['interval_cells'])
        doc['source']=dict(controls=cfg['chart']['controls'],definition=cfg['chart']['definition'],
            retained_shoulder_focal=doc0['source']['retained_shoulder_focal_witness'],physical_curvature_budget=B,
            original_certificate=doc0['selected_domain'],reference=cfg['reference']['field'],original_height=op['pole_height'])
        doc['initial_certificate']=directed(C)
        if not doc['initial_certificate']['passed']:raise ValueError('Rowwise source derivative test failed')
        save()
        for j in range(2):
            name='held'+str(j);snap=read('chart',name)
            if doc0['held'][j]['file']!=cfg['chart'][name]:raise ValueError('Unexpected held-map identity')
            x,u=snap['x'],snap['u'];W,_=g.jets(x,u,C);rad=axes.at(x)[1]
            gaps=np.max(np.linalg.norm(W-snap['X'],axis=-1),axis=(1,2))
            pd=np.max(abs(rad[0]-snap['p']))
            if np.max(gaps)>3e-8 or pd>2e-11:raise ValueError('Cannot reproduce a stored physical annulus')
            v=fit.roots.read(snap['X'],rad[0],rad[1],g.lam,g.radius,op['root_eps'])
            doc['initial_root_reads'].append(dict(file=cfg['chart'][name],physical_six_replay=gaps,reference_replay=pd,
                stats=fit.root_summary(v),peak_geometry=principal_site(W,rad[0],x,u,B),field=write('saved-eliminated-radius-%d.npz'%j,x=x,u=u,
                 **{k:v[k] for k in ('root_horizontal','root_gradient_sh_physical','root_gap','simple','window_lower',
                    'window_upper','center_ball_incompatible','eliminated_metric','local_best_metric')})))
            save()
        work=fit.Collar(g,axes,hard,op,*op['work'],.13);guard=fit.Collar(g,axes,hard,op,*op['guard'],.319)
        def measure(c):return [worker.measures(c) for worker in (work,guard)]
        def cost(m):
            return max(parent.fit.score(r,B) for r in m)
        vs=measure(C)
        def state():
            doc['selected_controls']=write('accepted-cylindrical-collar-controls.npz',C=C,t=g.t)
            doc['selected_certificate']=directed(C);doc['work_and_guard']=vs;save()
        state()
        for stage in range(1+op['shape_masters']):
            if stage==0:
                D,plan=work.root_proposal(C);kind='eliminated-radius values and slopes'
            else:
                D,plan=fit.direction(work,C);kind='released-collar physical peak linear program'
            row=dict(stage=stage,method=kind,direction=plan,trials=[]);doc['steps'].append(row)
            if D is None:
                save();break
            row['file']=write('actual-collar-direction-%d.npz'%stage,base=C,direction=D);save()
            before=vs;best=(cost(vs),C,vs,0.)
            for alpha in op['fractions']:
                trial=C+alpha*D;cert=directed(trial);entry=dict(alpha=alpha,directed=cert)
                row['trials'].append(entry)
                if cert['passed']:
                    try:
                        mm=measure(trial);score=cost(mm)
                        good=all(r['kappa']<=p['kappa']*(1+op['curvature_roundoff']) and
                            r['min_area']>=.82*p['min_area'] and r['gram']<=1.05*p['gram']+.001 and
                            r['phase']<=1.08*p['phase']+.001 and r['support']>0 and
                            all(b<=1.08*max(.01,c)+.006 for b,c in zip(r['balls'],p['balls'],strict=True))
                            for r,p in zip(mm,before,strict=True))
                        entry.update(actual=mm,cost=score,geometric_guard=good)
                        if good and score<best[0]-1e-8:best=(score,trial,mm,alpha)
                    except (ValueError,FloatingPointError,np.linalg.LinAlgError) as exc:
                        entry['finite_evaluation_error']=str(exc)
                save()
            _,C,vs,row['selected']=best;state()
            if stage and row['selected']==0:break
        for j in range(2):
            result,x,u,W=parent.snap(g,axes,C,hard,B,op,j)
            rad=axes.at(x)[1];rr=fit.roots.read(W,rad[0],rad[1],g.lam,g.radius,op['root_eps'])
            result.update(eliminated_radius=fit.root_summary(rr),peak_geometry=principal_site(W,rad[0],x,u,B),file=write('held-certified-collar-%d.npz'%j,x=x,u=u,X=W,
                p=rad[0],p_s=rad[1],root=rr['root_horizontal'],simple=rr['simple'],root_slope=rr['root_gradient_sh_physical']))
            doc['held'].append(result);save()
        doc.update(status='complete',scope='Rowwise directed controls and the original full hard-rim proof certify an embedded cylindrical annulus. The two independent samples compare its Cartesian curvature, common fixed metric, ordered phase, both reflected normal balls and normalized mirror frames. The eliminated-radius slope is read only at simple roots.');save()
    except Exception as err:
        doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
