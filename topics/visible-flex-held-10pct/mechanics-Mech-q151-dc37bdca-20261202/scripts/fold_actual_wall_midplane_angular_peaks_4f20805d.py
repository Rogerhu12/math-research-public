"""Read the missing 512-orbit midsurface peak angles at signed same-wall valley and saddle fields."""
import argparse
import json
from pathlib import Path
import tempfile
import time
import numpy as np
import fold_actual_wall_angular_first_variation_4f20805d as previous
from amplitude_measured_fixed_path_membrane_peaks_512_4f20805d import measure,peak
from fold_source_checkpoint_4f20805d import atomic_json
from amplitude_nested_equilibria_4f20805d import signature

radial,fold,cp,half,require=previous.radial,previous.fold,previous.cp,previous.half,previous.require

def signed(path,expected):
    require(radial.sha(path)==expected,'Wrong signed file '+str(path))
    return json.loads(path.read_bytes())


def one(a,p,tmp):
    request=signed(a.base/p['first_variation_plan'],p['first_variation_plan_sha256'])
    output=signed(a.base/p['angular_result'],p['angular_result_sha256'])
    require(request['degree']==output['angle_deg']==90 and request['K']==output['K'] and output['M']==5 and
        request['h_mm']==output['h_mm'] and output['request_sha256']==p['first_variation_plan_sha256'] and
        output['held_pair_difference']['both_registered_fields_first_order_256'],'Different preceding actual angular union')
    physical=signed(a.base/request['model_plan'],request['model_plan_sha256'])
    grid=physical['original_grid']
    require(grid==output['original_grid']==[64,128,25,5],'Different registered physical material ring')
    spec=request['actual_pair']
    mf,manifest=previous.header(a,spec)
    require(output['source_manifest']==manifest,'Physical root manifest changed')
    data={}
    names=[spec['report']]
    for spec0 in spec['states'].values():
        names+= [spec0['field'],spec0['progress']]
    root,proof=half.archive.fetch_members(a,spec['producer'],names,tmp)
    report=signed(root/spec['report'],spec['report_sha256'])
    base=fold.FreeShell(a.cache,*grid,physical['seed_h_mm'],grid_dir=a.grid_dir/'native')
    model=fold.nested_shell(base,request['K'])
    model._geom=fold.Q151Geometry.from_cache(a.cache)
    fold.wall(model,request['h_mm'])
    theta=np.deg2rad(90.)
    off,rows=model.projected_equator(theta)
    rules=[]
    for role,s0 in spec['states'].items():
        target=report['points'][role]['G5']
        require(target['npz_sha256']==s0['npz_sha256']==proof['members'][s0['field']] and
            target['state']==s0['field'] and target['x_sha256']==s0['x_sha256']==mf['outputs'][s0['field']]['npy_raw_payload_sha256']['x.npy'],
            'Wrong physical root payload')
        x,m,e=cp.load_state(root/s0['field'],s0['npz_sha256'],fold.SCHEMA,request['model_plan_sha256'])
        doc=signed(root/s0['progress'],s0['progress_sha256'])
        require(m['x_sha256']==doc['x_sha256']==s0['x_sha256']==output['points'][role]['actual_x_sha256'] and
            m['K']==request['K'] and m['M']==5 and m['h_mm']==request['h_mm'] and
            m['angle_deg']==90 and m['order']==5 and m['latest_observation']['radial_type']==role and
            np.max(abs(np.asarray(m['original_ring_q'])-model.grid.q[model.rings]))<1e-13 and
            max(abs(off+rows@x-[m['C_mm'],0.]))<1e-8 and max(abs(model.gauge@x))<1e-8,'Wrong ring, phase, amplitude or body frame')
        fold.trusted_parent(m)
        values=cp.sampled_jets(model,x)
        jet_error=[cp.max_relative(a,b) for a,b in zip(values,e['jets'],strict=True)]
        require(max(jet_error)<1e-9 and cp.max_relative(rows,e['control_rows'])<=1e-10 and cp.max_relative(model.gauge,e['gauge'])<=1e-9,
                'The signed source material jets or physical control map differ')
        point=output['points'][role]
        change=point['observable_changes']['mid_abs']
        require(point['composite256']['fixed_section_and_released_C_first_order'] and change['adjacent_2pct'] is False and
            change['relative_to_abs_256']>.02 and change['composite_256']==point['composite256']['mid_abs'],
            'Requested physical point did not have an unresolved membrane peak')
        data[role]=dict(x=x,field=dict(role=role,x_sha256=s0['x_sha256'],npz_sha256=s0['npz_sha256'],jet_relative=jet_error),
            doc=dict(h_mm=m['h_mm']),coarse=change['composite_256'],observed_128_256_relative=change['relative_to_abs_256'])
        r,_=previous.branch.polynomial(radial.RadialRule(model._geom,5,128,32),model._geom,m['axes'])
        rules.append(r)
    require(len(rules)==2 and rules[0].meta==rules[1].meta,'Two registered fields use different physical source coordinates')
    r=rules[0]
    u256=np.arange(256)*2*np.pi/256
    u512=np.arange(512)*2*np.pi/512
    require(np.array_equal(u256,u512[::2]) and np.array_equal(u256[::2],r.u) and
        np.array_equal(u256[1::2],half.half_rule(r).u),'Wrong actual source orbit')
    odd=u512[1::2]
    sig=signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),old=p['angular_result_sha256'],rule=r.meta,
        fields={n:v['field']['x_sha256'] for n,v in data.items()},new_odd_u=radial.digest(odd)))
    folder=a.out
    dest=folder/'cursor.json'
    if a.resume:
        run,att,case,_,_=a.resume.split('/')
        mf=json.loads((a.base/'results/runs'/run/('extension-'+att+'-'+case)/'run.json').read_bytes())
        require(mf['script_sha256']==radial.sha(Path(__file__)),'Different signed peak reader')
        if 'cursor.json' in mf['outputs']:
            saved,_=half.archive.fetch_members(a,a.resume,['cursor.json'],tmp)
            state=signed(saved/'cursor.json',mf['outputs']['cursor.json']['sha256'])
            require(state['contract']==sig,'Different original physical source bank')
            atomic_json(dest,state)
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
            atomic_json(dest,dict(contract=sig,done=done,maxima=best))
            raise TimeoutError('Saved actual odd-only G5 source peak prefix')
        for name,y in measure(q,odd,model,chart,side,data):
            v=peak(y,q,odd,side,chart,'new_odd256_on_512')
            if best[name] is None or v['value']>best[name]['value']:best[name]=v
        done+=1
        if done%16==0 or done==len(work):atomic_json(dest,dict(contract=sig,done=done,maxima=best))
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
    atomic_json(folder/'membrane_peak.json',dict(contract=sig,points=results,physical_blocks=done,
        old_full_domain_samples_reused=256,new_azimuths=256,new_energies=0,new_equilibria=0,new_Hessians=0,
        complete=True,scope='Azimuth sampling of the measured midsurface peak on the original source meridians plus equatorial and control-ring traces.'))



def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):parser.add_argument('--'+key,required=True,type=Path)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--minutes',type=float,default=250)
    parser.add_argument('--resume')
    a=parser.parse_args()
    p=signed(a.base/a.plan,a.plan_sha)
    require(np.isfinite(a.minutes) and a.minutes>0 and all(radial.sha(a.base/k)==h for k,h in p['source'].items()),'Different source or budget')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as root:one(a,p,Path(root))
    except TimeoutError as exc:
        atomic_json(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))


if __name__=='__main__':
    main()
