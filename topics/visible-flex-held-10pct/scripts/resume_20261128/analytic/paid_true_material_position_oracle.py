#!/usr/bin/env python3
"""Continuous true positions from already paid complete material data.

Read every paid outer point, complete prefix and continuous derivative bound.
Queries use the exact partial operator and its uniform Peano remainder. No
original core, inverse, phase, field, old point or kernel is recomputed. This
is the TRUE integral field, not the original finite floating partial routine.
"""
from __future__ import annotations

import argparse
from bisect import bisect_right
from datetime import datetime, timezone
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from math import isqrt
from pathlib import Path
import resource
import sys
import time

HERE=Path(__file__).resolve().parent
PRODUCER=HERE/'actual_material_position_table_posterior.py'
PRODUCER_SHA='7b57f49ce1a5b3b785ac4b1db38da62106efe428d74f8bb917c85d37b96496a8'
REPORT_SHA='5c85de6d6c386cb6232271eb4dc0bf6bf3cea950241f9e4abdb1a1a7ec2531a8'
SCHEMA='paid_complete_initial_M40_true_integral_continuous_position_oracle_v1'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ref(path):
    path=Path(path).resolve(strict=True)
    return dict(path=str(path),sha256=sha(path),bytes=path.stat().st_size)


def load(name,path,wanted):
    if sha(path)!=wanted:
        raise ValueError('A complete paid source changed: '+str(path))
    spec=importlib.util.spec_from_file_location(name,path)
    obj=importlib.util.module_from_spec(spec)
    sys.modules[name]=obj
    try:
        spec.loader.exec_module(obj)
    except BaseException:
        if sys.modules.get(name) is obj:
            sys.modules.pop(name)
        raise
    return obj


def exact(value):
    if isinstance(value,(float,bool)):
        raise TypeError('Use an explicit exact rational, not a float or boolean')
    return Q(value)


class PaidTrueMaterialPosition:
    """Geometry and independent physical a1,...,a40 columns, unscaled.

    at_fraction(r,sector=0) uses u=(2*pi/3)*r, exact r in [0,1].
    at_material_angle(u,sector=0) uses a rational angle inside the true sector.
    The two enclose_*_interval methods cover EVERY point in a closed interval.
    sector is one of the exact threefold rotations 0,1,2. These columns are
    true physical derivatives, not derivatives of an interpolating polynomial.
    """
    def __init__(self,report):
        report=Path(report).resolve(strict=True)
        if sha(report)!=REPORT_SHA:
            raise ValueError('Use the actually returned complete initial M40 report')
        S=load('_paid_true_position_producer',PRODUCER,PRODUCER_SHA)
        C=S.module('_paid_true_position_archive',S.POSTERIOR_SOURCE,S.POSTERIOR_SHA)
        P=S.module('_paid_true_position_scalar',C.POINT_SOURCE,C.POINT_SHA)
        K=S.module('_paid_true_position_rational',P.RATIONAL_SOURCE,P.RATIONAL_SHA)
        H=S.module('_paid_true_position_metadata',HERE/'actual_binary_gauss12_rule.py',P.CAPTURE_HELPER_SHA)
        r=json.loads(report.read_text())
        if (r['schema']!='actual_M40_complete_position_grid_and_true_center_posterior_v1'
                or r['source']['sha256']!=PRODUCER_SHA
                or r['reference_outer_half_panels']!=34 or r['new_outer_reference_points']!=408
                or r['new_outer_endpoint_queries']!=35 or r['geometry_and_physical_columns']!=41
                or r['all_physical_columns']!=40 or r['original_literal_position_grid_rows']!=69
                or r['original_core_factory_inverse_integral_field_RHS_Jacobian_or_BVP_calls']!=0
                or r['old_576_or_288_points_recomputed'] is not False
                or r['finite_position_and_independent_supplied_jets_claimed_derivative_consistent'] is not False):
            raise ValueError('The complete true-reference field scope changed')
        C.checked_ref(r['source'])
        binding=json.loads(C.checked_ref(r['input_binding']).read_text())
        for name in ('actual_capture','actual_tables'):
            if binding[name]!=r[name]:
                raise ValueError('The complete field identity differs across its records')
            C.checked_ref(r[name])
        for name in ('inverse_average_report','partial_kernel_report','center_residual_report',
                     'rational_primitive','inherited_range_source','execution_root_owner'):
            C.checked_ref(binding[name])
        if (binding['source']['sha256']!=PRODUCER_SHA
                or binding['rational_primitive']['sha256']!=P.RATIONAL_SHA
                or r['actual_coefficient_C_bytes_sha256']!=
                    '2ebd67611f83bd6120094a130994247fbe460883eb690c44dab7b668b6b3b411'):
            raise ValueError('Retain the exact complete initial coefficient vector')
        operator_path=C.checked_ref(binding['exact_partial_operator'])
        if sha(operator_path)!=S.OPERATOR_SHA:
            raise ValueError('Use the complete paid actual-node antiderivative operator')
        operator=json.loads(operator_path.read_text())
        nodes=list(map(Q,operator['nodes_exact']))
        self.antiderivatives=[list(map(Q,row)) for row in operator['antiderivative_power_coefficients_exact']]
        if (len(nodes)!=12 or len(self.antiderivatives)!=12
                or any(len(row)!=13 for row in self.antiderivatives)
                or operator['exact_monomial_moment_identities_verified']!=list(range(12))):
            raise ValueError('All twelve nodes, antiderivatives and paid moments are required')
        self.grid=list(map(Q,binding['reference_positive_halfsector_grid_exact']))
        self.L=C.box(r['true_halfperiod_interval_exact'])
        self.Lmid=Q(binding['rational_reference_halfperiod_exact'])
        self.Lradius=(self.L[1]-self.L[0])/2
        self.kernel=Q(r['all_upper_limit_Peano_kernel_bound_exact'])
        if (len(self.grid)!=35 or self.grid[0]!=0 or self.grid[-1]!=self.Lmid
                or any(a>=b for a,b in zip(self.grid,self.grid[1:]))
                or self.Lmid!=sum(self.L)/2 or self.kernel!=Q(53144623,125000000000000000)):
            raise ValueError('Retain the complete half-sector and paid uniform kernel')
        zero=[(K.point(0),K.point(0)) for _ in range(41)]
        self.points=[[] for _ in range(34)]
        for count,row in enumerate(S.read_gzip_rows(C,r['full_new_reference_point_archive'])):
            panel,index=divmod(count,12)
            if (panel>=34 or row['outer_panel']!=panel or row['rule_index']!=index
                    or Q(row['normalized_literal_node_exact'])!=nodes[index]
                    or list(map(Q,row['exact_reference_interval']))!=self.grid[panel:panel+2]
                    or Q(row['material_offset_exact'])!=self.grid[panel]+(self.grid[panel+1]-self.grid[panel])*nodes[index]):
                raise ValueError('Every paid outer point must keep its exact location')
            values=[(C.box(v[0]),C.box(v[1])) for v in
                    row['all_geometry_then_40_physical_position_integrand_intervals']]
            if len(values)!=41:
                raise ValueError('A complete geometric or physical column is missing')
            self.points[panel].append(values)
        if any(len(row)!=12 for row in self.points):
            raise ValueError('All 408 paid point boxes are required')
        self.prefixes=[(zero,[Q(0)]*41)]
        self.sixth=[]
        self.lipschitz=[Q(1)]+[Q(0)]*40
        for i,row in enumerate(S.read_gzip_rows(C,r['full_complete_outer_panel_archive'])):
            if (i>=34 or row['outer_panel']!=i
                    or list(map(Q,row['exact_reference_interval']))!=self.grid[i:i+2]
                    or row['within_one_closed_polynomial_window_branch'] is not True
                    or row['position_integrand_C5_across_true_window_joins'] is not True
                    or Q(row['sixth_measure_join_atoms_exact'])!=0):
                raise ValueError('The complete continuous piece/derivative contract changed')
            sixth=list(map(Q,row['complete_position_integrand_sixth_norm_bounds_exact']))
            values=[(C.box(v[0]),C.box(v[1])) for v in row['cumulative_reference_integral_intervals']]
            errors=list(map(Q,row['cumulative_Peano_remainders_exact']))
            phases=[list(map(Q,v)) for v in row['all_40_physical_phase_derivative_bounds_0_through_6_exact']]
            if (len(sixth)!=41 or len(values)!=41 or len(errors)!=41 or len(phases)!=40
                    or any(len(v)!=7 for v in phases) or any(v<0 for v in sixth+errors)):
                raise ValueError('A complete derivative, position or error column is missing')
            h=self.grid[i+1]-self.grid[i]
            if errors!=[old+h**7*self.kernel*v for old,v in zip(self.prefixes[-1][1],sixth)]:
                raise ValueError('The paid cumulative Peano arithmetic is inconsistent')
            for j,col in enumerate(phases,1):
                if any(value<0 for value in col):
                    raise ValueError('Complete norm bounds must be nonnegative')
                self.lipschitz[j]=max(self.lipschitz[j],col[0])
            self.prefixes.append((values,errors));self.sixth.append(sixth)
        if len(self.prefixes)!=35 or len(self.sixth)!=34 or any(v<=0 for v in self.lipschitz):
            raise ValueError('The entire continuous domain and all columns are required')
        self.S,self.C,self.P,self.K,self.H=S,C,P,K,H
        self.report_path,self.report,self.binding=report,r,binding
        scale=2**192;s=isqrt(3*scale*scale)
        self.sqrt3=Q(s,scale),Q(s+1,scale)
        self.rotation=(K.point(Q(-1,2)),K.scale(self.sqrt3,Q(1,2)))
        self.inverse_center_denominator=(K.point(Q(-1,2)),K.scale(self.sqrt3,Q(-1,6)))
        self.htrue=[S.cexpand(C,K,value,self.Lradius*lip) for value,lip in
                    zip(self.half_integral(self.Lmid),self.lipschitz)]
        self.rotated=[S.cmul(K,self.rotation,S.cconj(K,value)) for value in self.htrue]
        self.true_endpoint=[S.csub(K,a,b) for a,b in zip(self.htrue,self.rotated)]
        self.center=[S.cmul(K,self.inverse_center_denominator,value) for value in self.true_endpoint]

    def weights(self,t):
        t=exact(t)
        if not 0<=t<=1:
            raise ValueError('The exact upper limit must remain inside its panel')
        return [self.P.exact_poly(row,t) for row in self.antiderivatives]

    def half_integral(self,z):
        z=exact(z)
        if not 0<=z<=self.Lmid:
            raise ValueError('The complete reference covers this half-sector only')
        S,C,K=self.S,self.C,self.K
        if z==0:
            return [(K.point(0),K.point(0)) for _ in range(41)]
        panel=min(33,bisect_right(self.grid,z)-1)
        left,right=self.grid[panel:panel+2]
        h=right-left;weights=self.weights((z-left)/h)
        prefix,errors=self.prefixes[panel]
        values=[]
        for j in range(41):
            value=prefix[j]
            for i,w in enumerate(weights):
                value=S.cadd(K,value,S.cscale(K,self.points[panel][i][j],h*w))
            values.append(S.cexpand(C,K,value,errors[j]+h**7*self.kernel*self.sixth[panel][j]))
        return values

    def _rotate(self,values,sector):
        if type(sector) is not int or sector not in (0,1,2):
            raise ValueError('Select exactly one of the three material sectors')
        if sector==0:
            return values
        rotation=self.rotation if sector==1 else self.S.cconj(self.K,self.rotation)
        return [self.S.cmul(self.K,rotation,value) for value in values]

    def _centered(self,z,collar,branch,sector):
        S,C,K=self.S,self.C,self.K
        hz=[S.cexpand(C,K,v,collar*lip) for v,lip in zip(self.half_integral(z),self.lipschitz)]
        right=[S.csub(K,v,w) for v,w in zip(hz,self.rotated)]
        left=[S.cmul(K,self.rotation,S.cconj(K,S.csub(K,v,w))) for v,w in zip(hz,self.htrue)]
        if branch=='right':
            integral=right
        elif branch=='left':
            integral=left
        elif branch=='hull':
            integral=[tuple((min(a[d][0],b[d][0]),max(a[d][1],b[d][1])) for d in range(2))
                      for a,b in zip(left,right)]
        else:
            raise ValueError('Use an explicit true half-sector branch')
        return self._rotate([S.cadd(K,a,b) for a,b in zip(self.center,integral)],sector)

    def at_fraction(self,fraction,sector=0):
        fraction=exact(fraction)
        if not 0<=fraction<=1:
            raise ValueError('A true material fraction lies in the full closed sector')
        if fraction==0:
            return self._rotate(list(self.center),sector)
        if fraction==1:
            return self._rotate([self.S.cmul(self.K,self.rotation,v) for v in self.center],sector)
        a=abs(2*fraction-1)
        return self._centered(a*self.Lmid,a*self.Lradius,
            'left' if fraction<=Q(1,2) else 'right',sector)

    def at_material_angle(self,angle,sector=0):
        angle=exact(angle)
        if not 0<=angle<=2*self.L[0]:
            raise ValueError('Use a rational angle inside the proven period, or at_fraction(1) for its true endpoint')
        if angle==0:
            return self._rotate(list(self.center),sector)
        z=abs(angle-self.Lmid)
        if not 0<=z<=self.Lmid:
            raise ValueError('The rational angle left the declared complete sector')
        branch='left' if angle<=self.L[0] else 'right' if angle>=self.L[1] else 'hull'
        return self._centered(z,self.Lradius,branch,sector)

    def enclose_fraction_interval(self,left,right,sector=0):
        left,right=exact(left),exact(right)
        if not 0<=left<=right<=1:
            raise ValueError('Use a complete closed exact fraction interval')
        values=self.at_fraction((left+right)/2,sector)
        radius=self.L[1]*(right-left)
        return [self.S.cexpand(self.C,self.K,v,radius*lip) for v,lip in zip(values,self.lipschitz)]

    def enclose_material_angle_interval(self,left,right,sector=0):
        left,right=exact(left),exact(right)
        if not 0<=left<=right<=2*self.L[0]:
            raise ValueError('Use a complete interval inside the proven true period')
        values=self.at_material_angle((left+right)/2,sector)
        radius=(right-left)/2
        return [self.S.cexpand(self.C,self.K,v,radius*lip) for v,lip in zip(values,self.lipschitz)]

    def source_contract(self):
        return dict(schema=SCHEMA,source=ref(__file__),paid_report=ref(self.report_path),
            actual_capture=self.report['actual_capture'],actual_tables=self.report['actual_tables'],
            coefficient_C_bytes_sha256=self.report['actual_coefficient_C_bytes_sha256'],
            original_complete_position_producer=ref(PRODUCER),
            full_outer_points=self.report['full_new_reference_point_archive'],
            full_outer_panels=self.report['full_complete_outer_panel_archive'],
            partial_operator=self.binding['exact_partial_operator'],
            true_halfperiod_interval_exact=list(map(str,self.L)),
            geometric_and_physical_columns=41,independent_physical_columns=40,
            true_material_angle='u=(2*pi/3)*fraction; sector is exact rotation index 0,1,2',
            family_time_or_computational_psi_used=False,
            arbitrary_exact_point_and_closed_interval_queries_supported=True,
            true_integral_field_not_original_floating_partial_routine=True,
            original_finite_arbitrary_query_error_certified=False,
            derivative_of_reference_polynomial_used_as_true_parameter_column=False,
            current_initial_coefficients_only=True,final_Newton_or_lambda1_parameters_inferred=False,
            old_outer_or_inner_points_core_inverse_phase_field_or_kernel_calls=0)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--paid-position-report',type=Path,required=True)
    parser.add_argument('--fraction-left',required=True)
    parser.add_argument('--fraction-right',required=True)
    parser.add_argument('--sector',type=int,choices=(0,1,2),default=0)
    parser.add_argument('--outdir',type=Path,required=True)
    args=parser.parse_args();started=time.monotonic()
    obj=PaidTrueMaterialPosition(args.paid_position_report)
    left,right=exact(args.fraction_left),exact(args.fraction_right)
    values=obj.enclose_fraction_interval(left,right,args.sector)
    point_values=obj.at_fraction((left+right)/2,args.sector)
    C,P,K,S=obj.C,obj.P,obj.K,obj.S
    out=args.outdir.resolve()
    owner=C.EXECUTION_ROOT/'execution-root-owner.json'
    if C.EXECUTION_ROOT not in out.parents or sha(owner)!=C.EXECUTION_OWNER_SHA:
        raise ValueError('Place complete query boxes in the owned ordinary-ext4 execution root')
    out.mkdir(parents=True,exist_ok=False)
    def summary(rows):
        widths=[P.sqrt_upper((v[0][1]-v[0][0])**2+(v[1][1]-v[1][0])**2) for v in rows]
        return dict(geometry=P.upper_decimal(widths[0]),first_physical_q=P.upper_decimal(widths[1]),
            highest_physical_column=P.upper_decimal(widths[-1]),maximum_physical_column=P.upper_decimal(max(widths[1:])),
            complete_41_column_norm=P.upper_decimal(P.sqrt_upper(sum((v*v for v in widths),Q(0)))))
    record=dict(schema=SCHEMA,computed_utc=datetime.now(timezone.utc).isoformat(),source_contract=obj.source_contract(),
        exact_material_fraction_interval=[str(left),str(right)],sector=args.sector,
        exact_midpoint_fraction=str((left+right)/2),
        complete_midpoint_true_centered_positions=list(map(S.encode_complex,point_values)),
        complete_continuous_true_centered_position_enclosures=list(map(S.encode_complex,values)),
        all_column_true_material_derivative_norm_bounds_exact=list(map(str,obj.lipschitz)),
        all_exact_fractions_in_interval_covered=True,
        outward_enclosure_diameter_summary=dict(midpoint=summary(point_values),continuous_interval=summary(values)),
        enclosure_diameter_is_not_error_of_original_floating_query=True,
        original_numeric_or_new_reference_point_calls=0,execution_root_owner=ref(owner),
        seconds=time.monotonic()-started,maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    obj.H.write_atomic(out/'report.json',record)
    print(json.dumps(dict(status='complete_continuous_true_position_interval_query_returned',report=ref(out/'report.json'),
        scalar_summary=record['outward_enclosure_diameter_summary'],seconds=record['seconds'],
        maximum_rss_KiB=record['maximum_rss_KiB']),allow_nan=False),flush=True)


if __name__=='__main__':
    main()
