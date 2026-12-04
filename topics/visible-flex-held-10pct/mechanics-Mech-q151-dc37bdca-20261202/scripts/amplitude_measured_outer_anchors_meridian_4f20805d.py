"""Locate the L2 to L3 energy and strain changes of four measured H150 fields."""
import argparse
from collections import defaultdict
from pathlib import Path
from types import SimpleNamespace
import json
import tempfile
import time

import numpy as np

import amplitude_actual_L3_thickness_anchor_source_orbits_4f20805d as orbits
import amplitude_real_L1_L2_distribution_4f20805d as panels
import amplitude_full90_L2_L3_global_surface_peaks_4f20805d as surfaces
from q151_ritz import E, NU, R, forms

original, paths, radial, nested = orbits.original, orbits.paths, orbits.radial, orbits.nested
signed, require = orbits.signed, orbits.require
OBS = ('membrane_J','bending_J','quadrature_mid_abs','maximum_surface_abs',
       'quadrature_exterior_abs','quadrature_interior_abs')
LEVELS = ('L2','L3','pointwise_absolute_difference')
HALVES = ('even128','odd128')


def run_folder(a, producer):
    run, attempt, case, _, _ = producer.split('/')
    return a.base/'results'/'runs'/run/('extension-'+attempt+'-'+case)


def authenticate(a, producer, manifest_sha):
    folder = run_folder(a, producer)
    manifest = signed(folder,'run.json',manifest_sha)
    require(manifest['solver_step']=='success' and manifest['case']==producer.split('/')[2]
            and str(manifest['run_id'])==producer.split('/')[0], 'Different measured producer')
    return folder/'output', manifest['outputs']


def get_point(a, label, folder, members, name, point_sha, entry):
    doc = signed(folder,name,point_sha)
    state_name = 'points/'+label+'/progress.json'
    state = signed(folder,state_name,members[state_name]['sha256'])
    field = doc['field']
    witness = state['sample_witness']
    require(doc['label']==label and field==entry==state['field']
            and members[name]['sha256']==point_sha and members[field['member']]['sha256']==field['npz_sha256']
            and members[field['member']]['npy_raw_payload_sha256']['x.npy']==witness['x_sha256']==field['x_sha256']
            and members[witness['file']]['sha256']==witness['sha256'], 'Wrong physical state or witness')
    return doc, state


def couples(a, request, tmp):
    plan = signed(a.base,*request['angular_request'])
    physics = signed(a.base,*plan['physical_plan'])
    folder, members = authenticate(a,plan['producer'],plan['manifest_sha256'])
    def read(n):
        return signed(folder,n,members[n]['sha256'])
    source, metric, summary = (read(n) for n in ('source.json','physical_metric.json','anchor_results.json'))
    model, rules, _ = orbits.geometry(a,plan,source,metric)
    actual = signed(a.base,*request['angular_result'])
    require(actual['field_count']==12 and actual['stationary_256_count']==12 and
            actual['source_size']==plan['size']=='H150' and summary['contract']==source['contract'] and
            all(radial.sha(a.base/n)==d for n,d in plan['operators'].items()),'Wrong H150 L3 material measurement')
    ancestors = {v['producer']:v for v in physics['producers']}
    archives={plan['producer']:plan['manifest_sha256']}
    records, files = {}, defaultdict(set)
    for name in request['labels']:
        entry = summary['source_assessments'][name]
        orig = source['actual_parents'][name]
        f3 = summary['G3_states'][name]['field']
        d3, st3 = get_point(a,name,folder,members,entry['path'],entry['sha256'],f3)
        parent = d3['actual_L2_parent']
        prod2=parent['producer']
        anc=ancestors[prod2]
        archives[prod2]=anc['manifest_sha256']
        prefix2, members2=authenticate(a,prod2,archives[prod2])
        d2, st2=get_point(a,name,prefix2,members2,parent['document'],parent['document_sha256'],parent['previous_field'])
        angular=actual['states'][name]
        require(d3['source_stationary_both'] and d2['source_stationarity_both'] and entry['source_both']
                and orig['source']==parent and d3['h_mm']==orig['h']==d2['h_mm']
                and d3['row']==orig['row']==d2['control'] and d3['material_ring_q']==d2['material_ring_q']==source['material_ring_q']
                and st3['contract']==d3['contract'] and st2['contract']==parent['parent_node_contract']==d2['node_contract']
                and angular['x_sha256']==f3['x_sha256'] and angular['state_receipt_sha256']==entry['sha256']
                and angular['combined_256_stationary'] and angular['old_128_stationary'], 'Mixed controls, fields or source levels')
        files[plan['producer']].update([f3['member'],st3['sample_witness']['file']])
        files[prod2].update([d2['field']['member'],st2['sample_witness']['file']])
        records[name]=dict(h=d3['h_mm'],row=d3['row'],prod=(prod2,plan['producer']),state=(st2,st3),
                           docs=(d2,d3),angular=angular,point_sha=(parent['document_sha256'],entry['sha256']))
    dirs = {}
    for producer, names in files.items():
        dirs[producer], proof = original.spectra.fetch_members(a,producer,sorted(names),tmp)
        require(proof['receipt_sha256']==archives[producer], 'Archive manifest differs')
    for v in records.values():
        xs=[]
        for copy, prod, st, doc in zip((model.parent,model),v['prod'],v['state'],v['docs'],strict=True):
            f=doc['field']
            x=nested.checked_x(dirs[prod]/f['member'],f['x_sha256'],st['contract'])
            paths.corrector.verify_witness(SimpleNamespace(out=dirs[prod]),st,copy,v['row'],x)
            xs.append(x)
        y, transfer = original.local.mer.embed(model,xs[0],v['row']['degree'])
        require(radial.digest(y)==source['actual_parents'][v['docs'][1]['label']]['embedded'],'Wrong L2 physical embedding')
        v.update(xs=(y,xs[1]),transfer=transfer)
    return model, rules[1], records, source


def panel_grid(model):
    edges = dict(shoulder=np.asarray(model._geom.data['knots']),cap=np.linspace(0.,R,33))
    chart,side,lo,hi=[],[],[],[]
    offsets={}
    for s in (1,-1):
        for ch,e in edges.items():
            offsets[ch,s]=len(lo)
            chart.extend([ch]*(len(e)-1))
            side.extend([s]*(len(e)-1))
            lo.extend(e[:-1])
            hi.extend(e[1:])
    return edges, offsets, tuple(map(np.asarray,(chart,side,lo,hi)))


def distribution(a, model, records, rules, sig, layout):
    edges,offsets,(_,_,lo,_)=layout
    nc,npanel=len(records),len(lo)
    # Two real fields, plus positive and negative pointwise energy changes.
    en=np.zeros((2,nc,4,2,npanel))
    pk=np.zeros((2,nc,12,npanel))
    qhit=np.zeros_like(pk)
    uhit=np.zeros_like(pk)
    target=a.out/'source_panel_fields.npz'
    count=0
    if a.resume:
        folder=run_folder(a,a.resume)
        m=json.loads((folder/'run.json').read_bytes())
        require(m['script_sha256']==radial.sha(Path(__file__)), 'Different diagnostic prefix')
        data,_=original.spectra.fetch_members(a,a.resume,[target.name],a.tmp)
        target.write_bytes((data/target.name).read_bytes())
    if target.is_file():
        with np.load(target,allow_pickle=False) as z:
            require(str(z['contract'])==sig,'Different material fields or orbit layout')
            count=int(z['count'])
            for arr,k in ((en,'energy'),(pk,'peak'),(qhit,'q'),(uhit,'u')):
                val=z[k]
                require(arr.shape==val.shape and np.all(np.isfinite(val)), 'Invalid panel prefix')
                arr[:]=val
    require(0<=count<=1112, 'Invalid block cursor')
    def save():
        panels.profiles.save_npz(target,contract=sig,count=count,energy=en,peak=pk,q=qhit,u=uhit)
    for half,rule in enumerate(rules):
        skipped=min(556,max(0,count-556*half))
        if skipped==556:
            continue
        remaining=panels.RemainingRule(rule,skipped)
        for block,_,sign in radial.SplitQuadrature(model,remaining,False).blocks():
            g=block.grid
            chart='shoulder' if g.dq[0]<0 else 'cap'
            side=int(g.side[0])
            index=np.searchsorted(edges[chart],g.q,side='right')-1
            require(np.all((index>=0)&(index<len(edges[chart])-1)), 'Material point outside its chart')
            index+=offsets[chart,side]
            for j,v in enumerate(records.values()):
                block.h=v['h']
                block.Cm=E*block.h/(2*(1-NU**2))
                block.Cb=E*block.h**3/(24*(1-NU**2))
                p0,e0=panels.local_values(block,block.jets(v['xs'][0]),sign)
                p1,e1=panels.local_values(block,block.jets(v['xs'][1]),sign)
                delta=e1-e0
                for k,values in enumerate((e0,e1,np.maximum(0.,delta),np.minimum(0.,delta))):
                    for component,rows in enumerate(values.sum(axis=2)):
                        np.add.at(en[half,j,k,component],index,rows)
                panels.record_peaks(np.concatenate((p0,p1,abs(p1-p0))),index,g.q,g.u,
                                     pk[half,j],qhit[half,j],uhit[half,j])
            count+=1
            expired=time.monotonic()>=a.deadline
            if count%32==0 or count in (556,1112) or expired:
                save()
                if expired and count<1112:
                    raise TimeoutError('Saved full measured meridian prefix')
        require(count==(half+1)*556,'Incomplete G5 material coverage')
    return en,pk,qhit,uhit,target


def location(values, qhit, uhit, layout):
    chart,side,lo,hi=layout[2]
    i=int(np.argmax(values))
    return dict(value=float(values[i]),chart=str(chart[i]),side=int(side[i]),
                panel_q=[float(lo[i]),float(hi[i])],q=float(qhit[i]),
                azimuth_deg=float(np.rad2deg(uhit[i])))


def traces(model, record):
    """Evaluate both true equator traces and the two material control rings."""
    angles=np.arange(256)*2*np.pi/256
    out=[]
    for side in (1,-1):
        ring=model.rings[model.grid.side[model.rings]==side]
        require(len(ring)==1,'Expected one physical control ring per hemisphere')
        ringq=float(model.grid.q[ring[0]])
        qs=np.array([0.,ringq])
        view=model.sample('shoulder',qs,angles,side)
        aa,bb,_,jac=forms(view.grid.y0)
        require(np.min(jac)>0,'Singular reference shoulder trace')
        for label,x in zip(LEVELS[:2],record['xs'],strict=True):
            peaks,_=surfaces.data_for(view,x,-side,(np.asarray(aa),np.asarray(bb)),record['h'])
            for i,q in enumerate(qs):
                data={}
                for key,value in peaks.items():
                    j=int(np.argmax(value[i]))
                    data[key]=dict(value=float(value[i,j]),azimuth_deg=float(np.rad2deg(angles[j])))
                out.append(dict(side=side,q=float(q),trace=('equator','control_ring')[i],level=label,peaks=data))
    return out


def replay(values,wanted):
    actual=np.array(values)
    reference=np.array(wanted)
    require(np.all(np.isfinite(actual)) and np.all(abs(actual-reference)<=1e-14+1e-8*abs(reference)),
            'Per-panel observations do not reproduce the previous physical measurement')
    return dict(replayed=actual.tolist(),signed=reference.tolist(),absolute_difference=abs(actual-reference).tolist())


def describe(model, records, data, rules, layout, sig, nominal_bands):
    en,pk,qs,us,raw=data
    chart,side,lo,hi=layout[2]
    boundary=layout[0]['shoulder']
    band_ends=np.array([boundary[np.argmin(abs(boundary-target))] for band in nominal_bands for target in band])
    region=np.full(len(chart),-1)
    for i,(left,right) in enumerate(zip(band_ends[::2],band_ends[1::2],strict=True)):
        region[(chart=='shoulder')&(lo>=left)&(hi<=right)]=i
    region[(chart=='shoulder')&(region==-1)]=2
    region[chart=='cap']=3
    require(np.all(region>=0),'Incomplete support regions')
    items={}
    for j,(name,v) in enumerate(records.items()):
        ee=.5*(en[0,j]+en[1,j])
        peak=np.max(pk[:,j],axis=0)
        use_odd=pk[1,j]>pk[0,j]
        pq=np.where(use_odd,qs[1,j],qs[0,j])
        pu=np.where(use_odd,us[1,j],us[0,j])
        checks={}
        for lev,(doc,level) in enumerate(zip(v['docs'],LEVELS[:2],strict=True)):
            rec=doc['G5' if lev==0 else 'L3_G5']
            values=[*en[0,j,lev].sum(axis=1),*pk[0,j,4*lev:4*lev+4].max(axis=1)]
            checks[level+'_original_128']=replay(values,[rec[k] for k in OBS])
        actual=[*ee[1].sum(axis=1),*peak[4:8].max(axis=1)]
        checks['L3_combined_256']=replay(actual,[v['angular']['source_comparison'][k]['fine'] for k in OBS])
        amount=ee[2]-ee[3]
        require(np.allclose(ee[1]-ee[0],ee[2]+ee[3],rtol=2e-9,atol=1e-16),'Signed panel energies do not close')
        absolute=amount.sum(axis=1)
        fractions={}
        for index in range(4):
            cut=region==index
            c=ee[:,:,cut].sum(axis=2)
            fractions[('baseline_band_1','baseline_band_2','remaining_shoulder','cap')[index]]={
                k:dict(L2_J=float(c[0,i]),L3_J=float(c[1,i]),positive_J=float(c[2,i]),
                       negative_J=float(c[3,i]),absolute_change_fraction=float((c[2,i]-c[3,i])/absolute[i])
                       if absolute[i] else None) for i,k in enumerate(('membrane','bending'))}
        maxima={level:{k:location(peak[t*4+i],pq[t*4+i],pu[t*4+i],layout)
                       for i,k in enumerate(panels.SURF)} for t,level in enumerate(LEVELS)}
        shoulder=chart=='shoulder'
        nq=len(boundary)-1
        require(np.count_nonzero(shoulder)==2*nq and np.array_equal(hi[shoulder][:nq],hi[shoulder][nq:]),
                'Shoulder panel order differs across sides')
        cumulative={}
        dominant={}
        for i,k in enumerate(('membrane','bending')):
            along=amount[i,shoulder].reshape(2,nq).sum(axis=0).cumsum()
            cumulative[k]={str(fr):float(boundary[1+min(int(np.searchsorted(along,fr*along[-1])),nq-1)])
                           if along[-1]>0 else None for fr in (.1,.5,.9,.95)}
            dominant[k]=[dict(chart=str(chart[p]),side=int(side[p]),q_span=[float(lo[p]),float(hi[p])],
                    absolute_J=float(amount[i,p]),signed_J=float(ee[1,i,p]-ee[0,i,p]))
                    for p in np.argsort(amount[i])[-1:-7:-1]]
        items[name]=dict(h_mm=v['h'],control=v['row'],actual_C_mm=[d[key]['C_mm'] for d,key in zip(v['docs'],('G5','L3_G5'))],
                 original_producers=list(v['prod']),point_sha256=list(v['point_sha']),
                 x_sha256=[d['field']['x_sha256'] for d in v['docs']],embedded_x_sha256=v['transfer']['embedded_x_sha256'],
                 source_replays=checks,integrated_256={level:ee[t].sum(axis=1).tolist() for t,level in enumerate(LEVELS[:2])},
                 sampled_peak_256=maxima,exact_material_traces_256=traces(model,v),partition=fractions,
                 shoulder_cumulative_fraction_to_q=cumulative,largest_pointwise_energy_redistribution_panels=dominant)
    return dict(contract=sig,source_rules=[q.meta for q in rules],coverage_per_half=556,
        read_only=True,new_equilibria=0,new_tangents=0,original_scalar_replay_order=OBS,
        energy_unit='J',baseline_h060_nominal_q=nominal_bands,partition_edges_on_source_knots=band_ends.tolist(),
        panel_archive=dict(member=raw.name,sha256=radial.sha(raw),bytes=raw.stat().st_size,
           half_order=HALVES,field_order=list(records),energy_components=('membrane','bending'),
           energy_field_order=('L2','L3','positive_L3_minus_L2','negative_L3_minus_L2'),
           peak_levels=LEVELS,peak_components=panels.SURF,
           panel_order=['plus_shoulder','plus_cap','minus_shoulder','minus_cap']),
        cases=items,scope='The per-panel energies compare two actual stationary fields at the same thickness and control. The two free-amplitude wells may have different C. Source-panel locations and fractions describe the observed change; they do not estimate unmeasured displacement-space error.')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--minutes',type=float,default=250.)
    p.add_argument('--resume')
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=p.parse_args()
    request=signed(a.base,str(a.plan),a.plan_sha)
    require(all(radial.sha(a.base/k)==v for k,v in request['sources'].items()),'Different panel or geometry code')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+a.minutes*60
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            a.tmp=Path(tmp)
            model,even,records,source=couples(a,request,a.tmp)
            odd=orbits.angles.half.half_rule(even)
            sig=nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),even=even.meta,odd=odd.meta,
                source=source['contract'],fields={k:[d['field']['x_sha256'] for d in v['docs']] for k,v in records.items()}))
            layout=panel_grid(model)
            arrays=distribution(a,model,records,(even,odd),sig,layout)
            allocation=signed(a.base,*request['comparison_bands'])
            report=describe(model,records,arrays,(even,odd),layout,sig,allocation['local_peak_read_bands'])
            orbits.anchors.write(a.out/'outer_anchor_distributions.json',report)
    except TimeoutError as exc:
        orbits.anchors.write(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        orbits.anchors.write(a.out/'incomplete.json',dict(status='failed',reason=str(exc),exception=type(exc).__name__))
        raise


if __name__=='__main__':
    main()
