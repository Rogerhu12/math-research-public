"""R859 all-spatial-column continuation on the one donor vector and one fixed metric."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace
import time
import numpy as np
from scipy.linalg import qr,svd

from r851_native_paid_book import aid,plain,save_json,ClockStop
from r851_marked_closed_shell import sample
from r858_shared_paid_Fourier_meridian_jets import unpair
from r858_book_and_completed_donor import Paid,original,adopt_compact,digest_file
from r858_frozen_metric_and_all_material_jets import freeze_coefficients
from r859_completed_r858_scientific_operands import Source
from r859_canonical_numerical_Enneper_world import CanonicalWorld,FastCollar,floating_shared
from r859_genuine_clock_Gram_and_shell_rows import setup
from r859_exact_completed_valley_on_both_real_bottom_planes import Footprint


def qualifications(rep):
    tau=rep['radius_tested'];D=rep['diameter_at_sampled_material_all_phases']
    worst=max([float(k[0]) for k in rep['both_signs_worst'] if k is not None]+[0.])
    eps=1e-14
    return np.array([.03*D/tau,tau*rep['sampled_max_curvature'],worst,
             1-rep['all_relative_azimuths_mixed_disk_and_rim_sample_radii_minimum']/(2*tau*tau),
             2*tau/max(eps,rep['marked_region_separation_for_sampled_moving_points_all_angles']),
             .3*D/max(eps,rep['opposite_witness_distance_at_nodes']),.2*D/rep['held_diameter_at_least']])


def small_svd(J,R):
    Q,T=qr(J,mode='economic',pivoting=False,check_finite=True)
    U,s,Vh=svd(T,full_matrices=False,check_finite=True,lapack_driver='gesvd')
    return dict(s=s,Vh=Vh,rhs=U.T@(Q.T@R),full_columns=J.shape[1],
                rows=J.shape[0],explicit_full_J=aid(J),complete_singular_values=len(s))


def snapshots(book,model,q,fraction,geo,tags,phases,t,phi):
    seen=[]
    for alpha in phases:
        world_phi=np.mod(phi-alpha,2*np.pi)
        _,_,read,body=model.rows(q,[],fraction,geo,tags,extra_angles=world_phi,times=t)
        key=[aid(q),float(alpha),aid(t),aid(phi),fraction]
        def pose():
            P,N,K,L,F=sample(SimpleNamespace(t=t,s=world_phi),{'Y':body},model.conf['rim_order'],
                             phase=float(alpha),static_angles=phi)
            return dict(P=P,N=N,K=K,L=L,F=F,original_material_angles=phi,material_t=t,
                       phase=float(alpha),active_evaluation='Rz(alpha)F(t,phi-alpha)',cap_is_fixed=True)
        p=book.unit('R859_actual_fixed_material_whole_shell_snapshot',key,pose)
        seen.append(dict(phase=float(alpha),points=aid(p['P']),faces=aid(p['F']),columns=len(phi),clock=read))
    return seen


def solve(opt,req,root):
    start=time.monotonic();scope=req['scope'];a=Path(opt['completed_source_directory'])
    par=adopt_compact(a,opt['parent'],scope['completed_r851_provider'])
    net,q0,ancestor=original(a,par)
    source=Source(opt['completed_r858_directory'],scope['completed_r858_artifact'],ancestor,net,q0)
    identity=dict(bindings=scope['scientific_bindings'],completed=source.account['identity'],
                  frozen=ancestor['frozen_g'],q=aid(q0),config=req['source_sha256'][req['common_parameters']['config']],
                  fixed_metric=opt['frozen_material_identity'])
    original_valley_path=Path(opt['completed_r857_valley'])
    if digest_file(original_valley_path)!=req['source_sha256'][opt['completed_r857_valley']]:
        raise ValueError('different completed R857 valley or bottom planes')
    completed_valley=json.loads(original_valley_path.read_bytes())
    initial_io=time.monotonic()-start
    book=Paid(root,identity,opt['science_seconds']);checkpoint=root/'checkpoint.json'
    if checkpoint.exists():
        state=json.loads(checkpoint.read_bytes())
        if state['identity']!=book.id or not np.array_equal(np.asarray(state['q'])[-10:],q0[-10:]):
            raise ValueError('changed R859 checkpoint or target')
    else:state=dict(identity=book.id,level=0,iteration=0,q=q0.tolist(),q_identity=aid(q0),accepted=[],
             backtracks=[],completed_levels=[],transport_fraction=None,trust=opt['trust'],next=None)
    report=dict(R851_parent=ancestor,R858_parent=source.account,identity=book.id,
        input_io_seconds=initial_io,finite_results_only=True,
        R857_complete_q=completed_valley['original_complete_q'],R857_original_new_units=completed_valley['new_units'],
        R857_original_exclusive_seconds=completed_valley['allocation_science'],original_R851_rays_J_and_trials_replayed=0,
        performed_R851_relabeling_does_not_change_the_spatial_image=True)
    def save():
        save_json(checkpoint,state)
        save_json(root/'partial-readout.json',dict(report,current=state))
    try:
        records=source.all_modes(book)
        t,c,rounding=book.unit('R859_numerical_image_of_all_exact_shared_source_jets',source.fp,
                               lambda:floating_shared(net,records))
        coef=source.get('R858_missing_structural_constants_of_original_frozen_g',source.fp)
        if coef is None:
            param_node=SimpleNamespace(tail=SimpleNamespace(kind='R851'))
            coef=book.unit('R859_missing_structural_target_constants',source.fp,
                           lambda:freeze_coefficients(param_node))
        # The separately bound formula uses these same constants at every later level.
        tail=FastCollar(book,book.id,opt['slope_order'],opt['slope_depth'],source)
        report['actual_common_axial_source_and_signed_end_conversions']=book.unit(
            'R859_shared_exact_axial_parent_and_terminal_rounding',[book.id,opt['slope_depth']],tail.seam_debits)
        world=CanonicalWorld(t,c,tail,opt['degree'],opt['design_degree']);world.initial_q=q0
        world.footprint=Footprint(world,completed_valley,source)
        world.footprint.tighten_bottom(book,opt['stationary_mass_quadrature'])
        seed=world.footprint.candidate(book,q0,opt['trust'],opt['valley_lift_margin'])
        report['explicit_single_ball_candidate']={k:v for k,v in seed.items() if k!='q'}
        if seed.get('available'):
            sv=world.footprint.evaluate(book,seed['q'])
            report['single_ball_candidate_certificate']={k:v for k,v in sv.items() if k!='all_raw_ratio_columns'}
            if (sv['rho_on_unmarked_disk'] and unpair(sv['R858_ideal_gap'][0])<2*world.footprint.radius):
                raise ArithmeticError('selected genuine spatial step still violates its exact bottom requirement')
        report.update(reused_complete_donor_operands=source.used,new_donor_modes=source.new_modes,
            coefficient_conversion_jets=np.asarray(rounding).tolist(),realized_spatial_primitive_and_R858_difference=tail.discrepancy)
        save()
        for l in range(state['level'],len(opt['levels'])):
            level=opt['levels'][l]
            work,fine=setup(book,world,coef,q0,opt,level)
            initial=work.geometry(q0)
            state['initial_shape_gates']=initial['report'];save()
            if state.get('pending_snapshot'):
                sq=np.asarray(state['q']);sg=work.geometry(sq)
                state['material_snapshots']=snapshots(book,work,sq,state['transport_fraction'],sg,sg['tags'],
                         opt['phases'],work.gt,2*np.pi*np.arange(opt['snapshot_angles'])/opt['snapshot_angles'])
                state['pending_snapshot']=False;save()
            for it in range(state['iteration'],level['steps']):
                q=np.asarray(state['q'],dtype=float);n=len(q)-10
                if aid(q)!=state['q_identity']:raise ValueError('inconsistent current vector')
                g=work.geometry(q);tags=g['tags']
                scale=state['transport_fraction']
                # Save both original peak addresses before any complete Jacobian is requested.
                peaks=np.asarray(opt['original_peak_radii'],float)
                rr,_,spot,_=work.rows(q,[],scale,g,tags,extra_angles=[0.],times=peaks)
                scale=spot['fraction'];state['transport_fraction']=scale
                state['original_radial_peak_remeasurement']=spot;save()
                R,_,ar,_=work.rows(q,[],scale,g,tags)
                VR,_,br,_=fine.rows(q,[],scale,g,tags)
                state.update(work=ar,validation=br,physics=g['report'],stage=l,iteration=it,
                              next=['new full spatial operator',l,it]);save()
                if not state.get('material_snapshots'):
                    state['material_snapshots']=snapshots(book,work,q,scale,g,tags,opt['phases'],work.gt,
                                  2*np.pi*np.arange(opt['snapshot_angles'])/opt['snapshot_angles'])
                    save()
                chunks=[]
                for k in range(0,n,opt['column_block']):
                    cols=range(k,min(n,k+opt['column_block']))
                    _,Cj,_,_=work.rows(q,cols,scale,g,tags)
                    chunks.append(Cj)
                opkey=[l,aid(q),scale,tags]
                J=book.unit('R859_complete_unweighted_original_spatial_J',opkey,lambda:np.column_stack(chunks))
                fac=book.unit('R859_full_Householder_QR_and_SVD',opkey,lambda:small_svd(J,R))
                state['last_operator']=dict(J=aid(J),singular_values=np.asarray(fac['s']).tolist(),
                   rows=fac['rows'],active_spatial_columns=n,frozen_material_columns=10)
                save()
                # Independent shape directions through all original physics, retaining this
                # linearization's geometric labels. Fresh global geometry is paid on each trial.
                tests=[]
                for check_seed in opt['check_seeds']:
                    h=opt['check_step'];rng=np.random.default_rng(check_seed);d=rng.normal(size=n);d/=np.linalg.norm(d)
                    y=[]
                    for sign in (-1,1):
                        qh=q.copy();qh[:n]+=sign*h*d
                        gh=work.geometry(qh);tr,_,_,_=work.rows(qh,[],scale,gh,tags)
                        y.append(tr)
                    def comparison():
                        observed=(y[1]-y[0])/(2*h);expected=J@d
                        return dict(fd=observed,Jd=expected,absolute=float(np.linalg.norm(observed-expected)),
                            relative=float(np.linalg.norm(observed-expected)/max(1.,np.linalg.norm(observed),np.linalg.norm(expected))))
                    test=book.unit('R859_independent_full_operator_direction',opkey+[int(check_seed),h],comparison)
                    tests.append(test['relative'])
                state['last_operator']['directional_errors']=tests;save()
                if max(tests)>opt['operator_tolerance']:
                    state['next']=['diagnose checked operator before any state change',l,it];return report
                def direction():
                    s=fac['s'];dx=-(fac['Vh'].T@((s/(s*s+opt['damping']**2))*fac['rhs']))
                    return dx*min(1.,state['trust']/max(np.linalg.norm(dx),1e-300))
                dx=book.unit('R859_full_damped_direction_and_trust_clipping',
                             opkey+[state['trust'],opt['damping']],direction)
                accepted=False;old_gate=qualifications(g['report'])
                options=list(range(opt['backtracks']))
                if l==0 and it==0 and np.array_equal(q,q0) and seed.get('available') and seed['within_trust']:
                    options=[-1]+options
                for bt in options:
                    key=[l,it,bt,aid(q)]
                    previous=next((z for z in state['backtracks'] if z['key']==key),None)
                    if previous and not previous['accept']:continue
                    v=q.copy()
                    if bt<0:v=np.array(seed['q'],copy=True)
                    else:v[:n]+=dx*2.**(-bt)
                    state['next']=['actual trial',l,it,bt,aid(v)];save()
                    try:
                        new=work.geometry(v);rr,_,a1,_=work.rows(v,[],scale,new,tags)
                        vr,_,b1,_=fine.rows(v,[],scale,new,tags)
                        new_gate=qualifications(new['report'])
                        gate_ok=bool(np.all(new_gate<=np.where(old_gate<=1.,1.,old_gate*(1+opt['geometry_relative_slack']))+1e-12))
                        before=g['valley'];after=new['valley']
                        if before['strict_ideal_inward_ball_violation'] and after['rho_on_unmarked_disk']:
                            gate_ok=gate_ok and after['conservative_ratio']<=before['conservative_ratio']+1e-12
                        ok=bool(np.linalg.norm(rr)<np.linalg.norm(R) and np.linalg.norm(vr)<=np.linalg.norm(VR)*(1+1e-4)
                                and b1['worst_marked_Gram'][0]<=br['worst_marked_Gram'][0]*(1+opt['peak_slack'])
                                and gate_ok)
                        line=dict(key=key,accept=ok,candidate=aid(v),work=a1,validation=b1,
                                 global_physical_ratios=new_gate.tolist(),all_extrinsic_gate_guard=gate_ok)
                    except (ValueError,FloatingPointError,ArithmeticError) as e:
                        ok=False;line=dict(key=key,accept=False,candidate=aid(v),real_domain_or_geometry_error=repr(e))
                    state['backtracks'].append(line)
                    if ok:
                        state['q']=v.tolist();state['q_identity']=aid(v);state['accepted'].append(line)
                        state['iteration']=it+1;state['next']=None
                        state['material_snapshots']=[];state['pending_snapshot']=True;accepted=True
                        state.update(work=a1,validation=b1,physics=new['report']);save()
                        state['material_snapshots']=snapshots(book,work,v,scale,new,new['tags'],opt['phases'],work.gt,
                                  2*np.pi*np.arange(opt['snapshot_angles'])/opt['snapshot_angles']);state['pending_snapshot']=False;save()
                        break
                    save()
                if not accepted:
                    state['next']=['no accepted trial at this declared trust radius',l,it]
                    break
            state['completed_levels'].append(l);state['level']=l+1;state['iteration']=0
            state['transport_fraction']=None;save()
        state['next']=None;report['completed_schedule']=True
    except ClockStop:
        report['elapsed_budget']=True
    except (ValueError,FloatingPointError,ArithmeticError) as e:
        report['checked_failed_input_or_geometry']=repr(e)
    finally:
        report.update(new_units=book.new,reused_successor_units=book.used,
                      exclusive_scientific_seconds=book.cost,archiving_seconds=book.io,
                      wall_seconds=time.monotonic()-start,next_unstarted_scientific_unit=book.next,
                      application_seconds_outside_named_units_and_book_IO=time.monotonic()-start-initial_io-book.cost-book.io)
        save()
    return report


def tail_B_cut():
    from r858_outer_positive_material_graph import CUT
    return CUT


def main():
    p=argparse.ArgumentParser();p.add_argument('--config',required=True);p.add_argument('--request-path',required=True)
    c=p.parse_args();req=json.loads(Path(c.request_path).read_bytes())
    if digest_file(Path(c.config))!=req['source_sha256'][req['common_parameters']['config']]:
        raise ValueError('changed scientific R859 configuration')
    opt=json.loads(Path(c.config).read_bytes());root=Path('r859-paid-state');root.mkdir(exist_ok=True)
    report=solve(opt,req,root);state=json.loads((root/'checkpoint.json').read_bytes())
    save_json(root/'final.json',dict(report,current=state))
    out={k:v for k,v in report.items() if k not in ('R851_parent','R858_parent','coefficient_conversion_jets','actual_common_axial_source_and_signed_end_conversions')}
    out.update(R851_paid_units=report['R851_parent']['original_final_units'],
               R851_paid_seconds=report['R851_parent']['original_final_scientific_seconds'],
               R858_paid=report['R858_parent'],current_q=state['q_identity'],frozen=report['R851_parent']['frozen_g'],
               work=state.get('work'),validation=state.get('validation'),geometry=state.get('physics'),
               original_peaks=state.get('original_radial_peak_remeasurement'),accepted=len(state['accepted']),
               next=state['next'],phase_meshes=[r['points'] for r in state.get('material_snapshots',[])])
    print('R859_FINAL '+plain(out),flush=True)


if __name__=='__main__':main()
