"""Read the M15 endpoint source fields, root classification and amplification of residual energy scales."""
import hashlib
import inspect
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_a90_original_M13_connected_pair_and_source_cursors_4f20805d as former


archive,require=former.original,former.require


def finish(result, report, roots, prior):
    pair=report['accepted_pair']
    if pair is None:
        return
    require(pair['common_M15_middle']==report['shared_middle']['G5_state'] and
            set(roots)=={'minimum','saddle'} and roots['minimum']['C_mm']>roots['saddle']['C_mm'] and
            set(pair['by_rule'])=={'G3','G5'},'Different measured M15 pair')
    reference=prior['whole_family_reference']
    for tag,actual in pair['by_rule'].items():
        well=roots['minimum']['by_rule'][tag]
        saddle=roots['saddle']['by_rule'][tag]
        delta={k:saddle['source_observables'][k]-well['source_observables'][k]
               for k in ('energy_J','membrane_J','bending_J')}
        old=prior['by_rule'][tag]['saddle_minus_well']['energy_J']
        u=delta['energy_J']
        target=.02*abs(u)
        gap=abs(u-old)
        require(actual['M13_barrier_J']==old and actual['M15_saddle_minus_well_J']==delta and
                actual['absolute_barrier_difference_J']==gap and actual['relative_to_M15']==(gap/abs(u) if u else None) and
                actual['adjacent_barrier_within_2pct']==(u>0 and gap<=target) and
                actual['two_percent_of_actual_M15_barrier_J']==target,'Different adjacent barrier')
        scales={}
        for role,family in [('minimum','well'),('saddle','saddle')]:
            scale=result['branches'][role]['root']['accuracy']['local_energy_correction_scales'][tag]
            scales[role]=scale
            now=roots[role]['by_rule'][tag]
            before=prior['roots'][family]['by_rule'][tag]
            comparisons=actual['endpoint_comparisons'][family]
            for key in ('C_mm','k_N_per_mm','energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'):
                a=before.get(key,before['source_observables'].get(key))
                b=now.get(key,now['source_observables'].get(key))
                row=comparisons[key]
                require(row['M13']==a and row['M15']==b and row['absolute_difference']==abs(b-a)
                        and row['relative_to_M15']==(abs(b-a)/abs(b) if b else None) and
                        row['within_2pct']==(abs(b-a)<=.02*abs(b)),'Different endpoint comparison')
        total=sum(n for entry in scales.values() for n in (entry['fixed_face_residual_J'],entry['radial_residual_J']))
        require(scales==actual['endpoint_local_correction_scales_J'] and total==actual['combined_local_quadratic_scale_J']
                and actual['local_scale_over_2pct']==(total/target if target else None),'Different local energy correction scale')
        for ref in ('same_angle','whole_family'):
            den=reference[ref+'_J']
            require(actual[ref+'_reference_J']==den and actual[ref+'_ratio']==u/den and
                    actual[ref+'_local_dR_dlnh']==-2*delta['membrane_J']/den,'Different family normalization')
    result['accepted_pair']=pair


def run(a,p):
    j=former.read_registered(p['producer_job'])
    archive.original(former.BASE/p['producer_entry'][0],p['producer_entry'][1])
    physics=former.read_registered(p['producer_request'])
    work=former.read_registered(physics['M15_work_request'])
    prior=former.read_registered(work['measured_M13_pair'])
    expected=hashlib.sha256(former.json.dumps([p['producer_request'][1],p['producer_entry'][1],
                physics['M15_work_request'],physics['measured_work_archive']['archive_sha256']],sort_keys=True).encode()).hexdigest()
    require(j['name']==p['case'] and j['script']==Path(p['producer_entry'][0]).name and p['producer_request'][1] in j['args'] and
            prior['degree']==90 and prior['h_mm']==.00218,'Different original M15 run')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as workdir:
        path=Path(workdir)/'M15.zip'
        archive.archive_download(p,path)
        with ZipFile(path) as z:
            names=set(z.namelist())
            require(len(names)==len(z.infolist()),'Duplicate original M15 member')
            ident=former.json.loads(z.read('identity.json')) if 'identity.json' in names else None
            require(ident is None or ident==dict(contract=expected,request_sha256=p['producer_request'][1]),
                    'Different M15 case identity')
            result=dict(identity=ident,source={k:p[k] for k in ('archive_id','archive_bytes','archive_sha256','job_id','run_id')},
                        h_mm=.00218,degree=90,physical=6084,fixed_C_S=6076,original_middle=prior['common_middle_G5'],
                        source_cursors={},latest_states={},interior=[],branches={},accepted_pair=None)
            if 'incomplete.json' in names:
                result['incomplete']=former.json.loads(z.read('incomplete.json'))
            if 'connected_M15_pair.json' in names:
                raw=z.read('connected_M15_pair.json')
                report=former.json.loads(raw)
                require(ident is not None and report['contract']==expected and
                        report['actual_work']==physics['measured_work_archive'] and report['work_request']==physics['M15_work_request'] and
                        report['original_M13_middle']==prior['common_middle_G5'] and report['h_mm']==prior['h_mm'] and
                        (report['physical'],report['fixed_C_S'],report['angle_deg'])==(6084,6076,90),'Different M15 section')
                result.update(status=report.get('status'),report_sha256=hashlib.sha256(raw).hexdigest(),actual_frame=report['actual_frame'])
                original=inspect.getsource(former.collect)
                markers=("    ident = document('identity.json')","    for name in sorted(names):","    if r['accepted_pair'] is not None:")
                require(all(original.count(mark)==1 for mark in markers),'Different original connected-branch reader')
                start,records,end=(original.index(mark) for mark in markers)
                sig='def collect(z, p, job, physical, work, pair):'
                require(original.count(sig)==1,'Different archive source arguments')
                header=original[:start].replace(sig,'def verify(z,p,contract,r,result,prior):')
                core=original[records:end].replace('M13','M15').replace("r['original_M11_middle']","r['original_M13_middle']")
                require(core.count("m['M'] == 13")==2 and core.count('== 5296')==1,'Different source coordinate checks')
                core=core.replace("m['M'] == 13","m['M'] == 15").replace('== 5296','== 6076')
                code=header+core+"    finish(result,r,roots,prior)\n    return result\n"
                scope=dict(former.collect.__globals__,finish=finish)
                exec(compile(code,former.__file__+'::actual_M15','exec'),scope)
                params=dict(p,degree=90,h_mm=prior['h_mm'],old_native_columns=5304,added_columns=780,fixed_section_dimension=6076)
                result=scope['verify'](z,params,expected,report,result,prior)
            else:
                result['status']='original_M15_pair_report_absent'
    groups={}
    for kind in ('source_cursors','latest_states'):
        for path,doc in result.pop(kind,{}).items():
            groups.setdefault(Path(path).parts[1],{}).setdefault(kind,{})[path]=doc
    result['source_records']={}
    for key,doc in groups.items():
        folder=a.out/'actual_M15_source_records'
        folder.mkdir(exist_ok=True)
        dst=folder/(key+'.json')
        archive.save(dst,doc)
        result['source_records'][key]=dict(member=dst.relative_to(a.out).as_posix(),bytes=dst.stat().st_size,
            sha256=hashlib.sha256(dst.read_bytes()).hexdigest())
    archive.save(a.out/'actual_M15_connected_endpoints_and_adjacent_barrier.json',result)
    return result


if __name__=='__main__':
    import argparse
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('out','grid-dir','registration'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--sha256',required=True)
    args=cli.parse_args()
    run(args,former.read_registered([str(args.registration),args.sha256]))
