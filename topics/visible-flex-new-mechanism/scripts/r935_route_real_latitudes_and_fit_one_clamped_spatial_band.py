"""Select two-coordinate data and construct real closed Cartesian ring bands of the unchanged material."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr

from r935_whole_core_sparse_cartesian_spline_differential import Differential
from r935_finite_metric_cones_for_whole_latitudes import SupportedBasis
from r935_joint_positive_longitude_and_cartesian_metric_cones import RadialClock
from r937_positive_angular_registration_on_the_actual_annulus import AngularMap
from r935_two_material_coordinates_on_the_actual_broad_shoulder_height import Chart
from r935_true_nonlinear_response_of_both_material_coordinates_and_the_physical_gram import FiniteGrid,unstack,stack
from r935_two_branch_turning_of_a_closed_physical_ring_in_the_moving_material import RingTurning
from r935_match_the_two_conormals_of_real_complete_closed_curves import Profiles
from r935_shared_cartesian_hermite_field_for_cauchy_circle_data import ChainOfRings,RingBands,make_controls
from r935_actual_finite_spatial_control_of_conormal_velocity_and_acceleration import fit,weighted_coefficients


def actual_models(S,data,merit,basis,rad,angle):
    models=[]
    for g,row in zip(data,merit['physical'],strict=True):
        diff=Differential(g,S.orbit(g.y,g.p,0.)['six'],basis)
        D=row['phases'][0]['diameter']
        d=FiniteGrid(S,diff,rad,angle,D,.91)
        models.append((d,RingTurning(d)))
    return models


def measured_turning(models,s,r,p):
    return [test.read(d,s,r,p,False)[1] for d,test in models]


def chart_choices(S,models,basis,rad,angle,rules):
    s=np.zeros((basis.size,3));zero=np.zeros(rad.shape);p0=angle.q
    yield zero,p0,dict(mode='identity material chart')
    # Generate a scalar first estimate on the real physical ring moments. Then fit
    # the full two-coordinate field to the three fixed-material Gram entries and
    # those same moments on both grids. No current spatial coefficients enter this step.
    d,test=models[0]
    options=test.positive_scalar_clock(d,rad,angle,[rules['scalar_height_cap']])
    start,receipt=options[0];start=zero if start is None else start
    A=[];rhs=[];ns=3*basis.size
    for d,test in models:
        _,v,j=d.read(s,start,p0,True)
        u,jj,_=test.read(d,s,start,p0,True)
        A.extend([j[:,ns:]/np.sqrt(len(v)),.45*jj[:,ns:]/np.sqrt(len(u))]);rhs.extend([-v/np.sqrt(len(v)),-.45*u/np.sqrt(len(u))])
    M=sparse.vstack(A,format='csr');b=np.concatenate(rhs)
    scale=1./np.maximum(1.e-6,np.sqrt(M.multiply(M).sum(axis=0).A1))
    vec=scale*lsmr(M@sparse.diags(scale),b,damp=.035,atol=1.e-7,btol=1.e-7,maxiter=150)[0]
    _,r,p=unstack(np.r_[np.zeros(ns),vec],basis,rad,angle)
    fac=min(1.,rules['additional_height_cap']/max(1.e-16,np.max(abs(r))),
                rules['additional_angle_cap']/max(1.e-16,np.max(abs(p))))
    for step in (1.,.5,.25,.125,.0625,.03125):
        rr=start+step*fac*r;pp=p0+step*fac*p
        try:trial=Chart(S.base,basis,rad,angle.n,rr,pp)
        except ValueError:continue
        yield rr,pp,dict(mode='two inverse slope branches and full angle-dependent coframe',
                          actual_rate=fac*step,chart=trial.degrees,scalar_receipt=receipt)
        return


def signed_check(S,models,basis,rad,angle,rules):
    gen=np.random.default_rng(9354722);s=np.zeros((basis.size,3));rr=np.zeros(rad.shape);p=angle.q
    def random():
        v=stack(.001*gen.standard_normal(s.shape),.0005*gen.standard_normal(rr.shape),
                  .008*gen.standard_normal(p.shape))
        return stack(*unstack(v,basis,rad,angle))
    center=random();z=random();z2=z.copy();z2[:3*basis.size]=0.;h=2.**-16
    for _ in range(24):
        ss,rq,aq=unstack(center,basis,rad,angle)
        try: chart=Chart(S.base,basis,rad,angle.n,rq,aq);break
        except ValueError:center*=.5
    else:raise ValueError('no feasible nonzero center for the signed ring derivatives')
    rec=[]
    for i,(d,test) in enumerate(models):
        v,J,_=test.read(d,ss,rq,aq,True)
        for j,dx in enumerate((z,z2)):
            plus=test.read(d,*unstack(center+h*dx,basis,rad,angle),False)[0]
            minus=test.read(d,*unstack(center-h*dx,basis,rad,angle),False)[0]
            diff=(plus-minus)/(2*h);pred=J@dx
            rel=np.linalg.norm(diff-pred)/max(1.e-10,np.linalg.norm(pred))
            peak=np.max(abs(diff-pred))
            rec.append(dict(grid=i,mode=j,relative=float(rel),maximum=float(peak)))
            if not np.isfinite([rel,peak]).all() or rel>4.e-5 or peak>3.e-4:
                raise ArithmeticError('nonzero whole-ring derivative check failed at '+str(rec[-1]))
    return rec


def distinct(scores,rings,indices,count,span):
    order=sorted(indices,key=lambda i:scores[i],reverse=True);use=[]
    for i in order:
        if all(abs(rings[i]-rings[j])>=span for j in use):use.append(i)
        if len(use)==count:break
    return np.sort(use).astype(int)


def candidates(S,data,merit,basis,rad,rules,guard):
    angle=AngularMap(RadialClock(basis),rules['angle_count'])
    models=actual_models(S,data,merit,basis,rad,angle)
    initial=measured_turning(models,np.zeros((basis.size,3)),np.zeros(rad.shape),angle.q)
    check=signed_check(S,models,basis,rad,angle,rules)
    maxD=max(row['phases'][0]['diameter'] for row in merit['physical']);tau=.03*maxD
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
    def one(bank,chart,crec,rq,aq,blend):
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
        for _,fields,report,valid,change in sorted(results,key=lambda row:row[0]):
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
            co=make_controls(bank,fields,field,ix)
            diffs=[d.d for d,test in models]
            diameters=[v['phases'][0]['diameter'] for v in merit['physical']]
            unit=np.ones(3*len(ix))
            common=dict(material=crec,profile=report,selected_latitudes=y[ix].tolist(),source_turning=initial,
                directed_or_continuous_certificate=False,nonzero_signed_checks=check,trialable=True)
            try:
                gain,diagnostics=fit(S,diffs,diameters,chart,field,co,rules)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                gain=np.zeros_like(unit);diagnostics=dict(error=str(exc))
            for kind,z in [('finite independent position, radial velocity and acceleration gains',gain),
                           ('common full conormal data',unit)]:
                if not np.any(z):continue
                coeff=weighted_coefficients(field,co,z)
                yield (field,coeff,rq,aq,bank,fields,ix,diffs,z),dict(common,method=kind,
                    raw_modal_fit=diagnostics,actual_spatial_gains=z.tolist(),
                    full_amplitude_displacement_bound=field.displacement_bound(coeff))

    charts=list(chart_choices(S,models,basis,rad,angle,rules))
    prepared=[]
    for rq,aq,crec in charts:
        chart=Chart(S.base,basis,rad,angle.n,rq,aq)
        prepared.append((Profiles(S,chart,y,rules['circle_nodes']),chart,crec,rq,aq))
    # Each major geometric alternative gets its first genuine finite whole
    # trial before running through every alternate branch at one profile.
    order=rules['profile_schedule']
    jobs=[one(*prepared[k],blend) for k,blend in order if k<len(prepared)]
    while jobs:
        live=[]
        for job in jobs:
            try:yield next(job)
            except StopIteration:continue
            live.append(job)
        jobs=live
