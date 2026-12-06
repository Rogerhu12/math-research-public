"""Recover the original 90-degree M13 states at the second measured positive wall."""
import hashlib
import inspect
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import read_a90_original_M13_connected_pair_and_source_cursors_4f20805d as former


archive, require = former.original, former.require


def signed_wall(result, report, roots, earlier):
    pair=report['measured_thickness_pair']
    result['two_wall_comparison']=None
    if pair is None:
        return
    require(set(pair)=={'G3','G5'} and set(roots)=={'minimum','saddle'} and
            report['status']=='two_connected_M13_barriers_at_measured_positive_walls','Missing second-wall roots')
    h0=earlier['h_mm']
    h1=report['target']['target_h_mm']
    reference=earlier['whole_family_reference']['whole_family_J']
    for tag in ('G3','G5'):
        minimum,saddle=(roots[role]['by_rule'][tag] for role in ('minimum','saddle'))
        require(minimum['C_mm']>saddle['C_mm'] and saddle['k_N_per_mm']<0<minimum['k_N_per_mm'] and
                minimum['fixed_section_positive'] and saddle['fixed_section_positive'],'Different two-wall root order')
        new={k:saddle['source_observables'][k]-minimum['source_observables'][k] for k in
             ('energy_J','membrane_J','bending_J')}
        for key,h,den,components in [('original',h0,reference,earlier['by_rule'][tag]['saddle_minus_well']),
                                     ('thinner',h1,reference*(h1/h0)**3,new)]:
            v=pair[tag][key]
            u,um,ub=(components[k] for k in ('energy_J','membrane_J','bending_J'))
            require(v['h_mm']==h and v['original_family_bending_peak_J']==den and v['saddle_minus_well_J']==u and
                    v['delta_Um_J']==um and v['delta_Ub_J']==ub and v['R']==u/den and
                    v['energy_sum_residual_J']==u-(um+ub) and v['delta_Um_over_delta_Ub']==(um/ub if ub else None)
                    and v['dR_dlnh']==-2*um/den,'Different membrane, bending or family normalization')
        change=pair[tag]['thinner']['R']-pair[tag]['original']['R']
        require(pair[tag]['change_in_R']==change and pair[tag]['measured_dR_over_dlnh']==change/np.log(h1/h0),
                'Different two-wall ratio')
    result['two_wall_comparison']=pair


def collect(z,p,job,physical,earlier):
    name='M13_two_thicknesses_connected_barrier.json'
    require((earlier['degree'],earlier['h_mm'],earlier['physical_coefficients'],earlier['fixed_C_S_dimensions'])==
            (90,.00218,5304,5296),'Different reference M13 pair')
    expected=hashlib.sha256(former.json.dumps([p['producer_request'][1],p['producer_entry'][1],
                  physical['measured_M13_pair']],sort_keys=True).encode()).hexdigest()
    ident=former.json.loads(z.read('identity.json')) if 'identity.json' in z.namelist() else None
    require(job['name']==p['case'] and job['script']==Path(p['producer_entry'][0]).name and
            p['producer_request'][1] in job['args'] and
            (ident is None or ident==dict(contract=expected,request_sha256=p['producer_request'][1])),
            'Different original M13 second-wall execution')
    base=dict(producer={k:p[k] for k in ('run_id','job_id','archive_id','archive_bytes','archive_sha256')},
              identity=ident,source_cursors={},latest_states={},interior=[],branches={},two_wall_comparison=None)
    if 'incomplete.json' in z.namelist():
        base['incomplete']=former.json.loads(z.read('incomplete.json'))
    if name not in z.namelist():
        base['status']='original_thickness_report_absent'
        return base
    raw=z.read(name)
    report=former.json.loads(raw)
    first=earlier['h_mm']
    target=report['target']['target_h_mm']
    source=report['source']
    require(ident is not None and expected==report['contract']==source['study'] and
            report['old_pair']==physical['measured_M13_pair'] and report['original_middle']==earlier['common_middle_G5'] and
            report['target']['original_h_mm']==first and 0<target<first and
            (source['K'],source['M'],source['angle_deg'],source['physical_h_mm'])==(65,13,90,target) and
            (report['physical'],report['fixed_C_S'])==(5304,5296),'Different thinner wall, parent or physical space')
    for role,origin in [('minimum','well'),('saddle','saddle')]:
        old=earlier['roots'][origin]['by_rule']['G5']
        seed=report['original_source'][role]
        require(seed['old_field']==old['x_sha256'] and seed['source_state_sha256']==old['state_sha256'] and
                seed['old_full_source']==old['index'] and seed['delta_h_mm']==target-first,
                'Different retained M13 endpoint, full tangent or wall step')
        if role in report['branches']:
            history=report['branches'][role]
            require(history['original_root']==old['state_sha256'] and
                    history['original_common_middle']==earlier['common_middle_G5'],'Different root of the thickness path')
    base.update(status=report.get('status'),registration_sha256=hashlib.sha256(raw).hexdigest(),target=report['target'],
                physical=5304,fixed_C_S=5296,original_source=report['original_source'],
                original_middle=report['original_middle'],original_pair=physical['measured_M13_pair'])
    # The parent solver writes the same physical section records, progress indices and damped root steps.
    original=inspect.getsource(former.collect)
    a="    ident = document('identity.json')"
    b="    for name in sorted(names):"
    c="    if r['accepted_pair'] is not None:"
    require(original.count(a)==original.count(b)==original.count(c)==1 and
            original.count('def collect(z, p, job, physical, work, pair):')==1,'Original M13 archive reader changed')
    head=original[:original.index(a)].replace('def collect(z, p, job, physical, work, pair):',
                                               'def recover(z,p,contract,r,result,earlier):')
    core=original[original.index(b):original.index(c)]
    rewritten=dict(report)
    rewritten.update(h_mm=target, original_M11_middle=report['original_middle'],
                     interior_steps=[report['middle']] if report.get('middle') else [],
                     shared_middle=report.get('middle'))
    body=head+core+"    signed_wall(result,r,roots,earlier)\n    return result\n"
    scope=dict(former.collect.__globals__,signed_wall=signed_wall)
    exec(compile(body,former.__file__+'::M13_thinner_source', 'exec'),scope)
    parameters=dict(p,h_mm=target,degree=90,old_native_columns=4524,added_columns=780,fixed_section_dimension=5296)
    return scope['recover'](z,parameters,expected,rewritten,base,earlier)


def run(a,p):
    job=former.read_registered(p['producer_job'])
    archive.original(former.BASE/p['producer_entry'][0],p['producer_entry'][1])
    physics=former.read_registered(p['producer_request'])
    earlier=former.read_registered(physics['measured_M13_pair'])
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as work:
        path=Path(work)/'actual.zip'
        archive.archive_download(p,path)
        with ZipFile(path) as z:
            result=collect(z,p,job,physics,earlier)
    groups={}
    for field in ('latest_states','source_cursors'):
        for name,row in result.pop(field,{}).items():
            groups.setdefault(Path(name).parts[1],{}).setdefault(field,{})[name]=row
    result['source_records']={}
    for k,doc in groups.items():
        folder=a.out/'source_records'
        folder.mkdir(exist_ok=True)
        dest=folder/(k+'.json')
        archive.save(dest,doc)
        result['source_records'][k]=dict(member=dest.relative_to(a.out).as_posix(),bytes=dest.stat().st_size,
                                        sha256=hashlib.sha256(dest.read_bytes()).hexdigest())
    archive.save(a.out/'actual_M13_second_positive_wall_and_connected_sources.json',result)
    return result
