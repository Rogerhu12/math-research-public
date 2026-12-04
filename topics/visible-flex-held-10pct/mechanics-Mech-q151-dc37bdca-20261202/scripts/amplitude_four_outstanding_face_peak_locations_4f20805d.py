"""Locate selected physical face extrema and their pointwise changes on actual adjacent meridian fields."""
import argparse
from copy import copy
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import amplitude_measured_local_peak_sources_4f20805d as sources
import amplitude_remaining_wide_selected_surface_locations_4f20805d as profiles
from amplitude_radial_finish_4f20805d import ChartBlock
from fold_wall_complete_material_virtual_work_4f20805d import checkpoint
from q151_ritz import forms

radial, signed, require = sources.radial, sources.signed, sources.require


def model_pair(a, original, source, old_source, tmp):
    if 'inner_registration' in original:
        spec=signed(a.base,*original['native_registration'])
        grid=spec['native_grid']
        folder, proof=sources.inputs.archives.fetch_members(a,spec['producer'],[grid['member']],tmp)
        require(proof['receipt_sha256']==spec['manifest_sha256'] and proof['members'][grid['member']]==grid['sha256'],
                'Changed original four-chart grid')
        a.grid_dir=a.grid_dir/'accepted_H010'
        a.grid_dir.mkdir(exist_ok=True)
        target=a.grid_dir/Path(grid['member']).name
        shutil.copyfile(folder/grid['member'],target)
        config=signed(a.base,*original['inner_registration'])
        old,rule,owners,prior=sources.inner.geometry(a,config)
        require(owners[1]==original['field_owner'] and prior==old_source,'Different preceding 4239 field space')
    else:
        old,rules=sources.wide_model(a,original,old_source)
        rule=rules[1]
    new,info=sources.refinement.appended(old,original)
    require(old.size in (3711,4239) and new.size==original['target_dimension']==old.size+132 and
        source['space']['physical_parent_index_sha256']==info['physical_parent_index_sha256'] and
        [b['actual_q'] for b in source['space']['bands']]==[b['actual_q'] for b in info['bands']] and
        source['material_rings']==old.grid.q[old.rings].tolist() and rule.meta==source['radial_rules'][1],
        'Changed measured source knots, material rings or physical parent map')
    return old,new,rule


def fields(a, owner, labels, model, tmp):
    folder,entries=sources.inputs.manifest(a,owner)
    source,summary=sources.docs(a,owner,['source.json','summary.json'],tmp)
    require(summary['contract']==source['contract'] and summary['all_requested_returned'],
            'Requested adjacent producer did not return its actual fields')
    output={}
    for name in labels:
        entry=summary['final'][name]
        d=signed(folder,entry['result'],entry['sha256'])
        f=d['actual_field'];progress='points/'+name+'/progress.json'
        witness='points/'+name+'/states/'+f['x_sha256']+'-witness.npz'
        require(entry['source_stationarity'] and all(d['complete_and_retained_stationarity'].values()) and
                f==entry['field'] and entries[entry['result']]['sha256']==entry['sha256'] and
                entries[f['member']]['sha256']==f['npz_sha256'] and
                entries[f['member']]['npy_raw_payload_sha256']['x.npy']==f['x_sha256'],
                'Changed corrected equilibrium or source receipt')
        root,_=sources.inputs.archives.fetch_members(a,owner['producer'],[progress,witness,f['member']],tmp)
        rec=signed(root,progress,entries[progress]['sha256'])
        require(rec['field']==f and rec['contract']==d['contract'] and rec['sample_witness']['file']==witness and
                rec['sample_witness']['sha256']==entries[witness]['sha256'],'Wrong actual material witness')
        x=sources.inputs.nested.checked_x(root/f['member'],f['x_sha256'],d['contract'])
        sources.paths.corrector.verify_witness(SimpleNamespace(out=root),rec,model,d['control'],x)
        output[name]=(d,entry['sha256'],x,rec['resume_six_jet_relative'])
    return output


def measured_profiles(a,spec,tmp):
    cfg=signed(a.base,*spec['physical_plan']);owner=spec['producer']
    _, entries=sources.inputs.manifest(a,owner)
    cur,=sources.docs(a,owner,['source.json'],tmp)
    previous,=sources.docs(a,cfg['field_owner'],['source.json'],tmp)
    require(cur['old_contract']==previous['contract'] and cur['size']==spec['size'],'Different field family')
    old,new,base=model_pair(a,cfg,cur,previous,tmp)
    labels=spec['selected']
    originals=fields(a,cfg['field_owner'],labels,old,tmp)
    corrected=fields(a,owner,labels,new,tmp)
    roster=[];expected={};identity={}
    for name,keys in labels.items():
        d0,sha0,x0,w0=originals[name];d1,sha1,x1,w1=corrected[name]
        require(d1['parent']==d0['actual_field'] and d1['parent_point_sha256']==sha0 and
            cfg['fields'][name]['point_sha256']==sha0 and d0['h_mm']==d1['h_mm'] and
            d1['control']==d0['control'] and sha1==spec['point_sha256'][name],'Different adjacent shell or control')
        y0,_=sources.refinement.mer.embed(new,x0,d0['control']['degree'])
        require(radial.digest(y0)==cur['parents'][name]['x'] and d0['actual_field']==cur['parents'][name]['original'],
                'Changing basis changed the earlier field')
        for face in keys:
            key='quadrature_'+face+'_abs'
            change=d1['adjacent_space_same_field_controls_G5_256'][key]
            require(not change['pass_2pct'] and change['fine_relative']>.02,'This physical face was already qualified')
            expected[name,face]=([d0['source_G5_256'][key],d1['source_G5_256'][key]],
                [change['coarse'],change['fine']])
            roster.append((name,face,y0,x1,d1['h_mm']))
        identity[name]=dict(x=[d0['actual_field']['x_sha256'],d1['actual_field']['x_sha256']],
            points=[sha0,sha1],source_six_jet=[w0,w1],held_control=d1['control'])
    rule=copy(base);rule.u=2*np.pi*np.arange(256)/256;rule.wu=np.full(256,2*np.pi/256)
    require(np.array_equal(rule.u[::2],base.u),'Changed original 128 angular samples')
    bins,terms=sources.inputs.W1.located.source_panels(new,rule)
    sig=sources.inputs.nested.signature(dict(plan=a.plan_sha,source=cur['contract'],fields=identity,
            quantities=[(k,f) for k,f,*_ in roster],rule=base.meta,angles=radial.digest(rule.u)))
    folder=a.out/spec['size'];folder.mkdir(exist_ok=True)
    final=folder/'locations.json';fp=folder/'panel_profiles.npz'
    if final.is_file():
        rec=json.loads(final.read_bytes())
        require(rec['contract']==sig and rec['profile_sha256']==radial.sha(fp),'Changed completed peak profile')
        return rec
    data=np.zeros((len(roster),3,3,len(bins)));start=0
    if fp.exists():
        with np.load(fp,allow_pickle=False) as z:
            require(str(z['contract'])==sig and z['data'].shape==data.shape and np.isfinite(z['data']).all(),
                    'Wrong material face or source profile')
            start=int(z['done']);data=z['data'].copy()
        require(0<=start<=len(terms),'Wrong face prefix')
    for i,(side,chart,sl,ids) in enumerate(terms[start:],start+1):
        tile=ChartBlock(rule,chart,side,sl)
        b,_,sign=next(radial.SplitQuadrature(new,tile,False).blocks())
        by_name={}
        for k,(name,face,x0,x1,h) in enumerate(roster):
            if name not in by_name:
                forms_pair=[]
                for x in (x0,x1):
                    _,area,e,curvature=b.forms_at(b.jets(x))
                    require(np.min(area)>0,'Degenerate actual material surface')
                    forms_pair.append((e,curvature))
                by_name[name]=forms_pair
            sign_face=sign*(-1 if face=='exterior' else 1)
            values=[profiles.strain_abs(b.s,e+sign_face*.5*h*curvature) for e,curvature in by_name[name]]
            values=np.stack([*values,abs(values[1]-values[0])])
            sources.inputs.prior.panels.record_peaks(values,ids,b.grid.q,b.grid.u,*data[k])
        if i%16==0 or i==len(terms) or time.monotonic()>=a.deadline:
            checkpoint(fp,contract=sig,done=i,data=data)
            if i<len(terms) and time.monotonic()>=a.deadline:raise TimeoutError('Stored material face prefix')
    traces=[[] for _ in roster]
    for side in (1,-1):
        rings=new.rings[new.grid.side[new.rings]==side]
        require(len(rings)==1,'Missing original material control ring')
        q=np.array([0.,new.grid.q[rings[0]]]);b=new.sample('shoulder',q,rule.u,side)
        aa,bb,_,jac=forms(b.grid.y0);A=np.array(aa);B=np.array(bb);inv=1/jac**2
        ref=SimpleNamespace(ai=(A[2]*inv,-A[1]*inv,A[0]*inv),detai=inv)
        for k,(name,face,x0,x1,h) in enumerate(roster):
            vals=[profiles.strain(A,B,ref,b.jets(x),h,-side,[face])[face] for x in (x0,x1)]
            for l,val in enumerate((*vals,abs(vals[1]-vals[0]))):
                for t in range(2):
                    ix=int(np.argmax(val[t]))
                    traces[k].append(dict(level=l,side=side,trace=('equator','material_ring')[t],
                        q=float(q[t]),azimuth_deg=float(np.rad2deg(rule.u[ix])),value=float(val[t,ix])))
    result={}
    for k,(name,face,_,_,_) in enumerate(roster):
        def hit(l,idx):
            side,chart,lo,hi=bins[idx]
            return dict(value=float(data[k,0,l,idx]),q=float(data[k,1,l,idx]),
                azimuth_deg=float(np.rad2deg(data[k,2,l,idx])),side=int(side),chart=chart,
                left_q=float(lo),right_q=float(hi))
        peaks=[hit(l,int(np.argmax(data[k,0,l]))) for l in range(3)]
        all_peaks=[max([v,*[t for t in traces[k] if t['level']==l]],key=lambda e:e['value'])
                   for l,v in enumerate(peaks)]
        old_nodes,old_total=expected[name,face]
        for l in (0,1):
            for found,want in ((peaks[l],old_nodes[l]),(all_peaks[l],old_total[l])):
                require(abs(found['value']-want)<=1e-12+1e-8*want,'Actual signed face peak did not replay')
        result.setdefault(name,{})[face]=dict(adjacent_surface_peaks=all_peaks[:2],
            pointwise_absolute_change_maximum=all_peaks[2],sampled_peaks=peaks,
            twelve_largest_pointwise_change_panels=[hit(2,i) for i in np.argsort(-data[k,0,2])[:12]],
            checks_on_both_equator_and_material_ring_traces=traces[k])
    doc=dict(contract=sig,profile_sha256=radial.sha(fp),fields=identity,actual_fields_and_faces=result,
        source_blocks=len(terms),resumed_blocks=start,new_solve_count=0,new_matrices=0,new_energy_or_gradient_integrals=0)
    radial.save(final,doc);return doc

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--plan-sha',required=True);ap.add_argument('--resume')
    ap.add_argument('--minutes',type=float,default=260.)
    a=ap.parse_args();a.deadline=time.monotonic()+a.minutes*60
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    p=signed(a.base,str(a.plan),a.plan_sha)
    require(np.isfinite(a.minutes) and a.minutes>0 and all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),
        'Changed face profile code or budget')
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as directory:
            tmp=Path(directory)
            if a.resume:
                run,attempt,case,_,_=a.resume.split('/')
                mf=json.loads((a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json').read_bytes())
                require(mf['script_sha256']==radial.sha(Path(__file__)) and a.plan_sha in mf['job']['args'],
                    'Different physical face profile request')
                names=[n for n in mf['outputs'] if n in ('H150/panel_profiles.npz','H150/locations.json',
                    'D150/panel_profiles.npz','D150/locations.json')]
                root,_=sources.inputs.archives.fetch_members(a,a.resume,names,tmp)
                for n in names:
                    out=a.out/n;out.parent.mkdir(exist_ok=True);shutil.copyfile(root/n,out)
            complete={}
            for spec in p['families']:
                case_args=copy(a);case_args.grid_dir=a.grid_dir/spec['size'];case_args.grid_dir.mkdir(exist_ok=True)
                result=measured_profiles(case_args,spec,tmp)
                complete[spec['size']]=dict(contract=result['contract'],document=spec['size']+'/locations.json',
                    sha256=radial.sha(a.out/spec['size']/'locations.json'))
                radial.save(a.out/'summary.json',dict(measured=complete,requested_families=len(p['families'])))
    except TimeoutError as exc:radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failure',error=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':main()
