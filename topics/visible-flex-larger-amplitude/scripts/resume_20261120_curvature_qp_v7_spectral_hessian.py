#!/usr/bin/env python3
"""Same-metric weighted Gram QP with arbitrary physical geometry witnesses.

The original Gauss/legacy metric rows are unchanged. Extra points are
geometry-only evaluations of the actual quintic field and analytic lift.
They are necessary screens, never a continuous reach certificate.
The general halfspace repair below also handles negative linear bounds.
Known curvature basins are permanent priority seeds. Every direction keeps
all its actual arbitrary constraint points throughout its entire line search.
This version uses the published positive physical-height integrated step norm
and immutable geometry-witness manifests. This new version changes the
objective to a fixed-epsilon positive spectral Lp, while retaining every
original Gram row, the fixed metric and all geometric screens.
This version uses the exact positive Hessian with respect to the matrix
residual in its normal model. The true gradient is unchanged; the nonlinear
field Hessian is not claimed to be exact, and actual Phi still decides.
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



def spectral_evaluate(self, base_first, rho, coefficients, *, linearize=False):
    """All original rows; exact positive residual Hessian, true Phi readout.

    The returned normal and half-gradient are both multiplied by k/scale^2.
    Divide both by C0 before adding the physical-H2 step penalty.
    """
    o, spectral, parameters = self.o, self.spectral_module, self.spectral_parameters
    hessian = self.spectral_hessian_module
    c = self.coefficient_matrix(coefficients)
    yu, yy = self.stage_u@c, self.stage_y@c
    normal = np.zeros((self.dimension,self.dimension)) if linearize else None
    gradient = np.zeros(self.dimension) if linearize else None
    cost, raw_cost, loss, maximum, determinant = 0.,0.,0.,0.,float('inf')
    minimum_weight, maximum_weight = float('inf'),0.
    ri,cj = self.pairs.T
    mw = self.multiplicity
    factor = parameters.k/(parameters.scale*parameters.scale)
    for stage,a in enumerate(o.a):
        weight = self.radial_weights[stage]
        V = base_first[0,stage]+np.einsum('c,nck->nk',yu[stage],self.h)
        d = base_first[1,stage]+np.einsum('c,nck->nk',yy[stage],self.dh)
        ar = a*rho
        r0 = np.sum(V*V,axis=1)-1.
        r1 = np.sum(V*d,axis=1)/ar
        r2 = np.sum(d*d,axis=1)/(ar*ar)-1.
        residual = np.stack((r0,r1,r2),axis=-1)
        local = float(mw@(r0*r0+2*r1*r1+r2*r2))
        cost += weight*local
        raw_cost += local
        loss += weight*float(mw@spectral.point_loss(residual,parameters))
        metric_norm = (np.abs(r0+r2)+np.sqrt((r0-r2)**2+4*r1*r1))/2
        maximum = max(maximum,float(np.max(metric_norm)))
        determinant = min(determinant,float(np.min((1+r0)*(1+r2)-r1*r1)))
        if not linearize:
            continue
        blocks = hessian.HessianBlocks(residual,parameters)
        minimum_weight = min(minimum_weight,blocks.minimum_eigenweight)
        maximum_weight = max(maximum_weight,blocks.maximum_eigenweight)
        by,bu = self.stage_y[stage,ri],self.stage_u[stage,ri]
        active = np.flatnonzero((by != 0)|(bu != 0))
        if not active.size:
            continue
        vh = np.einsum('nk,nck->nc',V,self.h)
        dh = np.einsum('nk,nck->nc',d,self.h)
        vdh = np.einsum('nk,nck->nc',V,self.dh)
        ddh = np.einsum('nk,nck->nc',d,self.dh)
        # A: derivative with respect to radial velocity coefficients.
        # B: derivative with respect to radial position coefficients.
        J = np.zeros((o.N,3,2*self.nc))
        J[:,0,:self.nc] = 2*vh
        J[:,1,:self.nc] = dh/ar[:,None]
        J[:,1,self.nc:] = vdh/ar[:,None]
        J[:,2,self.nc:] = 2*ddh/(ar*ar)[:,None]
        moments,first = blocks.normal_and_gradient(J,residual,mw)
        kuu = moments[:self.nc,:self.nc]
        kuy = moments[:self.nc,self.nc:]
        kyy = moments[self.nc:,self.nc:]
        gu,gy = first[:self.nc],first[self.nc:]
        ci = cj[active]; ix = np.ix_(ci,ci)
        u,y = bu[active],by[active]
        block = (np.outer(u,u)*kuu[ix]+np.outer(u,y)*kuy[ix]
                 +np.outer(y,u)*kuy.T[ix]+np.outer(y,y)*kyy[ix])
        normal[np.ix_(active,active)] += weight*block
        gradient[active] += weight*(u*gu[ci]+y*gy[ci])
    C0 = float(np.sum(self.radial_weights))*o.full_N
    if linearize:
        normal *= factor
        gradient *= factor
    return dict(weighted_sse=cost,all_raw_sse=raw_cost,max_gram=maximum,
        min_determinant=determinant,phi_normalized=loss/C0,
        normal_matrix=normal,gradient=gradient,
        spectral_half_gradient_factor=factor,
        spectral_minimum_eigenweight=minimum_weight,
        spectral_maximum_eigenweight=maximum_weight)


def spectral_stats(o,x,stage_weights,spectral,parameters):
    return _qp_shared.spectral_stats(np, o, x, stage_weights, spectral, parameters)


def spectral_coarse_probe(o,x,basis,R,linear,normalization):
    """One new exact-space probe for the new spectral assembly and units."""
    spectral,parameters = basis.spectral_module,basis.spectral_parameters
    rng = np.random.default_rng(202611201)
    coefficients = R@rng.normal(size=basis.dimension)/np.sqrt(basis.dimension)
    free = basis.free_direction(coefficients)
    # This is the original complete derivative, not the coarse stage formula.
    jraw = o.unweight(o.jvp(x,free)).reshape(o.P,o.N,3)
    raw = o.raw_residual(x)
    exact_quadratic,cs_gradient = 0.,0.
    h = 1.e-25
    factor = parameters.k/parameters.scale**2
    for start in range(0,o.P,o.stage_block):
        stop=min(start+o.stage_block,o.P)
        blocks=basis.spectral_hessian_module.HessianBlocks(raw[start:stop],parameters)
        weights=basis.radial_weights[start:stop,None]*o.multiplicity[None]
        exact_quadratic += float(np.sum(weights*np.sum(
            jraw[start:stop]*blocks.apply(jraw[start:stop]),axis=-1)))
        losses=spectral.point_loss(raw[start:stop]+1j*h*jraw[start:stop],parameters)
        cs_gradient += float(np.sum(weights*losses.imag)/h)
    expected_quadratic=float(coefficients@linear['normal_matrix']@coefficients)/normalization
    exact_quadratic *= factor/normalization
    predicted_gradient=2*float(coefficients@linear['gradient'])/normalization
    cs_gradient /= normalization
    qerr=abs(expected_quadratic-exact_quadratic)/max(1.e-30,abs(expected_quadratic),abs(exact_quadratic))
    gerr=abs(predicted_gradient-cs_gradient)/max(1.e-30,abs(predicted_gradient),abs(cs_gradient))
    value=dict(normal_direction_relative_error=qerr,true_phi_gradient_relative_error=gerr,
        predicted_phi_gradient=predicted_gradient,complex_step_phi_gradient=cs_gradient,
        expected_mean_quadratic=expected_quadratic,original_Jv_mean_quadratic=exact_quadratic,
        half_gradient_factor=factor,normalization=normalization,
        probe='One whitened random physical direction against original complete Jv and complex polynomial Phi')
    if max(qerr,gerr)>2.e-8:
        raise ValueError('New positive spectral coarse mapping/units mismatch: '+repr(value))
    return value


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
        return _qp_shared.localmemory_observe_2(point_key, self, report)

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
                      repair_iterations=40000, relative_damping=1.e-3):
    """Approximate convex QP then general A-orthogonal halfspace repair.

    Unlike contraction to zero, this repair never assumes b >= 0.
    Every repair projection is z <- z - A^-1 r_i * violation/(r_i A^-1 r_i).
    A successful numerical repair is checked in the original unscaled rows.
    The nonlinear acceptance is independent and stricter.
    """
    return _qp_shared.general_direction_2(cho_factor, cho_solve, minimize, np, normal, gradient, Q, bounds, damping, norm_right, normalization, repair_iterations, relative_damping)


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
    spectral=load(args.spectral_source)
    spectral_hessian=load(args.hessian_source)
    parameters=spectral.Parameters(p=args.spectral_p,epsilon=args.spectral_epsilon,scale=args.spectral_scale)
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
    basis.spectral_module=spectral
    basis.spectral_hessian_module=spectral_hessian
    basis.spectral_parameters=parameters
    basis.evaluate=MethodType(spectral_evaluate,basis)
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
        for point in value.get('protected_curvature_points',[]):
            local.protect(point)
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
    initial=state=spectral_stats(o,x,radial_weights,spectral,parameters)
    initial_grid,initial_local=grid,current_local
    initial_restoration=current_local['necessary_reach_product']>args.safety
    args.out.with_suffix('.initial.json').write_text(json.dumps(dict(
        source_sha256=sha(__file__),input_sha256=sha(args.bundle),initial=initial,
        gauss_geometry=initial_grid,arbitrary_geometry=initial_local,
        arbitrary_derivative_probe=probe,witness_reference_checks=witness_checks,
        physical_norm=norm_metadata,fixed_witness_sources=fixed_sources),indent=2)+'\n')
    records=[]; damping=args.damping; status='iteration_budget'; restoration_failures=0
    initial_mapping_check=None; initial_spectral_mapping_check=None
    initial_damping_used=None; spectral_probe=None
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
        phi_difference=abs(linear['phi_normalized']-state['phi_normalized'])/max(1.e-300,abs(state['phi_normalized']))
        if phi_difference>2.e-10:
            raise ValueError('Actual positive spectral objective disagrees with coarse evaluation')
        if initial_mapping_check is None:
            initial_mapping_check=difference
            initial_spectral_mapping_check=phi_difference
            if not args.skip_spectral_probe:
                spectral_probe=spectral_coarse_probe(o,x,basis,norm_right,linear,normalization)
        cpoints,rpoints=memory.combine(curvatures,radii,o)
        Q,bounds,active=all_constraints(base,geometry,local_geometry,o,x,cpoints,rpoints,
            local,args.reach_ratio,args.safety-args.linear_margin)
        pinned_curvature=tuple(dict.fromkeys(list(local.protected)+list(local.curvature)))
        pinned_radius=tuple(local.radius)
        direction,qp=general_direction(linear['normal_matrix'],linear['gradient'],Q,bounds,damping,
            norm_right=norm_right,normalization=normalization,repair_iterations=args.repair_iterations,
            relative_damping=args.relative_damping)
        damping=qp['damping']
        if initial_damping_used is None:
            initial_damping_used=damping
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
                definition='predicted true-Phi model decrease = (-2 alpha g.p - alpha^2 p.N.p)/C0; g and N both contain k/scale^2; LM penalty excluded',
                spectral_weights=dict(minimum=linear['spectral_minimum_eigenweight'],maximum=linear['spectral_maximum_eigenweight']))
            for backtrack in range(args.backtracks):
                alpha=2.**(-backtrack)
                predicted=(-2*alpha*gp-alpha*alpha*pp)/normalization
                candidate=x+alpha*free
                trial=spectral_stats(o,candidate,radial_weights,spectral,parameters)
                actual=state['phi_normalized']-trial['phi_normalized']
                ratio=actual/predicted if predicted>0 else None
                item=dict(alpha=alpha,statistics=trial,predicted_decrease=predicted,
                          actual_decrease=actual,model_ratio=ratio,accepted=False)
                if np.isfinite(trial['phi_normalized']) and actual>0 and trial['min_determinant']>0:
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
                    item['rejection']='no_true_Phi_descent_or_nonpositive_metric'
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
    report=dict(schema='fullclosed-coarse-exact-spectral-residual-Hessian-physical-H2-curvature-QP-v7',status=status,
        source_sha256=sha(__file__),input_sha256=sha(args.bundle),output_bundle_sha256=sha(output),
        dependency_sha256={key:sha(getattr(args,key)) for key in
            ('gauss_source','qp_source','memory_source','operator','batch_source','observed_source',
             'carrier','base_source','coarse_source','norm_source','coordinate_source','scale_source','height_source','spectral_source','hessian_source')},
        initial=initial,final=state,initial_gauss_geometry=initial_grid,final_gauss_geometry=grid,
        initial_arbitrary_geometry=initial_local,final_arbitrary_geometry=current_local,
        initial_restore_required=initial_restoration,
        final_known_point_safety_pass=bool(current_local['complete'] and current_local['necessary_reach_product']<=args.safety),
        initial_height=float(data['Hcap']),final_height=float(height),
        initial_affine=affine,final_affine=final_affine,initial_memory=initial_memory,
        final_memory=dict(grid=grid_memory_state(),arbitrary=local_memory_state()),
        witness_reference_checks=witness_checks,arbitrary_derivative_probe=probe,
        physical_norm=norm_metadata,fixed_witness_sources=fixed_sources,
        mean_normalization=normalization,
        initial_unnormalized_step_penalty=None if initial_damping_used is None else normalization*initial_damping_used*initial_damping_used,
        spectral_parameters=parameters.as_dict(),spectral_half_gradient_factor=parameters.k/parameters.scale**2,
        initial_spectral_basis_operator_relative_difference=initial_spectral_mapping_check,
        spectral_coarse_probe=spectral_probe,
        initial_damping_policy='fixed explicit mu' if args.damping is not None else 'mu^2 = relative_damping * trace(whitened mean spectral normal)/dimension, evaluated at the initial parent only',
        initial_relative_damping=None if args.damping is not None else args.relative_damping,
        initial_weighted_basis_operator_difference=initial_mapping_check,
        subspace_dimension=basis.dimension,low_modes=args.low_modes,
        centers=[float(o.mesh[i]) for i in basis.center_nodes],full_variables=o.free_size,
        observation_metadata=o.observation_metadata(),all_original_gram_rows_retained=True,
        objective='True normalized fixed-epsilon spectral Phi on every original positive Simpson/Gauss/orbit row; Jw and maxGram remain diagnostics. Frozen blocks are not an MM majorant for p>2',
        all_new_arbitrary_witness_locations_retained=True,
        data_normal='(k/scale^2) J^T weights [T^* Dh(E) T] J; exact positive residual Hessian',
        data_gradient='(k/scale^2) J^T weights K(E)r; unchanged true half-gradient, not L(E)r',
        full_nonlinear_field_Hessian_exact=False,
        spectral_eigenweight_metadata='Dh(E) in orthonormal Frobenius coordinates',
        radial_weight_sum=float(np.sum(radial_weights)),legacy_fraction=args.legacy_fraction,
        numerical_safety=args.safety,linear_margin=args.linear_margin,reach_ratio=args.reach_ratio,
        local_refine=args.local_refine,initial_damping=initial_damping_used,final_damping=damping,
        iterations=records,elapsed_seconds=time.monotonic()-started,
        fixed_scalar_mesh_and_core_unchanged=True,continuous_metric_certified=False,
        reach_certified=False,held_amplitude_certified=False,exact_solution_claimed=False)
    args.out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='iterations'}),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('bundle','operator','batch-source','base-source','coarse-source','out',
                'gauss-source','qp-source','memory-source','observed-source','carrier',
                'norm-source','coordinate-source','scale-source','height-source','spectral-source','hessian-source'):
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
    damping_group=p.add_mutually_exclusive_group()
    damping_group.add_argument('--damping',type=float,default=None)
    damping_group.add_argument('--relative-damping',type=float,default=1.e-3)
    p.add_argument('--spectral-p',type=int,default=8)
    p.add_argument('--spectral-epsilon',type=float,default=.001)
    p.add_argument('--spectral-scale',type=float,default=.05)
    p.add_argument('--skip-spectral-probe',action='store_true')
    p.add_argument('--steps',type=int,default=12)
    p.add_argument('--backtracks',type=int,default=12)
    p.add_argument('--repair-iterations',type=int,default=40000)
    p.add_argument('--restoration-attempts',type=int,default=3)
    p.add_argument('--seconds',type=float,default=1800.)
    main(p.parse_args())






