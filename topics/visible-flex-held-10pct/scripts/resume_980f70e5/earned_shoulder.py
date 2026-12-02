"""Verify a returned fractional annulus without relabelling its input, then solve its physical shoulder."""
import argparse, hashlib, json, math, os, shutil, subprocess, sys, tarfile, zipfile
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from fresh_joint_return import REF, BASE, original_trace, shoulder_return
from paid_successor_return import identities
from fresh_return_pipeline import digest, read, write, watched_stage
from paid_keep_cap import package, verify
from null_actual_spectrum import measure
from rim_darboux_split import rational, split
from verify_35d_rim import poly,deriv,mul,scale,upper_lower
HERE=Path(__file__).resolve().parent

def select(ring, target, selector, case):
    contract=read(selector);row=contract['cases'][case];root=ring.parent
    assert digest(root/'checkpoint-ring.json')==contract['report']
    source=read(root/'checkpoint-ring.json')
    assert source['target']==contract['target']==digest(target) and source['parent_center_artifact']==contract['source_parent']
    assert digest(ring/'history.json')==contract['history']==source['small_receipts']['annulus/history.json']
    rows=read(ring/'history.json')
    row,= [r for r in rows if r.get('accepted') and all(r[k]==v for k,v in row.items())]
    assert not (ring/'final.json').exists()
    field=ring/row['field'];geometry=ring/row['geometry']
    assert field.parent==ring and geometry.parent==ring and row['field_sha256']==digest(field) and row['geometry_file_sha256']==digest(geometry)
    assert row['base_field_sha256']==REF and row['original_annular_metric']==BASE and row['target_sha256']==digest(target)
    assert row['modes']==32 and row['angles']==264 and row['radial_nodes']==977 and 0<row['fraction']<1
    start=next(r for r in rows if r['fraction']==0 and r['accepted']);spec=read(target)
    with np.load(field) as z:
        assert z['fraction'].item()==row['fraction'] and z['geometry'].item()==row['metric']
        for key,vec in (('coefficients_hex',z['coefficients']),('target_height_hex',z['Hphysical'])):
            a,b=[np.array(list(map(float.fromhex,q[key]))) for q in (start,spec)]
            expected=a+row['fraction']*(b-a)
            assert np.array_equal(vec,expected) and [float(val).hex() for val in vec]==row[key]
    return row,field,geometry

def archive_input(work,out,selector):
    spec=read(selector);archive=work/'earned-ring.zip';assert digest(archive)==spec['zip']
    with zipfile.ZipFile(archive) as f:
        name='checkpoint-ring.tgz';raw=f.read(name);header=f.read('checkpoint-ring.json')
    assert hashlib.sha256(raw).hexdigest()==spec['inner'] and hashlib.sha256(header).hexdigest()==spec['report']
    path=work/'earned-ring.tgz';path.write_bytes(raw)
    with tarfile.open(path,'r:gz') as src:
        for item in src:
            name=Path(item.name);assert not name.is_absolute() and '..' not in name.parts
            if item.isdir():continue
            assert item.isfile();dest=out/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(src.extractfile(item).read())
    assert (out/'checkpoint-ring.json').read_bytes()==header
    for name,h in json.loads(header)['small_receipts'].items():assert digest(out/name)==h
    path.unlink()

def true_rim(field,shoulder):
    sh=read(shoulder/'summary.json')
    assert sh['specification_sha256']==digest(field) and sh['raw_sha256']==digest(shoulder/'state.npz') and sh['quintic_sha256']==digest(shoulder/'physical.npz')
    with np.load(field) as z:
        slopes,seconds=[[[rational(v) for v in a] for a in pair] for pair in ((z['slope'],sh['physical_slope']),(z['second'],sh['physical_second']))]
        H=list(map(rational,z['Hphysical']));assert H==list(map(rational,sh['imposed_height']))
        response=split(H,rational(z['W'].item()),rational(z['R'].item()),slopes,seconds)
    gap=poly([v-u for u,v in zip(*slopes)]);dg=deriv(gap)
    out={}
    for name,values,power in [('slope',gap,1),('mixed',scale(mul([Q(1),Q(0),Q(-1)],mul(dg,dg)),4),2),
          ('second',poly([v-u for u,v in zip(*seconds)]),1)]:
        lo,hi,num=upper_lower(values)
        left,right=float(lo)**(1/power),float(hi)**(1/power)
        while Q(left)**power>lo:left=math.nextafter(left,-math.inf)
        while Q(right)**power<hi:right=math.nextafter(right,math.inf)
        assert 0<=left<=right and Q(left)**power<=lo<=hi<=Q(right)**power
        out[name]=dict(power=power,lower=str(lo),upper=str(hi),subdivisions=num,enclosure=[left,right])
    return dict(field=digest(field),physical=digest(shoulder/'physical.npz'),G=sh['axis_support_gap'],darboux=response,full_circle=out)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('work','out','selector','target','lineage','design'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--case',required=True);p.add_argument('--phase',choices=('restore','check','shoulder','archive'),required=True)
    a=p.parse_args();work=a.work.resolve();out=a.out.resolve();source=work/'center';out.mkdir(parents=True,exist_ok=True)
    if a.phase=='archive':
        folder=work/'earned-export';folder.mkdir(exist_ok=True)
        names=[n for n in ('annulus','checkpoint-ring.json','signed-parent.json','source-identity.json','selected-input.json','actual-spectra.json',
             'shoulder','measured.json','true-rim.json','commands.jsonl','rules-read-heads.txt') if (out/n).exists()]
        tar=folder/'earned-shoulder.tgz'
        subprocess.run(['tar','-I','gzip -1','-cf',str(tar),'-C',str(out),*names],check=True)
        receipts={str(f.relative_to(out)):digest(f) for n in names for f in ([out/n] if (out/n).is_file() else (out/n).rglob('*.json')) if f.is_file() and f.stat().st_size<100000}
        write(folder/'checkpoint.json',dict(case=a.case,archive=digest(tar),selector=digest(a.selector),receipts=receipts,
            complete=(out/'true-rim.json').is_file() and (out/'measured.json').is_file()))
        return
    if a.phase=='restore':
        for label in ('center','keep'):package(work,Path(os.environ['GITHUB_WORKSPACE']),label)
        verify(work,Path(os.environ['GITHUB_WORKSPACE']))
        archive_input(work,out,a.selector)
    record,old,rec,sh=identities(work/'null-native',a.target,a.design,a.lineage)
    row,field,geom=select(out/'annulus',a.target,a.selector,a.case)
    assert row['native_boundary_sha256']==rec['true_cut'] and row['anchor_field_sha256']==rec['field']
    cut=old.native/'independent-cut/boundary.npz'
    _,trace=original_trace(field,geom,cut,old.field,rec)
    assert trace['actual_original_rows']<2e-9 and trace['actual_domain']>0
    selected=dict(case=a.case,fraction=row['fraction'],field=digest(field),geometry=digest(geom),metric=row['metric'],
           selector=digest(a.selector),parent_target=digest(a.target),parent_archive=read(a.selector)['inner'],original=trace,
           original_history=digest(out/'annulus/history.json'),true_parent_cut=rec['true_cut'],true_parent_field=rec['field'])
    if a.phase in ('restore','check'):
        write(out/'selected-input.json',selected);print('VERIFIED_EARNED_PARTIAL',json.dumps(selected),flush=True);return
    assert read(out/'selected-input.json')==selected
    actual=measure(field,geom);parent=read(work/'null-native/actual-spectra.json')['actual']
    write(out/'actual-spectra.json',dict(parent=parent,new=actual,source=selected))
    shoulder_return(SimpleNamespace(center=source,out=out,target=a.target),old,rec,cut,sh,accepted=(row,field,geom))
    current=true_rim(field,out/'shoulder/dirichlet-001');before=true_rim(old.field,old.shoulder)
    write(out/'true-rim.json',dict(selected=selected,parent=before,actual=current,
         spectrum=digest(out/'actual-spectra.json'),original_shoulder=digest(out/'measured.json')))
    print('ACTUAL_EARNED_PAIR',a.case,current['G'],current['full_circle'],current['darboux']['independent_second'],flush=True)

if __name__=='__main__':
    if '--watch-rules' in sys.argv:watched_stage(Path(__file__))
    else:main()
