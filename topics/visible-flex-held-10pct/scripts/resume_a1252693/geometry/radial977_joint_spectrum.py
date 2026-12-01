"""Read the unprojected spectrum and top-eight covariant Hessian contributions of every newly accepted 977 annulus."""
import argparse
import hashlib
from pathlib import Path
import sys

import numpy as np

from affine_macro_model import BASE,metric_key,specification
from radial977_joint_design import FIELD,METRIC,REF,CUT
from radial977_joint_return import unique_file
from run_angular_refinement import digest,read,write,run

HERE=Path(__file__).resolve().parent
KEYS=('raw','S','root_mean_square_high','sum_abs_high','root_mean_square_projected','high8_angular_hessian','high8_mixed_hessian','high8_radial_hessian')


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,required=True)
    a=p.parse_args();r=a.root.resolve();joint=r/'joint/joint-977-return';out=r/'joint-977-spectra';out.mkdir()
    hand=read(joint/'handoff.json');assert hand['source_977']==FIELD and hand['source_cut']==CUT
    ring=joint/'annuli';history=read(ring/'history.json') if (ring/'history.json').exists() else []
    rows=[z for z in history if z.get('accepted') and z['fraction']>0]
    head=dict(joint_handoff=digest(joint/'handoff.json'),original_request=hand['original_design'],jointly_selected=hand.get('selected'),returned=[])
    if not rows:
        write(out/'comparison.json',head);return
    old=unique_file(r/'fine','field-000.npz',FIELD);oldrow=read(old.parent/'final.json');og=old.parent/oldrow['geometry']
    assert oldrow['metric']==METRIC and oldrow['field_sha256']==FIELD and oldrow['radial_nodes']==977 and oldrow['modes']==32
    with np.load(old) as oz:oldx=oz['x'];oldH=oz['Hphysical'];oldC=oz['coefficients']
    def spectrum(field,g,label):
        dest=out/(label+'.json')
        ret=run([sys.executable,'-u',HERE/'annulus_angular_spectrum.py','--field',field,'--geometry',g,'--angles',1024,'--fractions','0,.25,.5,.75,1','--out',dest],r)
        if ret:raise RuntimeError('Physical spectrum readback failed: '+label)
        z=read(dest);assert z['field_sha256']==digest(field) and z['geometry_file_sha256']==digest(g)
        assert z['modes']==32 and z['radial_nodes']==977 and z['angle_count']==1024 and z['high8_frequencies']==list(range(50,65,2))
        assert z['radial_fractions']==[0,.25,.5,.75,1]
        return dict(field=digest(field),metric=z['geometry_sha256'],report=digest(dest),extrema={k:z['extrema'][k] for k in KEYS},
                    top8_modewise_angular=z['high8_angular_per_mode_max'],parseval=z['extrema']['rms_parseval_roundoff'])
    def bits(v):return hashlib.sha256(np.asarray(v,dtype='<f8').tobytes()).hexdigest()
    baseline=spectrum(old,og,'original-977');baseline.update(signed_H_hex=[float(h).hex() for h in oldH],signed_H_sha256=bits(oldH))
    head['original']=baseline
    write(out/'comparison.json',head)
    trials={t['field']:t for t in hand['evaluated'] if 'actual_objective_ratio' in t}
    for i,row in enumerate(rows):
        ff=ring/row['field'];gg=ring/row['geometry']
        assert row['field_sha256']==digest(ff) and row['geometry_file_sha256']==digest(gg)
        assert row['anchor_field_sha256']==FIELD and row['native_boundary_sha256']==CUT and row['target_sha256']==hand['original_design']
        assert row['base_field_sha256']==REF and row['radial_nodes']==977 and row['angles']==264 and row['modes']==32
        with np.load(ff) as z:
            assert np.array_equal(z['x'],oldx) and z['fraction'].item()==row['fraction'] and z['geometry'].item()==row['metric']
            spec=read(gg);assert spec==specification(spec['log_bernstein'],z['coefficients']) and metric_key(spec['log_bernstein'])==BASE and metric_key(spec)==row['metric']
            H=z['Hphysical'].copy();dh=float(np.max(abs(H-oldH)));dc=float(np.max(abs(z['coefficients']-oldC)))
            assert [float(h).hex() for h in H]==row['target_height_hex']
        q=spectrum(ff,gg,f'accepted-{i:03d}');ext=q['extrema'];ref=baseline['extrema']
        key=row['field_sha256'];ratios={k:abs(ext[k]['value'])/abs(ref[k]['value']) for k in KEYS if k!='S' and ref[k]['value']!=0}
        q.update(fraction=row['fraction'],signed_H_sha256=bits(H),signed_H_hex=[float(h).hex() for h in H],identical_signed_H_to_origin=bits(H)==bits(oldH),maximum_absolute_height_change=dh,maximum_absolute_coefficient_change=dc,
                 same_readback_ratios=ratios,minimum_S_change=ext['S']['value']-ref['S']['value'],
                 actual_joint_pair=trials.get(key),selected_joint=bool(hand.get('selected')) and hand['selected']['field']==key)
        head['returned'].append(q);write(out/'comparison.json',head)
        print('RETURNED_977_SPECTRUM',q['fraction'],key,q['metric'],{k:ext[k]['value'] for k in KEYS},
              'same-baseline-ratios',ratios,'S-change',q['minimum_S_change'],'height-change',dh,'signed-H',bits(H),'same-signed-H-as-origin',q['identical_signed_H_to_origin'],'metric-coefficient-change',dc,flush=True)
    head['scope']='Identical physical radial nodes, fractions and angular integration. Physical degrees above 64 use the exact-bandwidth discrete Fourier integral on each sampled radius, in binary64. Spectral and curvature values are reported independently from measured seam progress and fixed-input refinement.'
    write(out/'comparison.json',head)


if __name__=='__main__':main()
