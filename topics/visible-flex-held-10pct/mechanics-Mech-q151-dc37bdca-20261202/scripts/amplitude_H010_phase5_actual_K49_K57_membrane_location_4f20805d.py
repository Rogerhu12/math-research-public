"""Locate the membrane-energy and peak-strain changes between the archived H010 5-degree K49/K57 fields."""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
import tempfile
import time

import numpy as np

import amplitude_K57_recovered_or_zero_tail_carrier_4f20805d as solved
import amplitude_G5_meridian_profiles_4f20805d as profiles
import amplitude_real_L1_L2_distribution_4f20805d as material
import amplitude_full90_L2_L3_global_surface_peaks_4f20805d as traces

radial,nested,require=solved.radial,solved.nested,solved.require
LEVELS=('K49','K57','absolute_pointwise_difference')
METRICS=('middle','both_faces','exterior','interior')


def signed_json(base,path,sha):
    path=base/path
    require(radial.sha(path)==sha,'Changed source document: '+str(path))
    return json.loads(path.read_bytes())


def source_rules(model,seal,state,contract):
    """Select a Gauss layout by the original field-and-rule signature before evaluating either field."""
    default=[radial.RadialRule(model._geom,k,256,c) for k,_,c in radial.RULES]
    proof=lambda rule:nested.signature(dict(state=state,rule=rule.meta,contract=contract))
    attempts={}
    for mode in solved.chart.modes():
        if mode=='current':
            trial=default
        else:
            # Recover only the small order-3/5 Legendre nodes and weights under this kernel.
            code=("import numpy as n,json; print(json.dumps({str(k):[v.tolist() for v in "
                  "n.polynomial.legendre.leggauss(k)] for k in (3,5)}))")
            env=dict(os.environ,OPENBLAS_CORETYPE=mode,OPENBLAS_NUM_THREADS='1')
            child=subprocess.run([sys.executable,'-c',code],capture_output=True,text=True,env=env,timeout=30)
            if child.returncode:
                attempts[mode]=dict(returncode=child.returncode)
                continue
            pairs=json.loads(child.stdout)
            def gauss(edges,order):
                t,w=np.asarray(pairs[str(order)])
                widths=np.diff(edges)
                require(np.all(widths>0),'Non-positive original source span')
                return ((edges[:-1,None]+widths[:,None]*(1+t)/2).ravel(),(widths[:,None]*w/2).ravel())
            init=solved.chart.bound(radial.RadialRule.__init__,gauss=gauss)
            trial=[]
            for k,_,c in radial.RULES:
                rule=object.__new__(radial.RadialRule)
                init(rule,model._geom,k,256,c)
                trial.append(rule)
        signature=proof(trial[1])
        attempts[mode]=signature
        if signature==seal['contract']:
            return trial,dict(selected_mode=mode,K57_original_G5_signature=signature,tried=attempts)
    raise ValueError('Cannot reproduce original G5/q/weights for K57: '+str(attempts))


def restore_fields(a,plan,tmp):
    receipt=signed_json(a.base,plan['K57_receipt'],plan['K57_receipt_sha256'])
    source=receipt['producer']
    require(source['revision']==plan['producer_revision'] and source['archive_sha256']==plan['K57_zip_sha256'],
            'Wrong original K57 source or binary')
    spec='/'.join(str(v) for v in (source['run'],1,source['case'],source['artifact'],source['archive_sha256']))
    names={'K57_result.json':source['result_sha256'],
           receipt['actual_chart_file']:receipt['chart_sha256'],
           'physical_phase_chart/selected.json':plan['selection_sha256'],
           receipt['source_K57_correction']['member']:receipt['source_K57_correction']['npz_sha256']}
    folder,proof=solved.spectra.fetch_members(a,spec,list(names),tmp)
    require(proof['receipt_sha256']==source['manifest_sha256'] and proof['members']==names,
            'Changed original K57 field, source chart or job manifest')
    doc=json.loads((folder/'K57_result.json').read_bytes())
    selection=json.loads((folder/'physical_phase_chart/selected.json').read_bytes())
    require(doc['reported_K49_and_K57_share_actual_direct_parent'] and doc['original_native_samples_exact']
            and doc['source_stationarity_all_three'] and selection['signed_K49_phase_chart_exact'],
            'Need the two physical fields in the original phase chart')
    actual=signed_json(a.base,plan['K57_plan'],plan['K57_plan_sha256'])
    x49,d49,carrier,origin=solved.original(a,actual,tmp)
    x57=nested.checked_x(folder/receipt['source_K57_correction']['member'],
                         doc['correction']['x_sha256'],doc['contract'])
    require(origin==doc['parent'] and doc['seed_x_sha256']==radial.digest(x49) and
            doc['correction']==receipt['source_K57_correction'],'Broken direct K49 to K57 parent link')
    base=radial.FreeShell(a.cache,48,128,41,5,.1,angles=solved.previous.phase_angles(3.75),grid_dir=a.grid_dir)
    base._geom=radial.Q151Geometry.from_cache(a.cache)
    seals=[]
    for record in plan['signed_G5_progress']:
        ptr=signed_json(a.base,record['path'],record['sha256'])
        require(ptr['completed_chunks']==ptr['total_chunks']==278,'Original physical source sweep was incomplete')
        seals.append(ptr)
    rules,layout=source_rules(base,seals[1],radial.digest(x57),doc['contract'])
    for field,stored,pointer in zip((x49,x57),(d49,doc),seals,strict=True):
        sig=nested.signature(dict(state=radial.digest(field),rule=rules[1].meta,contract=stored['contract']))
        layout['K'+str(stored['target_K'])+'_original_grid_exact']=bool(sig==pointer['contract'])
    # A K49 field can be sampled on the actual K57 grid even when its own historical
    # weights have different floating bytes. Its own signed G5 scalars must still replay.
    layout['pointwise_comparison_grid']='exact registered K57/G5/256 for both physical fields'
    family,representation=solved.chart.apply(base,rules,tmp/'actual_phase_chart',folder/receipt['actual_chart_file'],selection)
    require(representation['change_of_coordinates_sha256']==receipt['transform_sha256'] and
            representation['frequency_mask_sha256_complex']==receipt['raw_frequency_mask_sha256'] and
            base.grid.q[base.rings].tolist()==carrier['native_ring_q'],'Changed physical phase chart or rings')
    old=nested.nested_shell(family,49)
    old.parent=nested.nested_shell(base,49)
    target=nested.nested_shell(old,57)
    target.parent=nested.nested_shell(base,57)
    ids=solved.cp.indices_for_parent(target,49)
    y=np.zeros(target.size)
    y[ids]=x49
    require(len(x49)==len(ids)==1716 and len(x57)==target.size==1980 and
            np.array_equal(y[ids],x49) and not np.any(np.delete(y,ids)) and
            all(b is c for b,c in zip(old.basis.extra,target.basis.extra,strict=True)),
            'Nonzero phase directions or native coordinates lost')
    table=target.material_table
    solved.parent49.register_transfer_probes(table)
    errs=[solved.cp.max_relative(u,v) for u,v in zip(solved.cp.sampled_jets(old,x49),solved.cp.sampled_jets(target,y),strict=True)]
    off,rows=target.projected_equator(np.deg2rad(5.))
    require(max(errs)<=1e-9,'Six physical jet embedding changed')
    for v,d in ((y,d49),(x57,doc)):
        require(max(abs(off+rows@v-[d['G5']['C_mm'],d['G5']['S_mm']]))<=1e-8 and
                max(abs(target.gauge@v))<=1e-8,'Changed actual harmonic or body frame')
    # Append a witness after the official native/G3/G5 groups. Ring rows are already native.
    for side in (1,-1):
        ids_side=target.rings[target.grid.side[target.rings]==side]
        require(len(ids_side)==1 and ('shoulder',side,float(target.grid.q[ids_side[0]])) in table.lookup,
                'Unknown original material ring')
        if ('shoulder',side,0.) not in table.lookup:
            group=1+max(k[2] for k in table.batches if k[:2]==('shoulder',side))
            key=('shoulder',side,group)
            table.batches[key]=np.array([0.])
            table.lookup['shoulder',side,0.]=(key,0)
    native_ok={k:v['original_sha256']==carrier['rebuilt_native_source'][k]['original_sha256'] for k,v in table.native_proof.items()}
    require(len(native_ok)==4 and all(native_ok.values()),'Original four material-chart payloads could not be recovered')
    require(table.axis_proof==doc['source_carrier_representation']['exact_material_q_groups'],
            'Original natural and G3/G5 material registration batches could not be recovered')
    common=dict(K49=origin,K57=proof,K49_x_sha256=radial.digest(x49),K57_x_sha256=radial.digest(x57),
                embedded_K49_x_sha256=radial.digest(y),K49_native_indices_sha256=radial.digest(ids),
                six_material_jet_relative=errs,actual_phase_chart=representation['change_of_coordinates_sha256'],
                numerical_source_layout=layout,native_chart_bytes_match_original=native_ok,
                actual_registration=table.axis_proof,signed_registration=doc['source_carrier_representation']['exact_material_q_groups'])
    return target,[y,x57],[d49['G5'],doc['G5']],rules[1],common


def source_panels(model,rule):
    cuts={'shoulder':np.asarray(model._geom.data['knots']),'cap':np.linspace(0.,material.R,33)}
    panels=[]
    blocks=[]
    for side in (1,-1):
        for chart,edges in cuts.items():
            start=len(panels)
            panels.extend((side,chart,float(left),float(right)) for left,right in zip(edges[:-1],edges[1:],strict=True))
            q,w,u,_=rule.integration(chart,side)
            local=np.searchsorted(edges,q,side='right')-1
            require(np.all((local>=0)&(local<len(edges)-1)),'Unallocated Gauss rows')
            size=max(1,2048//len(u))
            for pos in range(0,len(q),size):
                part=slice(pos,pos+size)
                blocks.append((side,chart,part,start+local[part]))
    return panels,blocks


def integrate(a,model,xs,rule,panels,blocks,sig,tmp):
    archive=a.out/'source_panels.npz'
    if a.resume:
        run,att,case,_,_=a.resume.split('/')
        mf=json.loads((a.base/'results/runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
        require(mf['script_sha256']==radial.sha(Path(__file__)),'Different locator source on resume')
        if archive.name in mf['outputs']:
            folder,_=solved.spectra.fetch_members(a,a.resume,[archive.name],tmp)
            archive.write_bytes((folder/archive.name).read_bytes())
    en=np.zeros((4,2,len(panels)))
    peak=np.zeros((12,len(panels)))
    qq=np.zeros_like(peak)
    uu=np.zeros_like(peak)
    done=0
    arrays=dict(energy=en,peak=peak,q=qq,u=uu)
    if archive.exists():
        with np.load(archive,allow_pickle=False) as z:
            done=int(z['done'])
            require(str(z['contract'])==sig and 0<=done<=len(blocks),'Different fields or numerical source layout')
            for k,v in arrays.items():
                require(z[k].shape==v.shape and np.isfinite(z[k]).all(),'Invalid panel accumulator')
                v[:]=z[k]
    def save():
        profiles.save_npz(archive,contract=sig,done=done,**arrays)
    for side,chart,part,ids in blocks[done:]:
        if time.monotonic()>=a.deadline:
            save()
            raise TimeoutError('Readout stopped at a completed material block')
        sliced=solved.finish.ChartBlock(rule,chart,side,part)
        (block,_,sign),=radial.SplitQuadrature(model,sliced,False).blocks()
        q,_,u,_=sliced.integration(chart,side)
        (p0,e0),(p1,e1)=(material.local_values(block,block.jets(x),sign) for x in xs)
        difference=e1-e0
        for i,v in enumerate((e0,e1,np.maximum(difference,0.),np.minimum(difference,0.))):
            for k,density in enumerate(v):
                np.add.at(en[i,k],ids,density.sum(axis=1))
        material.record_peaks(np.concatenate((p0,p1,abs(p1-p0))),ids,q,u,peak,qq,uu)
        done+=1
        if done%16==0 or done==len(blocks):save()
    require(done==len(blocks),'Incomplete physical meridian coverage')
    return en,peak,qq,uu,archive


def compact(model,xs,records,rule,panels,arrays):
    en,peak,qq,uu,archive=arrays
    def location(i):
        side,chart,left,right=panels[i]
        return dict(side=side,chart=chart,q_span=[left,right])
    replays={}
    hits={}
    for j,level in enumerate(LEVELS):
        hits[level]={}
        for k,measure in enumerate(METRICS):
            row=4*j+k
            i=int(np.argmax(peak[row]))
            hits[level][measure]=dict(**location(i),q=float(qq[row,i]),azimuth_deg=float(np.rad2deg(uu[row,i])),value=float(peak[row,i]))
        if j==2:continue
        old=records[j]
        observed=[*en[j].sum(axis=1),*peak[4*j:4*j+4].max(axis=1)]
        expected=[old['membrane_J'],old['bending_J'],old['quadrature_mid_abs'],
                  max(old['quadrature_exterior_abs'],old['quadrature_interior_abs']),old['quadrature_exterior_abs'],old['quadrature_interior_abs']]
        relative=np.abs(np.asarray(observed)-expected)/np.maximum(np.abs(expected),1e-30)
        require(np.max(relative)<=1e-8,'Observed G5 energy or strain did not reproduce signed state')
        replays[level]=dict(values=list(observed),relative_errors=relative.tolist())
    areas={}
    for k,component in enumerate(('membrane','bending')):
        require(max(abs(en[1,k]-en[0,k]-en[2,k]-en[3,k]))<1e-14,'Signed energy change failed to close')
        mag=en[2,k]-en[3,k]
        recs=[]
        for ch in ('shoulder','cap'):
            ids=np.array([i for i,panel in enumerate(panels) if panel[1]==ch])
            by_end=np.array([panels[i][3] for i in ids])
            ends,inverse=np.unique(by_end,return_inverse=True)
            mass=np.bincount(inverse,weights=mag[ids],minlength=len(ends))
            cdf=mass.cumsum()
            limits={str(n):float(ends[min(np.searchsorted(cdf,n*cdf[-1]/100),len(ends)-1)])
                    for n in (50,80,90,95)} if cdf[-1]>0 else {}
            recs.append(dict(chart=ch,positive_J=float(en[2,k,ids].sum()),negative_J=float(en[3,k,ids].sum()),
                             fraction_absolute_change=float(mag[ids].sum()/mag.sum()) if mag.sum()>0 else None,
                             q_through_percent_of_own_absolute_energy_change=limits))
        areas[component]=dict(by_chart=recs,largest_absolute_pointwise_change_panels=[
            dict(**location(int(i)),positive_J=float(en[2,k,i]),negative_J=float(en[3,k,i]),
                 fraction_of_absolute_change=float(mag[i]/mag.sum()) if mag.sum()>0 else None)
            for i in np.argsort(-mag)[:8]])
    trace=[]
    for side in (1,-1):
        ring=model.grid.q[model.rings[model.grid.side[model.rings]==side]][0]
        qs=np.array([0.,ring])
        for nt in (256,512):
            u=np.arange(nt)*2*np.pi/nt
            vals=traces.sample(model,xs,'shoulder',qs,u,side)
            for j,q in enumerate(qs):
                entry=dict(side=side,q=float(q),location=('equator','original_material_ring')[j],nt=nt)
                quantities={}
                for level,(v,_) in zip(LEVELS[:2],vals,strict=True):
                    quantities[level]={}
                    for k,array in v.items():
                        i=int(np.argmax(array[j]))
                        quantities[level][k]=dict(value=float(array[j,i]),azimuth_deg=float(np.rad2deg(u[i])))
                trace.append(dict(**entry,quantities=quantities))
    return dict(G5_replays=replays,G5_absolute_peak_locations=hits,energy_redistribution=areas,
                exact_shoulder_traces=trace,panel_file=archive.name,panel_npz_sha256=radial.sha(archive),
                panel_axis_order=['positive_shoulder','positive_cap','negative_shoulder','negative_cap'],
                accumulated_energy_order=['K49','K57','positive_pointwise_K57_minus_K49','negative_pointwise_K57_minus_K49'],
                G5_observable_order=['membrane_J','bending_J',*METRICS])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--minutes',type=float,default=260.)
    p.add_argument('--resume')
    a=p.parse_args()
    plan=signed_json(a.base,a.plan,a.plan_sha)
    require(all(radial.sha(a.base/name)==h for name,h in plan['sources'].items()),'Different phase or panel operator')
    a.out.mkdir(exist_ok=True,parents=True)
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    require(np.isfinite(a.minutes) and a.minutes>0,'Invalid time budget')
    a.deadline=time.monotonic()+a.minutes*60
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as td:
            tmp=Path(td)
            model,xs,records,rule,provenance=restore_fields(a,plan,tmp)
            panels,blocks=source_panels(model,rule)
            sig=nested.signature(dict(request=a.plan_sha,fields=[radial.digest(x) for x in xs],source=rule.meta,
                                      numerical_q=provenance['actual_registration']))
            arrays=integrate(a,model,xs,rule,panels,blocks,sig,tmp)
            result=compact(model,xs,records,rule,panels,arrays)
            result.update(contract=sig,complete=True,actual_sources=provenance,source_G5=rule.meta,
                          material_blocks=len(blocks),source_panels=len(panels),new_equilibria=0,new_Hessians=0,
                          scope='Two frozen physical fields. Sampled strain locations and direct energy redistribution guide the next meridian refinement.')
            radial.save(a.out/'H010_membrane_location.json',result)
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',type=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':main()
