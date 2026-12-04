"""Change the complete Cartesian image on one frozen selected radial metric, with full physical six-jet trust."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag,cho_factor,cho_solve
from r938_continue_the_saved_smaller_exact_core_with_all_interior_spatial_modes_and_a_new_outer_clock import (
    restore_seed,layouts,trust_layout,verify,saved_hot)
from r938_select_an_independent_radial_length_from_the_saved_complete_smaller_core_metric import LapseClock,arrays
from r938_vary_the_outer_rotational_clock_without_changing_a_fixed_world_image_and_bound_six_spatial_trial_jets import (
    ClockedField,physical_trust_rows)
from r938_refine_the_saved_long_polar_position_using_the_actual_metric_and_ordered_normal_balls import (
    Layout,reports,positive_spectra,active_counts)
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import TAU,norm,archive
from r938_fit_a_whole_regular_positive_core_and_free_transition_to_the_registered_relief_shoulder import plain

class FrozenLapseClock(LapseClock):
    def __init__(self,row,state,cfg):
        super().__init__(row,state,cfg)
        if not np.array_equal(self.hs.t,state['lapse_knots']):
            raise ValueError('The selected lapse basis was changed')
        self.control=state['lapse_control'].copy()
        if len(self.control)!=self.n or np.max(abs(self.control))>=1:
            raise ValueError('Invalid retained lapse')
        self.radial_breaks=np.unique(np.r_[0.,self.knots,1.])
        self.gauss=np.polynomial.legendre.leggauss(cfg['physical_clock_quadrature'])
    def arclength(self,r):
        r=np.atleast_1d(r);nodes,weights=self.gauss;value=np.zeros_like(r,dtype=float)
        for left,right in zip(self.radial_breaks[:-1],self.radial_breaks[1:]):
            a=np.minimum(r,left);b=np.minimum(r,right);mid=(a+b)/2;half=(b-a)/2
            y=mid[:,None]+half[:,None]*nodes
            value+=half*np.sum(weights*self.lapse(y)/self.jet(y*y)[0],axis=-1)
        return value

class FrozenLapseField(ClockedField):
    def change(self,r):
        r=np.asarray(r);q0,d0,_=self.position.g.jet(r*r)
        q,d,_=self.g.jet(r*r);h,hx,_=self.g.hjet(r*r)
        speed=q/np.sqrt(h);a=speed/q0
        ar=2*r*a*(d/q-d0/q0-hx/(2*h))
        return a,-speed*ar

def covariant(W,p,ps):
    return np.stack((W[1],W[2]/p[:,None],W[3],
        (W[4]-(ps/p)[:,None]*W[2])/p[:,None],
        (W[5]+(p*ps)[:,None]*W[1])/p[:,None]**2))

def projected_target(W,p,ps,K,B,levels):
    old=covariant(W,p,ps)
    Z=np.stack((old[0],old[1]),axis=-1)
    A,sv,V=np.linalg.svd(Z,full_matrices=False);R=A@V
    T,U=R[:,:,0],R[:,:,1];N=np.cross(U,T)
    if np.min(sv)<1e-7:raise ValueError('Sampled tangent rank loss')
    S=np.zeros((len(p),2,2))
    S[:,0,0]=np.sum(old[2]*N,axis=1);S[:,0,1]=S[:,1,0]=np.sum(old[3]*N,axis=1)
    S[:,1,1]=np.sum(old[4]*N,axis=1)
    eig,Q=np.linalg.eigh(S)
    if np.max(abs(K))>=B*B:raise ValueError('Frozen intrinsic K exceeds the shape budget at a new working site')
    best=np.full(len(K),np.inf);chosen=np.zeros_like(eig)
    for sign in (-1.,1.):
        for fraction in np.linspace(0,1,levels):
            a=sign*((1-fraction)*np.sqrt(abs(K))+fraction*B)
            b=np.divide(K,a,out=np.zeros_like(K),where=abs(a)>1e-15)
            pair=np.sort(np.stack((a,b),axis=1),axis=1)
            loss=np.sum((pair-eig)**2,axis=1)
            # One coherent choice: EVERY positive-K component has negative II.
            # In particular the component meeting the exact core keeps its known sign.
            valid=np.ones(len(K),bool) if sign<0 else K<0
            take=(loss<best)&valid
            best[take]=loss[take];chosen[take]=pair[take]
    targetS=(Q*chosen[:,None,:])@Q.transpose(0,2,1)
    target=np.stack((T,U,N*targetS[:,0,0,None],N*targetS[:,0,1,None],N*targetS[:,1,1,None]))
    return target,old,dict(positive_K_sign='negative on every positive component',
        largest_determinant_roundoff=float(np.max(abs(chosen[:,0]*chosen[:,1]-K))),
        largest_target_principal=float(np.max(abs(chosen))))

def select_sites(layout,X,G,cfg,seed):
    ids=np.arange(layout.size).reshape(layout.nr,layout.nu)
    g=np.max(abs(G['eig']-1),axis=-1);k=np.max(abs(G['k']),axis=-1)
    angle=abs(G['I'][...,1,1]-1);radius=norm(X[0])
    chosen=list(ids[::cfg['ls_radial_stride'],::cfg['ls_angular_stride']].ravel())
    for a in np.array_split(ids,cfg['ls_radial_boxes'],axis=0):
        for b in np.array_split(a,cfg['ls_angular_boxes'],axis=1):
            flat=b.ravel()
            if not len(flat):continue
            for value in (g,k,angle,radius):
                chosen.append(flat[np.argmax(value.ravel()[flat])])
    # Whole circles through the inherited angular error and curvature peaks.
    for r in cfg['mandatory_full_circle_radii']:
        i=int(np.argmin(abs(layout.r-r)));chosen.extend(ids[max(0,i-1):min(layout.nr,i+2)].ravel())
    rng=np.random.default_rng(seed)
    chosen.extend(rng.choice(layout.size,size=min(cfg['ls_random_sites'],layout.size),replace=False))
    chosen=np.unique(chosen).astype(int)
    return chosen[layout.r[chosen//layout.nu]>layout.f.r0+1e-11]

def make_direction(work,z,trust_matrix,trust_bounds,cfg,anchor,index):
    start=time.perf_counter_ns();per=len(z)//3;data=[];sites=[]
    target_reads=[];scored=[a.assess(z,True) for a in work]
    for j,L in enumerate(work):
        X,G,_=L.values(z);ids=select_sites(L,X,G,cfg,1739+31*index+j)
        ir,iu=ids//L.nu,ids%L.nu
        p,v,K=L.g.geometry(L.r[ir]);ps=-v;W=X[:,ir,iu]
        target,old,read=projected_target(W,p,ps,K,1/L.radius,cfg['shape_target_levels'])
        err=np.max(abs(G['eig'][ir,iu]-1),axis=1)
        kk=np.max(abs(G['k'][ir,iu]),axis=1)
        wg=np.sqrt(1+np.minimum(5,err/cfg['metric_focus'])**2)
        wk=np.sqrt(1+cfg['curvature_focus']*np.maximum(0,kk*L.radius-.75)**2)
        weight=np.stack((wg,wg,anchor*wk,np.sqrt(2)*anchor*wk,anchor*wk))
        data.append((L,ids,p,ps,weight,target-old));sites.append(len(ids));target_reads.append(read)
    H=[];rhs=[];scales=[];residuals=[]
    for xyz in range(3):
        matrices=[];vectors=[]
        for L,ids,p,ps,weight,delta in data:
            grad=L.gradients(ids)
            C=covariant(np.stack([a[xyz] for a in grad]),p,ps)
            matrices.append((weight[:,:,None]*C).reshape(-1,per))
            vectors.append((weight*delta[:,:,xyz]).ravel())
        J=np.vstack(matrices);b=np.concatenate(vectors)
        scale=np.maximum(np.linalg.norm(J,axis=0),1e-10);A=J/scale
        normal=A.T@A+cfg['ls_damping']**2*np.eye(per)
        H.append(normal);rhs.append(A.T@b);scales.append(scale)
        residuals.append(float(np.linalg.norm(b)))
    scaling=np.concatenate(scales);normal=block_diag(*H);right=np.concatenate(rhs)
    values=np.concatenate([row[2][0] for row in scored]);extra=np.vstack([row[2][1] for row in scored])
    keep=values>-cfg['coupled_slack'];values=values[keep];extra=extra[keep]/scaling
    if len(values):
        factor=cfg['constraint_weight']*np.sqrt(sum(sites)/len(values))
        A=factor*extra;b=-factor*cfg['correct_constraint_fraction']*np.maximum(values,0)
        normal+=A.T@A;right+=A.T@b
    answer=cho_solve(cho_factor(normal,check_finite=True),right)/scaling
    raw=answer.copy()
    measured=trust_matrix@answer
    ratio=max(float(np.max(measured/trust_bounds)),float(np.max(abs(answer)))/cfg['position_control_trust'],1.)
    answer/=ratio
    rec=dict(index=index,anchor=anchor,sites=sites,physical_unknowns=len(z),
        coupled_rows=len(values),target_read=target_reads,unmoved_ls_residual=residuals,
        full_signed_physical_trust_rows=trust_matrix.shape[0],scaling_for_full_trust=ratio,
        actual_full_trust_maximum=float(np.max((trust_matrix@answer)/trust_bounds)),
        before=max(x[0] for x in scored),elapsed_ns=time.perf_counter_ns()-start)
    return answer,raw,rec

def actual_trust_read(work,z,dz,cfg):
    maxima=np.zeros(6)
    for L in work:
        X=L.f.apply(L.base,L.fac,z);Y=L.f.apply(L.base,L.fac,z+dz)
        p=L.p[None,:,None,None]
        factors=np.ones((6,L.nr,1,1));factors[2]=1/p[0];factors[4]=1/p[0];factors[5]=1/p[0]**2
        maxima=np.maximum(maxima,np.max(abs((Y-X)*factors),axis=(1,2,3)))
    return dict(full_working_six_component_change=maxima,nominal_trust=cfg['six_physical_trust'],
        scope='Full six physical components on both actual working grids; the direction is separately constrained on the complete trust grid. No continuous trust certificate is claimed.')

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes())
    shoulder,old,released,core,current,selected,out=map(Path,sys.argv[2:9]);out.mkdir(exist_ok=True)
    started=time.perf_counter_ns()
    doc=dict(status='entered',old_PDE=0,old_FFT=0,old_poses=0,old_spatial_directions=0,
        old_spatial_trials=0,old_target_searches=0,new_steps=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-started
        f=out/'summary.tmp';f.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
    save()
    try:
        verify(current,cfg['current_files']);verify(selected,[cfg['selected_state']])
        position,paid=restore_seed(cfg,shoulder,old,released,core,doc)
        state=arrays(selected/cfg['selected_state']['name'])
        clock=FrozenLapseClock(paid['new_metric_windows'][cfg['take_profile']],state,cfg)
        field=FrozenLapseField(position,clock);z=state['position_control'].copy()
        if len(z)!=field.n:raise ValueError('Retained full Cartesian vector has wrong size')
        def freeze(label,control):
            return archive(out,label,position_control=control,clock_control=clock.qcontrol,
                clock_knots=clock.qs.t,base_abc=np.array([clock.a,clock.b,clock.cut]),
                base_co=clock.co,lapse_knots=clock.hs.t,lapse_control=clock.control)
        doc['incoming_state']=cfg['selected_state']
        doc['frozen_metric']=dict(q=clock.qcontrol,h=clock.control,knots_q=clock.qs.t,knots_h=clock.hs.t,
            inner_abc=[clock.a,clock.b,clock.cut],outer_correction=clock.co,
            meaning='These finite coefficients and hard geometry remain unchanged in every new spatial step.')
        doc['field_dimension']=field.n
        r=np.unique(np.r_[np.linspace(.003,1,53),field.r0]);u=TAU*(np.arange(79)+.241)/79
        X=position.jets(r,u,z);Y=field.jets(r,u,z)
        G0=positive_spectra(X,position.g.geometry(r)[0]);G1=positive_spectra(Y,clock.geometry(r)[0])
        check=dict(position=float(np.max(norm(X[0]-Y[0]))),
            principal=float(np.max(abs(G0['k']-G1['k']))),normal=float(np.max(norm(G0['N']-G1['N']))))
        doc['new_physical_s_chain_rule_same_world_check']=check
        if max(check.values())>2e-8:raise ValueError('The independent lapse conversion changed the actual geometry')
        hot=[]
        for row in cfg['current_held']:hot+=saved_hot(current,row['name'])
        hot += [tuple(x) for x in cfg['additional_hot_sites']]
        work=layouts(field,cfg,hot);trust=trust_layout(field,cfg)
        fullT,fullb=physical_trust_rows(trust,cfg)
        doc['initial_working']=[L.assess(z)[1] for L in work]
        doc['initial_working_merit']=max(L.assess(z)[0] for L in work)
        doc['spatial_basis']=dict(radial=position.nr,angular=position.nm,coordinates=3,
            boundary='Every correction has all six zero two-jets at both hard ends; the entire exact core is retained.')
        save();rejected=0
        for step in range(cfg['fixed_metric_shape_steps']):
            oldz=z.copy();before=max(L.assess(z)[0] for L in work)
            group=dict(index=step,before=before,directions=[],trials=[])
            doc['new_steps'].append(group);best=(before,z.copy(),0.,None,None)
            for ai,anchor in enumerate(cfg['hessian_anchors']):
                local=dict(cfg);factor=.65**rejected
                local['six_physical_trust']=(factor*np.asarray(cfg['six_physical_trust'])).tolist()
                local['position_control_trust']=cfg['position_control_trust']*factor
                dz,raw,rec=make_direction(work,z,fullT,fullb*factor,local,anchor,step)
                rec['kind']='new coupled tangent and covariant-Hessian direction'
                rec['state']=archive(out,'fixed-lapse-direction-'+str(step)+'-'+str(ai),
                    position_control=z,direction=dz,raw_direction=raw,clock_control=clock.qcontrol,lapse_control=clock.control)
                rec['six_component_read']=actual_trust_read(work,z,dz,local)
                group['directions'].append(rec);save()
                for amount in cfg['fixed_metric_fractions']:
                    row=dict(anchor=anchor,amount=amount)
                    try:
                        candidate=z+amount*dz;vals=[L.assess(candidate) for L in work]
                        merit=max(x[0] for x in vals)
                        row.update(regular=True,merit=merit,working=[x[1] for x in vals])
                        if merit<best[0]-1e-9:best=(merit,candidate.copy(),amount,anchor,row['working'])
                    except (ValueError,np.linalg.LinAlgError) as exc:
                        row.update(regular=False,error=str(exc))
                    group['trials'].append(row);save()
            merit,z,amount,anchor,reads=best
            group.update(after=merit,selected_amount=amount,selected_anchor=anchor,
                actual_control_change=float(np.max(abs(z-oldz))),working=reads,
                state=freeze('fixed-lapse-complete-position-step-'+str(step),z))
            rejected=0 if amount else rejected+1;save()
            if rejected>=cfg['consecutive_rejections_stop']:break
            if amount and (step+1)%cfg['working_peak_refresh']==0:
                for L in work:
                    _,record,_=L.assess(z)
                    for key in ('metric_upper','metric_lower','positive_curvature','negative_curvature'):
                        hot.append((float(record[key]['r']),float(record[key]['u'])))
                work=layouts(field,cfg,hot)
        doc['final_state']=freeze('complete-smaller-core-position-on-the-frozen-independent-lapse',z)
        doc['final']=reports(field,z,cfg,out,'fixed-lapse-complete-smaller-core')
        r=np.unique(np.r_[np.linspace(.0003,field.r0,43),field.r0])
        doc['entire_hard_core_six_difference']=[]
        for shift in (0.,.413):
            u=TAU*(np.arange(159)+shift)/159
            doc['entire_hard_core_six_difference'].append(np.max(norm(field.jets(r,u,z)-position.core.physical(r,u)),axis=(1,2)))
        doc['final_working']=[L.assess(z)[1] for L in work]
        if not np.array_equal(clock.control,state['lapse_control']) or not np.array_equal(clock.qcontrol,state['clock_control']):
            raise ValueError('The supposedly frozen target changed')
        doc['status']='new_complete_physical_steps_on_one_frozen_independent_radial_metric'
        doc['scope']='Actual full Cartesian fields and all nonlinear trial measurements use one fixed q,h and identical hard pieces. Finite grids, K-compatible target tensors and working trust are not a continuous isometry, all-pair reach certificate, true-shoulder transfer, or completion.'
    finally:
        save()
        clean={k:v for k,v in doc.items() if k not in ('new_steps',)}
        print('FROZEN_LAPSE_SHAPE_RESULT',json.dumps(plain(clean),allow_nan=False),flush=True)
        for row in doc['new_steps']:
            print('FROZEN_LAPSE_SHAPE_STEP',json.dumps(plain(row),allow_nan=False),flush=True)

if __name__=='__main__':main()
