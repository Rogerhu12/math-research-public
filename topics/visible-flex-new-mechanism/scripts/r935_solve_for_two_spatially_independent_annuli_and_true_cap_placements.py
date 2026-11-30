"""Fit two three-dimensional annuli with distinct planar patches and cap placements on the fixed six-fifths material."""
import argparse
import json
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import raw,sha,put
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_follow_the_actual_marked_extrema_and_ball_partners import measured
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid,solve_step
from r935_solve_the_two_stationary_grip_poses_and_the_complete_curvature_contacts import compact,loss,GROUPS
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import fit
from r935_actual_joint_cap_and_three_coordinate_frame_steps import Directions
from r935_restore_the_actual_capacitary_end_positions_and_within_band_spline import receive
from r935_independent_spatial_wings_and_complete_ordered_contacts import Pair,Cloud,observe
from r935_compact_local_planes_and_spatially_integrable_area_fields import Atlas,Patch,locate,planar_field

FAIL=(ArithmeticError,ValueError,np.linalg.LinAlgError)


def build(half,grids,phases,r,which,cap):
    gs=[(g.y,np.unique(np.mod(np.concatenate([g.p+b for b in phases]),2*np.pi))) for g in grids]
    sites=locate(half,gs[which%len(gs)],r['patch_count'],r['breaks'][-1],r['patch_width'])
    ps=[]
    for y,p in sites:
        chosen=None
        for ratio in r['patch_sizes']:
            h=Patch(y,p,ratio*r['patch_width'][0],ratio*r['patch_width'][1],r['degree'])
            q,props=planar_field(half,h,r['quadratures'],r['similarity_weight'],r['bending_weight'],r['patch_trust'])
            if q is not None:
                chosen=(h,q,props);break
        if chosen is not None:ps.append(chosen)
    atlas=Atlas(r['breaks'],r['angles'],[h.desc for h,_,_ in ps]);field=[];diag=[]
    for j,(_,v,meta) in enumerate(ps):
        q=np.zeros((atlas.raw.size,3));q[atlas.offset[j]:atlas.offset[j+1]]=v;field.append(q);diag.append(meta)
    for rho in r['hessian_weights']:
        v,s=fit(half,gs,atlas.bulk,cap,rho,2,r['damping'],r['spatial_trust'],r['iterations'])
        q=np.zeros((atlas.raw.size,3));q[:atlas.offset[0]]=v;field.append(q);diag.append(s)
    if not field:raise ValueError('no spatial direction')
    return [h.desc for h,_,_ in ps],np.stack(field),diag


def verify(Z,g,step):
    width=Z.basis.count;z=np.arange(1,width+1,dtype=float);d=np.sin(z*np.sqrt(2.))+.4*np.sin(z*np.sqrt(11.))
    d/=np.linalg.norm(d);offset=0
    for S,n in zip(Z.sides,Z.widths,strict=True):
        start=offset+len(S.fields)+S.basis.n;end=offset+n;delta=float(d[start:end].sum())
        if min(S.limits[1]-S.lift_end,S.lift_end-S.limits[0])<step*abs(delta)+1.e-12:
            d[start:end]-=delta/S.basis.n;d[end-1]-=float(d[start:end].sum())
        offset=end
    v=[]
    for beta in (0.,.79,np.pi):
        a=Cloud(Z,g,beta);up=Cloud(Z.trial(step*d),g,beta);lo=Cloud(Z.trial(-step*d),g,beta)
        ids=np.unique(np.r_[np.linspace(0,len(a.Y)-1,129,dtype=int),a.upper[::max(1,len(a.upper)//37)],a.lower[::max(1,len(a.lower)//37)]])
        got=np.einsum('nkij,k->nij',a.columns(ids),d);fd=(up.Y[ids]-lo.Y[ids])/(2*step)
        v.append((np.abs(got-fd)/np.maximum(1.,np.maximum(abs(got),abs(fd)))).max(axis=(0,2)).tolist())
    return dict(six=v,max=float(np.max(v)))


def run(c,files,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    X,budget,hist,receipt=receive(F,c,files);S=Pair(X,X);lim=c['admissible_lift']
    # The two hard central cap points have vertical separation at least 2*(47/40+lim[0]) whatever the two yaws.
    # Use a deliberately smaller exactly specified number in the weak comparison. All direct physical gates use .1*D0.
    common=float(c['uniform_weak_floor'])
    from fractions import Fraction as Q
    if not 0<Q.from_float(common)<(min(Q(47,40),Q.from_float(47/40))+Q.from_float(lim[0]))/5:
        raise ValueError('weak comparison floor exceeds the hard axial bound')
    screen=dict(c['extra_rows'],active_per_group=c['active_per_group'],common_radius_floor=common,
                diameter_upper=float(Q(budget['ten_over_rootK_upper'])))
    state=dict(material=F.tag(),initial=sha(raw(S.tag())),source=receipt,accepted=[],rounds=[],trials=[],held=[],
               whole_qualification=False,continuous=False,required_radius='one tenth of the measured whole phase-zero diameter')
    def save():
        state.update(scene=sha(raw(S.tag())),two_poses=[[h.angle_end,h.lift_end] for h in S.sides],calls=dict(book.calls),
                     costs=dict(book.work),reuse=dict(book.reuse));put(out/'summary.json',state)
    def compute(Y,gs,ph,gradient=False,full=False):
        results=[book.unit('both material halves, measured full cloud, both ordered normal balls and triangle image orders',
            [Y.tag(),g.id,list(ph),screen,gradient,full],lambda g=g:observe(Y,g,ph,dict(screen,physical_each_phase=full),gradient)) for g in gs]
        H=[book.unit('old marked material and original physical partners on the asymmetric body',[Y.tag(),h,gradient],
            lambda h=h:measured(Y,h,gradient,mesh_type=Cloud)) for h in hist]
        v=[a for a,_ in results];return v,[e for _,rows in results+H for e in rows],loss(Y,v,[a for a,_ in H],c['merit'])
    def hold():
        g=grid(F,c['holdout'],'independent two-sided spatial body');v=compute(S,[g],np.pi*np.asarray(c['holdout_phases']),False,True)[0][0]
        state['held'].append(dict(scene=sha(raw(S.tag())),whole=v));save()
        print('INDEPENDENT_NON_MIRROR_BODY',len(state['accepted']),state['two_poses'],compact(v),v['actual_hemisphere_components'],flush=True)
        return g
    end=book.limit;book.limit-=c['terminal_reserve'];pending=None
    try:
        hold()
        for level,r in enumerate(c['levels']):
            gs=[grid(F,b,'independent spatial hemispheres '+str(level)) for b in r['grids']]
            ph=np.pi*np.asarray(r['phases'])
            for it in range(r['rounds']):
                center=S;v,_,base=compute(S,gs,ph);cap=1./(.1*max(a['D'] for a in v))
                dt=[];spec=[];meta=[]
                for i,side in enumerate(S.sides):
                    p,f,info=book.unit('fixed-height compact planar corrections and shared Cartesian Gauss alternatives',
                        [side.tag(),i,[g.id for g in gs],list(ph),cap,r],lambda i=i,side=side:build(side,gs,ph,r,i,cap))
                    at=Atlas(r['breaks'],r['angles'],p);dt.append(Directions(side,at,f));spec.append(p);meta.append(info)
                Z=Pair(*dt);test=book.unit('independent signed spatial and cap columns on both real physical annuli',
                    [Z.tag(),gs[0].id,c['signed_step']],lambda:verify(Z,gs[0],c['signed_step']))
                rec=dict(level=level,it=it,patches=spec,models=meta,columns=test,pose_widths=Z.widths);state['rounds'].append(rec);save()
                print('BOTH_REAL_PATCH_AREAS_AND_DIRECTION_ERRORS',level,it,meta,test,flush=True)
                if test['max']>c['signed_tolerance']:continue
                _,rows,_=compute(Z,gs,ph,True)
                scaling=np.concatenate([np.r_[np.ones(len(h.fields)),np.full(h.basis.count,r['pose_trust'])] for h in dt])
                rr=[(name,a,j*scaling) for name,a,j in rows];directions=[]
                for weights in r['objectives']:
                    d,inf=book.unit('common finite shape and released cap step with original cross-side normal partners',
                        [Z.tag(),[g.id for g in gs],list(ph),r,weights],lambda:solve_step(rr,len(scaling),weights,1.,c['regularize'],GROUPS))
                    if d is not None:directions.append(('both independent spatial and cap fields',d*scaling))
                    rec.setdefault('lp',[]).append(inf)
                # Local planar reductions on both sides, then their joint global frame correction.
                for policy in ('planar','frame'):
                    d=np.zeros(len(scaling));off=0
                    for i,h in enumerate(dt):
                        k=len(spec[i]);n=len(h.fields)
                        if policy=='planar' and k:d[off:off+k]=1./np.sqrt(k)
                        if policy=='frame':d[off+k:off+n]=1./max(1,n-k)
                        off+=Z.widths[i]
                    if np.any(d):directions.append((policy+' on both physical halves',d))
                best=None
                for name,d in directions:
                    wall=1.;off=0
                    for i,h in enumerate(dt):
                        endi=off+Z.widths[i];rate=float(d[endi-h.basis.n:endi].sum())
                        if rate>0:wall=min(wall,(h.limits[1]-h.lift_end)/rate)
                        if rate<0:wall=min(wall,(h.limits[0]-h.lift_end)/rate)
                        off=endi
                    for f in r['fractions']:
                        dx=d*f*wall
                        if not np.any(dx) or f*wall<1.e-9:continue
                        try:
                            Y=Z.trial(dx);values,_,scores=compute(Y,gs,ph)
                            valid=all(a['duplicates']==0 and all(v==2 for v in a['topology']) and a['seam']<c['seam_limit']
                                and a['stationary_cap_six_error']<c['seam_limit'] and a['grip_over_D']>=.2 for a in values)
                            eligible=bool(valid and all(x<b-c['minimum_decrease'] for x,b in zip(scores,base,strict=True)))
                            t=dict(name=name,fraction=float(f*wall),scores=scores,eligible=eligible,scene=sha(raw(Y.tag())),
                                   observed=[compact(a) for a in values]);state['trials'].append(t);save()
                            print('BOTH_HALVES_ACTUAL_TRIAL',name,float(f*wall),eligible,
                                  [[h['eta'],h['curvature_ratio'],h['squared_ball_margin'],h['best_phase_separation']] for h in t['observed']],flush=True)
                            if eligible and (best is None or max(scores)<best):
                                best=max(scores);sides=[]
                                for i,x in enumerate(np.split(dx,[Z.widths[0]])):
                                    h=dt[i];n=len(h.fields);co=np.einsum('k,kij->ij',x[:n],h.fields)
                                    sides.append(dict(previous_cap=center.sides[i].q.tolist(),cap=Y.sides[i].q.tolist(),
                                            knots=r['breaks'],angles=r['angles'],charts=spec[i],coeff=co.tolist()))
                                pending=(Y,dict(previous=sha(raw(center.tag())),scene=t['scene'],trial=t,sides=sides))
                        except FAIL as exc:state['trials'].append(dict(name=name,fraction=float(f*wall),error=repr(exc)));save()
                if pending is None:break
                S,op=pending;pending=None;state['accepted'].append(op);save();hold()
        state['status']='finite two-sided spatial family completed'
    except Budget as e:
        if pending is not None:S,op=pending;state['accepted'].append(op)
        state.update(status='science budget',next_unit=str(e))
    except Exception as e:state.update(status='scientific exception',error=repr(e));raise
    finally:
        book.limit=end
        try:
            g=hold()
            def snapshot(s,y,p,beta,n):
                C=Cloud(s,g,beta);return dict(complete_six=C.Y,triangles=C.faces)
            state['meshes']=write_meshes(S,g,[0.,np.pi/2,np.pi],out,snapshot)
        except (Budget,*FAIL) as e:state['terminal_error']=repr(e)
        save();print('TWO_INDEPENDENT_SPATIAL_HEMISPHERES_FINAL',state.get('status'),len(state['accepted']),
             len(state['trials']),sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','source','moments','spatial','cylindrical','harmonic','free','output'):p.add_argument('--'+k,required=True,type=Path)
    a=p.parse_args();run(json.loads(a.config.read_bytes()),[a.source,a.moments,a.spatial,a.cylindrical,a.harmonic,a.free],a.output)
