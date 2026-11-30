"""Fit actual Cauchy traces with angularly varying gains and retest both complete material grids."""
import numpy as np
from r935_shallow_shell_full_diameter_and_both_ordered_ball_gates import RATIO
from r935_route_real_latitudes_and_fit_one_clamped_spatial_band import (
    chart_choices, distinct, measured_turning, signed_check,
)
from r935_joint_positive_longitude_and_cartesian_metric_cones import RadialClock
from r937_positive_angular_registration_on_the_actual_annulus import AngularMap
from r935_two_material_coordinates_on_the_actual_broad_shoulder_height import Chart
from r935_match_the_two_conormals_of_real_complete_closed_curves import Profiles
from r935_shared_cartesian_hermite_field_for_cauchy_circle_data import BandSurface, ChainOfRings, RingBands, make_controls
from r935_complete_shape_contacts_of_angular_cauchy_ring_controls import domains
from r935_solve_for_finite_angular_cauchy_gains_with_whole_phase_contacts import MetricRows, solve_modal
from r935_angular_controls_of_connected_cauchy_circle_bands import AngularControls
from r935_whole_core_sparse_cartesian_spline_differential import Differential
from r935_two_material_coordinates_on_the_actual_broad_shoulder_height import height
from r935_true_nonlinear_response_of_both_material_coordinates_and_the_physical_gram import FiniteGrid
from r935_two_branch_turning_of_a_closed_physical_ring_in_the_moving_material import RingTurning
from r935_actual_broad_shoulder_and_shared_closed_material import A


class RingMetric(FiniteGrid):
    """Material/Gram part of FiniteGrid without the legacy physical cloud or its radius."""
    def __init__(self,S,d,rad,angular):
        self.F=S.base;self.d=d;self.basis=d.basis
        g=d.grid;y=g.y
        self.ly=g.L[:,0,0];self.lp=g.L[:,1,1]
        self.value,self.uy,self.up=rad.matrices(y,g.p)[:3]
        self.py,self.pp=angular.matrices(y,g.p)
        self.h0,self.hy,_=height(self.F,y);self.central=y<A
        self.parent_raw_height_speed=self.ly/self.hy
        self.parent_radius=self.lp


def actual_models(S,data,merit,basis,rad,angular):
    out=[]
    for g in data:
        diff=Differential(g,S.orbit(g.y,g.p,0.)['six'],basis)
        d=RingMetric(S,diff,rad,angular);out.append((d,RingTurning(d)))
    return out

from r935_choose_complete_conormal_branches_across_spatial_latitudes import signs_for_chain


def center_debits(field,bank,data,co,factor,indices,control):
    modes,weights=control
    C,P,V,M,_,L,PP,ids,_=data
    j=np.asarray([np.flatnonzero(ids==i)[0] for i in indices]);ix=np.asarray(indices)
    raw=bank.source[ix]
    # World jets are ordered (value,y,p,yy,yp,pp). The angular derivatives of
    # each gain enter the angular and mixed traces at the common Hermite node.
    goal=np.stack((C[ix],V[j],P[ix],L[j],M[j],PP[ix]),axis=2)-raw
    gain=np.zeros((len(ix),3,len(bank.phase),3));displacement=np.zeros((len(ix),3))
    for (r,trace,k,kind),v in zip(modes.labels,weights,strict=True):
        if kind=='translate':
            displacement[r,k]+=v*modes.translation_scale
            continue
        t=bank.phase
        if not k:h=np.ones_like(t);hp=0*t
        elif kind=='cos':h=np.cos(k*t);hp=-k*np.sin(k*t)
        else:h=np.sin(k*t);hp=k*np.cos(k*t)
        gain[r,trace]+=v*np.stack((h,hp,-k*k*h),axis=1)
    g=gain[...,None]
    z=np.stack((g[:,0,:,0]*goal[:,:,0],g[:,1,:,0]*goal[:,:,1],
                g[:,0,:,0]*goal[:,:,2]+g[:,0,:,1]*goal[:,:,0],g[:,2,:,0]*goal[:,:,3],
                g[:,1,:,0]*goal[:,:,4]+g[:,1,:,1]*goal[:,:,1],
                g[:,0,:,0]*goal[:,:,5]+2*g[:,0,:,1]*goal[:,:,2]+g[:,0,:,2]*goal[:,:,0]),axis=2)
    z[:,:,0]+=displacement[:,None,:]
    true=field.value(bank.y[ix],bank.p[ix],factor*co)
    return np.max(np.linalg.norm(true-factor*z,axis=-1),axis=(0,1)).tolist()


def candidates(S,chain,data,merit,basis,rad,rules,guard,checkpoint):
    angle=AngularMap(RadialClock(basis),rules['angle_count'])
    models=actual_models(S,data,merit,basis,rad,angle)
    initial=measured_turning(models,np.zeros((basis.size,3)),np.zeros(rad.shape),angle.q)
    check=[]
    maxD=max(row['phases'][0]['diameter'] for row in merit['physical']);tau=RATIO*maxD
    risk_y=[];risk_v=[]
    for d,_ in models:
        g=d.d.grid;err=np.max(abs(np.linalg.eigvalsh(g.B@g.B.swapaxes(-1,-2))-1.),axis=1).reshape(g.shape)
        risk_y.append(g.y.reshape(g.shape)[:,0]);risk_v.append(np.max(err,axis=1))
    limits=rules['limits'];labels=np.r_[rules['latitude_samples'],[y[np.argmax(e)] for y,e in zip(risk_y,risk_v,strict=True)]]
    y=np.unique(labels[(labels>limits[0])&(labels<limits[1])])
    if len(y)<4:raise ValueError('too few actual interior Cauchy circles')
    score=np.maximum.reduce([np.interp(y,yy,ee) for yy,ee in zip(risk_y,risk_v,strict=True)])
    # Interleave each actual chart and profile, so its first complete body is
    # replayed before fitting the next shape or another radial family.
    cloud_cache={};warm_sent=False
    def one(bank,chart,crec,rq,aq,blend):
        nonlocal warm_sent
        goals=bank.goals(blend);results=[]
        for sign in (-1,1):
            fields,report=bank.targets(goals,sign)
            if fields is None:continue
            C,P,V,M,Ypy,L,PP,ids,kmax=fields
            keep=ids[(tau*kmax.max(axis=1)<rules['maximum_target_curvature_ratio']) &
                     (y[ids]<(rules['flat_cutoff'] if guard else limits[1]))]
            if not len(keep):continue
            # Rank the two true branches by the required change of transverse
            # direction, curvature demand and mixed-trace incompatibility.
            base=bank.source[ids,:,1,:]
            change=np.linalg.norm(V-base,axis=-1)
            q=np.median(change,axis=1)+.08*tau*kmax.max(axis=1)
            best=np.zeros(len(y))+np.inf;best[ids]=q
            results.append((float(np.median(best[keep])),fields,report,keep,best))
        if not results:
            yield None,dict(method='no complete ring passes the finite conormal and curvature tests',material=crec,
                initial_turning=initial,signed_checks=check,profile=goals[-1],trialable=False)
            return
        offered=sorted(results,key=lambda row:row[0])
        if len(results)==2:
            eligible=np.union1d(results[0][3],results[1][3])
            cost=np.full_like(results[0][4],np.inf)
            for _,_,_,at,local in results:cost[at]=np.minimum(cost[at],local[at])
            offered=[(0.,None,None,eligible,cost)]+offered
        seen_profiles=set()
        for _,fields,report,valid,change in offered:
            limits0=[limits[0],min(limits[1],rules['flat_cutoff']) if guard else limits[1]]
            score2=score/(1.+.22*change)
            ix=distinct(score2,y,valid,rules['chain_count'],rules['center_separation'])
            if not len(ix):continue
            if len(ix)>=2:
                field=ChainOfRings(basis,y[ix],bank.phase.size,limits0)
            else:
                width=min(rules['single_band_width'],.9*(y[ix[0]]-limits0[0]),.9*(limits0[1]-y[ix[0]]))
                if width<=0.:continue
                field=RingBands(basis,y[ix],[width],bank.phase.size)
            if fields is None:
                if len(ix)<2:continue
                fields,mix=signs_for_chain(bank,field,ix,results)
                sub=np.searchsorted(fields[7],ix)
                report=dict(goals[-1],**mix,
                       peak_required_principal_curvatures_at_selected_rings=fields[8][sub].max(axis=1).tolist(),
                       original_two_complete_branch_receipts=[v[2] for v in results])
                sig=tuple(mix['physical_sign_at_each_selected_ring'])
            else:
                sig=(int(report['branch']),)*len(ix)
            key=tuple(ix),sig
            if key in seen_profiles:continue
            seen_profiles.add(key)
            co=make_controls(bank,fields,field,ix)
            diffs=[d.d for d,test in models]
            diameters=[v['phases'][0]['diameter'] for v in merit['physical']]
            common=dict(material=crec,profile=report,selected_latitudes=y[ix].tolist(),source_turning=initial,
                directed_or_continuous_certificate=False,nonzero_signed_checks=check,trialable=True)
            def build(z):
                return BandSurface(S,field,z,rad,angle.n,rq,aq)
            if isinstance(field,ChainOfRings) and not warm_sent:
                modes=AngularControls(field,co,rules['gain_frequency'],rules['translation_scale'])
                z=modes.center*min(.35,rules['balanced_start_radius']/max(1.e-16,field.displacement_bound(co)))
                trial,balance=modes.balance_translations(z,rules['gain_bound'])
                if balance is not None and np.max(abs(trial-z))>1.e-10:
                    warm_sent=True
                    c=modes.coefficients(trial);model=[MetricRows(d,chart,modes) for d in diffs]
                    baseline_gram=[m.read(np.zeros_like(trial),1,False)[0] for m in model]
                    measurement=[m.read(trial,1,False)[0] for m in model]
                    info=dict(rows_at_zero=baseline_gram,chosen_actual_gram=measurement,chosen_actual_physics=[],
                        offer_only=True,ring_position_balance=balance,preconditioning_only=True,
                        physical_phase_gates='independently replayed next',continuous_certificate=False)
                    yield (field,c,rq,aq,bank,fields,ix,diffs,(modes,trial)),dict(common,method='finite ring-position balance',
                          actual_spatial_gains=trial.tolist(),angular_fit=info,full_amplitude_displacement_bound=field.displacement_bound(c))
            if id(chart) not in cloud_cache:
                ds=[]
                for i,diff in enumerate(diffs):
                    q=merit['physical'][i]['phases']
                    chosen={0.,np.pi}
                    if len(diff.grid.phases)!=len(q):
                        raise ValueError('physical observations and actual phases have different lengths')
                    for sign in (0,1):
                        j=min(range(len(q)),key=lambda k:q[k]['both_ordered_balls'][sign]['squared_clearance'])
                        chosen.add(diff.grid.phases[j])
                    j=max(range(len(q)),key=lambda k:q[k]['curvature_radius_product'])
                    chosen.add(diff.grid.phases[j])
                    ds.extend(domains(S,chain,build(np.zeros_like(co)),chart,diff.grid,sorted(chosen)))
                cloud_cache[id(chart)]=ds
            ds=cloud_cache[id(chart)]
            seen=False
            try:
                def keep_solver(modes,center,dx,meta):
                    candidate=modes.coefficients(center+dx)
                    checkpoint(dict(field=field.name,radial_partition=rad.name,nangle=angle.n,
                        cartesian=candidate.tolist(),radial=rq.tolist(),angular=aq.tolist(),
                        profile=report['profile'],branch=report['branch'],labels=modes.labels,
                        center_weights=center.tolist(),raw_step=dx.tolist(),solver=meta))
                for modes,z,diagnostics in solve_modal(diffs,chart,field,co,ds,rules,build,keep_solver):
                    seen=True
                    c=modes.coefficients(z)
                    yield (field,c,rq,aq,bank,fields,ix,diffs,(modes,z)),dict(common,
                        method='angular position, conormal and acceleration gains with active whole-body pairs',
                        actual_spatial_gains=z.tolist(),angular_fit=diagnostics,
                        full_amplitude_displacement_bound=field.displacement_bound(c))
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                import traceback
                yield None,dict(common,method='failed finite angular control model',error=str(exc),
                                traceback=traceback.format_exc())
                continue
            if not seen:
                yield None,dict(common,method='no finite angular control offered from this branch')

    def prepare(row):
        rq,aq,crec=row
        chart=Chart(S.base,basis,rad,angle.n,rq,aq)
        return (Profiles(S,chart,y,rules['circle_nodes']),chart,crec,rq,aq)
    charts=chart_choices(S,models,basis,rad,angle,rules)
    prepared=[prepare(next(charts))]
    first_blend=rules['first_identity_profile'];first_job=one(*prepared[0],first_blend)
    try:
        result=next(first_job);yield result
        if result[1]['method']=='finite ring-position balance':
            yield next(first_job)
    except StopIteration:
        first_job=None
    # Only the non-identity new chart uses the full signed turning derivative.
    # The first actual spatial replay can proceed on the original material before that work.
    check.extend(signed_check(S,models,basis,rad,angle,rules))
    for row in charts:prepared.append(prepare(row))
    jobs=[one(*prepared[k],blend) for k,blend in rules['profile_schedule']
          if k<len(prepared) and not (k==0 and blend==first_blend)]
    if first_job is not None:jobs.append(first_job)
    while jobs:
        live=[]
        for job in jobs:
            try:
                result=next(job);yield result
                if result[1]['method']=='finite ring-position balance':yield next(job)
            except StopIteration:continue
            live.append(job)
        jobs=live
