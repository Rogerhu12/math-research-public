"""Screen selected original shell fields at a specified nested K. Only failed states need new relaxation."""
import argparse
import csv
import hashlib
import inspect
import json
import shutil
import tempfile
import time
from copy import copy
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectra
import amplitude_radial_equilibrium_4f20805d as v1
import amplitude_radial_refine_4f20805d as v2
import amplitude_source_field_bank_4f20805d as bank
from amplitude_grid_correct_4f20805d import archive_source
from fold_source_derivatives_4f20805d import wall

require=bank.require


class ExactNativeMap:
    """Expand only harmonic meridian order on an unchanged native material grid and F family."""
    def __init__(self,old,new):
        require(old.grid is new.grid and old.K<=new.K and old.M==new.M and old.angles==new.angles
                and old.scale==new.scale and old.enrichment==new.enrichment and
                np.array_equal(old.rings,new.rings),'A different grid, angular space or normalization needs a separate map')
        self.old,self.new=old,new
        old_ids=np.arange(new.basis.size).reshape(new.basis.shape)[:,:old.K,:].ravel()
        self.ids=np.r_[old_ids,np.arange(new.basis.size,new.size)]
        require(all(np.array_equal(a,b[:,:,:old.K]) for a,b in zip(old.basis.B,new.basis.B)) and
                all(np.array_equal(a,b) for a,b in zip(old.basis.H,new.basis.H)) and
                all(a is b or np.array_equal(a,b) for a,b in zip(old.basis.extra,new.basis.extra)) and
                all(np.array_equal(old.enrichment_coeff[k],new.enrichment_coeff[k]) for k in old.enrichment_coeff),
                'Non-nested ordinary or enriched basis columns')
        require(np.allclose(old.gauge,new.gauge[:,self.ids],rtol=2e-12,atol=2e-13) and
                np.allclose(old.observables,new.observables[:,self.ids],rtol=2e-12,atol=2e-13) and
                np.array_equal(old.natural_observables,new.natural_observables),'Different registered material controls')
        self.samples=[]
        for side in (1,-1):
            for chart,radius in (('shoulder',v1.L),('cap',v1.R)):
                q=radius*np.array([.00317,.1857,.6119,.9981])
                u=np.array([.013,.917,2.801,4.529,6.174])
                self.samples.append((old.sample(chart,q,u,side),new.sample(chart,q,u,side)))

    def apply(self,x,degree):
        require(x.shape==(self.old.size,),'Different source field shape')
        y=np.zeros(self.new.size)
        y[self.ids]=x
        peak=np.zeros(6)
        scale=np.ones(6)
        for old,new in self.samples:
            a,b=old.jets(x),new.jets(y)
            peak=np.maximum(peak,np.max(abs(a-b),axis=(1,2,3)))
            scale=np.maximum(scale,np.max(abs(a),axis=(1,2,3)))
        A,J=self.old.projected_equator(np.deg2rad(degree))
        B,Q=self.new.projected_equator(np.deg2rad(degree))
        controls=float(max(abs((A+J@x)-(B+Q@y))))
        pose=float(max(abs(self.old.gauge@x-self.new.gauge@y)))
        require(max(peak/scale)<=1e-9 and controls<=1e-9 and pose<=1e-8,
                'Actual independent-chart jets, material harmonics or frame differ after expansion')
        return y,dict(from_K=self.old.K,to_K=self.new.K,independent_six_jet_relative=(peak/scale).tolist(),
                      two_control_difference_mm=controls,frame_difference=pose)


def read_states(specs,solvers,shell):
    fields={}
    requested=[]
    receipts={}
    for row in specs:
        h=float(row['h_mm'])
        require(np.isfinite(h) and h>0 and h in solvers and solvers[h].s.h==h,'Different signed thickness')
        rp=Path(row['receipt_path'])
        key=rp,row['receipt_sha256']
        if key not in receipts:
            require(v1.sha(rp)==key[1],'Different Actions source receipt')
            receipts[key]=json.loads(rp.read_bytes())['outputs']
        record=receipts[key][row['member']]
        state=Path(row['state_path'])
        require(state.stat().st_size==record['bytes'] and
                v1.sha(state)==record['sha256']==row['npz_sha256'],'Numerical state is not the signed member')
        with np.load(state,allow_pickle=False) as archive:
            x=archive['x'].copy()
            source_space=row['coordinate_map']
            require(isinstance(source_space,ExactNativeMap) and source_space.new is shell,
                    'A verified native coordinate map for the receiving shell is required')
            require(x.shape==(source_space.old.size,) and x.dtype==np.dtype('<f8') and np.isfinite(x).all() and
                    v1.digest(x)==row['x_sha256'],'Different coefficient payload')
            if row.get('contract_sha256'):
                require(str(archive['contract'])==row['contract_sha256'],'Different signed solver contract')
        require(record.get('npy_raw_payload_sha256',{}).get('x.npy',row['x_sha256'])==row['x_sha256'],
                'Producer raw coefficient SHA differs')
        a=row['degree']
        C=row['target_mm']
        require(np.isfinite(a) and (C is None or (np.isfinite(C) and C>=0)),'Invalid material controls')
        source_x=v1.digest(x)
        x,transfer=source_space.apply(x,float(a))
        signature=v1.digest(x)
        if signature not in fields:
            fields[signature]=x
        requested.append(dict(name=row['name'],h_mm=h,degree=float(a),target_mm=C,identity=signature,
                source_x_sha256=source_x,source_transfer=transfer,signed_receipt_sha256=key[1],
                signed_member=row['member'],signed_npz_sha256=row['npz_sha256']))
    require(requested and len({e['name'] for e in requested})==len(requested),'Distinct named requests are required')
    keys=sorted({(v['identity'],v['h_mm']) for v in requested})
    return fields,requested,keys


def supported_group(a,tmp,catalog):
    requests=[]
    skipped=[]
    scales=[]
    sources={}
    for case in catalog['cases']:
        if case['geometry']!=a.geometry or (a.thickness and case['h_mm'] not in a.thickness):
            continue
        root=tmp/case['case']
        root.mkdir()
        sel=SimpleNamespace(base=a.base,archive=None,source=case['source'],kind=a.kind)
        path,rp,rc=archive_source(sel,root)
        require(v1.sha(path)==case['documents'][a.kind] and v1.sha(rp)==case['receipt_sha256'],
                'Original physical path or Actions receipt has changed')
        doc=json.loads(path.read_bytes())
        require([doc[k] for k in ('nr','nt','K','M','n_coeff')]==[48,128,17,5,576] and
                doc['frame_rank']==6 and doc['stationarity_gate']==v1.GATE and doc['size']==a.geometry and
                doc['h_mm']==case['h_mm'] and doc['kind']==a.kind and
                doc['raw_angles_deg']==list(np.arange(15.,180.,15.)),'Different native space or case')
        pv=doc['provenance']
        sequence=[pv[k] for k in ('input_sha256','script_sha256','parameter_sha256','settings','numpy')]
        local=v1.provenance(a.cache,())
        require(nested.signature(sequence)==doc['checkpoint_signature'] and local['input_sha256']==pv['input_sha256']
                and all(pv['script_sha256'][k]==v for k,v in local['script_sha256'].items()) and
                hashlib.sha256(inspect.getsource(v1.PathSolver).encode()).hexdigest()==
                'de57468c38ed227ee65b177529e53046560c577f1d01ab583d7ba65bc2a9f18a','Different material or coordinate gauge')
        source_root=v1.choose_root(path.parent/'states',path,doc)
        entries=v1.verified_rows(path,source_root,doc,rc)
        require(a.stop<=len(entries),'Requested ordinal lies beyond the signed branch document')
        sources[case['case']]=dict(producer=case['source'],receipt_sha256=v1.sha(rp),document_sha256=v1.sha(path),
            native_ancestry_verified=len(entries),checkpoint_signature=doc['checkpoint_signature'],C0_mm=doc['C0_mm'],
            h_mm=doc['h_mm'],scale=doc['scale'])
        scales.append(float(doc['scale']))
        for ordinal in range(a.start,a.stop):
            e=entries[ordinal]
            row=e['row']
            name=case['case']+'-'+a.kind+'-'+str(ordinal)
            # These exact native point identifiers already have actual corrected source fields.
            # Continue them with their corrected field as parent, independent of the native-only bank.
            prior=(a.geometry=='H150' and ((case['h_mm']==.6 and ((a.kind=='amplitude' and 200<=ordinal<=224) or
                        (a.kind=='cycle' and ordinal==6))) or (case['h_mm']==.1 and a.kind=='cycle' and ordinal==1)))
            if prior:
                skipped.append(dict(name=name,ordinal=ordinal,native_x_sha256=e['x_sha256'],
                                    reason='Existing source-corrected field is the appropriate parent'))
                continue
            member=e['path'].relative_to(root/'original').as_posix()
            require(rc['outputs'][member]['sha256']==e['npz_sha256'],'Original checkpoint path differs')
            requests.append(dict(name=name,case=case['case'],ordinal=ordinal,h_mm=doc['h_mm'],degree=float(row['degree']),
                branch=row['branch'],checkpoint_index=int(row['index']),target_mm=row['target_mm'],state_path=e['path'],
                member=member,receipt_path=rp,receipt_sha256=case['receipt_sha256'],npz_sha256=e['npz_sha256'],
                x_sha256=e['x_sha256'],original_parent=e['parent']))
    require(sources and len(set(scales))==1,'Choose one actual geometry scale per field bank')
    if a.thickness:
        require(set(a.thickness)=={r['h_mm'] for r in sources.values()},'Requested thickness not in this group')
    return sources,requests,skipped,scales[0]


def recover(a,stage,target,tmp):
    if not a.resume:
        return
    run,attempt,case,_,_=a.resume.split('/')
    manifest=json.loads((a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json').read_bytes())
    require(manifest['script_sha256']==v1.sha(Path(__file__)),'Different source-screen entry')
    name=stage+'/bank.json'
    if name not in manifest['outputs']:
        return
    prefix=stage+'/'
    small=[name,prefix+'first_block_validation.json','screen_progress.json']
    folder,_=spectra.fetch_members(a,a.resume,small,tmp)
    previous=json.loads((folder/'screen_progress.json').read_bytes())
    require(previous['selection_sha256']==a.selection,'Different field and geometry selection')
    pointer=json.loads((folder/name).read_bytes())
    names=small[:-1]
    for rec in pointer['shards']:
        file=Path(rec['file'])
        require(file.name==rec['file'] and file.suffix=='.npz','Invalid numeric state shard')
        names.append(prefix+file.name)
    folder,_=spectra.fetch_members(a,a.resume,names,tmp)
    target.mkdir(parents=True,exist_ok=True)
    for name in names:
        shutil.copy2(folder/name,target/Path(name).name)


def ok(row):
    return bool(row['stationarity_pass'] and row['constraint_pose_pass'] and row['min_area_ratio']>0
                and row['registration_min_eigen_mm2']>0)


def results(a,specs,low,high):
    provenance={r['name']:r for r in specs}
    checked={r['name']:r for r in high}
    counts={}
    groups={}
    for lo in low:
        hi=checked.get(lo['name'])
        source=provenance[lo['name']]
        data={k:source[k] for k in ('name','case','ordinal','degree','target_mm','h_mm','branch','checkpoint_index',
                                      'x_sha256','npz_sha256','original_parent')}
        data.update(embedded_x_sha256=lo['identity'],material_embedding_six_jet_max_relative=
                    max(lo['source_transfer']['independent_six_jet_relative']))
        state='needs_G3_equilibrium_correction'
        for tag,r in (('G3',lo),('G5',hi)):
            for k in (*v2.METRICS,'maximum_surface_abs','projected_inf','stationarity_pass','constraint_error_mm',
                      'pose_error','registration_min_eigen_mm2','C_mm','S_mm','C_reaction_N','boundary_reaction_N','torque_Nm',
                      'S_constraint_reaction_N','canonical_Ccos_reaction_N','canonical_Csin_reaction_N'):
                data[tag+'_'+k]=r.get(k) if r else None
        if hi is not None:
            cm,_=v2.compare_metrics(lo,hi)
            for name,record in cm.items():
                data[name+'_radial_relative_to_abs_G5']=record['relative_to_abs_fine']
            gross=['membrane_J','bending_J','total_J','quadrature_mid_abs']
            gaps=[cm[k]['relative_to_abs_fine'] for k in gross]
            surf=hi['maximum_surface_abs']
            surf_gap=abs(surf-lo['maximum_surface_abs'])/surf if surf else None
            data['maximum_surface_abs_radial_relative_to_abs_G5']=surf_gap
            gaps.append(surf_gap)
            if source['target_mm'] is not None:
                relevant=['C_reaction_N']
            elif hi['active_C_nonnegative'] and lo['active_C_nonnegative']:
                relevant=['boundary_reaction_N']
            else:
                relevant=['C_mm','torque_Nm','S_constraint_reaction_N']
            mechanical=[]
            changed_active=bool(lo['active_C_nonnegative'])!=bool(hi['active_C_nonnegative'])
            for k in relevant:
                a0,b0=lo[k],hi[k]
                d=abs(a0-b0)
                relative=d/abs(b0) if b0 else None
                data[k+'_radial_abs_difference']=d
                data[k+'_radial_relative_to_abs_G5']=relative
                mechanical.append((relative is not None and relative<=.02) or (a0==b0==0.))
            data['active_set_agrees']=not changed_active
            exact_zero=all(lo[k]==hi[k]==0. for k in v2.METRICS)
            state=('needs_independent_rule_equilibrium_correction' if not ok(hi) else
                   'passes_stationarity_and_source_observables_on_this_space' if not changed_active and all(mechanical) and
                   (exact_zero or all(v is not None and v<=.02 for v in gaps)) else 'source_observables_not_converged')
        elif ok(lo):
            state='awaits_independent_G5_screen'
        data['screen_status']=state
        counts[state]=counts.get(state,0)+1
        groups.setdefault(source['case'],[]).append(data)
    for case,rows in groups.items():
        path=a.out/(case+'-'+a.kind+'-screen.csv')
        keys=list(dict.fromkeys(k for row in rows for k in row))
        with path.open('w',newline='') as f:
            writer=csv.DictWriter(f,keys)
            writer.writeheader()
            writer.writerows(rows)
    return counts


def run(a,tmp):
    require(v1.sha(a.plan)==a.plan_sha,'Different signed archive catalog')
    data=json.loads(a.plan.read_bytes())
    require(data['schema']=='q151-six-original-48-material-ring-source-inputs-v1','Unknown archive catalog')
    source,specs,skipped,scale=supported_group(a,tmp,data)
    a.selection=nested.signature(dict(cases=source,kind=a.kind,start=a.start,stop=a.stop,K=a.K,
        skipped=skipped,operator=v1.sha(Path(__file__)),bank=v1.sha(Path(bank.__file__))))
    progress=dict(selection_sha256=a.selection,K=a.K,M=5,F_spacing_deg=15.,source_geometry=a.geometry,
                  kind=a.kind,original_ordinals_half_open=[a.start,a.stop],signed_originals=source,
                  excluded_already_corrected=skipped,selected=len(specs),states_evaluated_as_equilibria=0,
                  displacement_space_convergence_verified=False)
    pointer=a.out/'screen_progress.json'
    v1.save(pointer,progress)
    if not specs:
        progress['status']='all_selected_native_parents_superseded'
        v1.save(pointer,progress)
        return
    old=v1.FreeShell(a.cache,48,128,17,5,.6,scale=scale,angles=np.arange(15.,180.,15.),grid_dir=a.grid_dir)
    old._geom=v1.Q151Geometry.from_cache(a.cache)
    shell=nested.nested_shell(old,a.K) if a.K!=17 else old
    coordinate=ExactNativeMap(old,shell)
    for spec in specs:
        spec['coordinate_map']=coordinate
    solvers={}
    for h in sorted({s['h_mm'] for s in specs}):
        model=copy(shell)
        model.s=copy(shell.s)
        model._reference=model.s._last=None
        wall(model,h)
        solvers[h]=v1.PathSolver(model,SimpleNamespace(maxiter=0,stationarity=v1.GATE))
    stop_time=time.monotonic()+a.budget_minutes*60
    combined=[]
    for index,label,trial in ((0,'G3',specs),(1,'G5',None)):
        if trial is None:
            keep={r['name'] for r in combined if ok(r)}
            trial=[r for r in specs if r['name'] in keep]
        if not trial:
            progress['status']='completed'
            break
        folder=a.out/label
        recover(a,label,folder,tmp)
        rule=v1.RadialRule(shell._geom,*v1.RULES[index])
        read=bank.read_bank(shell,solvers,rule,trial,folder,stop_time,a.block_group,
                            state_reader=read_states,write_rows=False)
        progress[label]={k:v for k,v in read.items() if k not in ('rows','first_block_validation')}
        if not read['complete']:
            progress['status']='partial_'+label
            v1.save(pointer,progress)
            return
        if label=='G3':
            combined=read['rows']
            progress['status_counts']=results(a,specs,combined,[])
        else:
            progress['status_counts']=results(a,specs,combined,read['rows'])
            progress['status']='completed'
        v1.save(pointer,progress)
    progress['scope']='Screen of named original fields, on this specified spherical space and original F15 family. Failed fields require actual correction. A stationary field does not establish stability, branch selection or adjacent-space convergence.'
    v1.save(pointer,progress)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for opt in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+opt,type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--geometry',required=True,choices=('H150','D150'))
    p.add_argument('--kind',required=True,choices=('amplitude','cycle'))
    p.add_argument('--start',required=True,type=int)
    p.add_argument('--stop',required=True,type=int)
    p.add_argument('--K',type=int,required=True)
    p.add_argument('--thickness',type=float,nargs='+')
    p.add_argument('--block-group',type=int,default=8)
    p.add_argument('--budget-minutes',type=float,default=255.)
    p.add_argument('--resume')
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    a=p.parse_args()
    require(0<=a.start<a.stop and a.K>=17 and np.isfinite(a.budget_minutes) and a.budget_minutes>0,
            'Invalid ordinal range, receiving space or physical time budget')
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as scratch:
        run(a,Path(scratch))


if __name__=='__main__':
    main()
