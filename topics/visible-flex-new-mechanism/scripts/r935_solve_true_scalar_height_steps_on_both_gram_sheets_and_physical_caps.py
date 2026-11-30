"""Physical spatial steps from a single integrated height on the existing retimed closed surface."""
import argparse
import json
from fractions import Fraction
from pathlib import Path

import numpy as np

from r885_complete_named_scientific_operands import put,raw,sha
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid,row_summary,merit,KINDS
from r935_read_the_complete_marked_waist_before_integrated_height_steps import receive
from r935_complete_sphere_geometry_with_the_released_isometric_cylinder import evaluate
from r935_clamped_single_axis_height_on_the_actual_nonrigid_waist_shell import ScalarBasis,Shape,Mesh
from r935_integrable_single_axis_cartesian_heights_and_the_exact_two_gram_sheets import ScalarGram
from r935_continuous_yaw_and_both_orders_of_moving_stationary_ball_contacts import cross_ball_rows
from r935_common_material_witness_and_both_rolling_ball_center_sets import extent
from r935_follow_the_actual_marked_extrema_and_ball_partners import measured


GROUPS=KINDS+('laplace','tangent','weak','inner_diameter','witness')
FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def actual(shape,g,ph,screen,jacobian,all_physical=False):
    def read():
        v,rows=evaluate(shape,g,ph,dict(screen,physical_each_phase=all_physical),jacobian,mesh_type=Mesh)
        zero=Mesh(shape,g,0.);D,pair,dD=extent(zero,jacobian)
        cross,extra=shape.book.unit('both normal orders and signs at every yaw for each true moving and cap pair',
             [shape.tag(),g.id,jacobian,screen['active_per_group']],lambda:
             cross_ball_rows(zero,D,dD,jacobian,screen['active_per_group']))
        v['exact_phase_finite_cross']=cross;v['phase0_pair']=pair;rows.extend(extra)
        return v,rows
    return shape.book.unit('whole retimed body for one actual integrated height',
         [shape.tag(),g.id,list(ph),screen,jacobian,all_physical],read)


def compact(v):
    z=row_summary(v);peak=v['peak'];best=z.pop('pi_separation')
    z.update(best_phase_separation=best,best_phase=peak['macro'][1]['comparison_phase'],
        half_turn_distance=next(s.get('distance',0.) for s in v['complete_rotating_phase_comparison']['all_observed'] if s['beta']==np.pi),
        signed_cross=v['exact_phase_finite_cross']['smallest_cross_squared_ball_clearance'],
        closest_cross=v['exact_phase_finite_cross']['closest_cross_position'],joint=peak['witness'][0])
    return z


def score(v,w,old=None):
    cp=dict(v['peak']);tau=.1*v['D'];z=-v['exact_phase_finite_cross']['smallest_cross_squared_ball_clearance']/tau**2
    if z>cp['ball'][0]:cp['ball']=(z,None)
    if old is not None:
        for k in ('metric','curvature','ball'):
            val=max(r['followed'][k]['row'] for r in old)
            if val>cp[k][0]:cp[k]=(val,None)
    return merit(dict(peak=cp),w,GROUPS)


def material_samples(S,g,phases):
    # From F_beta=Q_-beta F0(y,p+beta), all three material Gram rows can be read at phase zero and these true raw angles.
    p=np.unique(np.mod(np.concatenate([g.p+float(b) for b in phases]),2*np.pi))
    y,a=np.meshgrid(g.y,p,indexing='ij')
    def read():
        T=S.orbit(y,a,0.)['six'][...,1:3,:];M=S.base.reference(g.y)['M'][:,None,:,:]
        return T,np.broadcast_to(M,T.shape[:-2]+(2,2)),y,a
    return S.book.unit('same full registered Gram samples at the physical raw angles on one whole grid',
                       [S.tag(),g.id,p.tolist()],read)


def ranking(samples,dirs):
    from scipy.optimize import linprog

    TT=np.concatenate([x[0].reshape(-1,2,3) for x in samples])
    MM=np.concatenate([x[1].reshape(-1,2,2) for x in samples])
    A=np.linalg.solve(np.linalg.cholesky(MM),TT);G=A@A.transpose(0,2,1)
    sizes=np.cumsum([len(x[0].reshape(-1,2,3)) for x in samples])
    directions={}
    def read(axis,source):
        u=np.asarray(axis,float);u=u/np.linalg.norm(u)
        if u[np.argmax(abs(u))]<0:u=-u
        key=tuple(u.tolist());previous=directions.get(key)
        h=A@u
        b00=G[:,0,0]-h[:,0]**2;b11=G[:,1,1]-h[:,1]**2;b01=G[:,0,1]-h[:,0]*h[:,1]
        gap=np.hypot(b00-b11,2*b01);top=(b00+b11+gap)/2;errors=abs(top-1.)
        i=int(np.argmax(errors));grid_id=int(np.searchsorted(sizes,i,side='right'))
        j=i-int(sizes[grid_id-1] if grid_id else 0)
        if previous is None:
            directions[key]=dict(axis=key,fixed_projection_floor=float(errors[i]),combined_index=i,
                projected_eigenvalue=float(top[i]),grid=grid_id,raw_y=float(samples[grid_id][2].ravel()[j]),
                raw_angle=float(samples[grid_id][3].ravel()[j]),original_gram=(TT[i]@TT[i].T).tolist(),
                fixed_metric=MM[i].tolist(),algorithm=source)
        return directions[key],(h,b00,b11,b01,gap,top,errors)
    candidates=list(dirs)
    candidates.extend([[1,0,sgn] for sgn in (-1,1)]+[[0,1,sgn] for sgn in (-1,1)])
    candidates.extend([[1,s,t] for s in (-1,1) for t in (-1,1)])
    for axis in candidates:read(axis,'prescribed physical direction')
    # Any unit test vector v requires |A^T v|^2-(u.A^T v)^2<=1+eta.
    # A common-axis lower bound follows from the largest eigenvalue of any weighted
    # sum of the three-dimensional outer products. Use its eigenvectors as further trial axes.
    ev,V=np.linalg.eigh(G)
    a=np.einsum('ni,nij->nj',V[:,:,1],A);length=np.sum(a*a,axis=1)
    K=np.zeros((3,3));mass=0.;total=0.;u=np.asarray(candidates[0],float);u/=np.linalg.norm(u)
    combined=-np.inf;mixture=[];best_mixture=[]
    for k in range(60):
        i=int(np.argmax(length-(a@u)**2));mass+=1.;total+=length[i]-1.
        K+=np.outer(a[i],a[i]);spectrum,Q=np.linalg.eigh(K);u=Q[:,-1]
        mixture.append(i);v=float((total-spectrum[-1])/mass)
        if v>combined:combined=v;best_mixture=mixture.copy()
        if k in (2,5,11,23,39,59):read(u,'weighted simultaneous-axis separation at measured points')
    squeeze=float(max(0.,1.-np.min(ev[:,1])))
    dual=dict(all_axis_finite_samples_floor=max(0.,combined,squeeze),upper_gram_separating_bound=combined,
              collapsed_largest_original_singular_square_floor=squeeze,active_sample_indices_with_multiplicity=best_mixture,
              certified_roundoff=False)
    for start in sorted(directions.values(),key=lambda h:h['fixed_projection_floor'])[:3]:
        axis=np.array(start['axis'])
        for it in range(4):
            center,parts=read(axis,'measured point');h,b00,b11,b01,gap,top,errors=parts
            axis=np.asarray(center['axis'])
            e=np.eye(3)[int(np.argmin(abs(axis)))];p=e-(e@axis)*axis;p/=np.linalg.norm(p)
            frame=np.column_stack((p,np.cross(axis,p)));n=min(96,len(errors))
            ids=np.argpartition(errors,-n)[-n:];rows=[];rhs=[]
            for i in ids:
                if gap[i]>1e-13:
                    a=np.array([b01[i],top[i]-b00[i]]);b=np.array([top[i]-b11[i],b01[i]])
                    v=a if a@a>b@b else b;vectors=(v/np.linalg.norm(v),)
                else:
                    vectors=(np.array([1.,0.]),np.array([0.,1.]),np.array([1.,1.])/np.sqrt(2.),
                             np.array([1.,-1.])/np.sqrt(2.))
                for v in vectors:
                    slope=-2.*(v@h[i])*(v@A[i]@frame)
                    sign=1. if top[i]>=1 else -1.
                    rows.append([*(sign*slope),-1.]);rhs.append(-errors[i])
            clip=.35/(1+it)
            op=linprog([0.,0.,1.],A_ub=rows,b_ub=rhs,bounds=[(-clip,clip),(-clip,clip),(0,None)],method='highs')
            if not op.success:break
            diff=frame@op.x[:2]
            if np.linalg.norm(diff)<1e-9:break
            tested=[read(axis+t*diff,'all-node recheck of a projected-spectrum axis step')[0] for t in (1.,.5,.2)]
            nxt=min(tested,key=lambda h:h['fixed_projection_floor'])
            if nxt['fixed_projection_floor']>=center['fixed_projection_floor']-1e-12:break
            axis=np.array(nxt['axis'])
    return sorted(directions.values(),key=lambda h:h['fixed_projection_floor']),dual


def verify_columns(Z,g,shapes,rule):
    V,rows=shapes
    count=rule['active_per_group'];observations=V['exact_phase_finite_cross']['both_ordered_normal_signs']
    cross=rows[-len(observations)*count:]
    if len(cross)!=4*count or any(k!='ball' for k,_,_ in cross):
        raise ValueError('missing the four original ordered contact derivatives')
    base=Mesh(Z,g,0.);D,ends,vec=extent(base,True);out=[]
    dt=rule['signed_step']
    for j in (9.,17.):
        ii=np.arange(1,len(Z.q)+1)
        d=np.cos(j*ii)+np.sin(ii*np.sqrt(7)+j);d/=np.linalg.norm(d)
        pair=[Shape(Z.parent,Z.basis,Z.q+sg*dt*d) for sg in (1.,-1.)]
        errs=[]
        for phase in (0.,1.255):
            here=base if phase==0. else Mesh(Z,g,phase)
            sides=[Mesh(sh,g,phase) for sh in pair]
            idx=np.unique(np.r_[np.linspace(0,len(here.Y)-1,69,dtype=int),here.upper[::max(1,len(here.upper)//31)]])
            finite=(sides[0].Y[idx]-sides[1].Y[idx])/(2*dt)
            direct=np.einsum('nkij,k->nij',here.columns(idx),d)
            scale=np.maximum(1.,np.maximum(abs(finite),abs(direct)))
            errs.append(dict(phase=phase,errors=(abs(finite-direct)/scale).max(axis=(0,2)).tolist()))
            if phase==0.:zero=sides
        sizes=[float(np.linalg.norm(C.Y[ends[0],0]-C.Y[ends[1],0])) for C in zero]
        true_sizes=[extent(C,False)[0] for C in zero]
        checks=[]
        for j0,loc in enumerate(observations):
            i=loc['moving_raw']['vertex'];h=loc['static']['vertex']
            b=loc['beta'];axis=loc['moving_has_normal'];sign=loc['sign'];values=[]
            for C,Dfix in zip(zero,sizes,strict=True):
                tau=.1*Dfix;a=C.Y[i,0].copy();target=C.Y[h,0].copy()
                if axis:a+=sign*tau*C.normal[i]
                else:target+=sign*tau*C.normal[h]
                u,v=a[0],a[1];a[0]=np.cos(b)*u+np.sin(b)*v;a[1]=-np.sin(b)*u+np.cos(b)*v
                dx=a-target;values.append(1.-(dx@dx)/tau**2)
            diff=(values[0]-values[1])/(2*dt);direct=float(cross[j0*count][2]@d)
            checks.append(dict(beta=b,moving_raw=i,static=h,sign=sign,moving_has_normal=axis,
                       analytic=direct,signed_difference=diff,relative=abs(diff-direct)/max(1,abs(diff),abs(direct))))
        error=max([x['relative'] for x in checks]+[max(x['errors']) for x in errs])
        out.append(dict(seed=j,step=dt,all_six=errs,all_phase_stationary_branches=checks,
                        selected_pair_diameters=sizes,remeasured_diameters=true_sizes,max_error=error))
    return out


def full_model(S,B,samples,old,rule,guard):
    T=np.concatenate([v[0].reshape(-1,2,3) for v in samples]);M=np.concatenate([v[1].reshape(-1,2,2) for v in samples])
    J=np.concatenate([B.tangent_columns(v[2],v[3],0.).reshape(-1,2,B.count) for v in samples])
    cone=ScalarGram(T,M,B.axis,J)
    j=np.arange(1,B.count+1);guide=np.cos(j*np.sqrt(3.))+np.sin(j*np.sqrt(7.));guide/=np.linalg.norm(guide)
    d,ls=cone.integrated_direction(guide,rule['trust'],rule['ridge'])
    values=[('integrated rank-one slope fit',d,ls)]
    start=ls['original']['eta'];floor=cone.floor
    if start>floor+1e-10:
        for ratio in rule['target_fractions']:
            eta=floor+ratio*(start-floor)
            dt,res=cone.solve(eta,d,rule['trust'],iterations=rule['iterations_in_cut_model'],cap=rule['cuts_per_round'],
                              tolerance=1e-9,physical_rows=guard)
            values.append(('exact upper and signed lower cones at '+str(ratio),dt,res))
    return values


def run(c,files,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    parent,budget,prior=receive(F,c,*files);rules=c['scalar_levels']
    initial_basis=ScalarBasis(rules[0]['breaks'],rules[0]['modes'],[0,0,1])
    S=Shape(parent,initial_basis,np.zeros(initial_basis.count))
    hist=[prior['held']['peak'],prior['source']['original_observations']['peak'],
          prior['source']['previous']['physical'],prior['source']['previous']['source']['previous_independent_peaks']]
    unique={sha(raw(h)):h for h in hist};hist=list(unique.values())
    screen=dict(c['extra_rows'],active_per_group=c['active_per_group'],diameter_upper=float(Fraction(budget['ten_over_rootK_upper'])))
    state=dict(material=F.tag(),parent=prior['scene'],restored_waist_record=prior.get('original_record'),parent_waist_steps=prior['waist_accepts'],initial_scene=sha(raw(S.tag())),
               rounds=[],trials=[],accepted=[],held=[],whole_qualification=False,continuous_isometry_or_geometry_certificate=False)
    def save():
        state.update(scene=sha(raw(S.tag())),calls=dict(book.calls),costs=dict(book.work));put(out/'summary.json',state)
    def histories(Z,jac=False):
        result=[book.unit('original true material metric, curvature and close pair on a height correction',
             [Z.tag(),h,jac],lambda:measured(Z,h,jac,mesh_type=Mesh)) for h in hist]
        return [v for v,j in result],[a for v,j in result for a in j]
    def check():
        g=grid(F,c['holdout'],'independent integrated height');ph=np.pi*np.asarray(c['holdout_phases'])
        v,_=actual(S,g,ph,screen,False,True)
        h,_=histories(S);state['held'].append(dict(scene=sha(raw(S.tag())),actual=v,original_labels=h))
        print('INDEPENDENT_INTEGRATED_HEIGHT_ALL_YAW',len(state['accepted']),compact(v),flush=True);save();return g
    limit=book.limit;book.limit-=c['terminal_reserve']
    try:
        check()
        for level,rule in enumerate(rules):
            gs=[grid(F,x,level) for x in rule['grids']];ph=np.pi*np.asarray(rule['phases'])
            for it in range(rule['rounds']):
                center=[actual(S,g,ph,screen,False)[0] for g in gs];old,_=histories(S)
                scores=[score(v,c['merit'],old) for v in center]
                fields=[material_samples(S,g,r['phases']) for g,r in zip(gs,center,strict=True)]
                ranked,dual=book.unit('all candidate physical axes and their pointwise rank-one projection floors',
                       [S.tag(),[g.id for g in gs],rule['axes'],[r['phases'] for r in center]],lambda:ranking(fields,rule['axes']))
                rec=dict(level=level,iteration=it,axes=ranked,all_axis_dual=dual,current=[compact(v) for v in center],directions=[])
                state['rounds'].append(rec);best=None
                selected=[]
                for axis in ranked:
                    if all(abs(np.dot(axis['axis'],other['axis']))<np.cos(.14) for other in selected):
                        selected.append(axis)
                    if len(selected)==rule['axis_count']:break
                rec['actual_axes_for_shape_steps']=selected
                print('TRUE_AXES_AND_PROJECTED_GRAM_FLOORS',level,it,len(ranked),dual,selected,flush=True)
                for axis in selected:
                    B=ScalarBasis(rule['breaks'],rule['modes'],axis['axis']);Z=Shape(S,B,np.zeros(B.count))
                    data=[actual(Z,g,ph,screen,True) for g in gs];hh,jh=histories(Z,True)
                    checks=book.unit('signed independent complete six traces and the selected continuous-time contact branches',
                        [Z.tag(),gs[0].id,c['signed_step'],c['active_per_group']],lambda:
                        verify_columns(Z,gs[0],data[0],dict(signed_step=c['signed_step'],active_per_group=c['active_per_group'])))
                    error=max(x['max_error'] for x in checks)
                    rec.setdefault('signed_checks',[]).append(dict(axis=axis['axis'],check=checks,peak=error))
                    print('SIGNED_HEIGHT_AND_CONTINUOUS_PHASE_CONTACT_BRANCHES',level,it,axis['axis'],error,flush=True)
                    if error>c['signed_tolerance']:continue
                    rows=[a for v,js in data for a in js]+jh;bounds={}
                    for kind,val,j in rows:
                        if kind!='metric':bounds[kind]=max(0.,val,bounds.get(kind,0.))
                    physical=[(j,bounds[kind]-val) for kind,val,j in rows if kind!='metric']
                    models=book.unit('integrable scalar slope fit and finite two-sheet Loewner cut optimization',
                           [Z.tag(),[g.id for g in gs],rule,screen],lambda:full_model(S,B,fields,center,rule,physical))
                    for typ,d,model in models:
                        rec['directions'].append(dict(axis=axis['axis'],kind=typ,report=model,
                                                     d=None if d is None else d.tolist()))
                        if d is None or np.max(abs(d),initial=0.)<1e-13:continue
                        for frac in rule['fractions']:
                            try:
                                Y=Shape(S,B,frac*d);values=[actual(Y,g,ph,screen,False)[0] for g in gs]
                                hist_new,_=histories(Y);ss=[score(v,c['merit'],hist_new) for v in values]
                                valid=all(v['duplicates']==0 and v['seam']<c['seam_limit'] and
                                          all(k==2 for k in v['topology']) for v in values)
                                ok=valid and all(x<t-c['minimum_decrease'] for x,t in zip(ss,scores,strict=True))
                                trial=dict(level=level,it=it,axis=axis['axis'],kind=typ,scale=frac,
                                          eligible=bool(ok),scores=ss,actual=[compact(v) for v in values])
                                if ok and (best is None or max(ss)<best[0]):best=(max(ss),Y,trial)
                                print('ACTUAL_TWO_SHEET_FULL_BODY_STEP',level,it,typ,frac,ok,trial['actual'],flush=True)
                            except FAIL as exc:trial=dict(level=level,it=it,kind=typ,scale=frac,axis=axis['axis'],error=repr(exc))
                            state['trials'].append(trial);save()
                if best is None:break
                _,S,t=best;state['accepted'].append(dict(trial=t,description=S.basis.description,shape=S.q.tolist(),scene=sha(raw(S.tag()))))
                save();check()
        state['status']='complete finite integrated height and continuous-yaw physical test'
    except Budget as exc:state.update(status='science budget',pending=str(exc))
    except Exception as exc:state.update(status='scientific exception',error=repr(exc));raise
    finally:
        book.limit=limit
        try:
            g=check()
            def mesh_shape(W,y,p,b,order):
                C=Mesh(W,g,b);return dict(complete_six=C.Y,triangles=C.faces)
            state['meshes']=write_meshes(S,g,[0.,np.pi/2,np.pi],out,mesh_shape)
        except (Budget,*FAIL) as exc:state['terminal_error']=repr(exc)
        save();print('INTEGRATED_HEIGHT_FINAL',state.get('status'),len(state['accepted']),len(state['trials']),
                      sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('config','source','moments','spatial','output'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--waist',type=Path);a=p.parse_args()
    run(json.loads(a.config.read_bytes()),[a.source,a.moments,a.spatial,a.waist],a.output)
