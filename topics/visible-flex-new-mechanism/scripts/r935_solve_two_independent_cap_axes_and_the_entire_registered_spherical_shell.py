"""Solve the complete registered shell from H23 with independent cap axes under the December 1 material criterion."""
import argparse
import json
from copy import copy
from pathlib import Path
import numpy as np

from r885_complete_named_scientific_operands import sha,raw,put
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material
from r935_restore_the_actual_equatorial_spatial_trial_and_its_registered_controls import restore
from r935_independent_cap_axes_and_full_cartesian_wings import Design,Body,Mesh
from r935_continuous_phase_contacts_between_two_cap_axes import all_phases
from r935_identifiable_cap_circle_distances_for_independent_axes import mark_certificate
from r935_actual_long_shoulder_cartesian_curvature_contacts_and_image import Report,gram,geometry,inner_ball_diameter
from r935_common_material_witness_and_both_rolling_ball_center_sets import extent
from r935_matched_material_motion_and_unlabelled_body_inertia_on_the_equatorial_shell import material_displacement,certificate_derivative,squared_binary_lower
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid,merit,solve_step

KINDS=('metric','curvature','ball','inner_diameter','material_motion')
FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def observe(S,g,ph,reg,grad,hold):
    clouds=[Mesh(S,g,float(b)) for b in ph];c0=clouds[0]
    if c0.beta!=0 or clouds[-1].beta!=np.pi:raise ValueError('missing endpoint phase')
    D,ends,dD=extent(c0,grad)
    if dD is None:dD=np.zeros(S.basis.count)
    R=Report(6,grad);M=S.base.reference(g.y)['M']
    parts=[];regrows=[]
    for C in clouds:
        geom=Report(1,False) if hold else None
        geometry(R,C,D,dD);inner_ball_diameter(R,C,D,dD,ends)
        components=[]
        for ids in (C.upper,C.lower):
            tmp=copy(C);tmp.upper=ids;gram(R,tmp,M)
            G=C.g[ids].reshape(len(g.y),len(g.p),2,2)
            L=np.linalg.cholesky(M);I=np.linalg.inv(L)
            h=I[:,None]@G@I.transpose(0,2,1)[:,None]-np.eye(2)
            components.append(np.abs(h).max(axis=(0,1)).tolist())
        part=dict(beta=C.beta,gram_components=components,duplicates=int(C.duplicates),
                  seam_component_upper=C.seam,chi=int(C.full['chi']))
        if hold:
            geometry(geom,C,D,dD)
            part.update(k_tau=1+geom.peak['curvature'][0],ball=geom.peak['ball'][1]['squared_clearance'])
        parts.append(part)
        if C.beta==0:continue
        if not np.array_equal(C.faces,c0.faces):raise ValueError('different registered topology')
        info=S.book.unit('material matching on both components of O(3) for the complete two-axis shell',
            [S.tag(),g.id,C.beta,reg],lambda:material_displacement(c0.Y[:,0],C.Y[:,0],reg))
        regrows.append((C,info))
    C,am=max(regrows,key=lambda a:a[1]['lower'])
    R.peak['material_motion']=(1-am['lower']/(.3*D),dict(beta=C.beta,distance=am['lower']))
    if grad:
        for comp in am['components']:
            d=certificate_derivative(c0,C,comp);z=comp['lower']
            R.rows.append(('material_motion',1-z/(.3*D),-d/(.3*D)+z*dD/(.3*D**2)))
    contact=all_phases(c0,D)
    # The witnessed upper is an actual additional radial ball violation, whenever negative.
    # The analytic lower is reported for its finite labels. Its uncertainty does not reject a candidate.
    u=contact['minimum_witnessed_upper'];tau=.1*D
    scope=dict(eta=float(R.peak['metric'][0]),k_tau=float(1+R.peak['curvature'][0]),
               squared_ball_margin=-tau*tau*R.peak['ball'][0],all_angle_lower=contact['minimum_lower'],
               all_angle_witness=u,registered_lower_over_D=am['lower']/D,D=D,
               seam=max(v.seam for v in clouds),duplicates=max(v.duplicates for v in clouds))
    part_end=(2*C.nr-1)*C.np;count=len(C.full['caps'][0]['six'])
    candidate=min(am['upper_components'],key=lambda v:v['upper'])
    X=c0.Y[:,0];Y=C.Y[:,0]
    diff=np.linalg.norm(Y-X@np.array(candidate['rotation']).T-candidate['translation'],axis=1)
    by_group=[float(a.max()) for a in (diff[:part_end],diff[part_end:part_end+count],diff[part_end+count:])]
    doc=dict(peak=R.peak,summary=scope,material_sweep=[[v.beta,a['lower'],a['upper_on_entire_finite_label_set']] for v,a in regrows],
             material_supports=am,max_errors_at_one_shared_rigid_fit=by_group,phase_fields=parts,
             all_phase_two_axis_contacts=contact,positive_shape_change_condition=mark_certificate(S),
             continuous_qualification=False)
    if hold:doc['outward_sample_material_witness']=squared_binary_lower(X,Y,am)
    return doc,R.rows


def verify(S,g):
    rng=np.random.default_rng(673);d=rng.uniform(-1,1,size=S.basis.count);d/=np.linalg.norm(d)
    err=[];step=2e-6
    for phase in (0.,.63,np.pi):
        C=Mesh(S,g,phase);ids=np.unique(np.r_[np.arange(0,len(C.Y),max(1,len(C.Y)//70)),C.upper[::37],C.lower[::37]])
        J=C.columns(ids);a,b=[Mesh(S.trial(x*step*d),g,phase) for x in (-1.,1.)]
        actual=(b.Y[ids]-a.Y[ids])/(2*step);pred=np.einsum('nkij,k->nij',J,d)
        err.append(np.max(abs(actual-pred)/np.maximum(1.,abs(actual)+abs(pred)),axis=(0,2)).tolist())
    return err


def run(c,files,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    parent,bud,hist,prev,held=restore(F,c,files);d=Design(c['two_cap_axes'])
    if prev['steps']!=49:raise ValueError('wrong spatial parent')
    S=Body(parent,d,np.zeros((2,d.side_count)))
    state=dict(material=F.tag(),parent=dict(steps=49,scene=sha(raw(parent.tag())),run=c['actual_spatial_shot']),initial=S.q.tolist(),
               accepted=[],trials=[],hold=[],derivative_checks=[],continuous_qualification=False)
    def save():
        state.update(current=S.q.tolist(),scene=sha(raw(S.tag())),calls=dict(book.calls),exclusive_ns=dict(book.work))
        put(out/'summary.json',state)
    def read(Y,g,p,grad=False,hold=False):
        return book.unit('complete registered independent-axis positions, two-jet fields and all ordered sphere partners',
                     [Y.tag(),g.id,list(p),grad,hold,c['registered_motion']],lambda:observe(Y,g,p,c['registered_motion'],grad,hold))
    def score(z):
        v=z['summary'];return merit(z,c['axis_weights'],KINDS)+c['axis_weights'][2]*max(0.,-v['all_angle_witness']/(.1*v['D'])**2)
    hg=grid(F,c['axis_hold'], 'separate full tilted-cap geometry and material grid')
    hp=np.pi*np.asarray(c['axis_hold_phases'])
    def independent():
        tag=sha(raw(S.tag()))
        if state['hold'] and state['hold'][-1]['scene']==tag:return
        val=read(S,hg,hp,hold=True)[0];state['hold'].append(dict(scene=tag,whole=val));save()
        print('INDEPENDENT_TWO_AXES',len(state['accepted']),val['summary'],val['max_errors_at_one_shared_rigid_fit'],
              val['positive_shape_change_condition'],flush=True)
    gs=[grid(F,z,'actual two-axis full-body fit '+str(i)) for i,z in enumerate(c['axis_grids'])]
    ph=np.pi*np.asarray(c['axis_phases']);deadline=book.limit;save()
    try:
        independent();book.limit=deadline-c['axis_reserve']
        for it in range(c['axis_iterations']):
            center=S;refs=[read(center,g,ph)[0] for g in gs];base=list(map(score,refs))
            def attempt(step,label):
                nonlocal S
                Z=center.trial(step);res=[read(Z,g,ph)[0] for g in gs];new=list(map(score,res))
                ok=all(np.isfinite(v) and v<b-1e-8 for v,b in zip(new,base)) and all(
                    x['summary']['duplicates']==0 and x['summary']['seam']<1e-7 for x in res)
                record=dict(method=label,starting=center.q.tolist(),step=np.asarray(step).tolist(),
                         scope=[x['summary'] for x in res],merit=new,previous_merit=base,accepted=bool(ok))
                state['trials'].append(record)
                if ok:S=Z;state['accepted'].append(dict(index=len(state['trials'])-1,controls=S.q.tolist(),scene=sha(raw(S.tag()))))
                save();print('REAL_TWO_AXIS_TRIAL',label,bool(ok),record['scope'],flush=True)
                return ok
            if it==0:
                accepted=False
                for initial in c['axis_opening']:
                    q=np.zeros_like(center.q);q[:,:5]=initial
                    if attempt(q.ravel(),'actual two independently placed and spinning caps'):accepted=True;break
                if accepted:continue
            if not state['derivative_checks']:
                checks=book.unit('independent signed finite differences of all material and spatial two-jet columns',
                                  [center.tag(),gs[0].id],lambda:verify(center,gs[0]))
                state['derivative_checks'].append(checks);save()
                if np.max(checks)>2e-5:raise ArithmeticError('inconsistent physical pose or clamped Cartesian derivative')
            rows=[r for g in gs for r in read(center,g,ph,grad=True)[1]]
            step,info=book.unit('joint finite two-axis and three-coordinate descent of the whole registered shell',
                  [center.tag(),[g.id for g in gs],c['axis_trust']],lambda:solve_step(rows,d.count,c['axis_weights'],c['axis_trust'],.0001,KINDS))
            state.setdefault('linear_models',[]).append(info);save()
            if step is None:break
            if not any(attempt(f*step,'joint cap poses and periodic XYZ columns '+str(f)) for f in c['axis_steps']):break
        state['status']='finite spatial search completed'
    except Budget:state['status']='science budget'
    except FAIL as e:state['error']=repr(e);raise
    finally:
        book.limit=deadline
        try:
            independent()
            def snap(W,y,p,b,n):
                cloud=Mesh(W,hg,b);return dict(complete_six=cloud.Y,triangles=cloud.faces)
            state['meshes']=write_meshes(S,hg,[0.,np.pi/2,np.pi],out,snap)
        except (Budget,*FAIL) as e:state['terminal_output_error']=repr(e)
        save();print('TRUE_TWO_CAP_AXES_AND_ALL_REGISTERED_BODY_FINAL',len(state['accepted']),len(state['trials']),
                     sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    p.add_argument('--inputs',nargs='+',type=Path,required=True);a=p.parse_args();run(json.loads(a.config.read_bytes()),a.inputs,a.output)
