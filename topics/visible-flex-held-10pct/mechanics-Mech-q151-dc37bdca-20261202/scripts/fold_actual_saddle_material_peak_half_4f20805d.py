"""Refine only the measured material strain peaks at a signed wall saddle on its fixed shape."""
import json
from pathlib import Path
import time
import numpy as np
from q151_ritz import forms
import fold_selected_wall_midplane_fields_4f20805d as wall
import fold_actual_wall_midplane_angular_peaks_4f20805d as parent
from amplitude_measured_fixed_path_membrane_peaks_512_4f20805d import peak
from fold_K65_angular_deformed_border_4f20805d import bound

require, radial = wall.require, wall.radial
KEYS = ('mid_abs','exterior_abs','interior_abs','surface_abs')


def material_values(model, x, chart, side, q, u):
    view = model.sample(chart,q,u,side)
    A,B,_,j0 = forms(view.grid.y0)
    metric,curvature,_,jac = forms(view.jets(x))
    require(np.isfinite(jac).all() and np.isfinite(j0).all() and j0.min()>0 and jac.min()>0,
            'Singular material sample')
    inv = 1/j0**2
    ai = (A[2]*inv,-A[1]*inv,A[0]*inv)
    eps = (np.asarray(metric)-A)/2
    change = np.asarray(curvature)-B
    outward = -side if chart=='shoulder' else side
    values = {}
    for name, strain in zip(KEYS[:3],(eps,eps-outward*model.h*change/2,eps+outward*model.h*change/2),strict=True):
        a,b,c = strain
        mean = .5*(ai[0]*a+2*ai[1]*b+ai[2]*c)
        values[name] = abs(mean)+np.sqrt(np.maximum(0.,mean**2-inv*(a*c-b*b)))
    values['surface_abs'] = np.maximum(values['exterior_abs'],values['interior_abs'])
    require(all(np.isfinite(v).all() for v in values.values()), 'Nonfinite material strain')
    return values


def difference(lo,hi):
    delta=abs(hi-lo)
    return dict(coarse=lo,fine=hi,absolute_difference=delta,
                relative_to_abs_fine=delta/abs(hi) if hi else None,passes_2pct=delta<=.02*abs(hi) if hi else None)


def run(a,p,tmp):
    model,rule,data,source = wall.fields(a,p,tmp)
    require(set(data)=={'saddle'},'Only the measured saddle is selected')
    field = data['saddle']
    old = parent.signed(a.base/p['angular_result'],source)['points']['saddle']
    failed = sorted(k for k in KEYS if old['observable_changes'][k]['adjacent_2pct'] is False)
    require(failed==sorted(p['unresolved_metrics']),'Different unresolved strain measurements')
    angle256 = np.arange(256)*2*np.pi/256
    angle512 = np.arange(512)*2*np.pi/512
    odd = angle512[1::2]
    require(np.array_equal(angle512[::2],angle256) and np.array_equal(angle256[::2],rule.u) and
            np.array_equal(angle256[1::2],wall.half.half_rule(rule).u),'Different material sampling orbit')
    sig = parent.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),source256=source,
            field=field['field']['x_sha256'],rule=rule.meta,new_half=radial.digest(odd)))
    checkpoint = a.out/'cursor.json'
    if a.resume:
        rr,at,case,_,_=a.resume.split('/')
        manifest=json.loads((a.base/'results'/'runs'/rr/f'extension-{at}-{case}'/'run.json').read_bytes())
        require(manifest['script_sha256']==radial.sha(Path(__file__)),'Different material peak reader')
        if 'cursor.json' in manifest['outputs']:
            restored,_=wall.half.archive.fetch_members(a,a.resume,['cursor.json'],tmp)
            update=parent.signed(restored/'cursor.json',manifest['outputs']['cursor.json']['sha256'])
            require(update['contract']==sig,'Different partial material field')
            parent.atomic_json(checkpoint,update)
    work=[(side,chart,q[i:i+8]) for side in (1,-1) for chart in ('shoulder','cap')
          for q in (rule.axes[chart][0],) for i in range(0,len(q),8)]
    done,best=0,{k:None for k in KEYS}
    if checkpoint.is_file():
        update=json.loads(checkpoint.read_bytes())
        done,best=update['done'],update['maxima']
        require(update['contract']==sig and 0<=done<=len(work) and set(best)==set(KEYS),
                'Changed signed full-domain peak prefix')
    require(len(work)==1110,'Unexpected original G5 source partition')
    for side,chart,q in work[done:]:
        if time.monotonic()>=a.deadline:
            parent.atomic_json(checkpoint,dict(contract=sig,done=done,maxima=best))
            raise TimeoutError('Saved actual saddle peak prefix')
        for k,v in material_values(model,field['x'],chart,side,q,odd).items():
            hit=peak(v,q,odd,side,chart,'new_odd_256')
            if best[k] is None or hit['value']>best[k]['value']:best[k]=hit
        done+=1
        if done%16==0 or done==len(work):
            parent.atomic_json(checkpoint,dict(contract=sig,done=done,maxima=best))
    traces={k:[] for k in KEYS}
    for side in (1,-1):
        ids=model.rings[model.grid.side[model.rings]==side]
        require(len(ids)==1,'Different original controlled latitude')
        q=np.array([0.,model.grid.q[ids[0]]])
        for k,v in material_values(model,field['x'],'shoulder',side,q,angle512).items():
            for i,where in enumerate(('equator','original_ring')):
                traces[k].append(dict(coarse=peak(v[i:i+1,::2],q[i:i+1],angle256,side,'shoulder',where),
                                      fine=peak(v[i:i+1],q[i:i+1],angle512,side,'shoulder',where)))
    result={}
    for k in KEYS:
        lo=old['composite256'][k]
        hi=max(lo,best[k]['value'])
        coarse=max([lo]+[v['coarse']['value'] for v in traces[k]])
        fine=max([hi]+[v['fine']['value'] for v in traces[k]])
        result[k]=dict(source_nodes=difference(lo,hi),source_nodes_and_traces=difference(coarse,fine),
                       new_odd_location=best[k],traces=traces[k])
    require(result['surface_abs']['source_nodes']['fine']==max(result[k]['source_nodes']['fine']
            for k in ('exterior_abs','interior_abs')),'Physical-face union differs')
    parent.atomic_json(a.out/'saddle_material_peaks.json',dict(contract=sig,field=field['field'],h_mm=model.h,
        original_unresolved_metrics=failed,measurements=result,new_full_domain_azimuths=256,
        original_full_domain_azimuths_reused=256,material_blocks=done,new_equilibria=0,
        new_source_forces=0,new_Hessians=0,displacement_space_convergence_measured=False))


if __name__=='__main__':
    bound(parent.main,__file__=__file__,one=run)()
