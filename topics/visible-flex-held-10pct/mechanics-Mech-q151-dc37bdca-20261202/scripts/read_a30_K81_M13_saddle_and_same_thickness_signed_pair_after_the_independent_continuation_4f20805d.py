"""Receive the connected 30-degree M13 saddle and compare signed energies at the measured wall thickness."""
import argparse
import hashlib
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_a30_K81_M13_minimum_after_resuming_its_second_material_section_4f20805d as well_reader

prior=well_reader.prior
signed,require=well_reader.signed,well_reader.require
TAGS=well_reader.TAGS
ENERGIES=prior.OBSERVABLES[:3]


def saddle_reader():
    # Preserve the original section, source-shard, parent, frame and equilibrium checks.
    scope=dict(well_reader.collect.__globals__,ROLE='saddle')
    src=inspect.getsource(well_reader.source_files)
    old="spec['progress']['completed'] == 224 and spec['progress']['total'] == 328"
    require(src.count(old)==1,'Changed original registration check')
    exec(compile(src.replace(old,"spec['progress']['completed'] == 556 and spec['progress']['total'] == 556"),
                 __file__+'::saddle_source', 'exec'),scope)
    src=inspect.getsource(well_reader.collect)
    require(src.count('minimum')==7 and src.count("r['k_N_per_mm'] > 0")==1,'Changed connected root receiver')
    src=src.replace('minimum','saddle').replace("r['k_N_per_mm'] > 0","r['k_N_per_mm'] < 0")
    exec(compile(src,__file__+'::saddle_section','exec'),scope)
    return scope['source_files'],scope['collect']


def established_well(doc,temp):
    require((doc['degree'],doc['h_mm'],doc['K'],doc['M'],doc['role'],doc['minimum_stage'])==
            (30,.00365,81,13,'minimum','measured_connected_root') and doc['accepted_minimum'] is not None,
            'Different accepted same-thickness M13 well')
    path=temp/'completed_well.zip'
    well_reader.archive.archive_download(doc['reader_archive'],path)
    name=doc['member']
    with ZipFile(path) as z:
        require(z.namelist().count(name)==1,'Missing or ambiguous original well report')
        raw=z.read(name)
    path.unlink()
    require((len(raw),hashlib.sha256(raw).hexdigest())==(doc['bytes'],doc['sha256']),'Changed original M13 well report')
    full=json.loads(raw);root=full['accepted_minimum']
    require(full['archive']==doc['physical_archive'] and full['contract']==doc['contract'] and
            full['common_negative']==doc['common_negative'] and {k:root[k] for k in doc['accepted_minimum']}==doc['accepted_minimum'],
            'Different branch, source or accepted well')
    return root


def difference(a,b):
    change=b-a
    return dict(first=a,second=b,second_minus_first=change,absolute=abs(change),
                relative_to_second=abs(change/b) if b else None,passes_2pct=abs(change/b)<=.02 if b else None)


def compare(well,saddle,original):
    points={'minimum':well,'saddle':saddle}
    require(well['C_mm']>saddle['C_mm'] and
            all(r['fixed_section_positive'] and sign*r['k_N_per_mm']>0
                for root,sign in ((well,1),(saddle,-1)) for r in root['by_rule'].values()),'Different connected pair')
    rows=prior.adjacent(points,original,{role:{'root':row} for role,row in points.items()})
    for tag,row in rows.items():
        delta=row['M13_saddle_minus_minimum_J'];old=original['by_rule'][tag]['M11_saddle_minus_minimum']
        row['signed_differences_M11_to_M13']={k:difference(old[k],delta[k]) for k in ENERGIES}
        row['decomposition_residual_J']=delta['energy_J']-(delta['membrane_J']+delta['bending_J'])
    source={k:difference(rows['G3']['M13_saddle_minus_minimum_J'][k],rows['G5']['M13_saddle_minus_minimum_J'][k]) for k in ENERGIES}
    endpoint_sources={}
    for role,root in points.items():
        x,y=(root['by_rule'][t] for t in TAGS)
        endpoint_sources[role]={k:difference(x['source_observables'][k],y['source_observables'][k]) for k in prior.OBSERVABLES}
        endpoint_sources[role].update({k:difference(x[k],y[k]) for k in ('C_mm','k_N_per_mm')})
    return dict(h_mm=.00365,sign='saddle minus minimum within each material source',by_rule=rows,
                endpoint_G3_to_G5=endpoint_sources,signed_differences_G3_to_G5=source)


def run(a):
    p=signed([str(a.request),a.request_sha])
    for k in ('receiver','section_receiver'):
        well_reader.archive.original(prior.common.BASE/p[k][0],p[k][1])
    source_files,collect=saddle_reader()
    spec,reg,physics,before=source_files(p)
    middle=spec['common_negative'];progress=spec['progress']
    require(progress['state']==middle and progress['progress']=='points/same_middle_M13/G5/progress.json' and
            progress['parent']['state_sha256']==before['interior'][-1]['by_rule']['G3']['state_sha256'],
            'Different original negative G3/G5 parent')
    old=signed(before['original_pair']);well_document=signed(p['minimum'])
    require((old['degree'],old['h_mm'],old['K'],old['M'])==(30,.00365,81,11) and
            old['measured_branch']['common_M11_middle']==before['original_middle'] and
            well_document['contract']==spec['contract'] and well_document['common_negative']==middle,
            'Different original M11 pair, wall or common M13 interior')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        temp=Path(folder);well=established_well(well_document,temp)
        physical=temp/'original_saddle.zip'
        well_reader.archive.archive_download(p['archive'],physical)
        with ZipFile(physical) as z:s=collect(z,p,spec,reg,physics,before)
    r=s['accepted_saddle']
    out={k:s[k] for k in ('archive','producer_request','producer_entry','contract','degree','h_mm','K','M','physical','fixed_C_S',
                           'stage','original_stops','common_negative','original_documents')}
    out.update(accepted_well=p['minimum'],well_physical_archive=well_document['physical_archive'],well_G5_state=well['G5_state'],
               original_M11=before['original_pair'],saddle_stage=s.get('saddle_stage'),
               accepted_saddle=r,accepted_pair=None,new_source_integrations=0,new_equilibria=0)
    if r is not None:out['accepted_pair']=compare(well,r,old)
    else:
        for key in ('restoration','latest_saddle_progress','latest_measured_fixed_section','corrected_sections'):
            if key in s:out[key]=s[key]
    (a.out/'a30_K81_M13_same_thickness_saddle_and_signed_pair_at_00365.json').write_text(
        json.dumps(out,separators=(',',':'),allow_nan=False)+'\n')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('out','grid-dir','request'):cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    a=cli.parse_args()
    try:run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        (a.out/'saddle_read_stop.json').write_text(json.dumps(dict(type=type(exc).__name__,reason=str(exc)))+'\n')
        raise
