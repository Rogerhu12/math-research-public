#!/usr/bin/env python3
"""Enclose the original complete M40 position table and center a posteriori.

Consume the paid 576 inverse-average point boxes, their complete prefix
remainders, and the paid all-upper-limit partial interpolation kernel. Make
only genuinely new outer-position reference queries. All 41 columns, the
actual literal outer grid, true pi, reflection, and true period are retained.
No original core, finite integral, field, BVP, or Jacobian is evaluated.
"""
from __future__ import annotations

import argparse
from bisect import bisect_right
from datetime import datetime, timezone
from fractions import Fraction as Q
import gzip
import hashlib
import importlib.util
import json
from math import comb, isqrt
from pathlib import Path
import resource
import sys
import time


HERE = Path(__file__).resolve().parent
POSTERIOR_SOURCE = HERE/'actual_material_inverse_average_48_table_posterior.py'
POSTERIOR_SHA = '1c58093bf85957aabd95ace988dcad6776e7fad4e1b8d5dccd6bcc729bb316bb'
POSTERIOR_REPORT_SHA = 'ce5729324c3d686935d40c0f5d9e4faa8468ee402f1f9143788ab3917feb7085'
PARTIAL_SOURCE = HERE/'partial_integral_lagrange_peano.py'
PARTIAL_SHA = '9f5e212512fb8b2127dece4c44b7d0e8337781c306e0a3cab6355bf3da33937b'
PARTIAL_REPORT_SHA = '243d33c9c10917850e9bc1b075e22af929be9312db61cca6458275731418cc0e'
OPERATOR_SHA = '0b5ab346677dd926375e53e1ed28e74a7865da7ae3369360c948152b475d6096'
CENTER_SOURCE = HERE/'actual_material_center_normalization_residual_v2.py'
CENTER_SOURCE_SHA = '5750aed78dc0767154aa32e86a5c3514f7d6f5125b9ca7eef07960fd9d012350'
CENTER_REPORT_SHA = '3e7ff1c238ee6e7070de624ca84ec70e5637e74246011abefc0630a7517f991e'


def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda:stream.read(1024*1024),b''):
            h.update(block)
    return h.hexdigest()


def ref(path):
    path=Path(path).resolve(strict=True)
    return dict(path=str(path),sha256=sha(path),bytes=path.stat().st_size)


def module(name,path,digest):
    if sha(path)!=digest:
        raise ValueError('A frozen complete source changed: '+str(path))
    spec=importlib.util.spec_from_file_location(name,path)
    value=importlib.util.module_from_spec(spec)
    sys.modules[name]=value
    try:
        spec.loader.exec_module(value)
    except BaseException:
        if sys.modules.get(name) is value:
            sys.modules.pop(name)
        raise
    return value


def encode_box(value):
    return list(map(str,value))


def encode_complex(value):
    return [encode_box(value[0]),encode_box(value[1])]


def read_gzip_rows(C,record):
    path=C.checked_ref(record)
    digest,size,count=hashlib.sha256(),0,0
    with gzip.open(path,'rb') as stream:
        for line in stream:
            digest.update(line);size+=len(line);count+=1
            yield json.loads(line)
    if (digest.hexdigest()!=record['uncompressed_sha256']
            or size!=record['uncompressed_bytes'] or count!=record['complete_rows']):
        raise ValueError('The complete inherited interval archive failed byte/count verification')


def cadd(K,a,b):
    return K.add(a[0],b[0]),K.add(a[1],b[1])


def csub(K,a,b):
    return K.sub(a[0],b[0]),K.sub(a[1],b[1])


def cscale(K,a,value):
    return K.scale(a[0],value),K.scale(a[1],value)


def cconj(K,a):
    return a[0],K.neg(a[1])


def cmul(K,a,b):
    return (K.sub(K.mul(a[0],b[0]),K.mul(a[1],b[1])),
            K.add(K.mul(a[0],b[1]),K.mul(a[1],b[0])))


def cexpand(C,K,a,radius):
    # A complex Euclidean error <= radius lies in this Cartesian box.
    return C.expand(K,a[0],radius),C.expand(K,a[1],radius)


class TrueReference:
    def __init__(self,C,P,H,R,K,capture,nodes,coefficients,paid,kernel,operator):
        self.C,self.P,self.H,self.R,self.K=C,P,H,R,K
        self.capture,self.nodes=capture,tuple(nodes)
        settings=capture['literal_setting_binary64']
        self.S=H.decode_scalar(settings['halfwidth'])
        self.b=H.decode_scalar(settings['transition'])
        self.k=H.decode_scalar(settings['target_curvature'])
        self.lam=H.decode_scalar(settings['homotopy'])
        if H.decode_scalar(settings['curvature_blend'])!=1 or not 0<=self.lam<=1:
            raise ValueError('This true reference retains the actual blend-one material model')
        self.oracle=P.CompleteSupportPointOracle(coefficients,K)
        self.L=self.oracle.halfperiod
        self.Lmid=sum(self.L)/2
        self.Lradius=(self.L[1]-self.L[0])/2
        if not 0<self.S<self.S+self.b<self.L[0]:
            raise ValueError('All original protected/transition/complement branches must fit')
        self.polys=R.signed_curvature_polynomials(6)
        self.beta=[C.box(v) for v in paid['complete_true_beta_intervals']]
        if len(self.beta)!=41:
            raise ValueError('The full geometric and forty physical beta columns are required')
        if (list(map(Q,operator['nodes_exact']))!=list(nodes)
                or operator['exact_monomial_moment_identities_verified']!=list(range(12))
                or operator['original_finite_quadrature_weights_replaced_in_original_core'] is not False):
            raise ValueError('The paid reference operator must use the actual twelve literal nodes')
        self.antiderivatives=[list(map(Q,row)) for row in operator['antiderivative_power_coefficients_exact']]
        if len(self.antiderivatives)!=12 or any(len(row)!=13 or row[0] for row in self.antiderivatives):
            raise ValueError('The complete twelve degree-twelve antiderivatives are required')
        self.kernel=Q(kernel['all_t_uniform_integral_absolute_kernel_upper']['upper_exact'])
        if (self.kernel<Q(kernel['all_t_uniform_integral_absolute_kernel_upper_exact'])
                or kernel['all_t_and_v_including_node_boundaries_and_diagonal_covered'] is not True
                or kernel['interpolation_reference_exact_moments_through_degree']!=11):
            raise ValueError('Use the paid uniform absolute Peano bound, not a point estimate')
        self.inner_points=[]
        for row in read_gzip_rows(C,paid['full_true_reference_point_archive']):
            n=len(self.inner_points);panel,index=divmod(n,12)
            if (row['panel_index']!=panel or row['actual_rule_index']!=index
                    or Q(row['normalized_binary_rule_node_exact'])!=nodes[index]
                    or Q(row['target_material_offset_exact'])!=self.S+self.b*(panel+nodes[index])/48):
                raise ValueError('All inherited reference points keep their exact panel/node roles')
            col=[C.box(v) for v in row['full_inverse_average_integrand_intervals']]
            if len(col)!=41:
                raise ValueError('An inherited physical inverse-average column is missing')
            self.inner_points.append(col)
        if len(self.inner_points)!=576:
            raise ValueError('Use all 576 already paid points exactly once as input')
        zero=[K.point(0) for _ in range(41)]
        self.inner_prefix=[(zero,[Q(0)]*41)]
        for i,row in enumerate(read_gzip_rows(C,paid['full_reference_sum_and_remainder_archive'])):
            if row['panel_index']!=i or row['inherited_complete_range_panel']!=i//2:
                raise ValueError('The complete inherited prefix-sum order changed')
            sums=[C.box(v) for v in row['cumulative_quadrature_intervals']]
            errors=list(map(Q,row['cumulative_complete_remainders_exact']))
            if len(sums)!=41 or len(errors)!=41 or any(v<0 for v in errors):
                raise ValueError('A complete inherited integral/error column is missing')
            self.inner_prefix.append((sums,errors))
        if len(self.inner_prefix)!=49:
            raise ValueError('Every complete inherited half-panel prefix is required')
        range_report,_,self.inner_bounds=C.read_paid_ranges(
            C.checked_ref(paid['paid_local_panel_report']),capture,self.S,self.b)
        self.range_report=range_report
        self.inverse_count=0
        self.max_inverse_iterations=0
        self.max_inner_errors=[Q(0)]*41
        # On the exact sector use the proved complete phase-parameter mass
        # bound. The rational midpoint Lmid can lie just beyond true L;
        # there the explicit complement formula gives the second bound.
        self.global_parameter_phase=[max((1+self.lam)*Q(abs(d),m)/self.oracle.rho_lower,
            Q(abs(d),m)/self.oracle.rho_lower+self.lam*self.C.mag(self.beta[j])*self.Lradius)
            for j,(m,d) in enumerate(zip(self.oracle.m,self.oracle.d),1)]
        self.tangent_bounds=[Q(1),*self.global_parameter_phase]

    def weights(self,t):
        if not isinstance(t,Q) or not 0<=t<=1:
            raise ValueError('The reference upper limit is an exact same-panel fraction')
        return [self.P.exact_poly(row,t) for row in self.antiderivatives]

    def inverse(self,z):
        """New arbitrary nonnegative offset queries, with full residual proof.

        This extends the paid point search to the protected center without
        asserting that its old transition-only positive bracket applies.
        Every nonzero result is again proved by residual/rho_lower; zero is
        the exact odd inverse and all original coefficients are retained.
        """
        z=Q(z)
        if z<0:
            raise ValueError('Use the explicitly nonnegative half-sector offset')
        if not z:
            return self.K.point(0),dict(exact_odd_inverse_at_zero=True,iterations=0)
        low=max(Q(0),z-self.oracle.arc_shift_bound)
        high=z+self.oracle.arc_shift_bound
        center=z
        for iteration in range(80):
            arc,rho=self.oracle.arc_and_rho(center)
            residual=self.K.sub(arc,self.K.point(z))
            radius=self.C.mag(residual)/self.oracle.rho_lower
            lower=max(Q(0),center-radius)
            upper=center+radius
            box=self.K.outward(lower,upper)
            if radius<=self.oracle.root_radius_goal:
                self.inverse_count+=1
                self.max_inverse_iterations=max(self.max_inverse_iterations,iteration+1)
                return box,dict(iterations=iteration+1,center_exact=str(center),
                    complete_residual_enclosure_exact=encode_box(residual),
                    global_rho_lower_exact=str(self.oracle.rho_lower),certified_radius_exact=str(radius),
                    lower_bound_zero_follows_from_monotonic_odd_inverse=True,
                    floating_seed_or_iteration_convergence_used_as_proof=False)
            if residual[1]<0:
                low=max(low,center)
            elif residual[0]>0:
                high=min(high,center)
            if low>=high:
                raise ArithmeticError('The exact odd monotone inverse bracket became empty')
            proposal=center-(residual[0]+residual[1])/(rho[0]+rho[1])
            if not low<proposal<high:
                proposal=(low+high)/2
            scale=10**70
            center=Q((proposal.numerator*scale)//proposal.denominator,scale)
            if not low<center<high:
                center=(low+high)/2
        raise ArithmeticError('A new position-node inverse did not meet its declared exact residual goal')

    def base_point(self,z):
        K=self.K
        normal,certificate=self.inverse(z)
        actual=[(K.scale(si,s),K.scale(co,s)) for s,(si,co) in
                zip(self.oracle.parity,self.oracle.sincos_harmonics(normal))]
        rho=K.point(1)
        for b,(_,co) in zip(self.oracle.b,actual):
            rho=K.add(rho,K.scale(co,b))
        rho=max(self.oracle.rho_lower,rho[0]),min(self.oracle.rho_upper,rho[1])
        if rho[0]<=0 or rho[0]>rho[1]:
            raise ArithmeticError('The complete true radius lost its proven positive bound')
        phases=[normal]+[K.scale(K.divide(si,rho),-Q(d,m))
                         for m,d,(si,_) in zip(self.oracle.m,self.oracle.d,actual)]
        return phases,certificate

    def inverse_average_partial(self,z):
        if not self.S<=z<=self.S+self.b:
            raise ValueError('The inner interpolation remains in the true transition')
        h=self.b/48
        index=min(47,int((z-self.S)//h))
        t=(z-(self.S+index*h))/h
        weights=self.weights(t)
        sums,errors=self.inner_prefix[index]
        answer=[]
        radii=[]
        for j in range(41):
            value=sums[j]
            for i,w in enumerate(weights):
                value=self.K.add(value,self.K.scale(self.inner_points[12*index+i][j],h*w))
            error=errors[j]+h**7*self.kernel*self.inner_bounds[index//2][j][6]
            answer.append(self.C.expand(self.K,value,error))
            radii.append(error)
            self.max_inner_errors[j]=max(self.max_inner_errors[j],error)
        return answer,radii,index,t

    def position_node(self,z):
        K=self.K
        base,inverse=self.base_point(z)
        if z<=self.S:
            phase=[K.add(K.scale(base[0],1-self.lam),K.point(self.lam*self.k*z))]
            phase.extend(K.scale(v,1-self.lam) for v in base[1:])
            branch='protected'
            inner_meta=None
        elif z>=self.S+self.b:
            x=K.sub(K.point(z),self.L)
            phase=[K.add(v,K.scale(K.mul(beta,x),self.lam)) for v,beta in zip(base,self.beta)]
            branch='complement'
            inner_meta=None
        else:
            t=(z-self.S)/self.b
            W=self.P.exact_poly(self.P.STEP,t)
            primitive=self.P.exact_poly([Q(0)]+[Q(c,i+1) for i,c in enumerate(self.P.STEP)],t)
            chi=1-W
            C=self.S+self.b*(t-primitive)
            integrals,radii,index,tau=self.inverse_average_partial(z)
            phase=[]
            for j,(v,beta,I) in enumerate(zip(base,self.beta,integrals)):
                omega=K.sub(K.scale(v,-chi),I)
                if j==0:
                    omega=K.add(omega,K.point(self.k*C))
                correction=K.add(omega,K.scale(beta,z-C))
                phase.append(K.add(v,K.scale(correction,self.lam)))
            branch='transition'
            inner_meta=dict(inherited_half_panel=index,partial_upper_limit_exact=str(tau),
                            all_column_partial_remainders_exact=list(map(str,radii)))
        absolute_phase=K.add(self.L,phase[0])
        if absolute_phase[0]<0:
            raise ArithmeticError('The positive material sector left the declared Taylor domain')
        si,co=K.sincos(absolute_phase)
        si=max(Q(-1),si[0]),min(Q(1),si[1])
        co=max(Q(-1),co[0]),min(Q(1),co[1])
        columns=[(K.neg(si),co)]
        columns.extend((K.neg(K.mul(co,v)),K.neg(K.mul(si,v))) for v in phase[1:])
        return columns,dict(material_offset_exact=str(z),branch=branch,
            true_positive_material_angle_interval_exact=encode_box(K.add(self.L,K.point(z))),
            inverse_residual_certificate=inverse,
            complete_true_material_phase_and_parameter_intervals=list(map(encode_box,phase)),
            inherited_inner_reference=inner_meta)

    def derivative_range(self,left,right,left_normal,right_normal):
        K,R=self.K,self.R
        if not 0<=left<right<=self.Lmid:
            raise ValueError('Use a full ordered positive half-sector reference panel')
        actual,rho,base_curvature=R.base_range(self.oracle,(left_normal[0],right_normal[1]),self.polys)
        base_phase=R.full_phase_derivatives(self.oracle,(left_normal[0],right_normal[1]),actual,base_curvature)
        if right<=self.S:
            branch='protected';W=[K.point(0)]*6
        elif left>=self.S+self.b:
            branch='complement';W=[K.point(1)]+[K.point(0)]*5
        elif self.S<=left<right<=self.S+self.b:
            branch='transition'
            lo,hi=(left-self.S)/self.b,(right-self.S)/self.b
            W=[K.scale(R.bernstein_range(R.derivative_coefficients(self.P.STEP,r),lo,hi),1/self.b**r)
               for r in range(6)]
        else:
            raise ValueError('Every new outer panel is split at both true polynomial joins')
        chi=[K.sub(K.point(1),W[0])]+[K.neg(v) for v in W[1:]]
        multiplier=K.add(K.point(1-self.lam),K.scale(W[0],self.lam))
        curvature=[]
        for r in range(6):
            value=K.mul(multiplier,base_curvature[r])
            for ell in range(1,r+1):
                value=K.add(value,K.scale(K.mul(W[ell],base_curvature[r-ell]),self.lam*comb(r,ell)))
            value=K.add(value,K.scale(chi[r],self.lam*self.k))
            value=K.add(value,K.scale(K.mul(self.beta[0],W[r]),self.lam))
            curvature.append(value)
        bounds=list(map(self.C.mag,curvature))
        tangent=[Q(1)]
        for r in range(6):
            tangent.append(sum((Q(comb(r,ell))*bounds[ell]*tangent[r-ell] for ell in range(r+1)),Q(0)))
        sixth=[tangent[6]]
        phase_bounds=[]
        for j in range(1,41):
            q0=(1-self.lam)*self.C.mag(base_phase[j][0]) if branch=='protected' else self.global_parameter_phase[j-1]
            derivatives=[q0]
            for r in range(6):
                value=K.mul(multiplier,base_phase[j][r+1])
                for ell in range(1,r+1):
                    value=K.add(value,K.scale(K.mul(W[ell],base_phase[j][r-ell+1]),self.lam*comb(r,ell)))
                value=K.add(value,K.scale(K.mul(self.beta[j],W[r]),self.lam))
                derivatives.append(self.C.mag(value))
            phase_bounds.append(derivatives)
            sixth.append(sum((Q(comb(6,ell))*tangent[ell]*derivatives[6-ell] for ell in range(7)),Q(0)))
        return sixth,dict(exact_reference_interval=[str(left),str(right)],branch=branch,
            full_normal_offset_interval=encode_box((left_normal[0],right_normal[1])),
            complete_base_rho_normal_derivative_intervals=list(map(encode_box,rho)),
            full_material_curvature_derivative_intervals_0_through_5=list(map(encode_box,curvature)),
            tangent_derivative_norm_bounds_0_through_6_exact=list(map(str,tangent)),
            all_40_physical_phase_derivative_bounds_0_through_6_exact=[list(map(str,row)) for row in phase_bounds],
            complete_position_integrand_sixth_norm_bounds_exact=list(map(str,sixth)),
            within_one_closed_polynomial_window_branch=True,
            position_integrand_C5_across_true_window_joins=True,sixth_measure_join_atoms_exact='0')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--capture',type=Path,required=True)
    parser.add_argument('--actual-tables',type=Path,required=True)
    parser.add_argument('--inverse-average-report',type=Path,required=True)
    parser.add_argument('--partial-kernel-report',type=Path,required=True)
    parser.add_argument('--center-residual-report',type=Path,required=True)
    parser.add_argument('--outdir',type=Path,required=True)
    args=parser.parse_args();started=time.monotonic()
    C=module('_position_paid_posterior',POSTERIOR_SOURCE,POSTERIOR_SHA)
    P=module('_position_paid_point',C.POINT_SOURCE,C.POINT_SHA)
    H=module('_position_binary_reader',HERE/'actual_binary_gauss12_rule.py',P.CAPTURE_HELPER_SHA)
    R=module('_position_complete_derivative_ranges',C.PANEL_SOURCE,C.PANEL_SOURCE_SHA)
    K=module('_position_rational_elementary',P.RATIONAL_SOURCE,P.RATIONAL_SHA)
    if sha(args.capture)!=P.ACTUAL_CAPTURE_SHA:
        raise ValueError('These actual bounds concern the named complete initial M40 coefficients')
    capture,nodes,weights,coefficients=H.read_capture(args.capture)
    tables,arrays=C.read_actual_tables(args.actual_tables,H,capture,nodes,weights,coefficients)
    for path,wanted in ((args.inverse_average_report,POSTERIOR_REPORT_SHA),
                        (args.partial_kernel_report,PARTIAL_REPORT_SHA),
                        (args.center_residual_report,CENTER_REPORT_SHA)):
        if sha(path)!=wanted:
            raise ValueError('A required actually returned complete report changed: '+str(path))
    paid=json.loads(args.inverse_average_report.read_text())
    kernel=json.loads(args.partial_kernel_report.read_text())
    center=json.loads(args.center_residual_report.read_text())
    if sha(PARTIAL_SOURCE)!=PARTIAL_SHA or sha(CENTER_SOURCE)!=CENTER_SOURCE_SHA:
        raise ValueError('The paid kernel or center source changed')
    for record in (paid,kernel,center):
        if record['actual_capture']['sha256']!=sha(args.capture):
            raise ValueError('The complete initial coefficient capture must be the same')
        C.checked_ref(record['source']);C.checked_ref(record['actual_capture'])
    if (paid['actual_tables']['sha256']!=sha(args.actual_tables)
            or center['actual_tables']['sha256']!=sha(args.actual_tables)
            or paid['complete_physical_coefficient_C_bytes_sha256']!=capture['complete_physical_coefficients']['literal_C_bytes_sha256']
            or paid['new_panels']!=48 or paid['new_rule_points']!=576):
        raise ValueError('Do not transfer numerical bounds across tables or coefficients')
    operator_path=C.checked_ref(kernel['exact_reference_operator'])
    if sha(operator_path)!=OPERATOR_SHA:
        raise ValueError('Use the exact paid complete partial operator')
    operator=json.loads(operator_path.read_text())
    true=TrueReference(C,P,H,R,K,capture,nodes,coefficients,paid,kernel,operator)
    out=args.outdir.resolve()
    owner=C.EXECUTION_ROOT/'execution-root-owner.json'
    if C.EXECUTION_ROOT not in out.parents or sha(owner)!=C.EXECUTION_OWNER_SHA:
        raise ValueError('Keep complete new point evidence in the owned ordinary-ext4 execution root')
    out.mkdir(parents=True,exist_ok=False)
    grid=sorted(set([true.Lmid*Q(j,32) for j in range(33)]+[true.S,true.S+true.b]))
    if len(grid)!=35 or grid[0]!=0 or grid[-1]!=true.Lmid:
        raise ValueError('Retain all original 64-cell half-sector counterparts and the two true joins')
    input_record=dict(schema='actual_M40_position_table_reference_inputs_v1',source=ref(__file__),
        actual_capture=ref(args.capture),actual_tables=ref(args.actual_tables),
        inverse_average_report=ref(args.inverse_average_report),partial_kernel_report=ref(args.partial_kernel_report),
        center_residual_report=ref(args.center_residual_report),exact_partial_operator=ref(operator_path),
        rational_primitive=ref(P.RATIONAL_SOURCE),inherited_range_source=ref(C.PANEL_SOURCE),
        true_halfperiod_interval_exact=encode_box(true.L),rational_reference_halfperiod_exact=str(true.Lmid),
        reference_positive_halfsector_grid_exact=list(map(str,grid)),execution_root_owner=ref(owner))
    H.write_atomic(out/'input-binding.json',input_record)
    points=C.DurableGzipRows(out/'new-position-reference-points.jsonl.gz')
    ranges=C.DurableGzipRows(out/'complete-position-reference-panels.jsonl.gz')
    zero=[(K.point(0),K.point(0)) for _ in range(41)]
    prefixes=[(zero,[Q(0)]*41)]
    panel_points=[];panel_sixth=[];normal_endpoints=[]
    endpoints=C.DurableGzipRows(out/'new-outer-reference-endpoints.jsonl.gz')
    try:
        for i,z in enumerate(grid):
            value,certificate=true.inverse(z)
            normal_endpoints.append(value)
            # Endpoints are new outer reference input, not any old point replay.
            endpoints.write(dict(index=i,material_offset_exact=str(z),
                normal_offset_interval_exact=encode_box(value),inverse_residual_certificate=certificate))
            endpoints.sync()
    finally:
        endpoints.close()
    endpoint_ref=endpoints.record()
    fullweights=true.weights(Q(1))
    try:
        for panel,(left,right) in enumerate(zip(grid,grid[1:])):
            h=right-left
            sixth,rangerow=true.derivative_range(left,right,normal_endpoints[panel],normal_endpoints[panel+1])
            current=[]
            for i,node in enumerate(nodes):
                z=left+h*node
                columns,metadata=true.position_node(z)
                current.append(columns)
                points.write(dict(outer_panel=panel,rule_index=i,normalized_literal_node_exact=str(node),
                    exact_reference_interval=[str(left),str(right)],**metadata,
                    all_geometry_then_40_physical_position_integrand_intervals=list(map(encode_complex,columns))))
            previous,old_errors=prefixes[-1]
            sums=[];errors=[]
            for j in range(41):
                value=previous[j]
                for i,w in enumerate(fullweights):
                    value=cadd(K,value,cscale(K,current[i][j],h*w))
                sums.append(value)
                errors.append(old_errors[j]+h**7*true.kernel*sixth[j])
            panel_points.append(current);panel_sixth.append(sixth);prefixes.append((sums,errors))
            ranges.write(dict(outer_panel=panel,**rangerow,
                complete_panel_Peano_remainders_exact=list(map(str,(h**7*true.kernel*v for v in sixth))),
                cumulative_reference_integral_intervals=list(map(encode_complex,sums)),
                cumulative_Peano_remainders_exact=list(map(str,errors))))
            points.sync();ranges.sync()
            print(json.dumps(dict(event='complete_new_position_panel',panel=panel+1,total_panels=34,
                new_points=12*(panel+1),seconds=time.monotonic()-started)),flush=True)
    finally:
        points.close();ranges.close()
    point_ref,range_ref=points.record(),ranges.record()

    def half_integral(z):
        if not 0<=z<=true.Lmid:
            raise ValueError('The reference partial stays in the complete half-sector')
        panel=min(33,bisect_right(grid,z)-1)
        if z==0:
            return list(zero)
        left,right=grid[panel],grid[panel+1]
        h=right-left;t=(z-left)/h
        ws=true.weights(t)
        prefix,errors=prefixes[panel]
        values=[]
        for j in range(41):
            value=prefix[j]
            for i,w in enumerate(ws):
                value=cadd(K,value,cscale(K,panel_points[panel][i][j],h*w))
            radius=errors[j]+h**7*true.kernel*panel_sixth[panel][j]
            values.append(cexpand(C,K,value,radius))
        return values

    # Exact cubic rotation, using an independently outward integer sqrt.
    scale=2**192;r=isqrt(3*scale*scale)
    sqrt3=Q(r,scale),Q(r+1,scale)
    rotation=(K.point(Q(-1,2)),K.scale(sqrt3,Q(1,2)))
    hmid=half_integral(true.Lmid)
    htrue=[cexpand(C,K,v,true.Lradius*lip) for v,lip in zip(hmid,true.tangent_bounds)]
    rotated=[cmul(K,rotation,cconj(K,v)) for v in htrue]
    true_endpoint=[csub(K,v,w) for v,w in zip(htrue,rotated)]
    final_actual=arrays['_position_grid'][-1]
    def literal_complex(value):
        return K.point(Q.from_float(float(value.real))),K.point(Q.from_float(float(value.imag)))
    def complex_error(actual,interval):
        difference=csub(K,literal_complex(actual),interval)
        return P.sqrt_upper(C.mag(difference[0])**2+C.mag(difference[1])**2)
    endpoint_errors=[complex_error(v,target) for v,target in zip(final_actual,true_endpoint)]
    center_rows=center['all_complete_column_residuals']
    if len(center_rows)!=41 or [row['column'] for row in center_rows]!=list(range(41)):
        raise ValueError('Retain every already paid original center residual column')
    center_errors=[Q(row['original_normalization_component_upper_exact'])+error/sqrt3[0]
                   for row,error in zip(center_rows,endpoint_errors)]
    grid_rows=C.DurableGzipRows(out/'actual-complete-position-grid-posterior.jsonl.gz')
    maxima=[Q(0)]*41;centered_maxima=[Q(0)]*41
    try:
        for index,(u,actual) in enumerate(zip(arrays['_integration_grid'],arrays['_position_grid'])):
            u=Q.from_float(float(u))
            final_row=index==len(arrays['_integration_grid'])-1
            if index and not final_row and not 0<u<2*true.L[0]:
                raise ValueError('Every nonterminal literal grid point must lie in the true open period')
            zmid=abs(u-true.Lmid)
            z=min(zmid,true.Lmid)
            collar=true.Lradius+max(Q(0),zmid-true.Lmid)
            hz=[cexpand(C,K,v,collar*lip) for v,lip in zip(half_integral(z),true.tangent_bounds)]
            if index==0:
                targets=list(zero)
                branch='exact_integral_origin'
            elif final_row:
                # The last original literal-period value is compared at TRUE
                # 2*pi/3. No arbitrary continuation beyond that period or an
                # unproved phase-parameter bound outside the period is used.
                targets=true_endpoint
                branch='literal_endpoint_to_true_period'
            elif u>=true.L[1]:
                targets=[csub(K,v,w) for v,w in zip(hz,rotated)]
                branch='right'
            elif u<=true.L[0]:
                targets=[cmul(K,rotation,cconj(K,csub(K,v,w))) for v,w in zip(hz,htrue)]
                branch='left'
            else:
                # At an unresolved true halfperiod, both valid reflection
                # formulas are enclosed; no floating sign is trusted.
                right=[csub(K,v,w) for v,w in zip(hz,rotated)]
                left=[cmul(K,rotation,cconj(K,csub(K,v,w))) for v,w in zip(hz,htrue)]
                targets=[tuple((min(a[d][0],b[d][0]),max(a[d][1],b[d][1])) for d in range(2))
                         for a,b in zip(left,right)]
                branch='true_halfperiod_hull'
            errors=[complex_error(v,target) for v,target in zip(actual,targets)]
            for j,error in enumerate(errors):
                maxima[j]=max(maxima[j],error)
                centered_maxima[j]=max(centered_maxima[j],error+center_errors[j])
            grid_rows.write(dict(actual_grid_index=index,literal_material_u_exact=str(u),
                true_target_material_u_interval_exact=encode_box(K.scale(true.L,2) if final_row else K.point(u)),
                reference_offset_exact=str(z),true_halfperiod_and_endpoint_collar_exact=str(collar),
                reflection_branch=branch,complete_true_integral_intervals=list(map(encode_complex,targets)),
                all_complete_original_position_grid_error_bounds_exact=list(map(str,errors)),
                all_complete_centered_grid_error_bounds_exact=list(map(str,(e+c for e,c in zip(errors,center_errors))))))
            grid_rows.sync()
    finally:
        grid_rows.close()
    def summary(values):
        return dict(geometry=P.upper_decimal(values[0]),first_physical_q=P.upper_decimal(values[1]),
            highest_physical_column=P.upper_decimal(values[-1]),maximum_physical_column=P.upper_decimal(max(values[1:])),
            complete_41_column_norm=P.upper_decimal(P.sqrt_upper(sum((v*v for v in values),Q(0)))))
    report=dict(schema='actual_M40_complete_position_grid_and_true_center_posterior_v1',
        computed_utc=datetime.now(timezone.utc).isoformat(),source=ref(__file__),input_binding=ref(out/'input-binding.json'),
        actual_capture=ref(args.capture),actual_tables=ref(args.actual_tables),actual_table_arrays=tables['complete_arrays'],
        actual_table_context_refs=tables['context_refs'],actual_coefficient_C_bytes_sha256=capture['complete_physical_coefficients']['literal_C_bytes_sha256'],
        paid_inner_576_report=ref(args.inverse_average_report),paid_partial_kernel_report=ref(args.partial_kernel_report),
        paid_center_residual_report=ref(args.center_residual_report),
        reference_outer_half_panels=34,new_outer_reference_points=408,new_outer_endpoint_queries=35,
        all_physical_columns=40,geometry_and_physical_columns=41,original_literal_position_grid_rows=len(arrays['_integration_grid']),
        true_halfperiod_interval_exact=encode_box(true.L),true_period_interval_exact=encode_box(K.scale(true.L,2)),
        all_upper_limit_Peano_kernel_bound_exact=str(true.kernel),
        full_new_reference_point_archive=point_ref,full_complete_outer_panel_archive=range_ref,
        full_new_outer_endpoint_archive=endpoint_ref,
        full_actual_grid_posterior_archive=grid_rows.record(),
        all_true_endpoint_intervals=list(map(encode_complex,true_endpoint)),
        all_actual_true_period_endpoint_error_bounds_exact=list(map(str,endpoint_errors)),
        all_actual_center_error_bounds_exact=list(map(str,center_errors)),
        all_actual_position_grid_maximum_error_bounds_exact=list(map(str,maxima)),
        all_actual_centered_grid_maximum_error_bounds_exact=list(map(str,centered_maxima)),
        all_column_point_reference_inner_remainder_maxima_exact=list(map(str,true.max_inner_errors)),
        scalar_summary=dict(actual_true_period_endpoint=summary(endpoint_errors),actual_true_center=summary(center_errors),
            complete_actual_position_grid=summary(maxima),complete_actual_centered_grid=summary(centered_maxima)),
        column_norm_definition='sqrt(sum_j(max_grid_error_j)^2), geometry and all independent physical columns; not the 69-by-41 table matrix norm',
        terminal_grid_target_is_true_period_not_literal_period=True,
        reflection_identity_all_columns='t(L-z)=-exp(2iL)*conjugate(t(L+z)); P(2L)=H(L)-exp(2iL)*conjugate(H(L))',
        all_true_window_joins_retained=True,position_integrand_C5=True,sixth_measure_join_atoms_exact='0',
        actual_literal_period_replaced_in_original_core=False,actual_cumsum_affine_exp_and_projection_errors_included_by_output_comparison=True,
        original_libm_accuracy_assumptions=False,original_core_factory_inverse_integral_field_RHS_Jacobian_or_BVP_calls=0,
        old_576_or_288_points_recomputed=False,paid_kernels_or_R102_recomputed=False,
        original_arbitrary_partial_query_floating_outputs_paid=False,
        finite_position_and_independent_supplied_jets_claimed_derivative_consistent=False,
        final_Newton_or_lambda1_parameter_bounds_inferred=False,
        maximum_new_inverse_iterations=true.max_inverse_iterations,seconds=time.monotonic()-started,
        maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    H.write_atomic(out/'report.json',report)
    print(json.dumps(dict(status='complete_actual_position_grid_and_center_posterior_returned',report=ref(out/'report.json'),
        scalar_summary=report['scalar_summary'],seconds=report['seconds'],maximum_rss_KiB=report['maximum_rss_KiB']),allow_nan=False),flush=True)


if __name__=='__main__':
    main()
