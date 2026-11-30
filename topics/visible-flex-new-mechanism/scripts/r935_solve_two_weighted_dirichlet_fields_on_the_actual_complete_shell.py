"""A whole-annulus weighted elliptic spatial solve from the actual retained cylindrical terminal body."""
import argparse
import json
from fractions import Fraction
from pathlib import Path

import numpy as np

from r885_complete_named_scientific_operands import raw,sha,put,aid
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid,merit,solve_step,row_summary,KINDS
from r935_read_the_three_complete_cylindrical_layers_for_harmonic_recovery import receive
from r935_follow_the_actual_marked_extrema_and_ball_partners import measured
from r935_weighted_harmonic_height_angle_and_actual_boundary_ports import Fields,radius_candidate,radial_certificate
from r935_solve_true_scalar_height_steps_on_both_gram_sheets_and_physical_caps import actual as whole,compact as original_compact,score as whole_score
from r935_spatial_layers_from_cartesian_cylinder_chart_reconstructions import Basis,Shape,Mesh,checked_columns


GROUPS=KINDS+('laplace','tangent','weak','inner_diameter','witness')
FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def compact(v):
    r=original_compact(v);r.update(components=v['components'],locations=v['locations']);return r


def run(c,files,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    S,bb,prior=receive(F,c,*files);breaks=c['interior_knots']
    screen=dict(c['extra_rows'],active_per_group=c['active_per_group'],diameter_upper=float(Fraction(bb['ten_over_rootK_upper'])))
    ancestor=prior['prior'];former=[prior['held']['peak'],ancestor['original_observations']['peak'],ancestor['previous']['physical'],ancestor['previous']['source']['previous_independent_peaks']]
    state=dict(material=F.tag(),parent=prior['scene'],inherited_true_spatial_steps=prior['inherited_true_spatial_steps'],recorded_parent_angular_closure=prior['previous_cylindrical_closure'],history=[],accepted=[],trials=[],held=[],
               baseline=sha(raw(S.tag())),whole_qualification=False,continuous_isometry_or_geometry_certificate=False)
    def save():
        state.update(scene=sha(raw(S.tag())),calls=dict(book.calls),costs=dict(book.work));put(out/'summary.json',state)
    def raw_read(Z,g,ph,jac=False,full=False):
        return whole(Z,g,ph,screen,jac,full)
    def historical(Z,jac=False):
        ret=[book.unit('source curvature, Gram, image and contact partners followed in a true cylinder route',
                       [Z.tag(),h,jac],lambda:measured(Z,h,jac,mesh_type=Mesh)) for h in former]
        return [v for v,r in ret],[k for v,r in ret for k in r]
    def scores(Z,values):
        fields,_=historical(Z)
        return [whole_score(v,c['merit'],fields) for v in values]
    def held():
        g=grid(F,c['holdout'],'independent retimed cylinder route');ph=np.pi*np.array(c['holdout_phases'])
        v,_=raw_read(S,g,ph,full=True)
        h,_=historical(S);state['held'].append(dict(scene=sha(raw(S.tag())),actual=v,inherited_partners=h))
        print('INDEPENDENT_WEIGHTED_HARMONIC_PHYSICAL_SHELL',len(state['accepted']),compact(v),flush=True);save();return g

    def gen(Z,rule,shape):
        key=[Z.tag(),rule,shape.tolist()]
        def build():
            X=radius_candidate(Z,rule,shape)
            cert=book.unit('radial Bernstein subdivision with a positive interval-specific central clock bound',
                 [aid(X.r.y),aid(X.r.c.real),aid(X.r.c.imag),F.tag(),rule['depth']],lambda:radial_certificate(X.r,rule['depth']))
            if not cert['positive']:return None,None,dict(regular=cert,reason='directed radius enclosure unresolved')
            try:
                a=Fields(X,rule['cells'],rule['modes'],rule['order'],rule['quadrature_angles'],rule['twist'])
                limit=np.asarray(rule['constant_limits'])
                shift=rule['release']*np.clip(a.opt,-limit,limit)
                signed,read=a.defects(shift)
                tab,t=a.table(shift,rule['fade_in'],rule['fade_out'])
                return tab,signed,dict(regular=cert,elliptic=read,body=t,signed_rms=float(np.linalg.norm(signed)))
            except FAIL as exc:
                return None,None,dict(regular=cert,reason='elliptic or original boundary lift unavailable',error=repr(exc))
        return book.unit('two original weighted Dirichlet fields, capacitary end constants and their whole Cartesian spatial interpolation',key,build)
    def choose_radius(Z,rr,record):
        zero=np.zeros(5);tab,base,r=gen(Z,rr,zero)
        record['radii']=[dict(shape=zero.tolist(),diagnostic=r)]
        if tab is None:return []
        chosen=[(tab,zero)];fit=rr.get('fit')
        if not fit:return chosen
        columns=[]
        for j in range(len(zero)):
            u=zero.copy();u[j]=fit['signed_step'];a=gen(Z,rr,u);b=gen(Z,rr,-u)
            if a[0] is None or b[0] is None:
                record['derivative_unavailable']=dict(index=j,plus=a[2]['regular'],minus=b[2]['regular'])
                return chosen
            columns.append((a[1]-b[1])/(2*fit['signed_step']))
        J=np.stack(columns,axis=-1)
        def ls():
            scale=fit['ridge'];dx=np.linalg.lstsq(np.vstack((J,scale*np.eye(5))),np.r_[-base,np.zeros(5)],rcond=None)[0]
            dx*=min(1.,fit['trust']/max(1e-12,float(max(abs(dx)))))
            return dx,np.linalg.svd(J,compute_uv=False)
        dx,sv=book.unit('five true radius coefficients fitted to signed angle, both angular displacements and the terminal positions',
                         [Z.tag(),rr,aid(J),aid(base)],ls)
        record['signed_radius_jacobian']=dict(singular_values=sv.tolist(),step=dx.tolist(),step_size=fit['signed_step'])
        best=(np.linalg.norm(base),tab,zero)
        for t in fit['fractions']:
            q=t*dx;v,signed,obs=gen(Z,rr,q)
            record['radii'].append(dict(shape=q.tolist(),diagnostic=obs))
            if v is not None and np.linalg.norm(signed)<best[0]:best=(np.linalg.norm(signed),v,q)
        if np.any(best[2]):chosen.append((best[1],best[2]))
        return chosen
    limit=book.limit;book.limit-=c['terminal_reserve']
    try:
        held()
        for level,rule in enumerate(c['chart_levels']):
            center=S;rec=dict(level=level,parent=sha(raw(center.tag())),radii=[],directions=[]);state['history'].append(rec);save()
            routes=choose_radius(center,rule['radius'],rec);save()
            if routes:
                print('ACTUAL_WEIGHTED_HARMONIC_EIKONAL_CONJUGACY_AND_FLUX',level,[(r['shape'],r['diagnostic'].get('elliptic'),r['diagnostic'].get('reason')) for r in rec['radii']],flush=True)
            if not routes:
                print('UNRESOLVED_WEIGHTED_PHYSICAL_RADIUS',level,rec['radii'],flush=True);continue
            B=Basis(breaks,[t for t,q in routes]);base=Shape(center,B,np.zeros(B.count))
            gs=[grid(F,s,'cylinder route '+str(level)) for s in rule['grids']];ph=np.pi*np.asarray(rule['phases'])
            signed=book.unit('two independent signed directions for all six traces and both body halves on reconstructed routes',
                              [base.tag(),gs[0].id,c['jacobian_step']],lambda:checked_columns(base,gs[0],c['jacobian_step']))
            rec['signed_body']=signed;err=max(max(v['relative']) for v in signed)
            if err>c['jacobian_tolerance']:rec['direction_error']=err;continue
            train=[raw_read(base,g,ph,True) for g in gs];values=[v for v,r in train]
            baseline=scores(base,values);rec['baseline']=[compact(v) for v in values]
            rows=[row for v,rr in train for row in rr]+historical(base,True)[1];model=[];best=None
            for ii in range(len(routes)):
                d=np.zeros(B.count);d[B.n+ii]=1.;model.append(('complete weighted harmonic spatial correction '+str(ii),d))
            for wi,w in enumerate(rule['objectives']):
                d,info=book.unit('joint true cylindrical chart and full spatial Cartesian correction of all shell constraints',
                      [base.tag(),[g.id for g in gs],list(ph),w,rule['trust']],lambda:solve_step(rows,B.count,w,rule['trust'],c['regularize'],GROUPS))
                rec['directions'].append(dict(weights=w,model=info,d=None if d is None else d.tolist()))
                if d is not None and max(abs(d))>1e-13:model.append(('joint spatial direction '+str(wi),d))
            for name,d in model:
                for t in rule['fractions']:
                    try:
                        Y=Shape(center,B,t*d);values=[raw_read(Y,g,ph)[0] for g in gs];ss=scores(Y,values)
                        regular=all(v['seam']<c['seam_limit'] and v['max_open_waist_gram']<c['seam_limit'] and
                                    not v['duplicates'] and all(i==2 for i in v['topology']) for v in values)
                        good=regular and all(s<b-c['minimum_decrease'] for s,b in zip(ss,baseline,strict=True))
                        v=dict(level=level,model=name,fraction=t,score=ss,accepted_gate=bool(good),actual=[compact(x) for x in values])
                        if good and (best is None or max(ss)<best[0]):best=max(ss),Y,v
                        print('TRIAL_WEIGHTED_DIRICHLET_CARTESIAN_CLOSED_WORLD',name,t,good,v['actual'],flush=True)
                    except FAIL as exc:v=dict(level=level,model=name,fraction=t,error=repr(exc))
                    state['trials'].append(v);save()
            if best:
                _,S,v=best
                paths=[];folder=out/('accepted-table-'+str(len(state['accepted'])));folder.mkdir(exist_ok=True)
                for j,(table,q) in enumerate(routes):
                    p=folder/('table-'+str(j)+'.npz');np.savez_compressed(p,y=table.y,c=table.c);paths.append(str(p.relative_to(out)))
                state['accepted'].append(dict(trial=v,coefficients=S.q.tolist(),scene=sha(raw(S.tag())),tables=paths,
                     source_radius_coefficients=[q.tolist() for t,q in routes],parent=rec['parent']))
                save();held()
        state['status']='completed finite weighted boundary value and closed spatial searches'
    except Budget as exc:state.update(status='science budget',pending=str(exc))
    except Exception as exc:state.update(status='scientific exception',error=repr(exc));raise
    finally:
        book.limit=limit
        try:
            g=held()
            def snapshot(X,y,p,b,order):
                C=Mesh(X,g,b);return dict(complete_six=C.Y,triangles=C.faces)
            state['meshes']=write_meshes(S,g,[0.,np.pi/2,np.pi],out,snapshot)
        except (Budget,*FAIL) as exc:state['terminal_error']=repr(exc)
        save();print('WEIGHTED_HARMONIC_CLOSED_SHELL_FINAL',state.get('status'),len(state['accepted']),len(state['trials']),
                     sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    a=argparse.ArgumentParser()
    for k in ('config','source','moments','spatial','cylindrical','output'):a.add_argument('--'+k,type=Path,required=True)
    v=a.parse_args();run(json.loads(v.config.read_bytes()),[v.source,v.moments,v.spatial,v.cylindrical],v.output)
