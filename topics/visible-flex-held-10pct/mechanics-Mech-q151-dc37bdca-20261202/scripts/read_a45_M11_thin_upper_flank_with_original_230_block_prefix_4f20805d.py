"""Read the measured 45-degree M11 thinner-wall minimum and its two continuation flanks."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_a45_M11_original_negative_neighbor_and_connected_flank_fields_4f20805d as prior

wall,require=prior.wall,prior.require


def run(a,p):
    for name,sha in p['operators'].items():
        wall.archived.original(wall.BASE/name,sha)
    resume=wall.registered(p['producer_request'])
    job=wall.registered(p['producer_job'])
    source=wall.registered(resume['archive_registration'])
    physical=wall.registered(source['producer_request'])
    former=prior.previous.original_record(resume['actual_readback'])
    reference=prior.previous.original_record(resume['measured_walls'])
    target=reference['thinner_wall']['upper_C']
    minimum=former['local_sections'][-1]
    require(job['name']==p['case'] and job['script']==p['producer_entry'][0].split('/')[-1] and
            job['args'][job['args'].index('--request-sha')+1]==p['producer_request'][1] and
            former['producer']['archive_sha256']==source['archive_sha256'] and
            former['controls']['degree']==45 and former['controls']['ratio']==.99 and
            (former['controls']['physical_columns'],former['controls']['fixed_C_and_S_directions'])==(4524,4516) and
            former['measured_minimum']['measured_reaction_sign']==-1 and set(former['flanks'])=={'lower_C'} and
            former['flanks']['lower_C']['measured_reaction_sign']==1 and
            target['parent']==minimum['by_rule']['G5']['state_sha256'] and
            (target['G3']['completed'],target['G3']['total'])==(230,328),'Different original upper continuation')
    center=wall.registered(physical['measured_fold'])['alpha45']
    observation=wall.registered(physical['observed_original'])
    thick=prior.previous.original_record(source['thicker_report'])
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'actual_45_upper.zip'
        wall.archived.archive_download(p,path)
        with ZipFile(path) as z:
            names=set(z.namelist())
            result=prior.read(z,source,physical,center,observation,thick)
            documents={}
            def read(name):
                raw=z.read(name)
                documents[name]=dict(sha256=wall.digest(raw),bytes=len(raw))
                return json.loads(raw)
            if 'upper_flank_execution.json' in names:
                execution=read('upper_flank_execution.json')
                require(execution['request_sha256']==p['producer_request'][1] and
                        execution['original_physical_request']==source['producer_request'] and
                        execution['original_producer_archive']==source['archive_sha256'] and
                        execution['original_upper_checkpoint']==target,'Different registered 230-block continuation')
                result['continuation_execution']=execution
            if 'measured_wall_side.json' in names:
                raw=read('measured_wall_side.json')
                kept=read('upper_flank_retained_source.json')
                require(kept['original_middle']==target['parent'] and kept['restored_upper']==target['checkpoint'] and
                        kept['upper_G3_source']==target['G3']['sha256'] and kept['source_completed']==230 and
                        kept['source_total']==328 and kept['finite_difference_directions_reassembled']==0 and
                        result['original_center']==former['original_center'] and result['controls']==former['controls'] and
                        result['measured_minimum']==former['measured_minimum'] and
                        result['local_sections']==former['local_sections'] and
                        result['flanks']['lower_C']==former['flanks']['lower_C'] and
                        raw['contract']==result['continuation_execution']['physical_contract'],'Different retained sections')
                result['restored_upper_source']=kept
                result['upper_continuation']=[]
                parent=target['parent']
                for step in raw['flank_steps']['upper_C']:
                    if not step.get('continuation_accepted'):
                        result['upper_continuation'].append({k:step[k] for k in ('status','continuation_accepted','C_mm') if k in step})
                        continue
                    m,edge=step['measurement'],step['local_continuation']
                    high=m['by_rule']['G5']
                    require(edge['parent_checkpoint']==parent and m['h_mm']==result['controls']['h_mm'],
                            'Different chronological upper parent')
                    if parent==target['parent']:
                        require(m['C_mm']==target['C_mm'] and edge['source_path']=='section-021','Different first upper control')
                    result['upper_continuation'].append(dict(parent=parent,C_mm=m['C_mm'],source_path=edge['source_path'],
                        measured_reaction_sign=m['measured_reaction_sign'],force_interval_N=m['measured_force_interval_N'],
                        slope_interval_N_per_mm=m['measured_slope_interval_N_per_mm'],G3=m['by_rule']['G3']['state_sha256'],
                        G5=high['state_sha256'],x=high['x_sha256']))
                    parent=high['state_sha256']
    result['producer']={k:p[k] for k in ('run_id','job_id','archive_id','archive_bytes','archive_sha256','source_commit')}
    result['original_thin_archive']=source['archive_sha256']
    result['continuation_documents']=documents
    wall.archived.save(a.out/'a45_M11_thin_wall_after_continued_upper_flank.json',result)
    return result


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('out','grid-dir','request'):
        ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--request-sha',required=True)
    a=ap.parse_args()
    run(a,wall.registered([str(a.request),a.request_sha]))
