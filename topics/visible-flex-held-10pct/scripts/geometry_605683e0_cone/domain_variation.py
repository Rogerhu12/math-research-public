"""Evaluate the full-domain zero-field derivative of the native positive leading factor A."""
import argparse
import base64
import gzip
import json
from hashlib import sha256
import os
from pathlib import Path
import subprocess

import numpy as np
from spatial_bootstrap import PREFIX, digest, materialize, once, read, write


def native_modules(scripts, config, work):
    radius = read(config)['rCut']
    materialize(scripts, config, work, [radius])
    base = scripts/(PREFIX+'base.mjs')
    weighted = scripts/(PREFIX+'weighted.mjs')
    subdivision = scripts/'950f-tail-subdivision.mjs'
    if (digest(base) != '70f307aae197bc0e2892ab0915093a6281311f8f04a519667c4d84545001a67f'
        or digest(weighted) != '03e86290902b80c0325fe7f21987159e7a10714bb73e43033ad67783f5721f2c'
        or digest(subdivision) != 'e44317579d483147aa7fe73b086aba059695aa0f675b831c178902a2c0cb62e6'):
        raise ValueError('Different physical meridian or original subdivided linear graph')
    cache = Path(__file__).resolve().parents[1]/'resume_605683e0/q20/packed_cache.mjs'
    packed = scripts/(PREFIX+'domain-cache.mjs')
    packed.write_text('import {PackedPointCache} from '+json.dumps(cache.as_uri())+';\n'+
                      once(base.read_text(), 'const cache=new Map();entry.point=x=>',
                           'const cache=new PackedPointCache();entry.point=x=>'))
    physical = scripts/(PREFIX+'domain-weights.mjs')
    physical.write_text(once(weighted.read_text(), './'+base.name, './'+packed.name))
    return physical, subdivision


def derivative(rows, graph, height):
    mu,ri,wi,ro,wo,ratio,cell,segment = np.asarray(rows).T
    if len(rows)!=1152 or len(height)!=24:
        raise ValueError('Expected the full signed 24-mode input and 1152 physical stages')
    def decoded(key):
        return np.asarray([np.frombuffer(base64.b64decode(v),dtype='<f8') for v in graph[key]])
    G, gains = decoded('graphs'), decoded('gains')
    if gains.shape != (1152,24) or G.shape != (1153,24):
        raise ValueError('Unexpected complete native graph dimensions')
    if not all(np.isfinite(v).all() for v in (np.asarray(rows), np.asarray(height), G, gains)) or np.any(gains == 0) or np.any(ri <= 0) or np.any(ro <= 0) or np.any(wi <= 0) or np.any(wo <= 0):
        raise ValueError('Non-finite or nonphysical full-domain graph input')
    q0 = np.asarray(height)/ro[0]**4
    q = np.vstack((q0, q0/np.cumprod(gains,axis=0)))
    momentum = q*G
    modes = 2*np.arange(1,25)
    theta = np.arange(384)*2*np.pi/384
    cosine = np.cos(modes[:,None]*theta)
    def coefficients(y, pi, r, w, port):
        return ((np.sqrt(12)*mu*port/(r**4*w**2))[:,None]*pi
                - (r**3*w)[:,None]*y*modes[None,:]**2)
    inside = coefficients(q[1:],momentum[1:],ri,wi,np.ones(1152))
    outside = coefficients(q[:-1],momentum[:-1],ro,wo,ratio)
    values = np.stack((inside@cosine,outside@cosine))
    if not np.isfinite(values).all():
        raise ValueError('Full-domain linear derivative overflowed')
    side,stage,angle = np.unravel_index(values.argmin(),values.shape)
    vals = (inside,outside)[side][stage]*cosine[:,angle]
    return dict(stages=1152,positive_modes=24,angles=384,stage=int(stage),
                side=['inner','outer'][side],angle_index=int(angle),
                raw_cell=int(cell[stage]),raw_segment=int(segment[stage]),
                signed_leading_variation=float(values.min()),
                formal_floor_crossing=float(-.99/values.min()),
                per_mode_signed_here=vals.tolist(),
                individual_mode_sup_norms=np.max(np.abs([inside,outside]),axis=(0,1)).tolist(),
                first_two_graph_sha256=sha256(G[:,:2].tobytes()).hexdigest(),
                first_two_gains_sha256=sha256(gains[:,:2].tobytes()).hexdigest())


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('source','config','heights','out'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--node',default='node')
    a=p.parse_args()
    source,config,heights,work=[getattr(a,k).resolve() for k in ('source','config','heights','out')]
    work.mkdir(parents=True,exist_ok=False)
    cfg=read(config)
    if any(cfg[k]!=v for k,v in dict(depth=8,shootingParts=16,steps=4,modes=24,spacing=2,
                                          quadrature=384,linearFar=48,linearSteps=2048,orientation=1).items()):
        raise ValueError('Different original linear graph or cut representation')
    physical,subdivision=native_modules(source/'scripts',config,work)
    owner=work/'native.mjs'
    owner.write_text('import {createRecalibrationFactory} from '+json.dumps(physical.as_uri())+';\n'+
        'import {buildStableStageGraphs,subdividePhysical} from '+json.dumps(subdivision.as_uri())+';\n'+"""
import fs from 'node:fs';
import {gzipSync} from 'node:zlib';
const [config,graph,meridian]=process.argv.slice(2),cfg=JSON.parse(fs.readFileSync(config));
const physical=createRecalibrationFactory(cfg).assemble();
const stages=subdividePhysical(physical,cfg.depth,cfg.shootingParts);
const grid=buildStableStageGraphs(physical,stages,cfg);
const toBytes=rows=>rows.map(row=>Buffer.from(row.buffer,row.byteOffset,row.byteLength).toString('base64'));
fs.writeFileSync(graph,gzipSync(JSON.stringify({graphs:toBytes(grid.graphs),gains:toBytes(grid.gains)})));
const geometry=stages.cells.map(c=>{
 const p=c.profiles[0],a=p(0),b=p(1);
 return [c.mu,a.r,Math.exp(a.logw),b.r,Math.exp(b.logw),c.portRatio,c.rawCell,c.rawSegment];
});
fs.writeFileSync(meridian,JSON.stringify(geometry));
""")
    graph,meridian=work/'graph.json.gz',work/'geometry.json'
    src=source/'repro/source-root'
    env=dict(os.environ,VISIBLE_FLEX_SOURCE_ROOT=str(src),
             CLOSING_TAIL_CACHE=str(src/'topics/large-amplitude-twist-flex/scripts'))
    subprocess.run([a.node,owner,config,graph,meridian],check=True,env=env)
    with gzip.open(graph,'rt') as f:
        result=derivative(read(meridian),json.load(f),read(heights))
    result.update(config_sha256=digest(config),height_sha256=digest(heights),geometry_sha256=digest(meridian))
    write(work/'return.json',result)
    print(json.dumps(result),flush=True)


if __name__=='__main__':
    main()
