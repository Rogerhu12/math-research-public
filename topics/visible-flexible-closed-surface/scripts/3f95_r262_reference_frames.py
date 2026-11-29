#!/usr/bin/env python3
"""Export the original X+C reference frames on the registered R262 mesh grid.

Only the 33 tail radii whose positions are needed enter the point evaluator.
All 18,552 integrated source spans and all 141 channels enter the exact sums.
The resulting files are marked reference-only; none is the corrected field W.
"""
import argparse
import bisect
from fractions import Fraction as Q
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np


def load(path):
    s=importlib.util.spec_from_file_location(path.stem,path)
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dyadic_rows(*arrays):
    """One common binary exponent, exact integer mantissae, including subnormals."""
    packed=[]
    exponents=[]
    for a in arrays:
        mant,exp=np.frexp(a)
        m=np.ldexp(mant,53).astype(np.int64)
        packed.append((m,exp))
        if np.any(m):
            exponents.append(int(exp[m!=0].min()))
    e=min(exponents,default=53)
    shifted=[m.astype(object) << np.maximum(exp.astype(np.int32)-e,0).astype(object)
             for m,exp in packed]
    return shifted,Q(2)**(e-53)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--scripts',type=Path,default=Path(__file__).resolve().parent)
    p.add_argument('--work',type=Path,required=True)
    p.add_argument('--grid',type=Path,required=True,help='Actual registered G12 grid')
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    s,w,g,o=a.scripts.resolve(),a.work.resolve(),a.grid.resolve(),a.out.resolve()
    o.mkdir(parents=True,exist_ok=True)
    cache=o/'reference-source.npz'
    report=o/'reference-source.json'
    if cache.exists() or report.exists():
        raise FileExistsError('Use a fresh reference directory')
    grid=json.loads(g.read_text())
    if (grid['order'],grid['gauss'],len(grid['unit_mesh'])-1)!=(48,12,487):
        raise ValueError('Expected the registered h487/M48/G12 grid')
    recipe=Path(str(g)+'.queries.json')
    if sha(recipe)!=grid['query_file_sha256']:
        raise ValueError('Unbound query grid')
    candidates=sorted(set(map(Q,json.loads(recipe.read_text())['radii'])),reverse=True)
    rr=sorted(set(min(candidates,key=lambda r:abs(float(r)-v)) for v in np.linspace(
        float(candidates[0]),float(candidates[-1]),33)))
    if len(rr)!=33:
        raise ValueError('The registered mesh needs 33 distinct radii')
    old=load(s/'6a65-m12-stream-tail-multiple-diagnostic-windows.py')
    table=load(s/'6a65-m12-stream-tail-exact-endpoint.py').BLOBS
    original=load(s/'3f95_r262_reconstruct.py')
    manifest=s.parent/'notes/2026-11-09-db6f-tail-inc-flat17-m12-critical-r01-s64-q512-manifest.json'
    if sha(manifest)!=old.MANIFEST_SHA:
        raise ValueError('Wrong original manifest')
    meta=json.loads(manifest.read_text())
    fmt,rad=meta['format'],meta['radialGeometry']
    C=fmt['coefficientCount']
    cuff,inner,outer=Q.from_float(meta['parameters']['rCuff']),Q(rad['innerAnchor']),Q(rad['outerAnchor'])
    if rr[0]!=cuff or rr[-1]!=outer:
        raise ValueError('Missing physical cuff or cut')
    scale=Q(int(rad['normalization']['numerator']),int(rad['normalization']['denominator']))
    pos=None
    previous=None
    cursor=inner
    coeff=np.full((len(rr),3,C),np.nan,dtype=np.longdouble)
    covered=0
    for file in meta['files']:
        name=Path(file['path']).name
        key=name.split('-raw')[1].split('.f64')[0].replace('-part','-')
        raw=original.check((w/'raw-cache'/name).read_bytes(),table[key],file['bytes'],file['sha256'])
        rows=np.frombuffer(gzip.decompress(raw),dtype='<f8').reshape(file['rows'],file['columns'])
        if previous is not None and not np.array_equal(previous,rows[0]):
            raise ValueError('Raw source seam differs')
        previous=rows[-1].copy()
        v=rows[:,2:2+4*C].reshape(len(rows),4,C)
        if pos is None:
            pos=list(map(Q.from_float,v[0,0]))
            first0=list(map(Q.from_float,v[0,1]))
            second0=list(map(Q.from_float,v[0,2]))
            h=inner-cuff
            for j,r in enumerate(rr):
                if r>=inner:
                    break
                t=(r-cuff)/h
                for b,(x,d,dd) in enumerate(zip(pos,first0,second0)):
                    c3,c4,c5=10*x-4*h*d+h*h*dd/2,-15*x+7*h*d-h*h*dd,6*x-3*h*d+h*h*dd/2
                    vals=[t**3*(c3+t*(c4+t*c5)),t*t*(3*c3+t*(4*c4+t*5*c5))/h,
                          t*(6*c3+t*(12*c4+t*20*c5))/(h*h)]
                    coeff[j,:,b]=list(map(old.ld,vals))
        lens=list(map(Q.from_float,rows[1:,-1]))
        if min(lens)<=0:
            raise ValueError('Nonpositive original source span')
        nodes=[cursor]
        for h in lens:
            nodes.append(nodes[-1]+scale*h)
        (L,),unit_l=dyadic_rows(rows[1:,-1])
        (F,M),unit_f=dyadic_rows(v[:,1],v[1:,3])
        (D,),unit_d=dyadic_rows(v[:,2])
        inc1=L[:,None]*(7*(F[:-1]+F[1:])+16*M)
        inc2=(L*L)[:,None]*(D[:-1]-D[1:])
        mult1,mult2=scale*unit_l*unit_f/30,scale*scale*unit_l*unit_l*unit_d/60
        def position_at(i):
            s1,s2=inc1[:i].sum(axis=0),inc2[:i].sum(axis=0)
            return [x+mult1*int(y)+mult2*int(z) for x,y,z in zip(pos,s1,s2)]
        for j in range(bisect.bisect_left(rr,nodes[0]),bisect.bisect_right(rr,nodes[-1])):
            i=min(len(lens)-1,bisect.bisect_right(nodes,rr[j])-1)
            h=scale*lens[i]
            t=(rr[j]-nodes[i])/h
            for b,x in enumerate(position_at(i)):
                jets=old.span_jet(x,Q.from_float(v[i,1,b]),Q.from_float(v[i+1,1,b]),
                    Q.from_float(v[i,2,b]),Q.from_float(v[i+1,2,b]),Q.from_float(v[i+1,3,b]),h,t)
                coeff[j,:,b]=list(map(old.ld,jets))
        pos=position_at(len(lens))
        cursor=nodes[-1]
        covered+=len(lens)
    if cursor!=outer or covered!=18552 or not np.isfinite(coeff).all():
        raise ValueError('Incomplete exact source coverage')
    if not np.array_equal(coeff[-1,0],np.array(list(map(old.ld,pos)),np.longdouble)):
        raise ValueError('Endpoint from independent exact span quadrature differs')
    np.savez_compressed(cache,query_fraction=np.array(list(map(str,rr))),coefficients=coeff,
        endpoint_numerator=np.array([str(x.numerator) for x in pos]),
        endpoint_denominator=np.array([str(x.denominator) for x in pos]),
        first=v[-1,1],second=v[-1,2],planar_modes=fmt['planarModes'],height_modes=fmt['heightModes'])
    report.write_text(json.dumps({'schema':'3f95-R262-reference-mesh-exact-query-v1',
        'endpoint_cache_sha256':sha(cache),'manifest_sha256':sha(manifest),
        'query_file_sha256':sha(recipe),'original_source_spans':covered,'complete_continuous_proof':False})+'\n')
    entry=load(s/'6a65-m12-entire-half-closed-stl.py')
    cached=load(s/'2ecf-m12-h2-cached-direct-lm-v2.py')
    orig=entry.load
    def mesh_module(label,path):
        module=orig(label,path)
        if label=='closed_stl_whole':
            cached.cache_tail_apply(module.TailQueries,[])
        return module
    entry.load=mesh_module
    sys.argv=list(map(str,[entry.__file__,'--scripts',s,'--data',w/'m12-prefix-data.npz.gz',
        '--grid',g,'--query-report',report,'--query-cache',cache,'--reference-only',
        '--angular',216,'--prefix-intervals',64,'--tail-intervals',32,'--out',o/'mesh-manifest.json']))
    entry.main()


if __name__=='__main__':
    main()
