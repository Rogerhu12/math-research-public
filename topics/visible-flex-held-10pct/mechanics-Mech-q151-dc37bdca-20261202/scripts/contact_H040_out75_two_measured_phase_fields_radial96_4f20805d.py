"""Read the 96 x 512 surface envelope on the two actual outgoing 75-degree 0.4 mm fields."""
import argparse
import json
import os
from pathlib import Path
import sys
import tempfile

os.environ.update(OPENBLAS_CORETYPE='Zen',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',
                  BLIS_NUM_THREADS='1',NPY_DISABLE_CPU_FEATURES='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR')
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,raw,check,digest,save
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_resume_4f20805d import freeze


def source(config,folder):
    rr,pack=archive(config,folder)
    with pack as z:
        read=lambda k:json.loads(member(z,rr,k))
        check(rr['job']==config['job'] and rr['script_sha256']==config['producer'] and
              all(rr['outputs'][k]['sha256']==h for k,h in config['members'].items()),'Original field registration changed')
        f,p,s,frame=[read(k) for k in ('field/terminal.json','field/progress.json','field/spectrum.json','phase_frame.json')]
        data=raw_arrays(z,rr,'field/'+f['endpoint'])
        x,d=data['x'],data['d'];md=json.loads(data['metadata'].item())
        expected=3*24*(2*config['M']+1)+27
        check(x.shape==(expected,) and d.shape==(2,) and np.array_equal(d,np.zeros(2)) and
              f['stage']=='complete' and md['model_contract']==p['model_contract'] and md['origin']==p['origin']==f['origin'] and
              f['origin']['index']==15 and f['origin']['theta_deg']==75 and f['face']['grid']==[48,512] and
              raw(x)==p['x_sha256']==f['final']['x_sha256'] and raw(d)==p['d_sha256']==f['final']['d_sha256'] and
              f['final']==p['observed']==md['observed'] and f['endpoint']==p['file'] and
              f['endpoint_sha256']==p['state_sha256']==rr['outputs']['field/'+f['endpoint']]['sha256'] and
              f['spectrum_sha256']==rr['outputs']['field/spectrum.json']['sha256'] and
              s['owner']==[raw(x),raw(d),f['operator']] and len(s['spectrum']['sorted_eigenvalues'])==expected-6 and
              md['rule']==p['rule']=='g5t512','Different displacement coordinates or true equilibrium')
    return x,d,f,frame


def main(a):
    check(digest(a.plan)==a.plan_sha256,'Different matched-grid plan')
    q=json.loads(a.plan.read_bytes())
    for k,h in q['implementations'].items():check(digest(BASE/'scripts'/k)==h,'Different measurement script '+k)
    for k,h in q['geometry'].items():check(digest(a.cache/k)==h,'Changed material geometry '+k)
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    p=BASE/json.loads(DEFAULT.read_bytes())['frozen_model_manifest']
    check(digest(p)==json.loads(DEFAULT.read_bytes())['frozen_model_manifest_sha256'],'Changed model manifest')
    with tempfile.TemporaryDirectory(prefix='q151-h040-peak-only-') as stage:
        frozen,_=freeze(Path(stage),json.loads(p.read_bytes()));sys.path.insert(0,str(frozen))
        from free_shell_4f20805d import FreeShell
        from q151_geometry import Q151Geometry
        from contact_common_phase_carrier_fields_4f20805d import shared_shell,TiledGeometry
        from contact_H020_fixed90_last_G5_secants_4f20805d import native
        from contact_H040_fixed75_last_G5_by_saved_chart_4f20805d import build_from_capture
        from contact_K24_retained_geometry_phase_columns_4f20805d import install_material_columns
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope
        from contact_held_grid_from_terminal_4f20805d import difference
        from contact_readback_4f20805d import Sample
        import q151_ritz
        for key in ('free_shell_4f20805d.py','q151_geometry.py','q151_ritz.py'):
            module=sys.modules[Path(key).stem]
            check(Path(module.__file__).resolve()==(frozen/key).resolve() and digest(Path(module.__file__))==q['physics'][key],
                  'Different applied physical module '+key)
        geom=TiledGeometry(Q151Geometry.from_cache(a.cache));rows=[]
        for spec in q['fields']:
            x,d,terminal,frame=source(spec,a.grid_dir/'parents')
            owner=[a.plan_sha256,spec['receipt_sha256'],terminal['endpoint_sha256'],raw(x),raw(d)]
            path=a.out/('M%d.json'%spec['M'])
            if path.exists():
                out=json.loads(path.read_bytes())
                check(out['owner']==owner,'Different completed face read')
                rows.append(out);continue
            labels,arrays=native(q['capture'],a.grid_dir/'capture',a.grid_dir,frame)
            old=FreeShell(a.cache,16,128,24,spec['M'],.4,grid_dir=a.grid_dir);old._geom=geom
            shell=shared_shell(old)
            if spec['M']==8:build_from_capture(old,shell,geom,labels,arrays)
            else:install_material_columns(old,shell,geom,labels,arrays)
            check(shell.size==len(x) and len(shell.enrichment)==27 and
                  all(raw(getattr(old.grid,k))==h for k,h in frame['owner']['grid'].items()) and
                  all(raw(shell.enrichment_coeff[k])==h for k,h in frame['owner']['coefficients'].items()),
                  'Different native material coordinates or normalized phase columns')
            prior=terminal['face'];witnesses={}
            for key,hit in prior['coordinates'].items():
                sample=Sample(shell,hit['chart'],hit['side'],np.array([hit['q']]),np.array([hit['u_rad']]))
                out=dict(extrema={},regional_strains={});sample.evaluate(shell,x,out,'hotspot zoom witness')
                value=out['extrema'][key]['strain']
                check(np.isclose(value,hit['strain'],atol=2e-10,rtol=2e-7),'Registered old surface coordinate did not replay '+key)
                witnesses[key]=dict(old=hit['strain'],actual=value)
            field=('loaded',15,{'fingers':terminal['hand']['fingers']},x,d)
            read=read_level(shell,[field],96,512)[0];fine=envelope(read)
            out=dict(owner=owner,M=spec['M'],field=terminal['final'],old_48_by_512=prior['envelope'],
                     registered_peak_readback=witnesses,grid=[96,512],new_envelope=fine,
                     principal_coordinates=read['extrema'],von_mises_coordinates=read['von_mises_MPa'],
                     radial_48_to_96=difference(prior['envelope'],fine))
            save(path,out);rows.append(out)
        check([r['M'] for r in rows]==[8,12],'Different adjacent spaces')
        save(a.out/'matched_96_by_512.json',dict(fields=rows,same_grid_M8_to_M12=difference(rows[0]['new_envelope'],rows[1]['new_envelope']),
             equilibrium_solves=0,loaded_source_derivative_evaluations=0,
             scope='Sampling differences compare each fixed field. The M8 to M12 comparison uses the separately equilibrated loaded fields on their common 96 by 512 grid.'))


if __name__=='__main__':
    arg=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):arg.add_argument('--'+k,type=Path,required=True)
    arg.add_argument('--plan-sha256',required=True);main(arg.parse_args())
