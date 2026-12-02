"""Compare the true continuous repaired skin and the addressed rational torus through their lifted generators."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path
import time
import numpy as np
from scipy.spatial import cKDTree


FINITE='b1da22b8cc8747063059ee777dc1387c3908cb785eaa23c1fdc400abe695556f'
FINITE_GRADIENT_HALF_LOWER=Q(224279867937642,10**15)


def dyadic(v):return Q.from_float(float(v))
def sha(p):return sha256(Path(p).read_bytes()).hexdigest()
def sqrt_pair(q,bits=48):
    if q<0:raise ArithmeticError('Negative square-root argument')
    den=1<<bits;n=isqrt((q.numerator*den*den)//q.denominator)
    lo=Q(n,den)
    return lo,(lo if lo*lo==q else Q(n+1,den))

def hdelta(a,b,r):
    la,ua=sqrt_pair(r*r-a);lb,ub=sqrt_pair(r*r-b)
    return max(ua-lb,ub-la)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--cloud',required=True);ap.add_argument('--support-return',required=True)
    ap.add_argument('--finite-archive',required=True);ap.add_argument('--return-file',required=True)
    ap.add_argument('--dual-return',help='Optional already-completed full continuous dual certificate')
    o=ap.parse_args();start=time.perf_counter_ns()
    try:
        if sha(o.finite_archive)!=FINITE:raise ArithmeticError('Expected the addressed exact rational torus')
        z=json.loads(Path(o.support_return).read_text())
        with np.load(o.cloud,allow_pickle=False) as d:
            ns=int(d['ns']);nu=int(d['nu']);S=int(d['grid_denominator']);E=int(d['error_denominator'])
            c=d['centers_grid'].reshape(ns,nu,3);aux=d['auxiliary_centers'];ao=d['auxiliary_q2']
            ec=Q(int(d['center_node_error_numerator']),E)
            ep=Q(int(d['center_panel_error_numerator']),E)
            r=dyadic(d['support_radius'])
            addr={str(d[k]) for k in ('core_spec_sha256','core_summary_sha256','finite_input_sha256')}
            if str(d['finite_input_sha256'])!=FINITE:raise ArithmeticError('Cloud and archived finite sites differ')
        if addr!=set(z['source_sha256'].values()) or (ns,nu)!=(z['ns'],z['nu']):
            raise ArithmeticError('Cloud and support certificate refer to different source geometry')
        with np.load(o.finite_archive,allow_pickle=False) as f:
            n=int(f['original_site_count']);fsite=f['centers'];fw=f['squared_radii']
        if n!=840 or fsite.shape!=(852,3) or fw.shape!=(852,) or not np.array_equal(aux,fsite[n:]) or not np.array_equal(ao,fw[n:]):
            raise ArithmeticError('Invalid original/auxiliary center correspondence')
        rr=Q(279,1000);wold=[dyadic(a) for a in fw];original_q=r*r
        if max(wold+[original_q])>rr*rr:raise ArithmeticError('The common reference height is too small')
        caps=sorted(z['auxiliary_caps'],key=lambda a:a['site'])
        if [v['site'] for v in caps]!=list(range(840,852)):raise ArithmeticError('Missing directed auxiliary cap')
        new=[]
        for i in range(0,12,4):
            v=min(wold[n+i:n+i+4]+[Q(a['certified_q2_floor']) for a in caps[i:i+4]])
            if v<=0:raise ArithmeticError('Invalid repaired orbit')
            new.extend([v]*4)
        # Nearest-neighbor queries only select exact pairs. Every old coordinate
        # is subsequently compared as a rational to its integer representative.
        old_grid=np.rint(fsite[:n]*S).astype(np.int64)
        eaxis=max(abs(dyadic(x)-Q(int(g),S)) for row,gr in zip(fsite[:n],old_grid) for x,g in zip(row,gr))
        eold=sqrt_pair(3*eaxis*eaxis)[1]
        raw=c.reshape(-1,3)
        ranges=np.ptp(np.vstack((raw,old_grid)),axis=0)
        if 3*max(int(v) for v in ranges)**2>=2**63-1:raise ArithmeticError('Integer squared-distance bound exceeded')
        cm=np.roll(c,-1,axis=0)
        corners=np.stack((c[:,:-1],c[:,1:],cm[:,:-1],cm[:,1:]),axis=2).reshape(-1,4,3)
        ix=cKDTree(old_grid).query(corners.mean(axis=1))[1]
        delta=corners-old_grid[ix,None,:];sq=(delta*delta).sum(axis=2).max(axis=1)
        im=int(np.argmax(sq));panel_direct=sqrt_pair(Q(int(sq[im]),S*S))[1]+ec+ep+eold
        iy=cKDTree(raw).query(old_grid)[1];delta=raw[iy]-old_grid
        sq2=(delta*delta).sum(axis=1);jm=int(np.argmax(sq2))
        old_direct=sqrt_pair(Q(int(sq2[jm]),S*S))[1]+ec+eold
        hd=max(hdelta(a,original_q,rr) for a in set(wold[:n]))
        extra_hd=[hdelta(v,old,rr) for v,old in zip(new,wold[n:])]
        etrue=sqrt_pair(panel_direct**2+hd**2)[1]
        efinite=sqrt_pair(old_direct**2+hd**2)[1]
        e=max([etrue,efinite]+extra_hd)
        D=Q(z['exact_D_upper']);rho=D/10;proven=False;dualhash=None
        if o.dual_return:
            zdual=json.loads(Path(o.dual_return).read_text());gid=zdual['geometry_and_target']
            if gid['cloud_sha256']!=sha(o.cloud) or gid['support_return_sha256']!=sha(o.support_return) or gid['auxiliary_squared_radii']!=[str(v) for v in new]:
                raise ArithmeticError('Dual certificate addresses another continuous family')
            proven=(zdual['continuous_whole_skin_reach_at_least_rho'] is True and zdual['chain_complete_from_full_root'] is True)
            rho=Q(gid['rho']);dualhash=sha(o.dual_return)
        rho=min(rho,FINITE_GRADIENT_HALF_LOWER)
        tube=2*rr*e+e*e;t=None
        if tube<rho*rho:
            for k in range(1,100):
                v=rho*(1-Q(1,2**k))
                if 2*rho*v-v*v>tube:
                    t=v;break
        result=dict(finite_input_sha256=FINITE,cloud_sha256=sha(o.cloud),support_return_sha256=sha(o.support_return),
            dual_return_sha256=dualhash,finite_half_gradient_lower=str(FINITE_GRADIENT_HALF_LOWER),
            common_reference_radius=str(rr),original_continuous_q2=str(original_q),
            actual_new_auxiliary_q2=[str(v) for v in new],new_panel_to_finite_xyz_upper=str(panel_direct),
            new_panel_max_proposed_old_site=int(ix[im]),new_panel_max_label=[im//(nu-1),im%(nu-1)],
            old_to_new_node_xyz_upper=str(old_direct),old_max_site=jm,old_max_node=[int(iy[jm])//nu,int(iy[jm])%nu],
            old_node_rounding_upper=str(eold),continuous_node_upper=str(ec),continuous_panel_upper=str(ep),
            original_lift_height_change_upper=str(hd),auxiliary_lift_height_change_upper=[str(v) for v in extra_hd],
            all_four_dimensional_Hausdorff_upper=str(e),numeric_upper=float(e),
            required_common_gradient_half_lower=str(rho),tube_quantity=str(tube),
            conditional_surface_distance_upper=str(t) if t is not None else None,
            conditional_topology_test_passed=t is not None,continuous_gradient_validated_here=proven,
            continuous_surface_is_a_torus=bool(proven and t is not None),science_ns=time.perf_counter_ns()-start,
            scope='The unconditional lifted-generator bound is independent of continuous dual success. The topology conclusion needs the gradient lower bound on both whole levels. No old tetrahedra or Betti computation is rerun.')
        dest=Path(o.return_file);dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(json.dumps(result,separators=(',',':'),sort_keys=True)+'\n')
        print('CONTINUOUS_LIFT_TOPOLOGY_RETURN '+json.dumps(result,sort_keys=True),flush=True)
    finally:
        print('CONTINUOUS_LIFT_TOPOLOGY_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()
