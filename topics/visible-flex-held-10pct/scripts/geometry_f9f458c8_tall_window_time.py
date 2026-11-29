"""Directed R112 regional bounds for all Cartesian time chords at one fixed design."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path

from geometry_f9f458c8_time_chord import gauge_rigid_piece, safe_decimal, sqrt_enclosure, transport

TOPIC = Path(__file__).resolve().parents[1]
TARGET = Q(1, 10**6)


def read_bound(path, digest):
    raw = (TOPIC / path).read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError("Different dated scalar input: "+path)
    return json.loads(raw)


def rotating_reference(angle, k, m, *, a, speed, e0, e1, e2, radius, sigma, K0):
    # The invariant orthonormal frame turns intrinsically at rate |a'|.
    angular_rate = abs(1-k) + (abs(k)+speed)*e1 + a*e2
    z = (angle*angular_rate/(1-e1))**2/4
    eta_ceiling = (TARGET-z)/(1+z)
    if m <= e1:
        raise ValueError("Tangent-plane margin absent")
    support = m*sigma-e0-radius*sqrt_enclosure(Q(2))[1]*e1/m
    curvature = (K0+e2)/(m-e1)**2
    return dict(static_metric_ceiling=safe_decimal(eta_ceiling,False,16),
                added_defect_at_eta_zero_upper=safe_decimal(z,True,15),
                support_lower=safe_decimal(support,False),
                curvature_upper=safe_decimal(curvature,True))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--N',type=int,nargs='+',default=[1024,2048,4096,8192,16384])
    parser.add_argument('--prefix',nargs=7,metavar=('HESS','A','ABS_AP','K','SIGMA','R','ETA'),
        help='Consume actual full-prefix bounds in the same unlengthened field and fixed metric')
    args = parser.parse_args()
    seed = read_bound('scripts/geometry_f9f458c8_short_endpoint_seed.json',
        'bca71379843ea1bd2a93c6554078b4d962e2b49775ea0d19d2e1010b73cd1bd7')
    design = read_bound('notes/2026-11-29-f9f458c8-math-tall-column-design.json',
        '2360ef8bfda33d0f28591859f8e8206f30c94d44ee9bfb9439c82cee297e7a55')
    bridge = read_bound('notes/2026-11-29-f9f458c8-math-tall-bridge-budget.json',
        'd1d7323e92f9960a821010fcb5af6c994f3600e451b52dad77b31c8404f7e317')
    narrow = design['designs'][0]
    assert Q(narrow['S_exact_binary'])==Q.from_float(.36)
    assert design['source_run_sha256']==seed['source_run_sha256']
    k = Q.from_float(seed['design_core_config']['target_curvature'])
    coeff = list(map(Q.from_float,seed['seed_normal_support_coefficients']))
    A = sum((9*j*j-1)*abs(c) for j,c in enumerate(coeff,1))
    low,high = map(Q,narrow['actual_complete_seed_beta'])
    assert len(coeff)==48 and A<1 and 1/(1+A)>k and low>0
    core_K = 1/(1-A)+high
    phase,reach = Q(design['phase']),Q(design['required_reach'])
    assert (phase,reach)==(Q(7,10),Q(423,5000))
    zones = list(map(Q,bridge['selected_zone_C0']))
    prefix=None if args.prefix is None else list(map(Q,args.prefix))
    if prefix is not None:
        Bp,ap,aps,Kp,sp,Rp,ep=prefix
        if min(Bp,ap,aps,Kp,Rp,ep)<0 or sp<=0 or ep>=1:
            raise ValueError('Valid complete-prefix bounds required')
    results=[]
    for N in args.N:
        if N<=0:
            raise ValueError('Positive time count required')
        angle=phase/N
        m=sqrt_enclosure(1-((1-k)*angle)**2/4)[0]
        direction=(core_K-k)*angle
        # The zero-length waist may be tested on its associated cylinder via
        # its horizontal projection. The normal and direction are horizontal.
        cc=transport(Q(121,100),Q(3,5),core_K,Q(0),direction,Q(0))
        cap=gauge_rigid_piece(Q(997,10000),Q(252,10000),(1-k)*angle)
        B=rotating_reference(angle,k,m,a=Q(1),speed=Q(1),e0=max(zones),
            e1=Q('.18'),e2=Q('3.8'),radius=Q('1.21'),sigma=Q('.74'),K0=Q('4.001'))
        T=rotating_reference(angle,k,m,a=Q('.3'),speed=Q(1),e0=Q('.04'),
            e1=Q('.03'),e2=Q(3),radius=Q('1.10'),sigma=Q('.65')/Q('1.09'),K0=Q(8))
        def vals(v):
            return dict(metric_upper=safe_decimal(v[0],True,15),
                        support_lower=safe_decimal(v[1],False),curvature_upper=safe_decimal(v[2],True))
        if N>=1024:
            assert cc[0]<TARGET and cap[0]<TARGET
            for region in [B,T,vals(cc),vals(cap)]:
                assert Q(region['support_lower'])>=reach and Q(region['curvature_upper'])*reach<=1
        row=dict(N=N,m_lower=safe_decimal(m,False,15),
            bridge_if_static_R112=B,tail_if_static_R112=T,
            R112_actual_seed_cylinder=vals(cc),R67_cap_if_same_marker=vals(cap))
        if prefix is not None:
            d=angle*((abs(k)+aps)*sqrt_enclosure(1+ep)[1]+ap*Bp)
            s=2*Bp*sqrt_enclosure(1/(1-ep))[1]
            if d*d>=1-ep:
                row['supplied_prefix']={'jacobian_angle_gate':False}
            else:
                p=transport(Rp,sp,Kp,ep,d,s)
                row['supplied_prefix']=dict(**vals(p),jacobian_angle_gate=True,
                    metric_passed=p[0]<=TARGET,reach_allocation_passed=p[1]>=reach and p[2]*reach<=1)
        results.append(row)
    print(json.dumps(dict(phase=str(phase),diameter_design=design['target_D'],
        required_absolute_reach=str(reach),actual_seed_core_curvature_upper=safe_decimal(core_K,True),
        active_design_full_field_certified=False,rows=results),indent=2))


if __name__=='__main__':
    main()
