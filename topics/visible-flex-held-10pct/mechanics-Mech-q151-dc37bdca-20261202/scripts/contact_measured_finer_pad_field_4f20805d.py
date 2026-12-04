"""Load the actual G5 coordinates, the full source gradient and a published same-field finer-pad read."""
import json
import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def load_field(plan,folder):
    reg=plan['anchor']
    rr,pack=archive(reg,folder)
    with pack as z:
        s=json.loads(member(z,rr,'ritz_summary.json'))
        detail=json.loads(member(z,rr,reg['detail_name']))
        ptr=json.loads(member(z,rr,'progress.json'))
        spec=json.loads(member(z,rr,reg['spectrum_name']))['spectrum']
        ep=raw_arrays(z,rr,reg['endpoint']);x,d=ep['x'],ep['d'];meta=json.loads(ep['metadata'].item())
        check(rr['script_sha256']==s['producer_sha256']==reg['producer_sha256'] and s['stage']=='complete' and
              rr['outputs']['ritz_summary.json']['sha256']==reg['summary_sha256'] and
              rr['outputs'][reg['detail_name']]['sha256']==s['detailed_sha256']==reg['detailed_sha256'] and
              rr['outputs'][reg['spectrum_name']]['sha256']==s['spectrum_sha256']==reg['spectrum_sha256'] and
              rr['outputs']['progress.json']['sha256']==reg['progress_sha256'] and
              digest(BASE/reg['producer_plan'])==reg['producer_plan_sha256']==s['plan_sha256'] and
              rr['job']['args'][rr['job']['args'].index('--plan-sha256')+1]==s['plan_sha256'],
              'Different actual source producer or published field')
        current=s['final'];owner=s['terminal_arrays'];files=owner['files'];contract=meta['model_contract']
        check(s['endpoint']==reg['endpoint'] and s['last_field']['state_sha256']==ptr['state_sha256']==reg['endpoint_sha256']
              and rr['outputs'][s['endpoint']]['sha256']==ptr['state_sha256'] and
              s['parent']==ptr['origin']==meta['origin'] and contract==ptr['model_contract'] and
              meta['rule']==ptr['rule']==current['source_rule']=='g5t512' and ptr['observed']==meta['observed']==current==detail['final'] and
              raw(x)==owner['x_sha256']==reg['x_sha256']==current['x_sha256'] and
              raw(d)==owner['d_sha256']==reg['d_sha256']==current['d_sha256'] and
              np.array_equal(d,current['finger_travel_mm']) and current['proper_pose'] and current['projected_inf']<=2.e-5,
              'Different shape, control, finger travels or G5 equilibrium')
        n,nshape,nspring=plan['coordinates']
        allowed=nshape+nspring
        check(x.shape==(n,) and d.shape==(2,) and nspring in (0,2) and
              (nspring==2 or np.array_equal(d,np.zeros(2))) and s['spectrum_head']==reg['spectrum_head'] and
              all(spec[k]==v for k,v in s['spectrum_head'].items()) and
              len(spec['sorted_eigenvalues'])==spec['dimension']==allowed and np.all(np.diff(spec['sorted_eigenvalues'])>=0)
              and spec['sorted_eigenvalues'][0]==spec['active_side_lowest'],'Wrong current physical space or spectrum')
        def read(r,shape):
            v=raw_arrays(z,rr,r['path'])['values']
            check(tuple(r['shape'])==v.shape==shape and raw(v)==r['raw_sha256'] and
                  rr['outputs'][r['path']]['sha256']==r['npz_sha256'],'A signed source derivative or reference changed')
            return v
        frame={}
        for key,ncol in [('W',nshape),('H0',n)]:
            starts=range(0,n,plan['row_block'])
            check({key+'_rows_'+str(i) for i in starts}=={k for k in files if k.startswith(key+'_rows_')},
                  'Unregistered reference/coordinate rows')
            frame[key]=np.vstack([read(files[key+'_rows_'+str(i)],(min(plan['row_block'],n-i),ncol)) for i in starts])
        for key,shape in [('A',(n-nshape,n)),('shell_gradient',(n,)),('contact_gradient',(n,)),
                          ('contact_travel_gradient',(2,)),('projected_total',(allowed,))]:
            frame[key]=read(files[key],shape)
        for key in ('A','W','H0'):
            check(raw(frame[key])==s['target_frame_identity'][key+'_sha256'],'Different assembled '+key)
        check(raw(frame['W'])==owner['W_sha256'] and raw(frame['H0'])==owner['H0_sha256'] and
              raw(frame['A'])==contract['A_sha256'] and raw(frame['W'])==contract['W_sha256'],'Different physical control mapping')
        if nspring:
            check(np.array_equal(read(files['spring_gradient'],(2,)),d),'Wrong two k=1 N/mm spring gradients')
        else:
            check(np.array_equal(read(files['fixed_gap_travel'],(2,)),d),'Wrong fixed finger spacing')
        finer=None;known={}
        if 'same_field_finer_pad' in s:
            finer=s['same_field_finer_pad']
            check(finer['original']==[48,1536] and finer['fine']==[96,3072] and finer['penalty']==128. and
                  finer['x_sha256']==raw(x) and finer['d_sha256']==raw(d) and
                  finer['source_gradient_sha256']==raw(frame['shell_gradient']) and
                  finer['projected_inf']==reg['finer_pad_projected_inf'],'Wrong measured one-axis change')
            for key,shape in [('finer_pad_shell_force',(n,)),('finer_pad_travel_force',(2,)),('finer_pad_projected_total',(allowed,))]:
                known[key]=read(finer['reference_arrays'][key],shape)
        root=contract
        while 'parent_contract' in root:root=root['parent_contract']
        check(root['geometry']==rr['source_fields_sha256'] and isinstance(root['model'],dict) and root['model'] and
              s['parent']['index']==reg['index'] and s['parent']['direction']==reg['direction'] and
              abs(s['parent']['theta_deg']-reg['theta_deg'])<1.e-10,'Different historical load or frozen material model')
    if 'source' in root and isinstance(root['source'],dict) and 'receipt_path' in root['source']:
        baseline=root['source']
    else:baseline=plan['native_archive']
    nr,pack=archive(baseline,folder)
    with pack as z:
        native=json.loads(member(z,nr,'cycle.json'))
        check(abs(native['states'][reg['index']]['theta_deg']-reg['theta_deg'])<1.e-8 and len(native['states'])==145,
              'Original loading history differs')
    return s,reg,root,contract,native['parameters'],x,d,frame,finer,known


def reconstruct_shell(plan,source,root,physical,frame,cache,grid,guard):
    from contact_cycle_4f20805d import FreeShell
    from q151_geometry import Q151Geometry
    geom=Q151Geometry.from_cache(cache)
    if plan['space']=='K24_M12_F15_sync':
        sh=FreeShell(cache,16,128,24,12,.8,grid_dir=grid)
        check(plan['coordinates']==[1815,1808,0] and sh.size==1815 and physical['end']=='sync'
              and physical['gap']=='fixed' and source['parent']['index']==82 and source['parent']['direction']=='decreasing'
              and source['parent']['theta_deg']==310. and source['fixed_K']==24 and source['target_M']==12,
              'Wrong signed return 310 synchronous K24/M12 space')
        sh._geom=geom
    elif plan['space']=='K16_M8_direct_midpoints':
        from contact_common_phase_carrier_fields_4f20805d import TiledGeometry,shared_shell
        from contact_F15_append_direct_midphases_4f20805d import build
        check(digest(build.__code__.co_filename)==plan['appended_source_sha256'] and plan['coordinates']==[843,837,2]
              and physical['gap']=='compliant' and physical['end']=='free' and source['parent']['theta_deg']==295.
              and source['parent']['index']==59 and source['parent']['direction']=='increasing','Wrong signed direct-phase source')
        tiled=TiledGeometry(geom);old=FreeShell(cache,16,128,16,8,.2,grid_dir=grid);old._geom=tiled
        sh=shared_shell(old);actual=build(old,sh,tiled,lambda event:guard())
        for key in ('old_size','fine_size','old_chart_order','appended_order'):
            check(actual[key]==source['basis'][key],'Different coordinate order for the retained direct phase functions')
    else:raise ValueError('Unregistered saved physical space')
    sh._reference=frame['H0']
    return sh,geom
