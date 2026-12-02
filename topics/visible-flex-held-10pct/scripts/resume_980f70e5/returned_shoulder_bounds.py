"""Bind the complete physical shoulder certificates and extract a strict curvature margin in the material chart."""
import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import numpy as np

F = Fraction


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def upper(x):
    return math.nextafter(float(x),math.inf)


def lower(x):
    return math.nextafter(float(x),-math.inf)


def radius_bound(knots,jets):
    """The convex hull of the six exact Hermite-derived Bernstein coefficients bounds each scalar quintic."""
    candidates = []
    for i in range(len(knots)-1):
        h = F(knots[i+1])-F(knots[i])
        y,d,dd = map(F,jets[:,i])
        z,e,ee = map(F,jets[:,i+1])
        values = (y,y+h*d/5,y+2*h*d/5+h*h*dd/20,z-2*h*e/5+h*h*ee/20,z-h*e/5,z)
        candidates.append(max(values))
    value = max(candidates)
    return value,candidates.index(value)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('field','geometry','shoulder','proof','out'):
        p.add_argument('--'+name,type=Path,required=True)
    a = p.parse_args()
    d = a.proof
    summary = read(a.shoulder/'summary.json')
    binding,diam,geom,aux,phys,rim = [read(d/(k+'.json')) for k in
                                      ('tensor-binding','diameter','geometry','auxiliary','physical','rim')]
    inp = {'field':a.field,'geometry':a.geometry,'physical':a.shoulder/'physical.npz',
           'state':a.shoulder/'state.npz','summary':a.shoulder/'summary.json',
           'recorded_auxiliary_port':a.shoulder.parent/'regular-port-48.json','tensor':d/'tensor.npz'}
    hashes = {k:sha(v) for k,v in inp.items()}
    assert summary['solver_success'] and summary['fixed'] and summary['terminal_kind']=='prescribed-physical-Dirichlet-height'
    assert hashes['field']==summary['angular_source_field'] and hashes['geometry']==summary['angular_geometry_file']
    assert hashes['physical']==summary['quintic_sha256']==binding['source_physical_sha256']
    assert hashes['state']==summary['raw_sha256']==binding['source_raw_sha256']
    assert hashes['recorded_auxiliary_port']==summary['port_file_sha256']
    assert hashes['tensor']==binding['tensor_sha256']==diam['tensor_sha256']==geom['data_sha256']==rim['tensor']
    target = read(d/'fixed-target.json')
    with np.load(a.field) as data:
        H = data['Hphysical']; metric = data['geometry'].item()
        assert np.array_equal(H,summary['imposed_height']) and metric==binding['source_metric']==summary['annular_metric']
        assert binding['source_H_sha256']==hashlib.sha256(np.asarray(H,dtype='<f8').tobytes()).hexdigest()
        assert target==dict(physical_cut=dict(radius=float(data['R']),backgroundSlope=float(data['W'])),
                            frozen_peak=summary['peak'],turn_caps=summary['turn_caps'])
    for k in ('source_raw_sha256','source_physical_sha256','source_metric','source_H_sha256','knots'):
        assert diam[k]==binding[k]
    with np.load(d/'tensor.npz') as z:
        knots=z['knots'];r5,span=radius_bound(knots,z['radius_jets'][:,0]);warp=abs(F(z['chart_warp'].item()))
        assert len(knots)==binding['knots'] and geom['covered_radial_min']==knots[0]==0
        assert geom['covered_radial_max']==knots[-1]==summary['meridian_length'] and z['chart_Epp']==0 and warp<1
    assert geom['success'] and geom['failed_boxes']==0 and geom['radial_boxes']==len(knots)-1
    assert geom['boxes']==geom['radial_boxes']*geom['angular_quadrant_boxes'] and geom['excluded_center_width']==0
    assert aux['auxiliary_below_threshold'] and aux['failed_leaves']==0 and aux['center']['validated_inverse_brackets']>=512
    assert phys['physical_metric_transfer_paid'] and phys['passes_1e_6']
    assert phys['auxiliary_metric_upper']==aux['auxiliary_full_metric_upper']
    assert rim['normal_sign']==1 and rim['angular_quadrant_boxes']>=1024
    bounds=geom['bounds']
    assert bounds['area_lower']>0 and bounds['support_lower']>.3
    k0=F(geom['thresholds']['curvature'])
    eps=F(phys['full_physical_metric_upper'])
    hp=max(abs(F(v)) for v in phys['profile']['coordinate_derivative_interval'])
    rtarget=r5+F(phys['physical_radius_vs_auxiliary_upper'])
    # The target material chart is h'^2 ds^2 + a(h)^2 du^2, u=psi-e(s) sin(2psi)/2.
    # Its Jacobian satisfies u_psi <= 1+|warp|, by the monotone quintic chart cutoff.
    # Consequently det(I) is at most (1+eps)^2 times the target determinant.
    detI=(1+eps)**2*hp**2*rtarget**2*(1+warp)**2
    det=F(bounds['curvature_psd_det_lower'])
    assert bounds['curvature_psd_diagonal_lower']>0 and det>0 and k0>0
    # det(k0 I ± II)=det(I)(k0±k1)(k0±k2); positivity first puts each factor below 2 k0.
    curvature=k0-det/(2*k0*detI)
    G=F(diam['analytic_core_axis_gap_exact'])
    diameter=F(diam['shoulder_diameter_upper'])
    certs={k:sha(d/(k+'.json')) for k in ('tensor-binding','diameter','geometry','auxiliary','physical','fixed-target','rim')}
    result=dict(**hashes,metric=metric,source=sha(Path(__file__)),certificates=certs,knots=len(knots),
        boxes=geom['boxes'],failed_boxes=geom['failed_boxes'],shoulder_diameter_upper=diam['shoulder_diameter_upper'],
        analytic_core_axis_gap_exact=str(G),analytic_core_axis_gap_over_diameter_lower=lower(G/diameter),
        physical_metric_upper=upper(eps),auxiliary_radius_upper=upper(r5),auxiliary_radius_exact=str(r5),auxiliary_radius_maximizing_span=span,
        physical_radius_upper=upper(rtarget),material_chart_warp_magnitude_upper=upper(warp),metric_determinant_upper=upper(detI),
        positive_curvature_psd_diagonal_lower=bounds['curvature_psd_diagonal_lower'],positive_curvature_psd_determinant_lower=bounds['curvature_psd_det_lower'],
        strict_principal_curvature_upper=upper(curvature),support_lower=bounds['support_lower'],area_lower=bounds['area_lower'],
        azimuth_numerator_lower=bounds['azimuth_numerator_lower'],planar_radial_projection_lower=bounds['planar_radial_projection_lower'],
        rim={k:rim[k] for k in ('horizontal_radius_upper','absolute_z_upper','vertical_tangent_upper','support_lower','tangential_position_upper')},
        scope='Complete finite returned shoulder, including its analytic central curve and its own full rim, in its original physical target metric. A cap and the whole-surface seam require their own original returns.')
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps({k:result[k] for k in ('boxes','shoulder_diameter_upper','analytic_core_axis_gap_over_diameter_lower','physical_metric_upper',
                                             'strict_principal_curvature_upper','metric_determinant_upper','area_lower','support_lower')}),flush=True)


if __name__=='__main__':
    main()
