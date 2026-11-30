"""Resume exact R262 G12 query evaluation after any complete original raw block.

The verified h487 receipt already pays the continuous original-source and
diagnostic bounds. Only new evaluation points are added. Every block binds
its actual predecessor, and a complete canonical whole-archive check binds
all fifteen result arrays to the archived R262 source before publication.
"""
import argparse
import bisect
from fractions import Fraction as Q
import gzip
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import numpy as np

H487='9e52284f3d2aafbccaa934bb858d83b6afed40d54703f169a98eb21deddd2810'
G12='568d2e7d079f67b05ea28044247ea9fbd0d76bc7815cfc0fab33fa27baedc4d6'
QUERY='9e3c21b04dfbfcf9b0dad933e47751893a5e9eb89b4099f2042f23114dbe3a37'
STREAM='8e365c5674eeea6ab3ec17e30caac1f2c16c8f12ff50d6d365bcfa1d62accedd'


def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def load(p):
    s=importlib.util.spec_from_file_location(p.stem,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


def read(p):return json.loads(p.read_text())


def save(p,**arrays):
    tmp=p.with_suffix('.pending')
    with tmp.open('wb') as f:np.savez_compressed(f,**arrays)
    os.replace(tmp,p)


def row_values(stream,values,lengths,nodes,scale,radii,start,stop,seed,s1,s2):
    C=values.shape[2]
    result=np.empty((stop-start,3,C),dtype=np.longdouble)
    groups={}
    for qi in range(start,stop):
        i=max(0,min(len(lengths)-1,bisect.bisect_right(nodes,radii[qi])-1))
        groups.setdefault(i,[]).append((qi-start,(radii[qi]-nodes[i])/(scale*lengths[i])))
    for j in range(C):
        d=[Q(float(v)) for v in values[:,1,j]]
        dd=[Q(float(v)) for v in values[:,2,j]]
        midpoint=[Q(float(v)) for v in values[1:,3,j]]
        a,b=s1[j],s2[j]
        for i,ell in enumerate(lengths):
            if i in groups:
                pos=seed[j]+scale*a/30+scale*scale*b/60
                for qi,t in groups[i]:
                    jet=stream.span_jet(pos,d[i],d[i+1],dd[i],dd[i+1],midpoint[i],scale*ell,t)
                    result[qi,:,j]=[stream.ld(v) for v in jet]
            a+=ell*(7*(d[i]+d[i+1])+16*midpoint[i])
            b+=ell*ell*(dd[i]-dd[i+1])
        s1[j],s2[j]=a,b
    return result


def deep(stream,radii,inner,cuff,triple):
    C=len(triple[0]);out=np.empty((len(radii),3,C),np.longdouble);h=inner-cuff
    for j,(a0,a1,a2) in enumerate(zip(*triple)):
        c3=10*a0-4*h*a1+h*h*a2/2;c4=-15*a0+7*h*a1-h*h*a2;c5=6*a0-3*h*a1+h*h*a2/2
        for i,r in enumerate(radii):
            t=(r-cuff)/h
            out[i,:,j]=[stream.ld(z) for z in (c3*t**3+c4*t**4+c5*t**5,
                 (3*c3*t*t+4*c4*t**3+5*c5*t**4)/h,(6*c3*t+12*c4*t*t+20*c5*t**3)/(h*h))]
    return out


def main():
    p=argparse.ArgumentParser();p.add_argument('--scripts',type=Path,default=Path(__file__).resolve().parent)
    p.add_argument('--work',type=Path,required=True);p.add_argument('--manifest',type=Path,required=True)
    p.add_argument('--blocks',type=Path,required=True);a=p.parse_args();a.blocks.mkdir(parents=True,exist_ok=True)
    s=a.scripts;w=a.work
    oldr=w/'h487-base'/'entire-half-exact-tail-queries.json';old=read(oldr);oldz=Path(str(oldr)+'.npz')
    grid=w/'h2-c2-m48-g12-04r1';qfile=grid/'grid.json.queries.json';report=grid/'exact-tail-queries.json';cache=Path(str(report)+'.npz')
    identity=load(s/'3f95_r262_query_identity.py')
    if report.exists():
        if read(report)['endpoint_cache_sha256']!=sha(cache) or identity.source_identity(cache)['canonical_archive_sha256']!=G12:
            raise ValueError('Prior final G12 output differs')
        return
    streamer=s/'6a65-m12-stream-tail-multiple-diagnostic-windows.py'
    if sha(streamer)!=STREAM or old['script_sha256']!=STREAM or sha(oldz)!=old['endpoint_cache_sha256'] or sha(qfile)!=QUERY:
        raise ValueError('Original registered input mismatch')
    if identity.source_identity(oldz)['canonical_archive_sha256']!=H487:raise ValueError('Historical h487 numeric payload differs')
    if sha(a.manifest)!=old['manifest_sha256']:raise ValueError('Wrong raw manifest')
    stream=load(streamer);meta=read(a.manifest);geo=meta['radialGeometry'];C=meta['format']['coefficientCount']
    scale=Q(int(geo['normalization']['numerator']),int(geo['normalization']['denominator']))
    inner,outer=Q(geo['innerAnchor']),Q(geo['outerAnchor']);cuff=Q(float(meta['parameters']['rCuff']))
    targets=sorted({Q(t) for t in read(qfile)['radii']})
    with np.load(oldz,allow_pickle=False) as z:old_q=[Q(str(x)) for x in z['query_fraction']]
    inherited=set(old_q);radii=[r for r in targets if r not in inherited]
    if len(targets)!=13185 or len(radii)!=8554 or not inherited<=set(targets):raise ValueError('Wrong source query union')
    begin=bisect.bisect_left(radii,inner);pos=inner
    s1=[Q(0)]*C;s2=[Q(0)]*C;prev=None;triple=None;binding=sha(Path(__file__))+H487+QUERY
    blocks=[];spans=0
    for j,(info,registered) in enumerate(zip(meta['files'],old['source_blocks'],strict=True)):
        raw=w/'raw-cache'/Path(info['path']).name;data=raw.read_bytes()
        if (len(data)!=info['bytes'] or hashlib.sha256(data).hexdigest()!=registered['sha256'] or info['sha256']!=registered['sha256']
                or hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()!=registered['git_blob']):
            raise ValueError('Physical original raw block mismatch')
        A=np.frombuffer(gzip.decompress(data),'<f8').reshape(info['rows'],info['columns']);del data
        if prev is not None and not np.array_equal(prev,A[0]):raise ValueError('Original adjacent raw rows differ')
        prev=A[-1].copy();V=A[:,2:2+4*C].reshape(len(A),4,C)
        if triple is None:triple=[[Q(float(v)) for v in V[0,k]] for k in range(3)]
        lengths=[Q(float(x)) for x in A[1:,-1]]
        nodes=[pos]
        for length in lengths:nodes.append(nodes[-1]+scale*length)
        end=bisect.bisect_right(radii,nodes[-1]);dest=a.blocks/f'raw-{j:02d}.npz'
        key=hashlib.sha256((binding+registered['sha256']+str(pos)+str(nodes[-1])+str([begin,end])).encode()).hexdigest()
        if not dest.exists():
            co=row_values(stream,V,lengths,nodes,scale,radii,begin,end,triple[0],s1,s2)
            save(dest,key=key,s1=[str(x) for x in s1],s2=[str(x) for x in s2],co=co,rows=[begin,end])
        with np.load(dest,allow_pickle=False) as z:
            if str(z['key'])!=key or tuple(z['rows'])!=(begin,end):raise ValueError('Checkpoint identity mismatch')
            s1=[Q(str(x)) for x in z['s1']];s2=[Q(str(x)) for x in z['s2']]
        blocks.append(dest);spans+=len(lengths);begin=end;pos=nodes[-1];binding=sha(dest)
        print(json.dumps(dict(block=j+1,spans=spans,covered_new_to=end,end=str(pos),sha=binding)),flush=True)
    if len(blocks)!=24 or pos!=outer or spans!=18552 or begin!=len(radii):raise ValueError('Incomplete original raw coverage')
    with np.load(oldz,allow_pickle=False) as z:
        endpoint=[Q(str(n)+'/'+str(d)) for n,d in zip(z['endpoint_numerator'],z['endpoint_denominator'])]
        if endpoint!=[v+scale*x/30+scale**2*y/60 for v,x,y in zip(triple[0],s1,s2)]:raise ValueError('Wrong exact common endpoint')
        copied={k:z[k] for k in z.files if k not in ('query_fraction','query_radius','coefficients')}
        co=np.lib.format.open_memmap(a.blocks/'merged.npy','w+',np.longdouble,(len(targets),3,C))
        rank={r:i for i,r in enumerate(targets)}
        co[[rank[q] for q in old_q]]=z['coefficients']
    nd=bisect.bisect_left(radii,inner);co[[rank[q] for q in radii[:nd]]]=deep(stream,radii[:nd],inner,cuff,triple)
    for b in blocks:
        with np.load(b,allow_pickle=False) as z:
            lo,hi=map(int,z['rows']);co[[rank[q] for q in radii[lo:hi]]]=z['co']
    save(cache,**copied,query_fraction=np.asarray([str(r) for r in targets]),query_radius=np.asarray([stream.ld(r) for r in targets]),coefficients=co)
    ident=identity.source_identity(cache)
    if ident['canonical_archive_sha256']!=G12:raise ValueError('Canonical G12 archive differs: '+str(ident))
    updated=dict(old,script_sha256=sha(__file__),schema='R262-checkpointed-original-source-query-extension-v1',
          query_file_sha256=sha(qfile),endpoint_cache_sha256=sha(cache),queries=len(targets),old_queries=len(old_q),
          new_distinct_queries=len(radii),original_Fraction_streamer_sha256=STREAM,old_report_sha256=sha(oldr),
          source_blocks=old['source_blocks'],canonical_archive_sha256=G12,verified_local_raw_blobs=24,
          original_exact_source_unchanged=True,original_g_unchanged=True,old_query_values_copied_without_refit=True)
    tmp=report.with_suffix('.pending');tmp.write_text(json.dumps(updated,indent=2,allow_nan=False)+'\n');os.replace(tmp,report)
    print(json.dumps(dict(original_archive_sha256=sha(cache),canonical_archive_sha256=G12,phase='G12 ready')),flush=True)

if __name__=='__main__':main()
