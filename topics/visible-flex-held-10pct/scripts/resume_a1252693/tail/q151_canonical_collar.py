"""Develop the canonical finite collar from a verified original core, without re-evaluating its F/J."""
import argparse
import gzip
import hashlib
import json
import struct
import subprocess
import sys
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from q151_annulus import digest


def read(p):
    return json.loads(p.read_bytes())


def write(p,obj):
    tmp=p.with_suffix('.tmp')
    tmp.write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')
    tmp.replace(p)


def run(program,*args):
    subprocess.run([sys.executable,str(Path(__file__).resolve().with_name(program)),*map(str,args)],check=True)


def same_words(a,b):
    return np.asarray(a,dtype='<f8').tobytes()==np.asarray(b,dtype='<f8').tobytes()


def build(native,root,boundary,field,out,portable=None,wires=None):
    out.mkdir(exist_ok=True,parents=True)
    bind=read(native/'binding.json');cfg=read(native/'runtime.json');ready=read(native/'ready.json')
    ret=read(boundary.with_name('return.json'));last=read(root/'history.json')[-1]
    st=root/'verified-state.npz';ssha=digest(st);m=cfg['modes'];n=cfg['depth']*144
    assert ret['verified'] and (ret.get('verified_nonlinear_deep') or 'audit' in ret)
    assert ret['saved_root']==ssha and ret['field']==bind['annulus_sha256']==digest(field)
    assert ret['metric']==bind['annulus_geometry'] and ret['boundary_sha256']==digest(boundary)
    assert ret['J_shape']==[3*m+2,m] and ret['root_blocks']==last['blocks']
    assert last['fresh_jacobian'] and max(last['blocks'].values())==last['norm']<1e-9
    assert min(last['A'],last['D'])>0 and last['A']==ret['min_A'] and last['D']==ret['min_D']
    if portable:
        assert read(portable/'binding.json')==bind
        dat=read(portable/'runtime.json')
        for key in ('depth','modes','steps','quadrature','spacing','linearFar','linearSteps','physicalSlopeFactor','shootingParts'):
            assert dat[key]==cfg[key]
        previous=read(portable/'ready.json')
        assert previous['cut']==ready['cut']
        for key in ('depth','physicalDepth','rCuff','microParent','physicalSlopeFactor','curvatureBound','slopeCap','capMode',
                    'protectCell','pulseCaps','valleyCaps','warpWeightLevels'):
            assert previous['parameters'][key]==ready['parameters'][key]
        prev=read(portable/'initial-export.json');curr=read(native/'initial-export.json')
        assert prev['authenticated_original_first_input']==curr['authenticated_original_first_input']
        assert prev['token']==curr['token'] and prev['stages']==curr['stages']==n
    with np.load(st) as z,np.load(boundary) as cu,np.load(field) as f:
        Y=z['states'];G=z['graph'];assert Y.shape==(n+1,2*m) and G.shape==(m,m)
        assert np.isfinite(Y).all() and np.isfinite(G).all() and float(z['linear_backward_error'])<1e-11
        assert cu['geometry'].item()==f['geometry'].item()==ret['metric'] and cu['source_field'].item()==ret['field']
        assert same_words(cu['U'],bind['normalized_U']) and same_words(cu['U'],f['y'][:m,0])
        box=native/'native-fields';meta=json.loads(gzip.decompress((box/'static-metadata.json.gz').read_bytes()))
        wire=bytearray((box/'static-template.bin').read_bytes());struct.pack_into('<i',wire,40,1)
        assert len(meta['stages'])==n
        for i,stage in enumerate(meta['stages']):
            off=int(stage['initialOffset']);wire[off:off+16*m]=np.asarray(Y[i+1],'<f8').tobytes()
        dh=hashlib.sha256(wire[:44]);dh.update(memoryview(wire)[108:]);token=dh.hexdigest()
        assert token==last['input_fingerprint']
        wire[44:108]=token.encode();input_sha=hashlib.sha256(wire).hexdigest();del wire
    if wires:
        def matches(p):
            with p.open('rb') as f:f.seek(44);return f.read(64)==token.encode()
        found=next(p for p in sorted(wires.glob('*.input')) if matches(p))
        assert digest(found)==input_sha and digest(found.with_suffix('.output'))==last['output_sha256']
    patch=out/'terminal';dev=out/'developed.json'
    run('q151_terminal_patch.py','--work',native,'--root',root,'--out',patch)
    run('q151_developed_patch.py','--work',native,'--root',root,'--patch',patch,'--out',dev)
    z=read(dev);p=read(patch/'patch.json');circles=read(patch/'circles.json')
    assert Q(circles['flat_radius'])==Q(float(.295))-Q(float(.245))>0
    assert p['cuff']<p['rotational_radius']<p['terminal'] and p['cuff']==circles['flat_radius']*bind['h']
    assert z['source_state']==ssha and z['depth']==cfg['depth'] and z['metric']==ret['metric']
    row=dict(field=ret['field'],metric=z['metric'],depth=z['depth'],modes=m,stages=n,source_state=ssha,
             native_binding=digest(native/'binding.json'),runtime=digest(native/'runtime.json'),cut_boundary=digest(boundary),
             root_input_fingerprint=token,original_FJ_input_sha256=input_sha,original_FJ_output_sha256=last['output_sha256'],
             original_FJ_wire_pair_verified=bool(wires),fixed_cuff=p['cuff'],fixed_cuff_factor=str(Q(circles['flat_radius'])),
             developed=digest(dev),circle_provenance=digest(patch/'circle-source.json'),
             collar_metric=z['relative_metric_operator'],collar_K=z['absolute_principal_curvature'],
             collar_hessian=z['hessian_change'],scope='Bound finite developed terminal collar and exactly rotational inner disk; full core/annular seam and the marked family require separate checks.')
    write(out/'return.json',row);print(json.dumps(row),flush=True);return row


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('native','root','boundary','field','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--portable',type=Path,help='Compare a reinstalled native working directory to the source-bound archived factory binding')
    p.add_argument('--wires',type=Path,help='Also verify the saved authentic final input/output pair byte by byte')
    a=p.parse_args();build(a.native,a.root,a.boundary,a.field,a.out,a.portable,a.wires)


if __name__=='__main__':main()
