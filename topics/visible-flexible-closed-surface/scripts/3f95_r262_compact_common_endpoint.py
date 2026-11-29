#!/usr/bin/env python3
"""Produce the six exact R21 endpoint inputs consumed by CommonCutSource.

If an actual whole-tail query cache is already available, use --from-cache
and its matching --from-report. Otherwise process the 24 verified original
compressed pieces once, without storing them. A shared --raw-directory also
works. All native cuts can reuse the resulting small packet and report.
"""
import argparse
from fractions import Fraction as Q
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path
import urllib.request
import numpy as np


HERE=Path(__file__).resolve().parent
MANIFEST='cc23977e25a09c34db91723dd784cab4b18b89e325fc2ca2fb8dd7ee6866a104'
NAMES=('endpoint_numerator','endpoint_denominator','first','second','planar_modes','height_modes')


def load(stem):
    path=HERE/(stem+'.py')
    spec=importlib.util.spec_from_file_location(stem,path)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def file_sha(path):
    h=hashlib.sha256()
    with path.open('rb') as fd:
        for block in iter(lambda:fd.read(1024**2),b''):
            h.update(block)
    return h.hexdigest()


def endpoint(meta,rawdir):
    ref=load('3f95_r262_reference_frames')
    src=load('3f95_r262_reconstruct')
    ids=load('6a65-m12-stream-tail-exact-endpoint').BLOBS
    geo=meta['radialGeometry'];fmt=meta['format'];C=fmt['coefficientCount']
    scale=Q(int(geo['normalization']['numerator']),int(geo['normalization']['denominator']))
    cursor=Q(geo['innerAnchor'])
    count=0;pos=None;previous=None
    for f in meta['files']:
        name=Path(f['path']).name
        key=name.split('-raw')[1].split('.f64')[0].replace('-part','-')
        if rawdir is None:
            url=f'https://raw.githubusercontent.com/{src.REPO}/{src.PIN}/{src.TOPIC}/notes/{name}'
            with urllib.request.urlopen(url,timeout=120) as response:
                raw=response.read()
        else:
            raw=(rawdir/name).read_bytes()
        src.check(raw,ids[key],f['bytes'],f['sha256'])
        a=np.frombuffer(gzip.decompress(raw),dtype='<f8').reshape(f['rows'],f['columns'])
        if previous is not None and not np.array_equal(previous,a[0]):
            raise ValueError('Actual original tail adjacency failed')
        previous=a[-1].copy()
        v=a[:,2:2+4*C].reshape(len(a),4,C)
        if pos is None:
            pos=[Q.from_float(float(vv)) for vv in v[0,0]]
        if not np.isfinite(v).all() or not np.isfinite(a[1:,-1]).all() or np.any(a[1:,-1]<=0):
            raise ValueError('Invalid literal binary64 source')
        (ell,),unit=ref.dyadic_rows(a[1:,-1])
        (F,S),uf=ref.dyadic_rows(v[:,1],v[1:,3])
        (D,),ud=ref.dyadic_rows(v[:,2])
        a1=(ell[:,None]*(7*(F[:-1]+F[1:])+16*S)).sum(axis=0)
        a2=((ell*ell)[:,None]*(D[:-1]-D[1:])).sum(axis=0)
        b1=scale*unit*uf/30
        b2=scale*scale*unit*unit*ud/60
        pos=[p+b1*int(x)+b2*int(y) for p,x,y in zip(pos,a1,a2)]
        cursor+=scale*unit*int(sum(ell));count+=len(ell)
        first=v[-1,1].copy();second=v[-1,2].copy()
    if len(meta['files'])!=24 or C!=141 or count!=18552 or cursor!=Q(geo['outerAnchor']):
        raise ValueError('Incomplete true R21 tail endpoint')
    return dict(endpoint_numerator=np.array([str(z.numerator) for z in pos]),
                endpoint_denominator=np.array([str(z.denominator) for z in pos]),
                first=first.astype('<f8'),second=second.astype('<f8'),
                planar_modes=np.asarray(fmt['planarModes'],dtype='<i8'),
                height_modes=np.asarray(fmt['heightModes'],dtype='<i8'))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--raw-directory',type=Path)
    p.add_argument('--from-cache',type=Path)
    p.add_argument('--from-report',type=Path)
    p.add_argument('--compare-cache',type=Path,help='Optional independent standard endpoint or full query cache')
    o=p.parse_args()
    if bool(o.from_cache)!=bool(o.from_report) or (o.from_cache and o.raw_directory):
        p.error('Select either one bound cache/report pair or the verified raw source')
    manifest=HERE.parent/'notes/2026-11-09-db6f-tail-inc-flat17-m12-critical-r01-s64-q512-manifest.json'
    if file_sha(manifest)!=MANIFEST:
        raise ValueError('Different physical R21 manifest')
    cache=Path(str(o.out)+'.endpoint.npz')
    if o.out.exists() or cache.exists():
        raise FileExistsError('A fresh compact endpoint receipt is required')
    o.out.parent.mkdir(parents=True,exist_ok=True)
    meta=json.loads(manifest.read_text())
    if o.from_cache:
        input_report=json.loads(o.from_report.read_text())
        if input_report['manifest_sha256']!=MANIFEST or file_sha(o.from_cache)!=input_report['endpoint_cache_sha256']:
            raise ValueError('Existing source cache does not match its original report')
        with np.load(o.from_cache,allow_pickle=False) as z:
            arrays={k:z[k].copy() for k in NAMES}
        source=dict(existing_cache_sha256=file_sha(o.from_cache),existing_report_sha256=file_sha(o.from_report))
    else:
        arrays=endpoint(meta,o.raw_directory)
        source=dict(original_source_pieces=24,original_integrated_spans=18552,
                    compressed_bytes=sum(f['bytes'] for f in meta['files']))
    if o.compare_cache is not None:
        with np.load(o.compare_cache,allow_pickle=False) as z:
            for k in NAMES:
                if not np.array_equal(arrays[k],z[k]):
                    raise ArithmeticError('Independent original endpoint values differ in '+k)
        source['independent_six_array_equality_sha256']=file_sha(o.compare_cache)
    if (len(arrays['endpoint_numerator'])!=141 or len(arrays['endpoint_denominator'])!=141 or
        [len(arrays[k]) for k in ('first','second')]!=[141,141] or
        not np.array_equal(arrays['planar_modes'],meta['format']['planarModes']) or
        not np.array_equal(arrays['height_modes'],meta['format']['heightModes'])):
        raise ValueError('Actual physical six-component payload shape changed')
    np.savez_compressed(cache,**arrays)
    receipt=dict(schema='3f95-original-R21-compact-common-cut-endpoint-v1',manifest_sha256=MANIFEST,
                 script_sha256=file_sha(Path(__file__)),endpoint_cache_sha256=file_sha(cache),
                 endpoint_cache_bytes=cache.stat().st_size,components=list(NAMES),source=source)
    o.out.write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
    print(json.dumps(receipt,sort_keys=True),flush=True)


if __name__=='__main__':
    main()
