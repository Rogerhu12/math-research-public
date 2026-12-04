"""Compare archived L3 panel maxima with the five outstanding peak profiles on four corrected wide fields."""
import argparse
from copy import copy
import json
from pathlib import Path
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import amplitude_measured_meridian_pair_inputs_4f20805d as inputs
from amplitude_G5_meridian_profiles_4f20805d import strain_abs
from amplitude_radial_finish_4f20805d import ChartBlock
from fold_wall_complete_material_virtual_work_4f20805d import checkpoint
from q151_ritz import forms

prior = inputs.prior
signed, require, radial = prior.signed, inputs.require, inputs.radial
STORED = {'middle':('mid', 4), 'exterior':('exterior', 6), 'interior':('interior', 7)}


def source(a, spec, tmp, receipt):
    size = spec['size']
    family = receipt['families'][size]
    registered = family['registration']
    owner = dict(producer=registered['producer'], manifest_sha256=registered['manifest_sha256'],
                 source_sha=registered['source_commit'], entry_sha256=registered['entry_sha256'])
    folder, manifest = inputs.manifest(a, owner)
    cfg = signed(a.base, *spec['science_plan'])
    report = signed(a.base, *cfg['distribution'])
    old_folder, old_members = inputs.manifest(a, spec['old_location'])
    distribution = cfg['distribution'][0]
    require((old_folder / 'outer_anchor_distributions.json').resolve() == (a.base / distribution).resolve() and
            old_members['outer_anchor_distributions.json']['sha256'] == cfg['distribution'][1],
            'The L3 material-location archive has changed')
    claim = signed(a.base, *cfg['original_location_request'])
    angular = signed(a.base, *claim['angular_request'])
    physical, old = prior.authenticate(a, angular['producer'], angular['manifest_sha256'])
    state = signed(physical, 'source.json', old['source.json']['sha256'])
    metric = signed(physical, 'physical_metric.json', old['physical_metric.json']['sha256'])
    l3, rules, _ = inputs.wide.orbits.geometry(a, angular, state, metric)
    basis = signed(a.base, *cfg['wide_definition'])
    model, structure = inputs.wide.bands.build(l3, basis['target_positive_band_knots'], basis['maximum_knot_offset'])
    signed_space = signed(folder, 'source.json', manifest['source.json']['sha256'])
    require(l3.size == 3447 and model.size == 3711 and signed_space['size'] == size and
            signed_space['old_contract'] == state['contract'] and [r.meta for r in rules] == signed_space['radial_rules'] and
            structure['physical_parent_index_sha256'] == signed_space['space']['physical_parent_index_sha256'] and
            [b['actual_q'] for b in structure['bands']] == [b['actual_q'] for b in signed_space['space']['bands']] and
            model.grid.q[model.rings].tolist() == signed_space['material_rings'] == family['material_ring_q'],
            'Different material size, space or source quadrature')
    even = rules[1]
    odd = inputs.wide.orbits.angles.half.half_rule(even)
    require(report['source_rules'] == [even.meta, odd.meta] and report['coverage_per_half'] == 556,
            'Different source grid in original L3 panel archive')
    combined = copy(even)
    combined.u = 2*np.pi*np.arange(256)/256
    combined.wu = np.full(256,2*np.pi/256)
    require(np.array_equal(combined.u[::2],even.u) and np.array_equal(combined.u[1::2],odd.u),
            'Unpaired old/new angular material nodes')
    records = {}
    wanted = []
    for label, measures in spec['fields'].items():
        row = family['fields'][label]
        result = signed(folder, row['result'], row['result_sha256'])
        loc = report['cases'][label]
        field = result['actual_field']
        parent = result['parent']
        require(field == row['field'] and parent == row['parent'] and parent['x_sha256'] == loc['x_sha256'][1] and
                result['parent_point_sha256'] == loc['point_sha256'][1] == row['parent_receipt_sha256'] and
                result['control'] == loc['control'] == row['controls'] and result['h_mm'] == loc['h_mm'] and
                all(result['complete_and_retained_stationarity'].values()) and
                all(not row['original_L3_vs_wide_same_G5_256']['quadrature_'+STORED[k][0]+'_abs']['pass_2pct']
                    for k in measures), 'Wrong field or already qualified peak profile: '+label)
        progress = 'points/'+label+'/progress.json'
        witness = 'points/'+label+'/states/'+field['x_sha256']+'-witness.npz'
        require(manifest[field['member']]['npy_raw_payload_sha256']['x.npy'] == field['x_sha256'] and
                manifest[field['member']]['sha256'] == field['npz_sha256'], 'Wrong corrected state')
        wanted.extend((progress,witness,field['member']))
        records[label] = dict(result=result,old=loc,measures=measures,progress=progress,witness=witness)
    archive, proof = inputs.archives.fetch_members(a,owner['producer'],wanted,tmp)
    require(all(proof['members'][n] == manifest[n]['sha256'] for n in wanted), 'Different corrected-field archive')
    for label, row in records.items():
        d = row['result']
        rec = signed(archive,row['progress'],manifest[row['progress']]['sha256'])
        f = d['actual_field']
        require(rec['field']==f and rec['contract']==d['contract'] and rec['sample_witness']['file']==row['witness'] and
                rec['sample_witness']['sha256']==manifest[row['witness']]['sha256'], 'Wrong six-jet or checkpoint')
        row['x'] = inputs.nested.checked_x(archive/f['member'],f['x_sha256'],rec['contract'])
        prior.paths.corrector.verify_witness(SimpleNamespace(out=archive),rec,model,d['control'],row['x'])
    bins, terms = inputs.W1.located.source_panels(model,combined)
    panel = report['panel_archive']
    require(panel['peak_levels'] == ['L2','L3','pointwise_absolute_difference'] and
            panel['peak_components'] == ['middle','both_faces','exterior','interior'] and
            panel['panel_order'] == ['plus_shoulder','plus_cap','minus_shoulder','minus_cap'] and
            panel['half_order'] == ['even128','odd128'] and old_members[panel['member']]['sha256'] == panel['sha256'],
            'Different L3 material panel convention')
    archived, proof = inputs.archives.fetch_members(a,spec['old_location']['producer'],[panel['member']],tmp)
    require(proof['members'][panel['member']] == panel['sha256'], 'Changed old per-panel peaks')
    with np.load(archived/panel['member'],allow_pickle=False) as z:
        require(str(z['contract']) == report['contract'] and int(z['count'])==1112, 'Incomplete original material panels')
        arrays = [z[k] for k in ('peak','q','u')]
        require(all(v.shape==(2,len(panel['field_order']),12,len(bins)) for v in arrays), 'Different source-panel axes')
        for label,row in records.items():
            field_index = panel['field_order'].index(label)
            row['old_profiles'] = {}
            for key in row['measures']:
                component = STORED[key][1]
                level = arrays[0][:,field_index,component,:]
                half = np.argmax(level,axis=0)
                row['old_profiles'][key] = [v[half,field_index,component,np.arange(len(bins))] for v in arrays]
    return model, combined, bins, terms, records, signed_space['contract'], panel['sha256']


def strain(A,B,ref,field,h,sign,keys):
    a,b,_,jac = forms(field)
    require(np.min(jac)>0,'Degenerate current surface')
    e = (np.asarray(a)-A)/2
    k = np.asarray(b)-B
    result = {}
    for key in keys:
        t = e if key=='middle' else e+(-1 if key=='exterior' else 1)*sign*h*k/2
        result[key] = strain_abs(ref,t)
    return result


def inspect(a,p,spec,tmp,receipt):
    model, rule, bins, terms, rows, source_contract, old_arrays = source(a,spec,tmp,receipt)
    roster = [(name,key) for name,row in rows.items() for key in row['measures']]
    sig = inputs.nested.signature(dict(plan=a.plan_sha,source=source_contract,
        x=[rows[n]['result']['actual_field']['x_sha256'] for n,_ in roster],roster=roster,
        previous_panels=old_arrays,angular=radial.digest(rule.u),radial_source=rule.meta))
    target = a.out/(spec['size']+'_selected_peaks.npz')
    if a.resume:
        run,attempt,case,_,_=a.resume.split('/')
        m=json.loads((a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json').read_bytes())
        require(m['script_sha256']==radial.sha(Path(__file__)), 'Wrong peak reader on resume')
        complete = spec['size']+'_wide_peak_locations.json'
        if target.name in m['outputs']:
            names=[target.name,complete] if complete in m['outputs'] else [target.name]
            folder,proof=inputs.archives.fetch_members(a,a.resume,names,tmp)
            require(all(proof['members'][n]==m['outputs'][n]['sha256'] for n in names),'Wrong peak prefix')
            target.write_bytes((folder/target.name).read_bytes())
            if complete in names:
                existing=signed(folder,complete,proof['members'][complete])
                require(existing['contract']==sig and existing['new_sampling_blocks']==len(terms)
                        and existing['new_wide_profile_sha256']==proof['members'][target.name],
                        'Changed completed surface profile')
                (a.out/complete).write_bytes((folder/complete).read_bytes())
                return
    data=np.zeros((3,len(roster),len(bins)))
    start=0
    if target.exists():
        with np.load(target,allow_pickle=False) as z:
            start=int(z['done'])
            require(str(z['contract'])==sig and z['data'].shape==data.shape and
                    np.isfinite(z['data']).all() and 0<=start<=len(terms),'Wrong partial profile')
            data=z['data'].copy()
    for idx,(side,chart,part,ids) in enumerate(terms[start:],start+1):
        if time.monotonic()>=a.deadline:raise TimeoutError('Saved selected material peaks')
        tile=ChartBlock(rule,chart,side,part)
        block,_,sign=next(radial.SplitQuadrature(model,tile,False).blocks())
        values=[]
        for row in rows.values():
            _,jac,e,k=block.forms_at(block.jets(row['x']))
            require(np.min(jac)>0,'Degenerate material field')
            h=row['result']['h_mm']
            for key in row['measures']:
                t=e if key=='middle' else e+(-1 if key=='exterior' else 1)*sign*h*k/2
                values.append(strain_abs(block.s,t))
        prior.panels.record_peaks(np.stack(values),ids,block.grid.q,block.grid.u,*data)
        if idx%16==0 or idx==len(terms) or time.monotonic()>=a.deadline:
            checkpoint(target,done=idx,contract=sig,data=data)
    traces={key:[] for key in roster}
    for side in (1,-1):
        rings=model.rings[model.grid.side[model.rings]==side]
        require(len(rings)==1,'Different material rings')
        q=np.array([0.,model.grid.q[rings[0]]]);view=model.sample('shoulder',q,rule.u,side)
        aa,bb,_,jac=forms(view.grid.y0);A,B=np.asarray(aa),np.asarray(bb)
        require(np.min(jac)>0,'Singular reference trace')
        inv=1/jac**2
        ref=SimpleNamespace(ai=(A[2]*inv,-A[1]*inv,A[0]*inv),detai=inv)
        for name,row in rows.items():
            found=strain(A,B,ref,view.jets(row['x']),row['result']['h_mm'],-side,row['measures'])
            for key,v in found.items():
                for j in range(2):
                    i=int(np.argmax(v[j]))
                    traces[name,key].append(dict(side=side,trace=('equator','control_ring')[j],q=float(q[j]),
                            azimuth_deg=float(np.rad2deg(rule.u[i])),value=float(v[j,i])))
    def hit(prof,i):
        side,chart,left,right=bins[i]
        return dict(value=float(prof[0][i]),side=side,chart=chart,panel_q=[left,right],
                    q=float(prof[1][i]),azimuth_deg=float(np.rad2deg(prof[2][i])))
    result={}
    for j,(name,key) in enumerate(roster):
        row=rows[name];d=row['result'];mapped=STORED[key][0];quantity='quadrature_'+mapped+'_abs'
        old=row['old_profiles'][key];new=data[:,j,:]
        old_peak=hit(old,int(np.argmax(old[0])));new_peak=hit(new,int(np.argmax(new[0])))
        old_traces=[dict(side=t['side'],trace=t['trace'],q=t['q'],**t['peaks'][mapped]) for t in row['old']['exact_material_traces_256'] if t['level']=='L3']
        new_traces=traces[name,key]
        require(len(old_traces)==len(new_traces)==4,'Missing a pole-side or material-ring trace')
        old_all=max([old_peak,*old_traces],key=lambda t:t['value']);new_all=max([new_peak,*new_traces],key=lambda t:t['value'])
        pair=d['L3_vs_wide_same_G5_256'][quantity]
        for actual,expected in [(old_peak['value'],d['original_L3_G5_256'][quantity]),
            (new_peak['value'],d['source_G5_256'][quantity]),(old_all['value'],pair['coarse']),(new_all['value'],pair['fine'])]:
            require(abs(actual-expected)<=1e-12+1e-8*abs(expected),'Original signed peak did not replay: '+name+' '+key)
        delta=new[0]-old[0]
        result.setdefault(name,{})[key]=dict(source_x=[d['parent']['x_sha256'],d['actual_field']['x_sha256']],
            sampled=[old_peak,new_peak],including_material_traces=[old_all,new_all],
            original_L3_traces=old_traces,wide_traces=new_traces,adjacent_space=pair,
            largest_panel_maximum_changes=[dict(signed_difference=float(delta[i]),L3=hit(old,i),wide=hit(new,i))
                for i in np.argsort(-abs(delta))[:12]])
    radial.save(a.out/(spec['size']+'_wide_peak_locations.json'),dict(contract=sig,results=result,
        comparison='Change of each material panel maximum; the two peak locations are recorded separately.',
        archived_L3_panel_sha256=old_arrays,new_wide_profile_sha256=radial.sha(target),
        new_sampling_blocks=len(terms),resumed_blocks=start,new_energy_or_gradient_integrals=0,new_equilibria=0))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('grid-dir','out','cache','plan'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--plan-sha',required=True)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--minutes',type=float,default=265)
    ap.add_argument('--resume')
    a=ap.parse_args()
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        p=signed(a.base,str(a.plan),a.plan_sha)
        require(all(radial.sha(a.base/k)==h for k,h in p['sources'].items()),'Changed physical reader')
        receipt=signed(a.base,*p['accepted'])
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as t:
            for spec in p['families']:inspect(a,p,spec,Path(t),receipt)
    except TimeoutError as exc:
        radial.save(a.out/'budget.json',dict(reason=str(exc),plan_sha256=a.plan_sha))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(kind=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':main()
