"""Append a smaller pair of shoulder patches to the measured 36 modes with every parent coordinate retained."""
import numpy as np
from scipy.linalg import null_space
from contact_F15_30deg_fine_4f20805d import check
from contact_material_footprint_ritz_4f20805d import Footprints


def patches(old,fingers,factor):
    check(len(old)==len(fingers)==2 and factor==3.,'Expected the measured pair and the registered second radius')
    new=[]
    for previous,f in zip(old,fingers):
        check(previous['source_peak']==f['peak_material'] and f['active_area_mm2']>0.,'The actual pressure centers moved')
        radius=float(factor*np.sqrt(f['active_area_mm2']/np.pi))
        check(radius<previous['radius_mm'],'The adjacent material supports must be distinct')
        new.append(dict(previous,radius_mm=radius,radius_to_equivalent_active_disk=factor,
                        sigma_bound=radius/np.sqrt(previous['g_sigma_sigma']-previous['g_sigma_u']**2/previous['g_u_u'])))
    return Footprints(list(old)+new)


def preserve_old_local(Ball,Call,Bold,Cold,common_native):
    """Ball,Call parameterize the complete border after native or source-block normalization."""
    check(Ball.shape==(72,72) and Bold.shape==(36,36) and Call.shape==(4113,72) and Cold.shape==(4113,36),
          'Wrong material border')
    physical_old=np.vstack([Bold,np.zeros((36,36))])
    old_in_measured=np.linalg.solve(Ball,physical_old)
    complementary=null_space(old_in_measured.T)
    check(complementary.shape==(72,36),'Unexpected rank of the old pressure fields in the larger chart')
    B=np.column_stack([physical_old,Ball@complementary])
    C=np.column_stack([Cold,Call@complementary])
    norm=float(np.max(abs(complementary.T@complementary-np.eye(36))))
    cross=float(np.max(abs(old_in_measured.T@complementary)))
    old_metric=float(np.max(abs(old_in_measured.T@old_in_measured-np.eye(36))))
    old_cross=float(np.max(abs(Call@old_in_measured-Cold)))
    # A different coefficient basis in an almost-degenerate eigenvalue cluster is harmless.
    # The old physical columns are copied, independent of the computed null-space signs.
    check(np.isfinite(B).all() and np.isfinite(C).all() and np.linalg.matrix_rank(B)==72 and
          np.array_equal(B[:36,:36],Bold) and not np.count_nonzero(B[36:,:36]) and np.array_equal(C[:,:36],Cold),
          'The nested material coordinates lost physical directions')
    return B,C,dict(remaining_columns=36,complete_local_rank=72,new_directions_norm_error=norm,
                    new_to_old_local_projection_max_abs=cross,old_local_metric_error=old_metric,
                    old_bulk_coupling_difference_max_abs=old_cross,
                    joint_native_metric_resolved=bool(common_native and max(norm,cross,old_metric,old_cross)<1.e-7))


def coverage(s,factor=3.):
    from q151_ritz import partitions,L,DC,D
    p=patches(s['operator']['pressure_patches'],s['fingers'],factor)
    old=Footprints(p.patches[:2]);peaks={}
    for name,v in s['peak_coordinates'].items():
        a=p.scalar_jets(v['chart'],np.array([v['q']]),np.array([v['u_rad']]),v['side'])
        former=old.scalar_jets(v['chart'],np.array([v['q']]),np.array([v['u_rad']]),v['side'])
        check(np.array_equal(a[:,:,:12],former),'Previous six jets changed')
        peaks[name]=dict(source=v,nearest_current_midsurface_chord_mm=s['distances_to_nearest_pressure_peak_mm'][name],
                         old_window_value=a[0,0,:12:6].tolist(),new_window_value=a[0,0,12::6].tolist())
    q=partitions(0,L,16,[L+DC-v for v in (.1*D,.15*D)])[0]
    q=q[q<max(abs(v['sigma0'])+v['sigma_bound'] for v in p.patches)]
    u=np.arange(128)*(2*np.pi/128);scale=p.patches[0]['radius_mm']/np.sqrt(p.patches[0]['g_sigma_sigma'])
    units=np.array([scale,scale,scale**2,scale**2,scale**2])
    mat=np.concatenate([(p.scalar_jets('shoulder',q[:,None],u[None,:],side)[1:]*units[:,None,None,None]).reshape(-1,24)
                        for side in (1,-1)])
    singular=np.linalg.svd(mat/np.linalg.norm(mat,axis=0),compute_uv=False)
    return dict(source=s['registration'],x_sha256=s['archive_endpoint']['x_sha256'],source_patch_count=2,
                target_patch_count=4,new_patches=p.patches[2:],extrema=peaks,
                normalized_five_jet_native_design_singular_values=singular.tolist(),
                source_physical_shell=4155,target_physical_shell=4191,source_allowed=4149,target_allowed=4185,
                scope='The design uses the old native shoulder nodes and dimensionless material derivatives. The added source virtual work, coupled Koiter metric, updated equilibrium, and all-domain surface peaks are measured separately.')


if __name__=='__main__':
    import argparse,json
    from pathlib import Path
    from contact_F15_30deg_fine_4f20805d import save
    a=argparse.ArgumentParser(description=__doc__)
    for key in ('received','out'):a.add_argument('--'+key,required=True,type=Path)
    args=a.parse_args();save(args.out,coverage(json.loads(args.received.read_bytes())))

