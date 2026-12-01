"""Run one original RK refinement and persist its complete finite material cap before the next level."""
import argparse
import json
from pathlib import Path
import shutil
import sys

from q151_feedback_collar_stages import BASE_CUT,BASE_FIELD,FIELD,METRIC,ORIGINAL,command,digest,read,rules

HERE=Path(__file__).resolve().parent


def backup_final(wire,out):
    out.mkdir(exist_ok=True,parents=True)
    for name in ('004.input','004.output','004.output.parallel.json'):
        f=wire/'final'/name
        if f.is_file():shutil.copyfile(f,out/name)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,required=True);ap.add_argument('--steps',type=int,choices=(32,64,128),required=True)
    a=ap.parse_args();r=a.root.resolve();lev=a.steps
    d=r/'design';base=r/'base';joint=r/'joint'
    ring=joint/'ring-target-002';field=ring/'field-008.npz';geo=ring/'geometry-008.json';history=ring/'history.json'
    target=joint/'proposals-full/target-002.json';source=d/'replay/field-021.npz';port=d/'port32/linear-port.json'
    oldcut=base/'jets09341/boundary.npz';oldbind=base/'native09341/binding.json'
    assert digest(field)==FIELD and digest(source)==BASE_FIELD and digest(oldcut)==BASE_CUT
    assert digest(geo)=='c915f8a843b67377461ac500c1b3b0681316d45d02a9f346afd794b31bbc10b1'
    template=next(p.parent for p in (r/'template').rglob('design.json') if digest(p)==ORIGINAL)
    cert=next(p for p in (r/'template').rglob('certificate.json') if read(p).get('config_sha256')==ORIGINAL)
    pg=next((r/'feedback').rglob('progress.json'));progress=read(pg);stage16=pg.parent/'deep-00'
    for k in ('deep-00/input','deep-00/all-node-root','deep-00/jets','deep-00/independent-cut'):
        row=progress['completed'][k];assert row
        for name,h in row.items():
            path=(pg.parent/name).resolve();assert path.is_relative_to(pg.parent.resolve()) and digest(path)==h
    prior16=stage16/'root'
    assert digest(prior16/'verified-state.npz')=='a4652023adfc1770731a698beff13fb2f6cf56d3dfba5019c7187289d6eb76c6'
    # The archived canonical package supplies the actual 16-step circles and full continuous disk.
    canon=r/'canonical16';old16=canon/'continuous-cores/depth-8'
    known16={'continuous-cores/depth-8/continuous.json':'63e97dbc5595cb272aacd0569ed9b7bf648fe1f6f6c296e5db54c18f570429d7',
             'continuous-cores/depth-8/computational-circles.npz':'733db96daa439d4d4adeb79efd07ae9eb3e4d51ec3eec0831651375267503752',
             'continuous-cores/depth-8/return.json':'ee4f84a14de3d6a40ab76bd589138527b387fc655a5dde19a482ba4950dc4e2a',
             'continuous-cores/depth-8/repaired-first-span.json':'a2db77ef18d23e42e136f6345b9af9dad15b0bdf573200d765cf9847e2a43349',
             'registered-eight/binding.json':'496dfe37af18aba2907bfea1047040df4f5a2394e3be4f4c857ad817d251fc2c',
             'canonical8/return.json':'251aa1ad73de0e21fc68545e21ffed329b41f3949f865be21df066356788ad62'}
    saved=read(canon/'received-files-sha256.json')
    for rel,token in known16.items():assert digest(canon/rel)==saved[rel]==token
    assert digest(canon/'canonical8/terminal/circles.json')==saved['canonical8/terminal/circles.json']
    assert read(old16/'continuous.json')['source_state']==digest(prior16/'verified-state.npz')
    parent=r/'step-science';parent.mkdir(exist_ok=True);folder=parent/f'steps-{lev}';folder.mkdir(exist_ok=True)
    if lev==32:n0,p0,j0,w0=stage16/'portable-native',prior16,stage16/'independent-cut/boundary.npz',stage16/'portable-wire/004.output'
    else:
        low=parent/f'steps-{lev//2}';before=read(low/'complete.json')
        assert before['steps']==lev//2 and before['field']==FIELD and before['metric']==METRIC
        for k,v in before['manifest'].items():assert digest(low/k)==v
        n0,p0,j0,w0=low/'portable-native',low/'root',low/'independent-cut/boundary.npz',low/'final-wire/004.output'
    work=r/f'steps-{lev}-working';work.mkdir(exist_ok=True);N=work/'native';wire=work/'wire';rt=folder/'root'
    def py(name,*args):
        command(r,[sys.executable,'-u',HERE/name,*args])
    py('q151_native_dn.py','--work',N,'--chord',r/'source-work/chord-source',
        '--factory',r/'factory/bundle/topics/visible-flexible-closed-surface','--template',template,
        '--annulus',field,'--history',history,'--geometry',geo,'--angular-port',port,
        '--affine-base-field',source,'--affine-target',target,'--affine-anchor-field',source,
        '--affine-anchor-boundary',oldcut,'--affine-anchor-binding',oldbind,'--workers',4,
        '--nonlinear-steps',lev,'--step-reference-work',n0,'--step-reference-root',p0,'--step-reference-boundary',j0,'--export-input-only')
    packed=folder/'portable-native'
    for n in ('binding.json','runtime.json','ready.json','initial-export.json','native/native-manifest.json'):
        dest=packed/n;dest.parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(N/n,dest)
    extra=['--coarsest-root',prior16 if lev==64 else parent/'steps-32/root'] if lev>=64 else []
    try:
        py('q151_step_refine.py','--work',N,'--prior-work',n0,'--prior-root',p0,'--prior-boundary',j0,'--prior-output',w0,
           '--out',rt,'--wire',wire,'--workers',4,'--span',18,*extra)
    finally:backup_final(wire,folder/'final-wire')
    j=folder/'jets';cut=folder/'independent-cut';collar=folder/'canonical';circles=folder/'circles'
    py('q151_binary_jets.py','--work',N,'--root',rt,'--out',j,'--audit-block',40)
    py('q151_bound_cut.py','--work',N,'--root',rt,'--jets',j,'--out',cut)
    py('q151_canonical_collar.py','--native',N,'--root',rt,'--boundary',cut/'boundary.npz','--field',field,
       '--wires',folder/'final-wire','--out',collar)
    py('q151_core_circle_readback.py','--work',N,'--root',rt,'--cut-jets',j/'jets.json','--collar',collar,'--out',circles)
    hull=folder/'continuous.json'
    py('q151_core_hull.py','--work',N,'--circles',circles,'--collar',collar,'--geometry',geo,'--template-certificate',cert,'--out',hull)
    same=['--compare',(parent/f'steps-{lev//2}' if lev>=64 else old16)/'repaired-first-span.json']
    seam=folder/'repaired-first-span.json'
    py('q151_splice_first_span.py','--field',field,'--geometry',geo,'--deep-frame',hull,'--circles',circles,
       '--cut-jets',j/'jets.json','--work',N,'--out',seam,*same)
    if lev==32:
        lcir,lhull,lcut,lbind,lcollar=old16,old16/'continuous.json',j0,canon/'registered-eight/binding.json',canon/'canonical8'
        compare_prior=[]
    else:
        low=parent/f'steps-{lev//2}';lcir,lhull,lcut,lbind,lcollar=low/'circles',low/'continuous.json',j0,n0/'binding.json',low/'canonical'
        compare_prior=['--predecessor',low/f'{lev//4}-to-{lev//2}-entire-height.json']
    difference=folder/f'{lev//2}-to-{lev}-entire-height.json'
    py('q151_step_circle_difference.py','--lower-circles',lcir,'--upper-circles',circles,
       '--lower-deep',lhull,'--upper-deep',hull,'--lower-cut',lcut,'--upper-cut',cut/'boundary.npz',
       '--lower-binding',lbind,'--upper-binding',packed/'binding.json','--lower-collar',lcollar,'--upper-collar',collar,
       '--out',difference,*compare_prior)
    if lev==128:
        ordered=[stage16,parent/'steps-32',parent/'steps-64',folder]
        py('q151_cut_refine_channels.py','--boundaries',*[u/'independent-cut/boundary.npz' for u in ordered],
           '--jets',*[u/'jets/jets.json' for u in ordered],'--out',folder/'all-cut-channels.json')
        py('q151_cut_step_sensitivity.py','--work',N,'--levels',parent/'steps-64',folder,'--out',folder/'cut-step-sensitivity')
    rules(r)
    files={str(p.relative_to(folder)):digest(p) for p in folder.rglob('*') if p.is_file() and p.name!='complete.json'}
    result=dict(steps=lev,field=FIELD,metric=METRIC,source_state=read(rt/'return.json')['root'],manifest=files,
                actual_height_difference=read(difference),root=read(rt/'return.json'),continuous=read(hull)['maxima'],seam_K=read(seam)['continuous_actual_principal_upper'],
                seam_metric=read(seam)['continuous_relative_metric_upper'])
    (folder/'complete.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='manifest'}),flush=True)


if __name__=='__main__':main()
