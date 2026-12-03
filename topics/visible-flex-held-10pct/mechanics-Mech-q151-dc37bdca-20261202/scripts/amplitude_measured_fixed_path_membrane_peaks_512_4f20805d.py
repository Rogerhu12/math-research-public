"""Locate the remaining angular midsurface-peak error using only new odd azimuths of signed fixed-amplitude fields."""
import argparse
import csv
import json
from pathlib import Path
import tempfile
import time
from types import SimpleNamespace

import numpy as np
import amplitude_fixed_path_angular_source_4f20805d as previous

radial,path,require=previous.radial,previous.path,previous.require


def signed(base,name,sha):
    f=base/name
    require(radial.sha(f)==sha,'Changed signed input '+str(name))
    return json.loads(f.read_bytes())


def measure(q,u,model,chart,side,states):
    view=model.sample(chart,q,u,side)
    Xq,Xu=view.grid.y0[1:3]
    dot=lambda a,b:np.einsum('...c,...c->...',a,b)
    a,b,c=dot(Xq,Xq),dot(Xq,Xu),dot(Xu,Xu)
    cross=np.cross(Xq,Xu)
    det=dot(cross,cross)
    require(np.all(np.isfinite(det)) and det.min()>0,'Invalid material reference metric')
    for name,v in states.items():
        yq,yu=view.jets(v['x'])[1:3]
        e,f,g=(dot(yq,yq)-a)/2,(dot(yq,yu)-b)/2,(dot(yu,yu)-c)/2
        mean=(c*e-2*b*f+a*g)/(2*det)
        val=abs(mean)+np.sqrt(np.maximum(0.,mean**2-(e*g-f*f)/det))
        require(np.all(np.isfinite(val)),'Invalid midsurface strain')
        yield name,val


def peak(values,q,u,side,chart,point_type):
    iq,iu=np.unravel_index(np.argmax(values),values.shape)
    return dict(value=float(values[iq,iu]),side=int(side),chart=chart,
                q=float(q[iq]),theta_deg=float(np.rad2deg(u[iu])),material_location=point_type)


def one(a,p,tmp):
    family=signed(a.base,p['angular_plan'],p['angular_plan_sha256'])
    primary=signed(a.base,family['physical_plan'],family['physical_plan_sha256'])
    anchor=signed(a.base,primary['original_anchor_plan'],primary['original_anchor_plan_sha256'])
    _,_,model,_=path.geom.hierarchy(a,anchor)
    sumdoc=signed(a.base,p['angular_path']+'/output/angular_path_summary.json',p['angular_summary_sha256'])
    source=signed(a.base,p['angular_path']+'/output/angular_source.json',p['angular_source_sha256'])
    csvp=a.base/p['angular_path']/'output/angular_path_fields.csv'
    require(sumdoc['contract']==source['contract'] and sumdoc['fields_csv_sha256']==radial.sha(csvp)
            and source['request_sha256']==p['angular_plan_sha256'] and source['parent']==family['parent'],
            'Different preceding measured angle union')
    with csvp.open(newline='') as f:
        rows=list(csv.DictReader(f))
    targets={r['point']:r for r in rows if r['combined_stationary']=='True' and
             float(r['quadrature_mid_abs_relative_to_256'])>.02}
    require(sorted(targets)==sorted(p['measured_failing_fields']) and bool(targets),
            'Requested list must consist of the actual unresolved angular membrane peaks')
    original=family['parent'];run,att,case,_,_=original['producer'].split('/')
    manifest=signed(a.base,f'results/runs/{run}/extension-{att}-{case}/run.json',original['manifest_sha256'])
    require(manifest['source_sha']==original['revision'] and manifest['script_sha256']==original['entry_sha256']
            and manifest['solver_step']=='success','Different original positive path receipt')
    take=lambda ns:previous.fetch(a,original['producer'],sorted(set(ns)),tmp)[0]
    root=take(['source.json','path_summary.json'])
    inventory=signed(root,'path_summary.json',original['summary_sha256'])
    meta=signed(root,'source.json',original['source_sha256'])
    require(meta['contract']==inventory['contract'] and meta['parameter_sha256']==family['physical_plan_sha256'],
            'Different source shape history')
    result_names=[inventory['states'][n]['result'] for n in targets]
    take(result_names+['points/'+n+'/progress.json' for n in targets])
    data={}
    fields=[]
    for name,row in targets.items():
        tag=inventory['states'][name]
        d=signed(root,tag['result'],tag['result_sha256'])
        progress=json.loads((root/'points'/name/'progress.json').read_bytes())
        x=d['field']
        require(d['label']==name and d['scale']==model.scale and d['h_mm']==float(row['h_mm']) and d['degree']==float(row['alpha_deg'])
                and d['index']==int(row['index']) and d['source_stationarity_both'] and d['chain_source_qualified'] and
                d['material_ring_q']==model.grid.q[model.rings].tolist() and tag['result_sha256']==row['original_point_sha256']
                and progress['field']==tag['field']==x and x['x_sha256']==row['x_sha256']==p['measured_failing_fields'][name] and
                progress['contract']==d['node_contract'] and manifest['outputs'][x['member']]['sha256']==x['npz_sha256'] and
                manifest['outputs'][x['member']]['npy_raw_payload_sha256']['x.npy']==x['x_sha256'],'Changed physical field or material control')
        data[name]=dict(field=x,doc=d,progress=progress,coarse=float(row['quadrature_mid_abs_256']),
            source_stationarity_256=True,observed_128_256_relative=float(row['quadrature_mid_abs_relative_to_256']))
        fields.extend((x['member'],progress['sample_witness']['file']))
    take(fields)
    for v in data.values():
        f=v['field'];d=v['doc'];pr=v['progress']
        v['x']=path.nested.checked_x(root/f['member'],f['x_sha256'],d['node_contract'])
        path.corrector.verify_witness(SimpleNamespace(out=root),pr,model,d['control'],v['x'])
    r=radial.RadialRule(model._geom,5,128,32)
    r,_=previous.polynomial(r,model._geom,source['even_rule'])
    require(r.meta==source['even_rule'] and previous.half.half_rule(r).meta==source['odd_rule'],
            'Different actual 128/256 source nodes or Gauss weights')
    u256=np.arange(256)*2*np.pi/256
    u512=np.arange(512)*2*np.pi/512
    require(np.array_equal(u256,u512[::2]) and np.array_equal(u256[::2],r.u)
            and np.array_equal(u256[1::2],previous.half.half_rule(r).u),'Different source azimuths')
    odd=u512[1::2]
    sig=path.nested.signature(dict(plan=a.plan_sha,source=source['contract'],original_G5=r.meta,
        odd_source=radial.digest(odd),fields={n:v['field']['x_sha256'] for n,v in data.items()}))
    folder=a.out/p['label']
    folder.mkdir(exist_ok=True)
    dest=folder/'cursor.json'
    if a.resume:
        rr,aa,cc,_,_=a.resume.split('/')
        m=json.loads((a.base/f'results/runs/{rr}/extension-{aa}-{cc}/run.json').read_bytes())
        require(m['script_sha256']==radial.sha(Path(__file__)),'Different peak locator')
        rel=p['label']+'/cursor.json'
        if rel in m['outputs']:
            out,_=previous.fetch(a,a.resume,[rel],tmp)
            dest.write_bytes((out/rel).read_bytes())
    work=[]
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            q=r.axes[chart][0]
            for start in range(0,len(q),8):work.append((side,chart,q[start:start+8]))
    best={name:None for name in data}
    done=0
    if dest.is_file():
        old=json.loads(dest.read_bytes())
        require(old['contract']==sig and 0<=old['done']<=len(work) and set(old['maxima'])==set(data),
                'Different cumulative sampled peaks')
        done,best=old['done'],old['maxima']
    for side,chart,q in work[done:]:
        if time.monotonic()>=a.deadline:
            radial.save(dest,dict(contract=sig,done=done,maxima=best))
            raise TimeoutError('Saved actual odd-only G5 source peak prefix')
        for name,y in measure(q,odd,model,chart,side,data):
            v=peak(y,q,odd,side,chart,'new_odd256_on_512')
            if best[name] is None or v['value']>best[name]['value']:best[name]=v
        done+=1
        if done%16==0 or done==len(work):radial.save(dest,dict(contract=sig,done=done,maxima=best))
    require(done==len(work),'Incomplete physical peak coverage')
    trace={n:[] for n in data}
    for side in (1,-1):
        ids=model.rings[model.grid.side[model.rings]==side]
        require(len(ids)==1,'Different material ring')
        q=np.array([0.,model.grid.q[ids[0]]])
        # One 512-row angular evaluation contains all 256 old trace nodes.
        for name,y in measure(q,u512,model,'shoulder',side,data):
            for j,where in enumerate(('exact_equator','original_control_ring')):
                trace[name].append(dict(old=peak(y[j:j+1,::2],q[j:j+1],u256,side,'shoulder',where),
                    fine=peak(y[j:j+1],q[j:j+1],u512,side,'shoulder',where)))
    def compare(lo,hi):
        delta=abs(lo-hi)
        return dict(coarse=lo,fine=hi,absolute_difference=delta,relative_to_abs_fine=delta/abs(hi) if hi else None,
                    passes_2pct=bool(hi and delta<=.02*abs(hi)))
    results={}
    for n,v in data.items():
        coarse=v['coarse'];fine=max(coarse,best[n]['value'])
        t=trace[n]
        lo=max([coarse]+[j['old']['value'] for j in t]);hi=max([fine]+[j['fine']['value'] for j in t])
        results[n]=dict(field=v['field'],h_mm=v['doc']['h_mm'],actual_128_256_relative=v['observed_128_256_relative'],
            source_G5_sampled_peak=compare(coarse,fine),G5_plus_exact_traces=compare(lo,hi),
            new_odd_G5_peak_location=best[n],source_traces=t)
    radial.save(folder/'membrane_peak.json',dict(contract=sig,points=results,physical_blocks=done,
        old_full_domain_samples_reused=256,new_azimuths=256,new_energies=0,new_equilibria=0,new_Hessians=0,
        complete=True,scope='Azimuth sampling of the measured midsurface peak on the original source meridians plus equatorial and control-ring traces.'))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):p.add_argument('--'+key,required=True,type=Path)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--minutes',type=float,default=250.)
    p.add_argument('--resume')
    a=p.parse_args()
    plan=signed(a.base,a.plan,a.plan_sha)
    require(np.isfinite(a.minutes) and a.minutes>0,'Invalid elapsed-time budget')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as work:
            for group in plan['groups']:one(a,group,Path(work))
    except TimeoutError as exc:radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',type=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':main()
