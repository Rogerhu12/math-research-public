"""Freeze terminal connection inputs from already published positive-amplitude source fields."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def checked(path,sha=None):
    raw=path.read_bytes()
    h=digest(raw)
    if sha is not None and h!=sha:
        raise ValueError(f'Different signed file {path}')
    return json.loads(raw),h


def producer(base,locator,mhash):
    run,att,case,bid,ziphash=locator.split('/')
    if not run.isdigit() or not bid.isdigit() or len(ziphash)!=64:
        raise ValueError('Incomplete Actions run/attempt/case/artifact/ZIP identity')
    folder=base/'results/runs'/run/f'extension-{att}-{case}'
    m,_=checked(folder/'run.json',mhash)
    if str(m['run_id'])!=run or m['case']!=case or m['solver_step']!='success':
        raise ValueError('Wrong source manifest')
    return folder,m


def build(a):
    anchor,asha=checked(a.base/a.positive_plan,a.positive_plan_sha)
    family,_=checked(a.base/anchor['original_anchor_plan'],anchor['original_anchor_plan_sha256'])
    case=next(c for c in family['cases'] if c['case_label']==a.case)
    common=anchor['actual_natural_metric']
    folder,manifest=producer(a.base,common['producer'],common['manifest_sha256'])
    def source(name):return checked(folder/'output'/name,manifest['outputs'][name]['sha256'])
    summary,ss=source('anchor_summary.json')
    points=summary['points'];ref=points[a.case+'-zero90']
    zero,ds=source(ref['result'])
    if ds!=ref['sha256'] or zero['field']!=ref['field'] or not zero['source_stationarity_both']:
        raise ValueError('Unavailable accepted zero field or original gradients')
    storage=dict(contract=summary['contract'],source_G5=zero['G5_numeric_layout'],
                 fields={k:v['field']['x_sha256'] for k,v in points.items()})
    parent='G5_fields/'+digest(json.dumps(storage,sort_keys=True).encode())+'/'
    cursor,cs=source(parent+'cursor.json')
    if cursor['blocks']!=556 or cursor['sha256']!=manifest['outputs'][parent+cursor['file']]['sha256']:
        raise ValueError('Incomplete original common-zero G5 gradient')
    ops=['amplitude_original48_actual_i23_to_zero','amplitude_original48_common_zero_field',
         'amplitude_stepwise_positive_fixed_curves','amplitude_H060_five_actual_i23_to_zero',
         'amplitude_H060_fixed_zero_meeting_fields','amplitude_H060_phase45_actual_active_correction',
         'amplitude_multithickness_source_corrector','amplitude_multithickness_fixed_path_inputs',
         'amplitude_multithickness_source_geometry','amplitude_multithickness_registered_sweeps']
    operators={}
    for op in ops:
        relative='scripts/'+op+'_4f20805d.py'
        operators[relative]=digest((a.base/relative).read_bytes())
    ends={}
    angles=[]
    for loc,mh in a.arrival:
        root,m=producer(a.base,loc,mh)
        s,_=checked(root/'output/path_summary.json',m['outputs']['path_summary.json']['sha256'])
        for angle in a.degrees:
            name=a.case+f'-a{angle}-i23'
            if name not in s['states']:continue
            v=s['states'][name];f=v['field'];doc=v['result']
            d,dsha=checked(root/'output'/doc,v['result_sha256'])
            if name in ends or dsha!=m['outputs'][doc]['sha256'] or d['field']!=f or d['label']!=name:
                raise ValueError('Duplicate or inconsistent actual i23')
            if not(d['source_stationarity_both'] and d['chain_source_qualified'] and d['index']==23 and
                   d['degree']==angle and d['h_mm']==case['h_mm'] and d['scale']==case['scale'] and
                   d['material_ring_q']==zero['material_ring_q'] and 
                   m['outputs'][f['member']]['npy_raw_payload_sha256']['x.npy']==f['x_sha256']):
                raise ValueError('Requested endpoint has not reached its own signed original i23')
            ends[name]=dict(producer=loc,manifest_sha256=mh,document=doc,document_sha256=dsha,field=f)
            angles.append(angle)
    if sorted(angles)!=sorted(set(a.degrees)) or any(t not in (0,30,45,60,90) for t in angles):
        raise ValueError('An actual source-qualified history to i23 is still missing')
    return dict(case_label=a.case,degrees=sorted(angles),positive_path_plan=a.positive_plan,
                positive_path_plan_sha256=asha,common=dict(summary_sha256=ss,point_sha256=ds,cursor_sha256=cs,
                accumulator_sha256=cursor['sha256']),operators=operators,incoming=ends,
                relative_to_magnitude_of_incoming_registered_step=.02)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=ROOT)
    p.add_argument('--positive-plan',required=True)
    p.add_argument('--positive-plan-sha',required=True)
    p.add_argument('--case',required=True)
    p.add_argument('--degrees',type=int,nargs='+',required=True)
    p.add_argument('--arrival',action='append',nargs=2,metavar=('RUN/ATTEMPT/CASE/ARTIFACT/ZIP_SHA','MANIFEST_SHA'),required=True)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    request=build(a)
    a.out.write_text(json.dumps(request,indent=2)+'\n')


if __name__=='__main__':main()
