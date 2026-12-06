"""Read two connected K81/M11 branches in the original thin 30-degree wall archive."""
import hashlib
import inspect
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_a90_original_M13_connected_pair_and_source_cursors_4f20805d as previous

archive, require = previous.original, previous.require


def collector():
    # The producer reused the same chronological section and root schemas at K81.
    # Only its actual dimension, signed ancestors and measured energy layout differ.
    require(hashlib.sha256(Path(previous.__file__).read_bytes()).hexdigest()=='906ef128d9495501d4bfa20ffe83ff9ecb7f222a2e8a543b7704970f7ffe5857',
            'Changed original chronological archive reader')
    text=inspect.getsource(previous.collect).replace('M11','M9').replace('M13','M11')
    changes=[
        ("physical['work_receipt']","physical['added_work']",2),
        ("report_name = 'connected_M11_pair.json'","report_name = 'a30_K81_connected_M11_pair.json'",1),
        ("r['measured_M9_pair']","r['original_pair']",1),
        ("work['common_M9_middle_G5']","work['original_common_middle']['common_middle_state']",1),
        ("pair['common_middle_G5']","pair['common_parent']['common_middle_state']",1),
        ("work['actual_natural_reference']","work['actual_M11_natural_reference']",1),
        ("r['angle_deg'] == p['degree'] == 90","(r['K'],r['M'],r['angle_deg']) == (81,11,p['degree']) and p['degree'] == 30",1),
        ("m['angle_deg'] == 90","m['angle_deg'] == 30",1),
        ("m['K'] == 65","m['K'] == 81",2),
        ("m['M'] == 13","m['M'] == 11",2),
        ("5304","5628",2),
        ("5296","5620",3),
        ("v['M11_saddle_minus_well']","v['M11_saddle_minus_minimum']",1),
        ("v['retained_M9_barrier_J']","v['actual_M9_barrier_J']",1),
        ("                    require(entry['M11']==value and entry['M9']==pair['by_rule'][tag][old][k],'Different adjacent-space endpoint')","                    expected=(pair[old+'_C_mm'] if k=='C_mm' else pair['by_rule'][tag][old+'_k_N_per_mm'] if k=='k_N_per_mm' else pair['by_rule'][tag][old][k])\n                    require(entry['M11']==value and entry['M9']==expected,'Different adjacent-space endpoint')",1),
        ("pair['reference']['whole_family_J']","pair['by_rule'][tag]['normalized']['whole_family']['reference_J']",1),
    ]
    for old,new,count in changes:
        require(text.count(old)==count,'Changed source-reader interface '+old)
        text=text.replace(old,new)
    scope=dict(previous.collect.__globals__)
    exec(compile(text,str(Path(__file__))+'::K81_connected_pair','exec'),scope)
    return scope['collect']


def run(a,p):
    job=previous.read_registered(p['producer_job'])
    archive.original(previous.BASE/p['producer_entry'][0],p['producer_entry'][1])
    physics=previous.read_registered(p['producer_request'])
    work=previous.read_registered(physics['added_work'])
    req=previous.read_registered(physics['work_request'])
    pair=previous.read_registered(req['pair'])['a30']['connected_pair']
    require(physics['K']==81 and physics['angle_deg']==p['degree']==30 and
            physics['h_mm']==work['h_mm']==p['h_mm']==pair['common_parent']['h_mm'] and
            work['original_common_middle']==pair['common_parent'] and
            (p['old_native_columns'],p['added_columns'],p['fixed_section_dimension'])==(4656,972,5620),
            'Different actual wall, material space or common M9 state')
    calc=collector()
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        path=Path(folder)/'original30.zip'
        archive.archive_download(p,path)
        with ZipFile(path) as z:
            result=calc(z,p,job,physics,work,pair)
    groups={}
    for kind in ('source_cursors','latest_states'):
        for name,item in result.pop(kind,{}).items():
            role=Path(name).parts[1]
            groups.setdefault(role,{}).setdefault(kind,{})[name]=item
    result['source_records']={}
    for role,values in sorted(groups.items()):
        folder=a.out/'M11_original_sections'
        folder.mkdir(exist_ok=True)
        path=folder/(role+'.json')
        archive.save(path,values)
        result['source_records'][role]=dict(member=str(path.relative_to(a.out)),sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    archive.save(a.out/'actual_a30_K81_M11_pair_and_source_cursors.json',result)
    return result
