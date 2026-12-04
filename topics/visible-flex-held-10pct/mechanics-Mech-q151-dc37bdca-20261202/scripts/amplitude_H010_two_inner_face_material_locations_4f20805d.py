"""Locate the remaining 3975-to-4239 inner-face strain differences on the two actual 0.1-mm fields."""
import argparse
from copy import copy
import json
from pathlib import Path
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import amplitude_H010_joint_support_knot_assignment_4f20805d as joint
import amplitude_measured_meridian_pair_inputs_4f20805d as inputs
import amplitude_H010_two_measured_inserted_shoulder_differences_4f20805d as survey
from amplitude_G5_meridian_profiles_4f20805d import strain_abs
from amplitude_radial_finish_4f20805d import ChartBlock
from fold_wall_complete_material_virtual_work_4f20805d import checkpoint
from q151_ritz import forms

physical=joint.physical
radial,require,signed=physical.radial,physical.require,physical.signed


def geometry(a,p):
    registration=signed(a.base,*p['source_registration'])
    out=a.base/registration['directory']
    current=signed(out,'run.json',registration['run_sha256'])
    require(current['source_sha']==registration['source_sha'] and current['script_sha256']==registration['driver_sha256']
            and current['solver_step']=='success','Different current measured gauge states')
    newest=signed(out/'output','source.json',current['outputs']['source.json']['sha256'])
    assignment=signed(a.base,*p['joint_support_plan'])
    cfg=signed(a.base,*assignment['physical_plan'])
    loc=signed(a.base,*cfg['locator_plan'])
    ins=signed(a.base,*loc['actual_solver_plan'])
    pop=signed(a.base,*ins['survey_plan'])
    broad_cfg=signed(a.base,*pop['broad_scientific_plan'])
    dist=signed(a.base,*broad_cfg['distribution_plan'])
    orig=signed(a.base,*dist['angular_request'])
    folder,members=inputs.prior.authenticate(a,orig['producer'],orig['manifest_sha256'])
    get=lambda n:signed(folder,n,members[n]['sha256'])
    l3,rules,_=inputs.wide.orbits.geometry(a,orig,get('source.json'),get('physical_metric.json'))
    wide,b1=inputs.wide.bands.build(l3,broad_cfg['target_positive_band_knots'],broad_cfg['maximum_knot_offset'])
    mid,b2=survey.inserted.build(wide,ins['target_positive_band_knots'],ins['maximum_knot_offset'])
    layers=[(pop['source'],b1),(loc['source'],b2)]
    def check_basis(b,meta):
        require(b['physical_parent_index_sha256']==meta['space']['physical_parent_index_sha256'] and
                [v['actual_q'] for v in b['bands']]==[v['actual_q'] for v in meta['space']['bands']],
                'An actual signed meridian space changed')
    for src,struct in layers:
        folder,members=inputs.manifest(a,src)
        check_basis(struct,signed(folder,'source.json',members['source.json']['sha256']))
    marks=joint.assign(mid._geom.data['knots'],mid.local_edges,cfg['target_positive_band_knots'],cfg['maximum_knot_offset'])
    require(marks.tolist()==assignment['joint_supports']['assigned_source_knots'] and
            [l3.size,wide.size,mid.size]==[3447,3711,3975],'Wrong actual shell hierarchy')
    fine,b3=joint.original_build(mid,marks.tolist(),cfg['maximum_knot_offset'])
    check_basis(b3,newest)
    fine=physical.paths.shared.geo.material(fine,.1)
    require(fine.size==4239 and fine.grid.q[fine.rings].tolist()==newest['material_rings'] and
            [r.meta for r in rules]==newest['radial_rules'],'Wrong measured G5 source or material ring')
    current_spec=dict(producer='/'.join(map(str,(registration['run'],1,registration['case'],
                       registration['artifact'],registration['zip_sha256']))),manifest_sha256=registration['run_sha256'],
                       source_sha=registration['source_sha'],entry_sha256=registration['driver_sha256'])
    return fine,rules[1],(loc['source'],current_spec),newest


def fields(a,p,tmp,fine,owners,newest):
    cases={}
    for m,(model,src) in enumerate(zip((fine.parent,fine),owners,strict=True)):
        folder,manifest=inputs.manifest(a,src)
        summary=signed(folder,'summary.json',manifest['summary.json']['sha256'])
        names=[];rows={}
        for case in p['labels']:
            item=summary['final'][case]
            require(item['source_stationarity'] and manifest[item['result']]['sha256']==item['sha256'],'Unsuitable measured field')
            doc=signed(folder,item['result'],item['sha256'])
            f=doc['actual_field'];st='points/'+case+'/progress.json'
            wit='points/'+case+'/states/'+f['x_sha256']+'-witness.npz'
            require(all(doc['complete_and_retained_stationarity'].values()) and f==item['field']
                    and manifest[f['member']]['sha256']==f['npz_sha256']
                    and manifest[f['member']]['npy_raw_payload_sha256']['x.npy']==f['x_sha256'],
                    'Changed actual equilibrium')
            names.extend((f['member'],st,wit));rows[case]=(item,doc,st,wit)
        root,proof=inputs.archives.fetch_members(a,src['producer'],names,tmp)
        require(all(proof['members'][n]==manifest[n]['sha256'] for n in names),'Changed signed state archive')
        for case,(item,doc,st,wit) in rows.items():
            f=doc['actual_field']
            rec=signed(root,st,manifest[st]['sha256'])
            require(rec['field']==f and rec['contract']==doc['contract'] and rec['sample_witness']['file']==wit,
                    'Wrong original corrected field, phase constraint or jets')
            x=inputs.nested.checked_x(root/f['member'],f['x_sha256'],rec['contract'])
            physical.paths.corrector.verify_witness(SimpleNamespace(out=root),rec,model,doc['control'],x)
            row=cases.setdefault(case,dict(xs=[],source=[],expected_nodes=[],expected_nodes_traces=[],documents=[]))
            if m==0:
                y,_=inputs.wide.original.local.mer.embed(fine,x,doc['control']['degree'])
                require(f==newest['parents'][case]['original'] and radial.digest(y)==newest['parents'][case]['x'],
                        'Wrong 3975 field or its zero embedding')
                x=y
            else:
                require(f['x_sha256']==p['labels'][case] and doc['parent']==row['source'][0] and
                        doc['parent_point_sha256']==row['documents'][0],'Different genuine adjacent pair')
            row['xs'].append(x);row['source'].append(f);row['documents'].append(item['sha256'])
            row['expected_nodes'].append(doc['source_G5_256']['quadrature_interior_abs'])
            row['expected_nodes_traces'].append(doc['G5_256_peaks_including_material_traces']['quadrature_interior_abs'])
    return cases


def read(a,p,tmp):
    model,base,owners,newest=geometry(a,p)
    cases=fields(a,p,tmp,model,owners,newest)
    rule=copy(base);rule.u=2*np.pi*np.arange(256)/256;rule.wu=np.full(256,2*np.pi/256)
    require(np.array_equal(rule.u[::2],base.u),'Paired angular nodes do not recover the actual even source')
    bins,terms=inputs.W1.located.source_panels(model,rule)
    contract=physical.nested.signature(dict(plan=a.plan_sha,source=newest['contract'],rows={k:v['documents'] for k,v in cases.items()},
        radial=base.meta,u=radial.digest(rule.u),indices=radial.digest(model.parent_indices)))
    fp=a.out/'inner_face_profiles.npz'
    if a.resume:
        run,attempt,case,_,_=a.resume.split('/')
        info=json.loads((a.base/'results/runs'/run/('extension-'+attempt+'-'+case)/'run.json').read_bytes())
        require(info['script_sha256']==radial.sha(Path(__file__)),'Different inner-face read')
        if fp.name in info['outputs']:
            root,_=inputs.archives.fetch_members(a,a.resume,[fp.name],tmp)
            fp.write_bytes((root/fp.name).read_bytes())
    store={name:np.zeros((len(cases),3,len(bins))) for name in ('peak','q','u')}
    start=0
    if fp.exists():
        with np.load(fp,allow_pickle=False) as z:
            require(str(z['contract'])==contract,'Other measured pair or grid')
            start=int(z['done'])
            require(0<start<=len(terms),'Bad material read cursor')
            for name,val in store.items():
                require(z[name].shape==val.shape and np.isfinite(z[name]).all(),'Changed profile '+name)
                store[name]=z[name].copy()
    for i,(side,chart,part,indices) in enumerate(terms[start:],start+1):
        if time.monotonic()>=a.deadline:raise TimeoutError('Saved inner-face source prefix')
        tile=ChartBlock(rule,chart,side,part)
        b,_,sign=next(radial.SplitQuadrature(model,tile,False).blocks())
        for j,v in enumerate(cases.values()):
            vals=[]
            for x in v['xs']:
                _,jac,e,k=b.forms_at(b.jets(x))
                require(np.min(jac)>0,'Degenerate measured field')
                vals.append(strain_abs(b.s,e+sign*.5*b.h*k))
            inputs.prior.panels.record_peaks(np.stack([*vals,abs(vals[1]-vals[0])]),indices,b.grid.q,b.grid.u,
                                             store['peak'][j],store['q'][j],store['u'][j])
        if i%16==0 or i==len(terms) or time.monotonic()>=a.deadline:
            checkpoint(fp,contract=contract,done=i,**store)
    results={}
    def hit(j,level,ib):
        sign,chart,left,right=bins[ib]
        return dict(value=float(store['peak'][j,level,ib]),q=float(store['q'][j,level,ib]),
                    azimuth_deg=float(np.rad2deg(store['u'][j,level,ib])),chart=chart,
                    side=int(sign),left_q=float(left),right_q=float(right))
    for j,(name,v) in enumerate(cases.items()):
        traces=[]
        for side in (1,-1):
            rings=model.rings[model.grid.side[model.rings]==side]
            require(len(rings)==1,'Different physical ring count')
            q=np.array([0.,model.grid.q[rings[0]]]);view=model.sample('shoulder',q,rule.u,side)
            aa,bb,_,jac=forms(view.grid.y0);aa=np.array(aa);bb=np.array(bb)
            inv=1/jac**2;ref=SimpleNamespace(ai=(aa[2]*inv,-aa[1]*inv,aa[0]*inv),detai=inv)
            vals=[]
            for x in v['xs']:
                actual_a,actual_b,_,area=forms(view.jets(x));require(np.min(area)>0,'Invalid trace')
                vals.append(strain_abs(ref,.5*(np.array(actual_a)-aa)-side*.05*(np.array(actual_b)-bb)))
            for n,val in enumerate((*vals,abs(vals[1]-vals[0]))):
                for iz in range(2):
                    ix=int(np.argmax(val[iz]))
                    traces.append(dict(level=n,side=side,trace=('equator','ring')[iz],q=float(q[iz]),
                                       azimuth_deg=float(np.rad2deg(rule.u[ix])),value=float(val[iz,ix])))
        peaks=[hit(j,l,int(np.argmax(store['peak'][j,l]))) for l in range(3)]
        together=[max([e,*[tr for tr in traces if tr['level']==l]],key=lambda v:v['value']) for l,e in enumerate(peaks)]
        for l in (0,1):
            require(abs(peaks[l]['value']-v['expected_nodes'][l])<=1e-12+1e-8*v['expected_nodes'][l]
                    and abs(together[l]['value']-v['expected_nodes_traces'][l])<=1e-12+1e-8*v['expected_nodes_traces'][l],
                    'The original inner-face peak failed replay for '+name)
        results[name]=dict(fields=v['source'],source_documents=v['documents'],order=['3975','4239','pointwise_absolute_change'],
                           sampled_peaks=peaks,with_physical_traces=together,traces=traces,
                           largest_changed_source_spans=[hit(j,2,i) for i in np.argsort(-store['peak'][j,2])[:12]])
    radial.save(a.out/'inner_face_measured_locations.json',dict(contract=contract,physical_source=newest['contract'],cases=results,
               actual_source_blocks=len(terms),resumed_blocks=start,profile_sha256=radial.sha(fp),
               new_equilibria=0,new_matrices=0,new_energy_or_force_integrals=0))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for n in ('cache','grid-dir','out','plan'):parser.add_argument('--'+n,type=Path,required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1]);parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--minutes',type=float,default=264);parser.add_argument('--resume')
    a=parser.parse_args();a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        p=signed(a.base,str(a.plan),a.plan_sha)
        require(all(radial.sha(a.base/k)==v for k,v in p['sources'].items()),'Different signed material reader')
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as t:read(a,p,Path(t))
    except TimeoutError as exc:radial.save(a.out/'budget.json',dict(reason=str(exc),plan=a.plan_sha))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(exception=type(exc).__name__,reason=str(exc)));raise


if __name__=='__main__':main()
