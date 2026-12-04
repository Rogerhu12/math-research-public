"""Compare source-evaluated and 256-sample Fourier reference families on five actual held fields."""
import argparse
from functools import lru_cache
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.optimize import minimize_scalar

from contact_five_held_material_positions_4f20805d import (
    actual_positions, archive_path, endpoint, file_sha, geometry_inputs, raw, require)
from q151_geometry import Q151Geometry
from q151_ritz import components


def compare(a):
    p=json.loads(a.plan.read_bytes())
    for k,h in p['operators'].items():
        require(file_sha(a.base/'scripts'/k)==h,'Changed registered geometry operator '+k)
    for k,h in p['canonical_geometry'].items():
        require(file_sha(a.canonical/k)==h,'Changed canonical geometry input '+k)
    reg=p['old_fit_source']
    require(file_sha(a.base/reg['path'])==reg['sha256'],'Different original five-state fit registration')
    registry=json.loads((a.base/reg['path']).read_bytes())
    require(len(p['rows'])==len(registry['rows'])==5 and all(
        all(row[k]==v for k,v in source.items()) for row,source in zip(p['rows'],registry['rows'],strict=True)),
        'The five measured states differ')
    measured={}
    for row in p['rows']:
        measured[row['id']]=archive_path(row,a.archives)
    with ZipFile(measured[p['geometry_archive_id']]) as z:
        grid,owner=geometry_inputs(z,p)
    require(grid.y0.shape==(168,128,3) and grid.samples.shape==(168,256,3) and
            len(grid.q)==len(grid.side)==168 and grid.weight.shape==grid.y0.shape[:2] and
            np.isfinite(grid.weight).all() and np.all(grid.weight>0) and abs(grid.weight.sum()-1)<1e-12,
            'Different native material nodes, position grid or area weights')
    geometry=Q151Geometry.from_cache(a.canonical)
    spectrum=np.fft.fft(grid.samples,axis=1)
    labels=np.arange(0.,np.pi,np.pi/36)
    frequency=np.fft.fftfreq(256,1/256)

    def fft_position(angle):
        y=np.fft.ifft(spectrum*np.exp(-1j*angle*frequency)[None,:,None],axis=1)
        return components(y.real[:,::2,:][None,...],grid.u,True)[0]

    masks=[]
    for s in (1,-1):
        for chart in ('shoulder','cap'):
            mask=(grid.side==s)&((grid.dq<0) if chart=='shoulder' else (grid.dq>0))
            masks.append((s,chart,mask))
    require(np.all(np.sum([mask for _,_,mask in masks],axis=0)==1),'Missing or repeated material row')

    @lru_cache(maxsize=96)
    def direct(angle):
        y=np.empty_like(grid.y0)
        for s,chart,mask in masks:
            native=geometry.jets(chart,grid.q[mask],grid.u,alpha=angle,side=s,
                                 reference='q151',markers=True)
            y[mask]=native[0]*(150./geometry.height)
        return y

    def square(y):
        return float(np.einsum('ruc,ruc,ru->',y,y,grid.weight))

    def rms(y):
        return float(np.sqrt(square(y)))

    natural_diff=direct(0.)-grid.y0
    direct_bank=[direct(float(angle)) for angle in labels]
    results=[]
    for row in p['rows']:
        with ZipFile(measured[row['id']]) as z:
            terminal,x=endpoint(row,a.base,z,owner)
        y=actual_positions(grid,x)
        old=terminal['hand']['fit']
        theta=terminal['origin']['theta_deg']
        def evaluate(degree):
            angle=float(np.deg2rad(degree))
            f=fft_position(angle)
            d=direct(angle)
            old_error=rms(y-f);exact_error=rms(y-d)
            return dict(alpha_deg=degree,FFT_RMS_mm=old_error,direct_RMS_mm=exact_error,
                direct_minus_FFT_RMS_mm=exact_error-old_error,reference_RMS_difference_mm=rms(d-f),
                largest_reference_node_difference_mm=float(np.max(np.linalg.norm(d-f,axis=-1))))
        prescribed=evaluate(-theta)
        fixed_best=evaluate(old['fitted_alpha_mod180_deg'])
        for comparison,expected in ((prescribed,old['minus_theta_family_rms_mm']),
                                    (fixed_best,old['fitted_family_rms_mm'])):
            require(np.isclose(comparison['FFT_RMS_mm'],expected,atol=2e-10,rtol=2e-10),
                    'Actual material field does not reproduce its original fitted reference')
        coarse_scores=[square(y-ref) for ref in direct_bank]
        i=int(np.argmin(coarse_scores))
        center=labels[i]
        refined=minimize_scalar(lambda alpha:square(y-direct(float(alpha))),
            bounds=(center-np.pi/36,center+np.pi/36),method='bounded',options={'xatol':1e-7})
        require(refined.success and np.isfinite(refined.fun),'Direct position fit did not finish')
        best=float(np.rad2deg(refined.x))
        wrapped=lambda angle:float((angle+90.)%180.-90.)
        fine=dict(alpha_deg_used=best,alpha_mod180_deg=best%180.,
            phase_change_from_FFT_best_deg=wrapped(best-old['fitted_alpha_mod180_deg']),
            RMS_mm=float(np.sqrt(refined.fun)),seeding_phase_deg=float(np.rad2deg(center)))
        results.append(dict(control=row['control'],index=terminal['origin']['index'],theta_deg=theta,
            actual_x_sha256=row['x_sha256'],actual_d_sha256=row['d_sha256'],coefficient_count=len(x),
            reconstructed_position_sha256=raw(y),
            terminal_sha256=row['sha256'],material_second_harmonic_deg=old['material_harmonic_angle_deg'],
            FFT_source_prescribed_RMS_mm=old['minus_theta_family_rms_mm'],
            FFT_source_fitted_RMS_mm=old['fitted_family_rms_mm'],prescribed_phase=prescribed,
            at_original_best_phase=fixed_best,independently_fitted_direct_family=fine))
    result=dict(schema='q151-five-held-fields-direct-material-position-fit-v1',
        registration_sha256=file_sha(a.plan),geometry_files=p['canonical_geometry'],
        material_grid=[168,128],material_rows_by_side_and_chart=[dict(side=s,chart=c,rows=int(mask.sum())) for s,c,mask in masks],
        normalized_area_weights_sha256=raw(grid.weight),FFT_reference_samples=256,direct_height_scale_mm=150./geometry.height,
        polar_markers=True,area_weighted=True,additional_rigid_registration=False,
        natural_direct_to_archived_reference_RMS_mm=rms(natural_diff),
        natural_max_node_difference_mm=float(np.max(np.linalg.norm(natural_diff,axis=-1))),
        measured=results,scope=('The five held coefficient vectors and pad travels are unchanged. '
        'Each comparison uses both hemispheres, the same material nodes, hand frame and natural area weights. '
        'Angles are position fits modulo 180 degrees. The scalar position objective uses 36 direct Q151Geometry '
        'reference states and one bounded refinement for each measured field. No shell energy, reaction, '
        'contact equilibrium, strain or stability is inferred from a positional RMS.'))
    result['reproduction'] = dict(geometry='Canonical input paths and SHA256 are listed in the registration.',
        archives='Save each registered original Actions artifact as ARTIFACT_ID.zip in the archives directory.',
        command='OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/contact_five_actual_material_positions_direct_isometry_4f20805d.py --base . --plan parameters/contact_five_actual_material_positions_direct_isometry_4f20805d.json --canonical /path/to/canonical-cache --archives /path/to/verified-archives --out direct_checks.json')
    a.out.write_text(json.dumps(result,ensure_ascii=False,allow_nan=False,indent=2)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('base','plan','canonical','archives','out'):
        parser.add_argument('--'+name,required=True,type=Path)
    compare(parser.parse_args())
