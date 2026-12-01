"""Pay the 977-knot field's actual cut, full finite C2 cap, and all 32 exterior Dirichlet derivatives."""
import argparse
from pathlib import Path
import shutil
import sys

import numpy as np

from q151_feedback_collar_stages import FIELD,METRIC,ORIGINAL,command,digest,read,rules
from q151_affine_deep_warm import save_json

HERE=Path(__file__).resolve().parent
FINE='bce4e536628f2ff41c58597ec440ff1f3730e57ab071a7ae18ff3cb602604f1a'
GEO='c915f8a843b67377461ac500c1b3b0681316d45d02a9f346afd794b31bbc10b1'
CUT='5b630d9bde632b177d8cc97fcfce75d579aa73a8a1e6231b11f94e534ada533e'
STATE='a4652023adfc1770731a698beff13fb2f6cf56d3dfba5019c7187289d6eb76c6'


def only(folder,name,token):
    hits=[p for p in folder.rglob(name) if digest(p)==token]
    assert len(hits)==1,(name,token,hits)
    return hits[0]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,required=True);a=p.parse_args();r=a.root.resolve()
    field=only(r/'fine','field-000.npz',FINE);level=field.parent
    hist=level/'history.json';row=read(level/'final.json');geometry=level/row['geometry']
    assert row['field_sha256']==FINE and row['metric']==METRIC and digest(geometry)==GEO
    assert row['radial_nodes']==977 and row['angles']==264 and row['modes']==32
    fine_manifest=read(next((r/'fine').rglob('science-manifest.json')))
    cart,cur=level/'cartan.json',level/'curvature.json'
    for f in (field,hist,geometry,cart,cur,level/'final.json'):
        assert digest(f)==fine_manifest['level-04/'+f.name]
    assert digest(cart)=='42527a0d00af92e367f2f135483541d0ec103b300157a36edd92b6d6a6696227'
    assert read(cart)['physical_radius_height_jets_sha256']==read(cur)['physical_radius_height_jets_sha256']
    anchor=only(r/'joint','field-008.npz',FIELD);phase=read(next((r/'feedback').rglob('progress.json')))
    prev=next((r/'feedback').rglob('deep-00/root/verified-state.npz')).parent.parent
    for k in ('input','all-node-root','jets','independent-cut'):
        assert phase['completed']['deep-00/'+k]
        for name,token in phase['completed']['deep-00/'+k].items():
            assert digest(prev.parent/name)==token
    old=prev/'root';portable=prev/'portable-native';boundary=prev/'independent-cut/boundary.npz';output=prev/'portable-wire/004.output'
    assert digest(old/'verified-state.npz')==STATE and digest(boundary)==CUT
    assert digest(output)=='9089bfb9d7037ae2ef90b7b07392dec756c4560140307a58c74a078df1d87c5b'
    assert digest(output.with_suffix('.input'))=='af4e24d118835e86b3f50b6352bcfc50c571f54fb573ca59b90afd569121718a'
    assert row['anchor_field_sha256']==FIELD and row['native_boundary_sha256']==CUT
    assert read(portable/'binding.json')['annulus_geometry']==METRIC
    port=r/'design/port32/linear-port.json'
    assert digest(port)=='7bde99a871b4abac6fc398c49c2d60843b80fdb1518145c56d407461a716e81c'
    template=next(f.parent for f in (r/'template').rglob('design.json') if digest(f)==ORIGINAL)
    cert=next(f for f in (r/'template').rglob('certificate.json') if digest(f)=='e98632f7e8f5936ec09019210cb866ce930d1caa240328ab786b565cb33fe4dd')
    prior_canon=only(r/'baseline-cap','repaired-first-span.json','a2db77ef18d23e42e136f6345b9af9dad15b0bdf573200d765cf9847e2a43349')
    before=read(prior_canon)
    assert before['source_state']==STATE and before['field']==FIELD and before['metric']==METRIC
    out=r/'radial-native';out.mkdir();work=r/'radial-internal';work.mkdir()
    N=work/'native';wire=work/'wire';root=out/'root';pack=out/'portable-native';rec={}
    def run(module,*values):
        command(r,[sys.executable,'-u',module,*values])
    def stage(name,**data):
        rec[name]=data;save_json(out/'progress.json',rec);print('REGISTERED_RADIAL',name,data,flush=True)
    run(HERE/'q151_native_dn.py','--work',N,'--chord',r/'source-work/chord-source','--factory',r/'factory/bundle/topics/visible-flexible-closed-surface',
        '--template',template,'--annulus',field,'--geometry',geometry,'--history',hist,'--same-order-radial','--angular-port',port,
        '--angular-field-angles',264,'--angular-reference-binding',portable/'binding.json','--angular-anchor-field',anchor,
        '--angular-anchor-boundary',boundary,'--workers',3,'--export-input-only')
    for name in ('binding.json','runtime.json','ready.json','initial-export.json','native/native-manifest.json'):
        dest=pack/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(N/name,dest)
    bind=read(N/'binding.json');track=bind['angular_validation']['same_order_radial']
    assert track['prior_field']==FIELD and track['prior_cut']==CUT and track['current_nodes']==977 and track['original_nodes']==685
    with np.load(field) as f,np.load(boundary) as b,np.load(anchor) as c:
        assert f['Hphysical'].tobytes()==c['Hphysical'].tobytes()
        true_U=np.asarray(f['y'][:32,0],'<f8')
        assert true_U.tobytes()==np.asarray(bind['normalized_U'],'<f8').tobytes()
        du=float(np.max(abs(true_U-b['U'])));assert 0<du<1e-9
    stage('new-input',field=FINE,metric=METRIC,old_cut=CUT,actual_inner_U_shift=du,nested_trace=track)
    final=out/'final-wire';final.mkdir()
    try:
        run(HERE/'q151_affine_deep_warm.py','--work',N,'--prior-work',portable,'--prior-root',old,'--prior-output',output,'--prior-boundary',boundary,
            '--out',root,'--wire',wire,'--workers',3,'--span',12)
    finally:
        for name in ('004.input','004.output','004.output.parallel.json'):
            f=wire/'final'/name
            if f.is_file():shutil.copyfile(f,final/name)
    report=read(root/'warm-return.json');state=digest(root/'verified-state.npz')
    assert report['verified'] and state==report['saved_root'] and state!=STATE
    assert report['field']==FINE and report['metric']==METRIC and report['original_complete_FJ']==digest(final/'004.output')
    assert report['final_input']==digest(final/'004.input') and digest(root/'node-tangents.npz')==report['all_node_tangents']
    stage('all-original-FJ',**report)
    jets=out/'jets';cut=out/'independent-cut';collar=out/'canonical';circles=out/'circles'
    run(HERE/'q151_binary_jets.py','--work',N,'--root',root,'--out',jets,'--audit-block',32)
    run(HERE/'q151_bound_cut.py','--work',N,'--root',root,'--jets',jets,'--out',cut)
    cb=cut/'boundary.npz';cr=read(cut/'return.json');assert cr['verified_nonlinear_deep'] and cr['saved_root']==state and cr['J_shape']==[98,32]
    with np.load(cb) as fresh,np.load(boundary) as original:
        assert true_U.tobytes()==np.asarray(fresh['U'],'<f8').tobytes()
        changes={key:float(np.max(abs(fresh[key]-original[key]))) for key in ('U','P','J','physical_second')}
    stage('verified-cut',root=state,boundary=digest(cb),physical_source=cr['bound_native_J'],changes=changes)
    run(HERE/'q151_canonical_collar.py','--native',N,'--root',root,'--boundary',cb,'--field',field,'--wires',final,'--out',collar)
    run(HERE/'q151_core_circle_readback.py','--work',N,'--root',root,'--cut-jets',jets/'jets.json','--collar',collar,'--out',circles)
    hull=out/'continuous.json';seam=out/'repaired-first-span.json';joined=out/'registered-cap.json'
    run(HERE/'q151_core_hull.py','--work',N,'--circles',circles,'--collar',collar,'--geometry',geometry,'--template-certificate',cert,'--out',hull)
    run(HERE/'q151_splice_first_span.py','--field',field,'--geometry',geometry,'--deep-frame',hull,'--circles',circles,'--cut-jets',jets/'jets.json',
        '--work',N,'--compare',prior_canon,'--out',seam)
    run(HERE.parent/'geometry/rebind_repaired_first_span.py','--field',field,'--geometry',geometry,'--cartan',cart,'--curvature',cur,
        '--deep-frame',hull,'--native-return',cut/'return.json','--corrected-first-span',seam,'--out',joined)
    j=read(joined);d=read(hull);s=read(seam);assert j['source_state']==d['source_state']==state and j['corrected_first_span']==digest(seam)
    K=max(d['maxima']['K']['upper'],j['complete_registered_annular_curvature_upper'])
    err=max(d['maxima']['metric']['upper'],j['complete_registered_annular_metric_upper'])
    stage('complete-cap',field=FINE,metric=METRIC,state=state,cartan=digest(cart),curvature=digest(cur),continuous=digest(hull),splice=digest(seam),actual_frame=digest(joined),
        relative_metric_upper=err,actual_K_upper=K,below_1e_6=err<1e-6,below_K_3_35=K<3.35,fixed_cuff=d['fixed_cuff_bounds'],
        finite_shared_twojets=[s['left_common_vertical_twojet'],s['right_common_vertical_twojet']],actual_first_span_comparison=s['same_metric_comparison'])
    outer=out/'outer'
    run(HERE/'q151_outer_implicit_dn.py','--field',field,'--geometry',geometry,'--history',hist,'--boundary',cb,'--angles',264,
        '--node-nullspace','--dn-batch',8,'--affine-native-binding',N/'binding.json','--out',outer)
    oj=read(outer/'outer-dn.json');assert oj['verified_nonlinear_deep'] and oj['source_field']==FINE and oj['endpoint_source']==digest(cb)
    assert oj['J_shape']==[98,32] and digest(outer/'outer-dn.npz')==oj['packet']
    matches=[p for p in (r/'feedback').rglob('outer-dn.npz') if digest(p)=='e1965643a1b4d16525b44c325a640c65f064e82d90f21253f10d5b1178fa1d12']
    assert matches;coarse=matches[0]
    with np.load(coarse) as co,np.load(outer/'outer-dn.npz') as fi:
        assert co['physical_H'].tobytes()==fi['physical_H'].tobytes()
        od={k:float(np.max(abs(fi[k]-co[k]))) for k in ('slope','second','J')}
    stage('new-exterior-response',physical_outer=digest(outer/'outer-dn.npz'),actual_shift_against_685=od,original_rows=oj['root_original_determinant_max'],
          full_derivative_backward=oj['relative_backward_error'],complete_C2_seam_verified=oj['complete_C2_seam_verified'])
    rules(r)
    save_json(out/'science-manifest.json',{str(p.relative_to(out)):digest(p) for p in out.rglob('*') if p.is_file()})


if __name__=='__main__':
    main()
