"""Continue the actual perspective sphere with a true positive angular clock and variable physical collars."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import time
import traceback

import numpy as np

import r938_release_a_whole_registered_donor_inside_the_actual_bounded_cartesian_sphere as paid
import r938_compute_one_positive_angular_clock_from_two_spectral_cones_on_the_same_cartesian_rings as ac
import r938_vary_both_true_cartesian_collars_and_the_integrable_angular_clock_on_one_bounded_sphere as spatial
import r938_exchange_metric_and_curvature_rays_after_varying_smooth_end_windows_and_one_global_clock as joint
import r938_measure_signed_circulation_and_normal_speed_on_returned_complete_cartesian_latitudes as integral

cart,old=paid.cart,paid.old


def state(root,name,y,mu,c,clock,gates):
    return old.record(root/(name+'.npz'),absolute_spatial=y,collar_coefficients=mu,material_clock=c,
        clock_degree=clock.degree,clock_cells=clock.cells,radial_knots=gates.m.knots,
        collar_angular_degree=gates.degree,left_widths=gates.widths[0],right_widths=gates.widths[1])


def physical(clock,controls,gates,donor,y,mu,groups,disks,disk,cfg,out=None):
    fields=gates.maps(donor,y,mu,groups,disks)
    registered,jets,errs=ac.registered_maps(clock,controls,groups,fields)
    v=paid.assess(registered,jets,gates.m,disk,cfg,out)
    v['source_six_replay']=errs
    return v,fields


def error_slots(before,after):
    return {tag:float(after[tag][0]-before[tag][0]) for tag in ('k','common','phase','flow','D_sample_lower')}


def row_menu(gates,opt):    
    for i,rec in enumerate(opt['seed_windows']):
        mu=np.zeros(gates.n);off=0
        for g,side in enumerate(('left','right')):
            widths=gates.widths[g];target=rec[side]
            block=mu[off:off+gates.counts[g]].reshape(len(gates.basis),len(widths))
            for j,t in enumerate(target):
                if t is not None:block[j,int(t)]=rec['fraction']
            off+=gates.counts[g]
        yield i,mu


def signed_shapes(groups,fields,disks,clock,c,gates,mu,donor,y):
    a,b=gates.m.a,gates.m.b;lw,rw=gates.extents
    areas=[('left',a,a+lw),('middle',a+lw,b-rw),('right',b-rw,b)]
    out={}
    for name,lo,hi in areas:
        best=None
        for ig,(g,J) in enumerate(zip(groups,fields,strict=True)):
            idx=np.flatnonzero((g.t>=lo)&(g.t<=hi))
            if not len(idx):continue
            n,_,_,k,v=cart.shape(J[:,idx])
            it,iu,ip=np.unravel_index(np.argmax(abs(k)),k.shape)
            if best is None or abs(k[it,iu,ip])>abs(best[0]):
                best=(float(k[it,iu,ip]),ig,int(idx[it]),int(iu),n[it,iu].copy(),v[it,iu,:,ip].copy())
        if best is None:continue
        curv,ig,it,iu,N,v=best;g=groups[ig];tt=g.t[it:it+1];u=g.th[it,iu:iu+1]
        Q=gates.free_position(donor,y,g)[:,it,iu]
        L,R=gates.weight_fields(tt,u,mu);F=-L-R;F[0]+=1
        def parts(source,weight):
            d=v[0]*weight[1,0]+v[1]*weight[2,0]
            dd=v[0]**2*weight[3,0]+2*v[0]*v[1]*weight[4,0]+v[1]**2*weight[5,0]
            DX=v[0]*source[1]+v[1]*source[2]
            DDX=v[0]**2*source[3]+2*v[0]*v[1]*source[4]+v[1]**2*source[5]
            return [float(weight[0,0]*(N@DDX)),float(2*d*(N@DX)),float(dd*(N@source[0]))]
        blocks=[parts(X,w) for X,w in zip((g.P[:,it,iu],disks[ig][:,it,iu],Q),(L,R,F),strict=True)]
        out[name]=dict(t=float(tt[0]),original_material_angle=float(u[0]),new_material_angle=float(clock.jet(c,tt,u)[0,0]),
            signed_curvature=curv,original_material_unit_ray=v.tolist(),physical_normal=N.tolist(),
            LRF=[float(x[0,0]) for x in (L,R,F)],source_order=['registered_old_surface','extended_positive_disk','free_spatial_net'],
            three_Hessian_product_terms=blocks,reconstructed_minus_physical=float(np.sum(blocks)-curv))
    return out


def reports(groups,fields,m):
    return [[integral.signed_rectangles(g,J,m.a,m.b,d1,d2) for d1,d2 in ((2,2),(1,1))]
            for g,J in zip(groups,fields,strict=True)]


def chart_trial(groups,fields,m,clock,c,muopt,v,doc,save,out):
    raw,t,u,station,_=paid.direct.work(groups,fields,paid.Frozen(m),muopt,paid.prior.interest(v,m.a,m.b))
    profiles=ac.ring_profiles(groups,fields)
    detail=np.array([[t0,lo,hi,p,(hi**2-lo**2)/(hi**2+lo**2)] for t0,(lo,hi,p) in sorted(profiles.items())])
    j=int(np.argmax(detail[:,-1]))
    doc['fixed_leaf_speed_from_every_layout']=dict(peak=detail[j].tolist(),columns=['t','Smin','Smax','P','epsilon'])
    records=[]
    for target in muopt['clock_targets']:
        sub=dict(target=target);doc['clock_cone_solves'].append(sub);save()
        try:
            sites=ac.conic_rows(clock,raw,t,u,profiles,target,muopt['strict_radial_margin'])
            def checkpoint(iteration,d,g,best,best_g,trace):
                sub['last_cone_iterate']=old.record(out/f'angular-cone-{target}-{iteration}.npz',
                    coefficients=d,scale_coefficients=g,best=best,best_scale=best_g)
                sub['exchange']=list(trace);save()
            d,history=ac.angular_step(clock,sites,c,muopt,checkpoint)
        except ValueError as err:
            sub['unavailable']=str(err);save();continue
        sub['exchange']=history;save()
        sub['physical_epsilon_range']=[float(sites['local_epsilon'].min()),float(sites['local_epsilon'].max())]
        for f in muopt['clock_fractions']:
            cc=(1-f)*c+f*d
            cert=clock.certificate(cc)
            if cert['positive']:records.append((target,f,cc,cert))
    return records


def variation_audit(raw,t,u,rows,clock,c,mu,delta):
    dx,dm,dc=delta
    P=rows.cart.P;Q=P-rows.donors[0];D=Q+rows.donors[1]
    dQ=rows.cart.action(dx)
    # The unprojected algebraic extension permits centered differences even
    # at a simplex face. Only actual certified states can enter a line search.
    ids=np.unique(np.r_[np.arange(0,len(t),max(1,len(t)//19)),
                         np.unravel_index(np.argmax(abs(cart.shape(raw)[3])),(len(t),2))[0]])
    base=raw[:,ids];tt=t[ids];uu=u[ids]
    N,_,_,ev,directions=cart.shape(base)
    branch=np.argmax(abs(ev),axis=1)
    ray=directions[np.arange(len(ids)),:,branch]
    probe=np.column_stack((np.cos(.17*np.arange(len(ids))),np.sin(.17*np.arange(len(ids)))))
    charge=spatial.kinetic_ray(raw,clock,c,t,u,ids,probe,rows)@np.r_[dx,dm,dc]
    newden=lambda A,v:np.sum((v[:,0,None]*A[1]+v[:,1,None]*A[2])**2,axis=-1)
    def curvature(A):
        normal=cart.shape(A)[0]
        a,b=ray[:,0,None],ray[:,1,None]
        return np.einsum('ij,ij->i',normal,a*a*A[3]+2*a*b*A[4]+b*b*A[5])/newden(A,ray)
    gr=np.empty((len(ids),6,3))
    for k,(gg,val,tag) in enumerate(cart.shape_rows(base,rows.donor.net)):
        if tag!='curvature':continue
        sel=branch==k
        gr[sel]=gg[sel]*np.where(ev[sel,k,None,None]<0,-1.,1.)/rows.donor.net.radius
    kp=rows.world(gr,ids)@np.r_[dx,dm]
    test=np.sin(np.arange(len(ids)*18,dtype=float)*.29).reshape(len(ids),6,3)
    expected=rows.world(test,ids)@np.r_[dx,dm]
    log=[]
    for h in (2e-5,1e-5):
        vals=[]
        for sg in (-1.,1.):
            z=sg*h;L,R=rows.gates.weight_fields(tt,uu,mu+z*dm)
            V=Q[:,ids]+z*dQ[:,ids]
            X=V+paid.core.scalar_product(L,P[:,ids]-V)+paid.core.scalar_product(R,D[:,ids]-V)
            W=ac.changed_material(X,clock.jet(c+z*dc,tt,uu),uu)
            vals.append((np.einsum('ija,jia->i',test,X),newden(W,probe),curvature(X)))
        names=('six_position_columns','material_metric_ray','principal_ray_on_the_physical_surface')
        row={'step':h}
        for a,b,pred,name in zip(vals[0],vals[1],(expected,charge,kp),names,strict=True):
            observed=(b-a)/(2*h)
            row[name]=dict(absolute=float(max(abs(observed-pred))),
                           relative=float(max(abs(observed-pred)/(1+abs(pred)))))
        log.append(row)
    return log


def main():
    ap=argparse.ArgumentParser()
    for name in ('config','input','out'):ap.add_argument('--'+name,required=True,type=Path)
    o=ap.parse_args();cfg=json.loads(o.config.read_bytes());opt=cfg['design'];out=o.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns();doc=dict(status='entered',previous_PDEs=0,previous_fits=0,
        previous_LPs=0,clock_cone_solves=[],clock_tests=[],collar_tests=[],coupled=[])
    def save():
        doc['science_ns']=time.perf_counter_ns()-start
        temp=out/'summary.part';temp.write_text(json.dumps(doc,default=old.serial,allow_nan=False)+'\n')
        temp.replace(out/'summary.json')
    save()
    try:
        # Only the actual donor definitions are needed. Prior LPs, seed comparisons,
        # and the former b225 five-layout metric calculation are not repeated.
        groups,disk=paid.direct.previous(cfg['previous'],o.input,doc)
        m=paid.net.ControlNet(opt)
        parent_net=cfg['bounded'];bf=o.input/'bounded'
        prev=json.loads(paid.digest(bf,parent_net['summary']).read_bytes())
        if prev['state']!=parent_net['state'] or prev['status']!='complete':raise ValueError('Changed original spatial spline definition')
        with np.load(paid.digest(bf,parent_net['state']),allow_pickle=False) as h:
            if not np.array_equal(h['radial_knots'],m.knots) or h['angular_quarter']!=m.m or list(h['collars'])!=[m.lw,m.rw]:
                raise ValueError('Changed donor knots or the two original end windows')
            if h['left']!=m.a or h['right']!=m.b or h['reach']!=m.radius or h['ball']!=m.R:
                raise ValueError('Changed donor physical interval or bounded controls')
            anchor_controls=h['controls'].copy()
            donor=paid.core.Donor(m,anchor_controls)
        p=cfg['perspective'];f=o.input/'perspective';receipt=json.loads(paid.digest(f,p['summary']).read_bytes())
        if receipt['status']!=p['status'] or receipt['accepted']!=0 or len(receipt['steps'])!=p['recorded_steps']:
            raise ValueError('Different interrupted perspective experiment')
        if any(step.get('plan') or step.get('accepted') is not None for step in receipt['steps']):
            raise ValueError('A later recorded spatial direction requires recovery')
        seeds=receipt['seeds']
        if [z['state'] for z in seeds]!=p['seed_manifest']:
            raise ValueError('Different archived seed controls')
        best=receipt['zero_parent']['actual_merit'];selected=-1
        for i,rec in enumerate(seeds):
            if 'metrics' not in rec:
                if 'failed' not in rec:raise ValueError('Candidate has no paid physical assessment')
                continue
            observed=rec['metrics']
            if observed['actual_merit']<best and observed['k'][0]<=receipt['zero_parent']['k'][0]:
                best=observed['actual_merit'];selected=i
        if selected!=p['selected_seed'] or selected!=receipt['selected_physical_seed']:
            raise ValueError('Archived selection disagrees with the actual merit and curvature comparisons')
        if selected<0:
            if p['state']!=parent_net['state']:raise ValueError('Different unchanged spatial net')
            y=donor.start(anchor_controls);baseline=receipt['zero_parent']
        else:
            if p['state']!=seeds[selected]['state']:raise ValueError('Different selected seed')
            with np.load(paid.digest(f,p['state']),allow_pickle=False) as h:
                if not np.array_equal(h['C_anchor'],donor.C) or h['left']!=m.a or h['right']!=m.b:
                    raise ValueError('Different selected spatial definition')
                y=np.r_[h['spatial_weights'],h['donor_weights']]
            baseline=seeds[selected]['metrics']
        doc['parent_identity']=dict(run=p['run'],job=p['job'],summary=p['summary'],state=p['state'],
            selected_seed=selected,recorded_steps=len(receipt['steps']),accepted=receipt['accepted'])
        save()
        gates=spatial.Collar(m,opt);clock=ac.AngularClock(m,opt['angle_degree'],opt['angle_cells'])
        doc['physical_windows']=[w.tolist() for w in gates.widths]
        doc['whole_D_bound']=receipt['continuous_D']
        support_arc=float(opt['pole_time'])-m.b+gates.extents[1]
        info=cfg['previous']['disk'];dr=json.loads(paid.digest(o.input/'disk',info['summary']).read_bytes())
        if cfg['bounded_polar_certificate'] not in dr['refinements'][1]['hard_extent_rational_bounds']:
            raise ValueError('Requested outer disk interval has no matching archived certificate')
        if support_arc>cfg['bounded_polar_certificate']['covered_through_arc']:
            raise ValueError('Proposed collar extends beyond the certified disk')
        rr=Fraction(cfg['bounded_polar_certificate']['upper_radius'])
        if 2*rr>Fraction(receipt['continuous_D']):raise ValueError('New collar would exceed the proved ball')
        disks=[gates.parents(g,disk,opt['pole_time']) for g in groups]
        c=np.zeros(clock.n);mu=np.zeros(gates.n);v,fields=physical(clock,c,gates,donor,y,mu,groups,disks,disk,cfg)
        old_boundaries=[m.boundary(g,disk,opt['pole_time']) for g in groups]
        old_fields=donor.maps(y,groups,old_boundaries)
        sample_errors=[[float(np.max(np.abs(J[j]-K[j]))) for j in range(6)]
                       for J,K in zip(fields,old_fields,strict=True)]
        if selected<0:
            # This winner already has independent physical tables from the completed bounded-net run.
            for i,(ref,J,g) in enumerate(zip(parent_net['maps'],fields,groups,strict=True)):
                with np.load(paid.digest(bf,ref),allow_pickle=False) as h:
                    if not np.array_equal(h['t'],g.t) or not np.array_equal(h['material_theta'],g.th):
                        raise ValueError('Different retained bounded material sample')
                    sample_errors[i]=[max(e,float(np.max(np.abs(val-h[k]))))
                                      for e,val,k in zip(sample_errors[i],J,cart.FIELDS,strict=True)]
        del old_fields,old_boundaries
        if np.max(sample_errors)>3e-9 or any(abs(v[k][0]-baseline[k][0])>5e-8 for k in ('common','phase','k','flow','D_sample_lower')):
            raise ValueError('Inherited five-layout position or returned objective changed')
        doc['old_fields_replay']=sample_errors;doc['parent_metrics']=v
        doc['restored_state']=state(out,'restored-selected-perspective-state',y,mu,c,clock,gates);save()
        doc['parent_circulation']=reports(groups,fields,m)
        doc['parent_separated_curvature']=signed_shapes(groups,fields,disks,clock,c,gates,mu,donor,y);save()
        seeds=chart_trial(groups,fields,m,clock,c,opt,v,doc,save,out)
        chosen=None
        for target,frac,cc,cert in seeds:
            w,_=physical(clock,cc,gates,donor,y,mu,groups,disks,disk,cfg)
            entry=dict(target=target,fraction=frac,clock_certificate=cert,metrics=w)
            doc['clock_tests'].append(entry);save()
            if w['actual_merit']<v['actual_merit']-1e-8 and (chosen is None or w['actual_merit']<chosen[0]):
                chosen=w['actual_merit'],cc,w,len(doc['clock_tests'])-1
        doc['chosen_clock']=None
        if chosen is not None:_,c,v,doc['chosen_clock']=chosen
        chosen=None
        for i,z in row_menu(gates,opt):
            try:w,_=physical(clock,c,gates,donor,y,z,groups,disks,disk,cfg)
            except (ValueError,np.linalg.LinAlgError) as err:doc['collar_tests'].append(dict(index=i,error=str(err)));save();continue
            doc['collar_tests'].append(dict(index=i,metrics=w));save()
            if w['flow'][0]>0 and w['k'][0]<=v['k'][0] and w['actual_merit']<v['actual_merit']-1e-8:
                if chosen is None or w['actual_merit']<chosen[0]:chosen=w['actual_merit'],z,w,i
        doc['chosen_collar']=None
        if chosen is not None:_,mu,v,doc['chosen_collar']=chosen
        doc['starting_state']=state(out,'positive-clock-and-free-collar-start',y,mu,c,clock,gates);save()
        for i,priority in enumerate(opt['joint_priorities']):
            fields=gates.maps(donor,y,mu,groups,disks)
            raw,t,u,station,rows=joint.core_rows(groups,fields,disks,gates,m,donor,y,mu,opt,v)
            row=dict(priority=priority,trials=[],previous=v)
            doc['coupled'].append(row);save()
            def checkpoint(x,epigraph,info0):
                dx,dm,dc=np.split(x,[donor.n,donor.n+gates.n])
                row['primary_direction']=old.record(out/f'primary-three-block-direction-{i}.npz',
                    absolute_spatial=y,absolute_step=donor.increment(dx),collar_parent=mu,collar_step=dm,
                    clock_parent=c,clock_step=dc,centered_cartesian=dx,epigraph=epigraph)
                row['primary_linear']=dict(info0);save()
            delta,info=joint.finite_shape_step(raw,t,u,station,rows,clock,c,mu,y,v,opt,priority,checkpoint)
            row['linear']=info;save()
            if delta is None:continue
            dx,dm,dc=delta;dy=donor.increment(dx)
            row['actual_direction']=old.record(out/f'new-three-block-direction-{i}.npz',absolute_spatial=y,absolute_step=dy,
                collar_parent=mu,collar_step=dm,clock_parent=c,clock_step=dc,centered_cartesian=dx)
            save()
            if i==0:row['independent_centered_rays']=variation_audit(raw,t,u,rows,clock,c,mu,delta);save()
            best=None
            for fstep in opt['physical_trials']:
                zz,proj=donor.project(y+fstep*dy);zmu=np.maximum(0.,mu+fstep*dm);zc=c+fstep*dc
                # Only round inward at an active simplex face, by a fixed explicitly measured amount.
                original=zmu.copy();off=0
                for k,ww in enumerate(gates.widths):
                    bb=zmu[off:off+gates.counts[k]].reshape(len(gates.basis),len(ww))
                    for rr0 in bb:
                        if sum(Fraction.from_float(float(x)) for x in rr0)>1:rr0*=((1.-3e-13)/rr0.sum())
                    off+=gates.counts[k]
                cert=clock.certificate(zc);zrow=dict(fraction=fstep,clock=cert,projected_spatial=proj,
                    max_absolute_collar_round_or_projection=float(abs(zmu-original).max()))
                row['trials'].append(zrow)
                if not cert['positive'] or not gates.admissible(zmu):save();continue
                try:w,_=physical(clock,zc,gates,donor,zz,zmu,groups,disks,disk,cfg)
                except (ValueError,np.linalg.LinAlgError) as err:zrow['error']=str(err);save();continue
                zrow['metrics']=w;zrow['physical_difference']=error_slots(v,w);save()
                if w['flow'][0]<=0 or w['k'][0]>v['k'][0]+1.e-8 or w['actual_merit']>=v['actual_merit']-1e-6:continue
                if best is None or w['actual_merit']<best[0]:best=w['actual_merit'],zz,zmu,zc,w,fstep
            row['selected_fraction']=0.
            if best is not None:_,y,mu,c,v,row['selected_fraction']=best
            row['selected_state']=state(out,f'after-coupled-stage-{i}',y,mu,c,clock,gates);save()
        doc['state']=state(out,'complete-position-and-single-angular-clock',y,mu,c,clock,gates)
        doc['spatial_control_certificate']=donor.certificate(y);doc['clock_certificate']=clock.certificate(c)
        doc['collar_simplexes_proved']=gates.admissible(mu);save()
        v,fields=physical(clock,c,gates,donor,y,mu,groups,disks,disk,cfg,out)
        doc['final']=v;doc['final_circulation']=reports(groups,fields,m)
        doc['final_separated_curvature']=signed_shapes(groups,fields,disks,clock,c,gates,mu,donor,y)
        doc['scope']='Same physical position on all stored material samples, exact end jets, global orientation and inherited upper diameter; selected ray, rectangle quadrature, curvature and metric bounds are finite reads.'
        doc['status']='complete';save()
    except Exception as err:
        doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
