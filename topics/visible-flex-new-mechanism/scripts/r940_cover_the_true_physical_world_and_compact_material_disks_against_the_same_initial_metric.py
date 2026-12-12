"""Check the continuous two-sided tensor on the registered physical family using outward spline intervals."""
from pathlib import Path
import json
import os
import subprocess
import numpy as np
from handed_physical_world_with_harmonic_loads import restore, RUN as WORLD_RUN, HASH as WORLD_SHA
import attained_two_direction_solver as core
import attained_both_positive_material_layers as chart
import combined_positive_material_clock as combined
from bound_actual_positive_clock_and_physical_world import CHART_RUN,CHART_SHA,CHART_DATA,CHART_MEM,CHART_TYPE

OUT='continuous_two_sided_registered_tensor_on_the_actual_physical_torus.json'


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);core.ctx.prec=180
    K,knots,den,_,_,_,rec=restore(p)
    D=json.loads((p/CHART_DATA).read_text());patches=[]
    if CHART_TYPE=='patches':
        if not D['finished'] or D['physical']!=chart.ID or D['reference']!=rec['reference']:
            raise ValueError('physical registration mismatch')
        patches=D['patches']
        if not patches:raise ValueError('expected actual retained disks')
        D=json.loads((p/'released_terminal_material_labels_on_the_certified_two_end_physical_torus.json').read_text())
    elif CHART_TYPE!='free':raise ValueError('unsupported outgoing chart source')
    times=np.asarray(D['nodes'],float)
    with np.load(p/CHART_MEM,allow_pickle=False) as z:
        if int(z['world_source'])!=chart.ID or int(z['denominator'])!=chart.DEN or not np.array_equal(z['nodes'],times):
            raise ValueError('incompatible shear controls')
        layers=z['layers'].copy()
    if len(layers)!=D['retained_layers'] or not len(layers) or any(np.any(c[0]) or min(chart.diagonal_bound(c))<=0 for c in layers):
        raise ValueError('the registered world must keep its initial chart')
    if not all(combined.valid(a,D['guards']) for a in patches):raise ValueError('failed exact disk support condition')
    if den<=0 or den&(den-1) or np.max(abs(K))>=2**53 or chart.DEN&(chart.DEN-1) or np.max(abs(layers))>=2**53:
        raise ValueError('controls do not have an exact dyadic binary64 representation')
    if not (knots[0]==times[0]==0 and knots[-1]==times[-1]==1 and min(np.diff(knots))>0 and min(np.diff(times))>0):
        raise ValueError('invalid common time interval')
    assert layers.shape[1:3]==(len(times),2)
    def output(f,a):np.asarray(a,dtype='<f8').tofile(f)
    meta=(len(knots),*K.shape[1:3],len(times),*layers.shape[-2:],len(layers),len(patches))
    Path('metric-input.meta').write_text(' '.join(map(str,meta)))
    with open('metric-input.bin','wb') as f:
        output(f,knots);output(f,times)
        for v in K:output(f,v.astype(float)/den)
        for c in layers:
            for k in (0,1):output(f,c[:,k].astype(float)/chart.DEN)
        for a in patches:
            output(f,[*a['q'],a['time'],a['radius'],a['time_radius'],*(np.asarray(a['matrix']).flatten()/combined.PATCH_DEN)])
    # Audit only the implementation convention; the continuous proof uses outward inequalities on whole boxes.
    sample=[(float(x),float(y),float(t)) for (x,y),t in zip(core.parent.points((7,11),.299),
              ((np.arange(77)*23)%77+.327)/77)]
    sample.extend((float(a['q'][0]),float(a['q'][1]),float(a['time'])) for a in patches)
    np.savetxt('metric-audit-sites.txt',sample,fmt='%.17g')
    subprocess.run(['g++','-std=c++17','-O3','-fopenmp','-fno-fast-math','-ffp-contract=off',
                    'actual_registered_full_tensor.cpp','-o','registered_tensor_cover'],check=True)
    subprocess.run(['./registered_tensor_cover','audit'],check=True)
    enclosures=np.loadtxt('metric-audit-intervals.txt').reshape(-1,2,3,2)
    if len(enclosures)!=len(sample) or np.any(enclosures[...,0]>enclosures[...,1]):raise ArithmeticError('inconsistent independent jet output')
    clock=combined.Clock(list(layers),patches);disagreement=0.
    for i,(x,y,t) in enumerate(sample):
        q=combined.physical(K,knots,den,np.array([[x,y]]),t,clock,times)[0,1:3]
        disagreement=max(disagreement,float(np.max(np.maximum(enclosures[i,...,0]-q,q-enclosures[i,...,1]))))
    if disagreement>2e-8:raise ArithmeticError(('world basis or chart convention mismatch',disagreement))
    record=dict(world=WORLD_RUN,world_sha=WORLD_SHA,chart=CHART_RUN,chart_sha=CHART_SHA,
                reference='first physical surface with the identity material registration',threshold=[15,16],
                true_world_knots=len(knots),material_knots=len(times),retained_disks=len(patches),
                checked_jets=len(sample),outside_interval_by=disagreement,finished=False)
    (out/OUT).write_text(json.dumps(record))
    cut=np.unique(np.r_[knots,times]);prior=None
    resume=p/'uncertified_registered_material_time_boxes.npz'
    if resume.exists():
        prior=json.loads((p/'previous_registered_metric_cover_summary.json').read_text())
        if (prior['world'],prior['world_sha'],prior['chart'],prior['chart_sha'],prior['threshold'])!=(WORLD_RUN,WORLD_SHA,CHART_RUN,CHART_SHA,[15,16]) or prior['counterexample'] or prior['complete']:
            raise ValueError('covered material and time domains do not match the specified physical object')
        with np.load(resume,allow_pickle=False) as z,open('resume-registered-boxes.bin','wb') as f:
            offsets=z['offsets'];boxes=z['boxes']
            if len(offsets)!=len(cut) or offsets[0]!=0 or offsets[-1]!=len(boxes) or len(boxes)!=prior['unresolved'] or min(np.diff(offsets))<0 or boxes.shape[1:]!=(6,):
                raise ValueError('incomplete saved cover')
            for i in range(len(cut)-1):
                np.array([offsets[i+1]-offsets[i]],dtype='<i8').tofile(f);output(f,boxes[offsets[i]:offsets[i+1]])
    deadline=int(float(os.environ['BOUR_SCIENCE_START'])+313*60)
    subprocess.run(['./registered_tensor_cover',str(deadline)],check=True)
    counts=np.atleast_2d(np.loadtxt(out/'registered-metric-cover-counts.txt'))
    if len(counts)!=len(cut)-1 or not np.array_equal(counts[:,0],np.arange(len(cut)-1)) or not np.array_equal(counts[:,1],cut[:-1]) or not np.array_equal(counts[:,2],cut[1:]):
        raise ArithmeticError('time slabs do not partition the full movie')
    offsets=[0];all_boxes=[];violations=[]
    for j in range(len(counts)):
        unresolved=out/('metric-cover-%d.bin'%j)
        if unresolved.stat().st_size!=int(counts[j,5])*6*8:raise ArithmeticError('unresolved box count does not match its exact coordinates')
        real=np.fromfile(unresolved,dtype='<f8').reshape(-1,6);offsets.append(offsets[-1]+len(real))
        if len(real):all_boxes.append(real)
        unresolved.unlink()
        bad=out/('metric-cover-%d-violations.txt'%j)
        if bad.stat().st_size:violations.extend(np.atleast_2d(np.loadtxt(bad)).tolist())
        bad.unlink()
    if all_boxes:
        np.savez_compressed(out/'uncertified_registered_material_time_boxes.npz',offsets=np.array(offsets,dtype=np.int64),boxes=np.vstack(all_boxes))
    record.update(finished=True,visits=int(counts[:,3].sum()),positive_boxes=int(counts[:,4].sum()),
                  unresolved=int(counts[:,5].sum()),counterexample=bool(np.any(counts[:,6])),
                  complete=bool(not np.any(counts[:,5:7])),full_slabs=np.flatnonzero(counts[:,5]==0).tolist())
    if prior:
        record['visits']+=prior['visits'];record['positive_boxes']+=prior['positive_boxes']
    record['violating_boxes_and_dyadic_directions']=violations
    (out/OUT).write_text(json.dumps(record))
    print('continuous complete two-sided metric test on the actual registered quintic world',record,flush=True)


if __name__=='__main__':main()
