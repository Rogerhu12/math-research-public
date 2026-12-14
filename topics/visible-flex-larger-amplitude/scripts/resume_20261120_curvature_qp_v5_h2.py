#!/usr/bin/env python3
"""Same-metric weighted Gram QP with arbitrary physical geometry witnesses.

The original Gauss/legacy metric rows are unchanged. Extra points are
geometry-only evaluations of the actual quintic field and analytic lift.
They are necessary screens, never a continuous reach certificate.
The general halfspace repair below also handles negative linear bounds.
Known curvature basins are permanent priority seeds. Every direction keeps
all its actual arbitrary constraint points throughout its entire line search.
This version uses the published positive physical-height integrated step norm
and immutable geometry-witness manifests. The true Gram objective is unchanged.
"""
import argparse
from collections import OrderedDict
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import time
from types import MethodType

import numpy as np
from scipy.linalg import cho_factor, cho_solve, solve_triangular
from scipy.optimize import minimize


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(path):
    name = 'arbitrary_curvature_dependency_' + sha(path)[:16]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


_qp_shared = load(Path(__file__).with_name("curvature_qp_formulas.py"))



def physical_norm(operator, basis, args):
    return _qp_shared.physical_norm(load, np, solve_triangular, operator, basis, args)


def point_key(point):
    return _qp_shared.point_key(np, point)


class ArbitraryField:
    """Original dense synthesis at one freely chosen (cell,u,phi)."""

    def __init__(self, dense_source, observed, data):
        return _qp_shared.arbitraryfield_init(load, self, dense_source, observed, data)

    def set_state(self, x):
        self.jets, self.height, self.core = self.o.unpack(x)

    def fields(self, point):
        return _qp_shared.arbitraryfield_fields(np, self, point)

    def read(self, point):
        return _qp_shared.arbitraryfield_read(np, self, point)


def stage_point(o, stage, angle):
    return (int(o.observation_cells[stage]), float(o.observation_u[stage]), float(o.phi[angle]))


class ArbitraryCoarseGeometry:
    """Exact restriction of all current coarse columns to an arbitrary point."""

    def __init__(self, field, basis):
        self.field, self.b = field, basis

    def row(self, point, cotangent):
        return _qp_shared.arbitrarycoarsegeometry_row(np, self, point, cotangent)


class LocalMemory:
    def __init__(self, curvature_capacity=12, radius_capacity=2):
        return _qp_shared.localmemory_init(OrderedDict, self, curvature_capacity, radius_capacity)

    def protect(self, point):
        self.protected[point_key(point)] = None

    def put(self, which, point):
        return _qp_shared.localmemory_put(point_key, self, which, point)

    def observe(self, report):
        return _qp_shared.localmemory_observe(self, report)

    def restore(self, path):
        return _qp_shared.localmemory_restore(Path, json, point_key, self, path)

    def state(self):
        return _qp_shared.localmemory_state(self)


def scan_local(field, o, x, grid, curvatures, radii, memory, *, refine=4, reach_ratio=.03,
               pinned_curvature=(), pinned_radius=()):
    return _qp_shared.scan_local(minimize, np, point_key, stage_point, field, o, x, grid, curvatures, radii, memory, refine, reach_ratio, pinned_curvature, pinned_radius)


def all_constraints(base, grid_geometry, local_geometry, o, x, cpoints, rpoints,
                    local_memory, reach_ratio, linear_safety):
    return _qp_shared.all_constraints(np, point_key, stage_point, base, grid_geometry, local_geometry, o, x, cpoints, rpoints, local_memory, reach_ratio, linear_safety)


def general_direction(normal, gradient, Q, bounds, damping, *, norm_right, normalization,
                      repair_iterations=40000):
    """Approximate convex QP then general A-orthogonal halfspace repair.

    Unlike contraction to zero, this repair never assumes b >= 0.
    Every repair projection is z <- z - A^-1 r_i * violation/(r_i A^-1 r_i).
    A successful numerical repair is checked in the original unscaled rows.
    The nonlinear acceptance is independent and stricter.
    """
    R=norm_right
    C=(R.T@normal@R)/normalization+damping*damping*np.eye(len(gradient))
    C=(C+C.T)/2
    factor=cho_factor(C,lower=True,check_finite=False)
    z0=cho_solve(factor,-(R.T@gradient)/normalization,check_finite=False)
    rawrows=Q@R
    rownorm = np.linalg.norm(rawrows,axis=1)
    if np.any((rownorm <= 1.e-30)&(bounds < -1.e-12)):
        return None,dict(feasible=False,reason='infeasible_constant_row',damping=damping)
    keep = rownorm > 1.e-30
    rows, rhs = rawrows[keep]/rownorm[keep,None], bounds[keep]/rownorm[keep]
    inverse_rows = cho_solve(factor,rows.T,check_finite=False)
    G = rows@inverse_rows
    G = (G+G.T)/2
    d = rhs-rows@z0
    def objective(lam):
        v=G@lam
        return float(.5*lam@v+d@lam),v+d
    result=minimize(objective,np.zeros(len(rhs)),jac=True,method='L-BFGS-B',
        bounds=[(0.,None)]*len(rhs),
        options=dict(maxiter=1800,ftol=1.e-14,gtol=1.e-10,maxls=50))
    lam=result.x.copy()
    z=z0-inverse_rows@lam
    violation=rows@z-rhs
    before=float(np.max(violation)) if len(rhs) else 0.
    # An explicit tiny inward margin allows a final unscaled check.
    margin=2.e-10
    repairs=0
    for repairs in range(repair_iterations):
        i=int(np.argmax(violation))
        if violation[i] <= -margin:
            break
        if not np.isfinite(G[i,i]) or G[i,i] <= 0:
            break
        delta=(violation[i]+2*margin)/G[i,i]
        lam[i]+=delta
        violation-=delta*G[:,i]
    z=z0-inverse_rows@lam
    direction=R@z
    true_violation=float(np.max(Q@direction-bounds))
    feasible=bool(np.isfinite(direction).all() and true_violation <= 2.e-8)
    return direction,dict(feasible=feasible,dual_success=bool(result.success),
        dual_message=str(result.message),dual_iterations=int(result.nit),
        constraints=len(bounds),negative_bounds=int(np.sum(bounds<0)),
        nonzero_dual=int(np.sum(lam>1.e-9)),
        scaled_max_violation_before_repair=before,projection_repairs=repairs,
        maximum_primal_violation=true_violation,
        original_gradient_dot_direction=float(gradient@direction),
        step_norm=float(np.linalg.norm(direction)),physical_coordinate_norm=float(np.linalg.norm(z)),
        damping=damping,mean_normalization=normalization,
        unnormalized_step_penalty_coefficient=normalization*damping*damping,
        repair='A-orthogonal halfspace projections; no feasible-zero assumption')


def arbitrary_probe(base, field, geometry, basis, x, point):
    return _qp_shared.arbitrary_probe(np, base, field, geometry, basis, x, point)


def update_damping(damping, accepted, alpha, ratio):
    return _qp_shared.update_damping(damping, accepted, alpha, ratio)


def main(args):
    started=time.monotonic()
    if args.out.exists() or args.out.with_suffix('.npz').exists():
        raise FileExistsError('Use a fresh output')
    gauss,base,memory_module=load(args.gauss_source),load(args.qp_source),load(args.memory_source)
    batch,observed,coarse=load(args.batch_source),load(args.observed_source),load(args.coarse_source)
    data=np.load(args.bundle,allow_pickle=False)
    carrier=np.load(args.carrier,allow_pickle=False)
    plan=observed.ObservationPlan.from_arrays(carrier)
    common=dict(M=(data['qjets'].shape[-1]-2)//3,N=args.angles,width=float(data['width']),
                quarter=True,stage_block=args.stage_block)
    inputs=(data['mesh'],data['a_stages'],float(data['radius']),data['fixed_core_first3'])
    native=batch.create(args.operator,*inputs,**common)
    o=observed.create(args.operator,*inputs,batch_source=batch,observation_plan=plan,
        a_observations=carrier['a_observations'],**common)
    x,affine=o.pack(data['qjets'],float(data['Hcap']),require_affine=True)
    original_core=x[:o.M-o.K].copy()
    basis=coarse.make_space(args.base_source,native,low_modes=args.low_modes,
        desired_centers=[float(v) for v in args.centers.split(',')])
    basis,geometry=gauss.retarget_basis(o,basis,base.CoarseGeometry(native,basis))
    radial_weights=o.mixed_stage_weights(args.legacy_fraction)
    if not np.all(radial_weights>0):
        raise ValueError('Every metric row must keep a positive radial weight')
    basis.radial_weights=radial_weights
    basis.evaluate=MethodType(gauss.weighted_evaluate,basis)
    base.fields_block=gauss.fields_block_observed
    norm_right,norm_metadata=physical_norm(o,basis,args)
    normalization=float(np.sum(radial_weights))*o.full_N
    memory=memory_module.ActiveMemory(args.memory_curvature,args.memory_radius)
    if args.memory_input is not None:
        payload=json.loads(args.memory_input.read_text())
        if payload.get('observation_carrier_sha256') != sha(args.carrier):
            raise ValueError('Grid memory must be bound to this exact observation carrier')
        memory.restore(args.memory_input)
    local=LocalMemory(args.local_curvature,args.local_radius)
    if args.local_memory_input is not None:
        payload=json.loads(args.local_memory_input.read_text())
        if payload.get('observation_carrier_sha256') != sha(args.carrier):
            raise ValueError('Arbitrary memory must be bound to this same mesh/carrier')
        local.restore(args.local_memory_input)
    fixed_sources=[]
    for path in args.fixed_point_input:
        value=json.loads(path.read_text())
        if value.get('carrier_sha256',sha(args.carrier))!=sha(args.carrier):
            raise ValueError('Fixed witness carrier mismatch')
        for point in value.get('curvature_points',[]):
            local.fixed_curvature[point_key(point)]=None
        for point in value.get('radius_points',[]):
            local.fixed_radius[point_key(point)]=None
        for stage,angle in value.get('grid_curvature_locations',[]):
            local.fixed_curvature[point_key(stage_point(o,stage,angle))]=None
        for stage,angle in value.get('grid_radius_locations',[]):
            local.fixed_radius[point_key(stage_point(o,stage,angle))]=None
        fixed_sources.append(dict(path=str(path),sha256=sha(path),source_bundle_sha256=value.get('bundle_sha256')))
    field=ArbitraryField(args.operator,observed,data)
    field.set_state(x)
    local_geometry=ArbitraryCoarseGeometry(field,basis)
    witness_checks=[]
    for value in args.protected_point:
        pieces=value.split(',')
        if len(pieces)!=3:
            raise ValueError('protected-point requires cell,u,phi')
        local.protect((int(pieces[0]),float(pieces[1]),float(pieces[2])))
    for path in args.witness_input:
        witness=json.loads(path.read_text())
        point=witness['final']
        loc=(point['cell'],point['u'],point['phi'])
        local.put('curvature',loc)
        local.protect(loc)
        if witness['bundle_sha256']==sha(args.bundle):
            read=field.read(loc)
            err=abs(read['maximum_absolute_principal_curvature']-point['maximum_absolute_principal_curvature'])
            if err>2.e-9:
                raise ValueError('Actual arbitrary witness disagrees with reference')
            witness_checks.append(dict(path=str(path),sha256=sha(path),absolute_kappa_difference=err))
    def grid_memory_state():
        value=memory.state()
        value.update(observation_carrier_sha256=sha(args.carrier),full_angles=o.full_N,
                     legacy_stages=o.legacy_P,total_stages=o.P)
        return value
    def local_memory_state():
        value=local.state()
        value.update(observation_carrier_sha256=sha(args.carrier))
        return value
    initial_memory=dict(grid=grid_memory_state(),arbitrary=local_memory_state())
    o.set_base(x)
    grid,curvatures,radii=base.scan_geometry(o,x,top_curvature=args.top_curvature,top_radius=args.top_radius)
    if not grid['complete']:
        raise ValueError('Input geometry invalid')
    current_local=scan_local(field,o,x,grid,curvatures,radii,local,refine=args.local_refine,reach_ratio=args.reach_ratio)
    local.observe(current_local)
    probe=arbitrary_probe(base,field,local_geometry,basis,x,current_local['best_arbitrary_curvature']['point'])
    initial=state=gauss.observed_stats(o,x,radial_weights)
    initial_grid,initial_local=grid,current_local
    initial_restoration=current_local['necessary_reach_product']>args.safety
    args.out.with_suffix('.initial.json').write_text(json.dumps(dict(
        source_sha256=sha(__file__),input_sha256=sha(args.bundle),initial=initial,
        gauss_geometry=initial_grid,arbitrary_geometry=initial_local,
        arbitrary_derivative_probe=probe,witness_reference_checks=witness_checks,
        physical_norm=norm_metadata,fixed_witness_sources=fixed_sources),indent=2)+'\n')
    records=[]; damping=args.damping; status='iteration_budget'; restoration_failures=0
    initial_mapping_check=None
    for iteration in range(args.steps):
        if time.monotonic()-started>args.seconds:
            status='time_budget'; break
        # Rejected trials may teach locations that expose a new witness in
        # the unchanged parent as well. Reread those current values now.
        current_local=scan_local(field,o,x,grid,curvatures,radii,local,
            refine=args.local_refine,reach_ratio=args.reach_ratio)
        local.observe(current_local)
        o.set_base(x)
        linear=basis.evaluate(o._base_first,o._base_p.rho,np.zeros(basis.dimension),linearize=True)
        difference=abs(linear['weighted_sse']-state['weighted_sse'])/max(1.,state['weighted_sse'])
        if difference>2.e-10:
            raise ValueError('Weighted metric basis mapping mismatch')
        if initial_mapping_check is None:
            initial_mapping_check=difference
        cpoints,rpoints=memory.combine(curvatures,radii,o)
        Q,bounds,active=all_constraints(base,geometry,local_geometry,o,x,cpoints,rpoints,
            local,args.reach_ratio,args.safety-args.linear_margin)
        pinned_curvature=tuple(dict.fromkeys(list(local.protected)+list(local.curvature)))
        pinned_radius=tuple(local.radius)
        direction,qp=general_direction(linear['normal_matrix'],linear['gradient'],Q,bounds,damping,
            norm_right=norm_right,normalization=normalization,repair_iterations=args.repair_iterations)
        record=dict(iteration=iteration,before=state,gauss_geometry_before=grid,
            arbitrary_geometry_before=current_local,qp=qp,active_constraints=active,
            pinned_curvature_points=pinned_curvature,pinned_radius_points=pinned_radius,
            memory_before=dict(grid=grid_memory_state(),arbitrary=local_memory_state()),trials=[])
        accepted=False; accepted_alpha=None; accepted_ratio=None
        if direction is not None and qp['feasible']:
            free=basis.free_direction(direction)
            gp=float(linear['gradient']@direction)
            pp=float(direction@(linear['normal_matrix']@direction))
            record['model']=dict(gradient_dot_direction=gp,GN_quadratic=pp,
                definition='predicted data-SSE decrease = -2 alpha g.p - alpha^2 p.GN.p; LM penalty excluded')
            for backtrack in range(args.backtracks):
                alpha=2.**(-backtrack)
                predicted=-2*alpha*gp-alpha*alpha*pp
                candidate=x+alpha*free
                trial=gauss.observed_stats(o,candidate,radial_weights)
                actual=state['weighted_sse']-trial['weighted_sse']
                ratio=actual/predicted if predicted>0 else None
                item=dict(alpha=alpha,statistics=trial,predicted_decrease=predicted,
                          actual_decrease=actual,model_ratio=ratio,accepted=False)
                if np.isfinite(trial['weighted_sse']) and actual>0 and trial['min_determinant']>0:
                    checked,cnext,rnext=base.scan_geometry(o,candidate,
                        top_curvature=args.top_curvature,top_radius=args.top_radius)
                    item['gauss_geometry']=checked
                    grid_pass=checked['complete'] and args.reach_ratio*checked['diameter_point_lower']*checked['maximum_absolute_principal_curvature']<=args.safety
                    if checked['complete']:
                        checked_local=scan_local(field,o,candidate,checked,cnext,rnext,local,
                            refine=args.local_refine if grid_pass else 0,reach_ratio=args.reach_ratio,
                            pinned_curvature=pinned_curvature,pinned_radius=pinned_radius)
                        item['arbitrary_geometry']=checked_local
                        if grid_pass and checked_local['complete'] and checked_local['necessary_reach_product']<=args.safety:
                            x,state,grid,current_local=candidate,trial,checked,checked_local
                            curvatures,radii=cnext,rnext
                            local.observe(checked_local)
                            item['accepted']=True
                            accepted=True; accepted_alpha=alpha; accepted_ratio=ratio
                            # Keep each actual accepted field reviewable. Rejected
                            # trial memory cannot erase or mutate this checkpoint.
                            cj,ch,_=o.unpack(x)
                            ck=('mesh','a_stages','radius','width','fixed_core_first3',
                                'a_stage_absolute_error','stage_time_absolute_error')
                            ca={key:np.array(data[key],copy=True) for key in ck if key in data.files}
                            ca.update(qjets=cj,Hcap=np.asarray(ch))
                            cp=args.out.with_name(args.out.stem+f'.accepted-{iteration+1}.npz')
                            np.savez_compressed(cp,**ca)
                            item['accepted_bundle_path']=str(cp)
                            item['accepted_bundle_sha256']=sha(cp)
                        else:
                            memory.observe(checked)
                            local.observe(checked_local)
                    else:
                        item['rejection']='invalid_gauss_geometry'
                else:
                    item['rejection']='no_true_SSE_descent_or_nonpositive_metric'
                record['trials'].append(item)
                if accepted:
                    break
        else:
            record['direction_rejected']='linear_halfspace_repair_not_feasible'
        damping,reason=update_damping(damping,accepted,accepted_alpha,accepted_ratio)
        record.update(accepted=accepted,damping_after=damping,damping_reason=reason,
            memory_after=dict(grid=grid_memory_state(),arbitrary=local_memory_state()),
            elapsed_seconds=time.monotonic()-started)
        records.append(record)
        print(json.dumps({k:v for k,v in record.items() if k!='active_constraints'}),flush=True)
        args.out.with_suffix('.memory.json').write_text(json.dumps(grid_memory_state(),indent=2)+'\n')
        args.out.with_suffix('.local-memory.json').write_text(json.dumps(local_memory_state(),indent=2)+'\n')
        args.out.with_suffix('.progress.json').write_text(json.dumps(dict(
            source_sha256=sha(__file__),input_sha256=sha(args.bundle),initial=initial,
            current=state,gauss_geometry=grid,arbitrary_geometry=current_local,records=records),indent=2)+'\n')
        if not accepted and current_local['necessary_reach_product']>args.safety:
            restoration_failures+=1
            if restoration_failures>=args.restoration_attempts:
                status='restoration_failed'; break
    current_local=scan_local(field,o,x,grid,curvatures,radii,local,
        refine=args.local_refine,reach_ratio=args.reach_ratio)
    local.observe(current_local)
    jets,height,_=o.unpack(x)
    _,final_affine=o.pack(jets,height,require_affine=True)
    if not np.array_equal(x[:o.M-o.K],original_core):
        raise ValueError('Core shape changed')
    keys=('mesh','a_stages','radius','width','fixed_core_first3','a_stage_absolute_error','stage_time_absolute_error')
    arrays={k:np.array(data[k],copy=True) for k in keys if k in data.files}
    arrays.update(qjets=jets,Hcap=np.asarray(height))
    output=args.out.with_suffix('.npz')
    np.savez_compressed(output,**arrays)
    report=dict(schema='fullclosed-coarse-physical-H2-curvature-QP-v5',status=status,
        source_sha256=sha(__file__),input_sha256=sha(args.bundle),output_bundle_sha256=sha(output),
        dependency_sha256={key:sha(getattr(args,key)) for key in
            ('gauss_source','qp_source','memory_source','operator','batch_source','observed_source',
             'carrier','base_source','coarse_source','norm_source','coordinate_source','scale_source','height_source')},
        initial=initial,final=state,initial_gauss_geometry=initial_grid,final_gauss_geometry=grid,
        initial_arbitrary_geometry=initial_local,final_arbitrary_geometry=current_local,
        initial_restore_required=initial_restoration,
        final_known_point_safety_pass=bool(current_local['complete'] and current_local['necessary_reach_product']<=args.safety),
        initial_height=float(data['Hcap']),final_height=float(height),
        initial_affine=affine,final_affine=final_affine,initial_memory=initial_memory,
        final_memory=dict(grid=grid_memory_state(),arbitrary=local_memory_state()),
        witness_reference_checks=witness_checks,arbitrary_derivative_probe=probe,
        physical_norm=norm_metadata,fixed_witness_sources=fixed_sources,
        mean_normalization=normalization,initial_unnormalized_step_penalty=normalization*args.damping*args.damping,
        initial_weighted_basis_operator_difference=initial_mapping_check,
        subspace_dimension=basis.dimension,low_modes=args.low_modes,
        centers=[float(o.mesh[i]) for i in basis.center_nodes],full_variables=o.free_size,
        observation_metadata=o.observation_metadata(),all_original_gram_rows_retained=True,
        objective='Same positive radial Simpson/Gauss weighted Gram SSE as v3; arbitrary geometry adds no metric rows',
        radial_weight_sum=float(np.sum(radial_weights)),legacy_fraction=args.legacy_fraction,
        numerical_safety=args.safety,linear_margin=args.linear_margin,reach_ratio=args.reach_ratio,
        local_refine=args.local_refine,initial_damping=args.damping,final_damping=damping,
        iterations=records,elapsed_seconds=time.monotonic()-started,
        fixed_scalar_mesh_and_core_unchanged=True,continuous_metric_certified=False,
        reach_certified=False,held_amplitude_certified=False,exact_solution_claimed=False)
    args.out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='iterations'}),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('bundle','operator','batch-source','base-source','coarse-source','out',
                'gauss-source','qp-source','memory-source','observed-source','carrier',
                'norm-source','coordinate-source','scale-source','height-source'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--memory-input',type=Path)
    p.add_argument('--local-memory-input',type=Path)
    p.add_argument('--witness-input',type=Path,action='append',default=[])
    p.add_argument('--protected-point',action='append',default=[])
    p.add_argument('--fixed-point-input',type=Path,action='append',default=[])
    p.add_argument('--legacy-fraction',type=float,default=.5)
    p.add_argument('--memory-curvature',type=int,default=32)
    p.add_argument('--memory-radius',type=int,default=4)
    p.add_argument('--local-curvature',type=int,default=12)
    p.add_argument('--local-radius',type=int,default=2)
    p.add_argument('--local-refine',type=int,default=4)
    p.add_argument('--angles',type=int,default=2048)
    p.add_argument('--stage-block',type=int,default=64)
    p.add_argument('--low-modes',type=int,default=12)
    p.add_argument('--centers',default='.30,.60,.83,1.05,1.20,1.35,1.55,1.75,1.95,2.15,2.26')
    p.add_argument('--top-curvature',type=int,default=32)
    p.add_argument('--top-radius',type=int,default=4)
    p.add_argument('--reach-ratio',type=float,default=.03)
    p.add_argument('--safety',type=float,default=.98)
    p.add_argument('--linear-margin',type=float,default=.0002)
    p.add_argument('--damping',type=float,default=.0025)
    p.add_argument('--steps',type=int,default=12)
    p.add_argument('--backtracks',type=int,default=12)
    p.add_argument('--repair-iterations',type=int,default=40000)
    p.add_argument('--restoration-attempts',type=int,default=3)
    p.add_argument('--seconds',type=float,default=1800.)
    main(p.parse_args())




