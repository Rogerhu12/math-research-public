"""Certify an inverse and a cut graph for one saved full, finite native F/J matrix."""
import argparse
import base64
import gzip
import hashlib
import json
import platform
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from scipy.linalg import qr, solve
from threadpoolctl import threadpool_limits

from native_grassmann import digest, original_system, read


def checked_source(a, scratch):
    native, ref = a.native, a.reference_native
    # The portable archive may omit the uncompressed graph. Reconstruct its whole
    # value from the named immutable packed graph, without modifying the archive.
    packed = json.loads(gzip.decompress(a.packed_graph.read_bytes()))
    packed_sha = digest(a.packed_graph)
    assert packed_sha == read(native/'binding.json')['actual_graph']
    graph = read(ref/'graph.json')
    for key in ('graphs','gains'):
        assert len(packed[key]) == len(graph[key])
        for saved, row in zip(packed[key],graph[key],strict=True):
            assert base64.b64decode(saved,validate=True) == np.asarray(row,dtype='<f8').tobytes()
    archived = native
    if not (native/'graph.json').exists() and not (a.root.parent/'circles/return.json').exists():
        native = scratch/'verified-native';native.mkdir()
        for name in ('binding.json','runtime.json','ready.json'):
            (native/name).symlink_to((archived/name).resolve())
        (native/'graph.json').symlink_to((ref/'graph.json').resolve())
    result = original_system(native,a.root,a.wire,ref)
    records,rho,y,height,scales,far,radius,identity = result
    source_ready, ref_ready=read(archived/'ready.json'),read(ref/'ready.json')
    original_par=source_ready['parameters'].copy();reference_par=ref_ready['parameters'].copy()
    for x in (original_par,reference_par):
        x.pop('traceFile',None)
        # The fixed spatial subdivision and port do not involve the per-piece RK count.
        x.pop('steps',None)
        x.pop('auditSteps',None)
    assert original_par==reference_par and source_ready['cut']==ref_ready['cut']
    assert source_ready['linearSlope']==ref_ready['linearSlope']
    assert original_par['a']==2.75 and original_par['shootingParts']==16
    sub=ref/'chord-source/scripts/950f-tail-subdivision.mjs'
    assert digest(sub)=='e44317579d483147aa7fe73b086aba059695aa0f675b831c178902a2c0cb62e6'
    original_rho=np.ones(len(rho));original_rho[::144]=np.float64(6.727171322029716)
    assert np.array_equal(original_rho,rho)
    identity.update(original_port_array=hashlib.sha256(np.asarray(rho,dtype='<f8').tobytes()).hexdigest(),
                    original_packed_graph=packed_sha,original_ready=digest(archived/'ready.json'),
                    reference_ready=digest(ref/'ready.json'),original_subdivision_source=digest(sub))
    return records,rho,y,scales,far,identity


def verify(a):
    assert sys.byteorder=='little' and platform.machine() in ('x86_64','AMD64')
    out=a.out;out.mkdir(parents=True,exist_ok=False)
    cpp=Path(__file__).with_suffix('.cpp');flags=['-O2','-std=c++17','-frounding-math','-fno-fast-math','-ffp-contract=off']
    with tempfile.TemporaryDirectory(dir=out) as scratchdir:
        scratch=Path(scratchdir)
        records,rho,y,scales,far,identity=checked_source(a,scratch)
        m=len(far);k=2*m;n=len(records);identity['stages']=n;identity['modes']=m
        d=np.r_[np.ones(m),np.maximum(1,abs(far))]
        p=np.empty((n+1,m),dtype='<i4');b=np.empty((n+1,k,m));v=np.empty((n,m,m));eye=np.eye(m)
        def stage_j(i):
            j=records['jac'][i,:k].copy();j[m:]/=rho[i]
            return j
        # Trial frames and inverses may be inaccurate. Only the independent directed
        # checker decides whether these values define a certificate.
        def chart(i,t):
            indices=np.arange(m) if i in (0,n) else qr(t.T,mode='economic',pivoting=True,check_finite=False)[2][:m]
            p[i]=indices;z=t[indices];b[i]=solve(z.T,t.T,check_finite=False).T;b[i,indices]=eye
            if i<n:v[i]=solve(z,eye,check_finite=False)
        chart(n,np.vstack((eye,np.diag(far/d[m:]))))
        for i in reversed(range(n)):
            j=stage_j(i)*(d[None,:]/d[:,None])*(scales[i+1]/scales[i]);chart(i,j@b[i+1])
        if a.claim_root:
            receipt=read(a.claim_root/'return.json')
            for key in ('source_root','final_original_input','final_original_output','original_fingerprint','field','metric'):
                assert receipt[key]==identity[key],key
            assert receipt['root']==digest(a.claim_root/'verified-state.npz')
            with np.load(a.claim_root/'verified-state.npz') as z:
                assert z['states'].tobytes()==y.tobytes();claim=z['graph']
            identity['claimed_root']=receipt['root']
        else:
            claim=d[m:,None]*b[0,m:]
        assert claim.shape==(m,m) and np.all(np.isfinite(claim))
        np.save(out/'claim-graph.npy',claim,allow_pickle=False)
        np.savez_compressed(out/'trial-frames.npz',P=p,B=b,V=v)
        wire=scratch/'interval-input.bin'
        with wire.open('wb') as target:
            def put(x,dtype='<f8'):target.write(np.ascontiguousarray(x,dtype=dtype).tobytes())
            put([n,m],'<i4');put(far);put(scales)
            for i in range(n+1):put(p[i],'<i4');put(b[i])
            for i in range(n):put(stage_j(i));put(v[i])
            put(claim)
        identity['checker_input']=digest(wire)
        binary=scratch/'checker'
        subprocess.run(['g++',*flags,str(cpp),'-o',str(binary)],check=True)
        subprocess.run([str(binary),str(wire),str(out/'bounds.hex')],check=True)
        if a.save_input:
            with wire.open('rb') as src,gzip.open(out/'checker-input.bin.gz','wb',compresslevel=1) as dest:
                shutil.copyfileobj(src,dest)
        numbers=list(map(float.fromhex,(out/'bounds.hex').read_text().splitlines()))
        assert len(numbers)==7+m
        keys=('max_local_left_residual','contraction','balanced_coordinate_c','balanced_inverse',
              'original_scaled_inverse','homogeneous_coordinate_error','claim_graph_infinity_error')
        report=dict(**identity,**dict(zip(keys,numbers[:7],strict=True)),claim_row_sum_errors=numbers[7:],
                    original_matrix='assembled binary64 in original unscaled node coordinates',
                    finite_certificate=True,original_scaled_norm='every original node times original cut scale / original node scale',
                    compiler=subprocess.check_output(['g++','--version'],text=True).splitlines()[0],flags=flags,
                    checker=digest(cpp),checker_binary=digest(binary),driver=digest(Path(__file__)),
                    original_system_reader=digest(Path(__file__).with_name('native_grassmann.py')),
                    trial=digest(out/'trial-frames.npz'),claim=digest(out/'claim-graph.npy'),output=digest(out/'bounds.hex'))
    (out/'return.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('native','root','wire','reference-native','packed-graph','out'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--claim-root',type=Path,help='Optional checked native_grassmann output for the same F/J.')
    p.add_argument('--save-input',action='store_true',help='Retain the complete C++ checker input for independent replay.')
    with threadpool_limits(limits=1):verify(p.parse_args())
