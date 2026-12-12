"""Enclose both full tensor inequalities for the selected affine torus and its single physical comparison metric."""
from pathlib import Path
import json
import os
import subprocess
import numpy as np
import static_tensor_on_the_certified_physical_splice as model

core=model.parent.core
combined=model.parent.clock
chart=model.parent.chart
WORLD_RUN=48937409398
WORLD_SHA='a982291f5d1dafc859bd3ca14e8bacd8ee4bf9927a2bc45e0d5e7d02f40280e9'
OUT='continuous_full_static_tensor_cover_on_the_selected_affine_physical_splice.json'


def generate():
    s=Path('original_registered_tensor.cpp').read_text()
    def change(old,new):
        nonlocal s
        if s.count(old)!=1:raise ValueError(('unexpected interval core',old))
        s=s.replace(old,new)
    change('struct Time {int j;I w;};','struct Time {int j;I w;int last=-1;};')
    change('if(a<knots[j]||b>knots[j+1])throw 11;', '''if(a<knots[j]||b>knots.back())throw 11;
    if(b>knots[j+1]){
        int last=int(lower_bound(knots.begin(),knots.end(),b)-knots.begin());
        return {j,I(0,1),last};
    }''')
    change('const double eps=.9375','const double eps=.75')
    i=s.index('V3 eval_cell(');j=s.index('V3 evaluate(',i)
    s=s[:i]+'#include "certified_cardinal_power_and_affine_law.hpp"\n'+s[j:]
    change('if(dx&&!g.sx.empty())return g.sx[pos];', '''if(dx+dy==2){
        I a=ctrl(g,k,i,j,c);
        if(dx==2)return I(g.nx)*g.nx*((a-ctrl(g,k,i-1,j,c))-(I(ctrl(g,k,i-1,j,c))-ctrl(g,k,i-2,j,c)));
        if(dy==2)return I(g.ny)*g.ny*((a-ctrl(g,k,i,j-1,c))-(I(ctrl(g,k,i,j-1,c))-ctrl(g,k,i,j-2,c)));
        return I(g.nx)*g.ny*((a-ctrl(g,k,i-1,j,c))-(I(ctrl(g,k,i,j-1,c))-ctrl(g,k,i-1,j-1,c)));
    }
    if(dx&&!g.sx.empty())return g.sx[pos];''')
    change('int classify(Box3 b){','int classify(Box3 b){\n    if(box_power_cache.size()>50000)box_power_cache.clear();')
    change('Tang o=initial_tang(q);','Tang o=apply_reference(initial_tang(q));')
    change('I g[3]={norm2(o[0]),ip(o[0],o[1]),norm2(o[1])},j[3]={norm2(e[0]),ip(e[0],e[1]),norm2(e[1])},lo[3],hi[3];',
           'auto P=affine_gram(I(b.tl,b.th));\n    I g[3]={norm2(o[0]),ip(o[0],o[1]),norm2(o[1])},j[3]={quadratic(e[0],P),cross_gram(e[0],P,e[1]),quadratic(e[1],P)},lo[3],hi[3];')
    change('void audit(){',Path('verify_six_physical_and_reference_entries.hpp').read_text()+'\nvoid audit(){')
    change('if(argc!=2)return 2;load_data();','if(argc!=2)return 2;load_data();load_affine();')
    change('if(string(argv[1])=="audit"){audit();return 0;}','if(string(argv[1])=="audit"){audit();affine_audit();return 0;} if(string(argv[1])=="curvature"){static_reference_curvature();return 0;}')
    Path('actual_registered_full_tensor.cpp').write_text(s)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);core.ctx.prec=180
    D=json.loads((p/model.OUT).read_text())
    if not D['finished'] or D['selected']!=2 or D['targets'][2]!=1 or D['world']!=model.RUN or D['world_sha']!=model.HASH:
        raise ValueError('unexpected physical world or comparison metric')
    K,knots,den,ep,clock,times,_,_,_,_,_=model.read(p)
    layers=np.array(list(clock));patches=clock.patches
    from fractions import Fraction
    if Fraction(*ep['D_rational'])!=Fraction(258859401,100000000):raise ArithmeticError('unexpected geometric radius')
    with np.load(p/model.PAR,allow_pickle=False) as z:
        if int(z['world'])!=model.RUN or int(z['physical_denominator'])!=model.parent.DEN or int(z['reference_denominator'])!=model.UNIT:
            raise ValueError('incompatible exact affine controls')
        law=z['triangular'][2].copy();nodes=z['nodes'].copy();ref=z['reference_triangular'][1].copy()
        model.check(law,z['positive_transfer'][2])
    if np.max(np.abs(ref))>=2**53 or np.max(np.abs(law))>=2**53 or min(ref.diagonal())<=0:
        raise ValueError('true triangular fields must be exactly representable')
    with open('true-affine-law.bin','wb') as f:
        np.array([len(nodes)],dtype='<u4').tofile(f)
        for a in (nodes,law.astype(float)/model.parent.DEN,ref.astype(float)/model.UNIT):np.asarray(a,dtype='<f8').tofile(f)
    generate()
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
    audit=np.loadtxt('affine-audit-intervals.txt').reshape(-1,6,2);affine_error=0.
    for i,(x,y,t) in enumerate(sample):
        q=np.array([[x,y]]);E=model.parent.physics(K,knots,den,clock,times,q,t)[0]
        E0=model.parent.physics(K,knots,den,clock,times,q,0.)[0]@(ref.astype(float)/model.UNIT)
        k,h=model.parent.at(t,nodes);X=law[k].astype(float)/model.parent.DEN;Y=law[k+1].astype(float)/model.parent.DEN
        G=(E@((1-h)*(X@X.T)+h*(Y@Y.T)))@E.T;H=E0@E0.T
        w=np.array([G[0,0],G[0,1],G[1,1],H[0,0],H[0,1],H[1,1]])
        affine_error=max(affine_error,float(np.max(np.maximum(audit[i,:,0]-w,w-audit[i,:,1]))))
    if affine_error>5e-8:raise ArithmeticError(('actual full tensor convention mismatch',affine_error))
    subprocess.run(['./registered_tensor_cover','curvature'],check=True)
    curvature=np.loadtxt(out/'static-reference-curvature-range.txt').tolist()
    record=dict(static_curvature=curvature,world=WORLD_RUN,world_sha=WORLD_SHA,physical_trial=2,reference_trial=1,threshold=[3,4],
                underlying_physical_splice=model.RUN,true_world_knots=len(knots),material_knots=len(times),
                checked_jets=len(sample),outside_interval_by=disagreement,six_tensor_audit_error=affine_error,finished=False)
    (out/OUT).write_text(json.dumps(record))
    cut=np.arange(33)/32;prior=None
    resume=p/'uncertified_registered_material_time_boxes.npz'
    if resume.exists():
        prior=json.loads((p/'previous_registered_metric_cover_summary.json').read_text())
        if (prior['world'],prior['world_sha'],prior['physical_trial'],prior['reference_trial'],prior['threshold'])!=(WORLD_RUN,WORLD_SHA,2,1,[3,4]) or prior['counterexample'] or prior['complete']:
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
    print('continuous fixed tensor on the certified affine splice',record['visits'],record['positive_boxes'],record['unresolved'],record['counterexample'],record['complete'],record['full_slabs'],disagreement,affine_error,curvature,violations[:2],flush=True)


if __name__=='__main__':main()
