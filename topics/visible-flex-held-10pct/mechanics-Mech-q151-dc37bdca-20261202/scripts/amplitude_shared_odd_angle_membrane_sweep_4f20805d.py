"""Scan the new odd 256 material angles across signed G5 source meridians for selected fields."""
import json
from pathlib import Path
import time
import numpy as np

import amplitude_fixed_path_angular_source_4f20805d as previous
from amplitude_measured_fixed_path_membrane_peaks_512_4f20805d import measure, peak

radial, path, require = previous.radial, previous.path, previous.require


def scan(a, label, model, r, data, source_contract, tmp):
    u256=np.arange(256)*2*np.pi/256
    u512=np.arange(512)*2*np.pi/512
    require(np.array_equal(u256,u512[::2]) and np.array_equal(u256[::2],r.u)
            and np.array_equal(u256[1::2],previous.half.half_rule(r).u),'Different source azimuths')
    odd=u512[1::2]
    sig=path.nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),source=source_contract,original_G5=r.meta,
        odd_source=radial.digest(odd),fields={n:v['field']['x_sha256'] for n,v in data.items()}))
    folder=a.out/label
    folder.mkdir(exist_ok=True)
    dest=folder/'cursor.json'
    if a.resume:
        rr,aa,cc,_,_=a.resume.split('/')
        m=json.loads((a.base/f'results/runs/{rr}/extension-{aa}-{cc}/run.json').read_bytes())
        require(m['script_sha256']==a.entry_sha,'Different peak locator')
        rel=label+'/cursor.json'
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

