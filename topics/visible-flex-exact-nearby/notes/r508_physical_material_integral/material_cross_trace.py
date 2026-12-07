"""Verified cross entries for different incident orders on the same full material band."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from material_mobius_wave_design import PolynomialWave, polynomial_probe
from r508_material_scalar import Ball, Scalar, root_table
from r508_material_taylor import Taylor
from r508_material_field import scalar_fields
from verified_material_wave_panels import ScalarAngular, WaveAngular

def extract(data, notes, sections, out, side, orders):
    P=PolynomialWave(data,data/'metric6.json',1536,-1.0058324694667465e-11)
    labels=P.label(notes,sections)
    for j in orders:
        polynomial_probe(P,labels,side,j,268,start_panel=len(P.clock)+1,trial_dir=out)
        f=out/f'j{j}-cut268-side{side}.bin'
        with f.open('rb') as stream:
            digest=hashlib.file_digest(stream,'sha256').hexdigest()
        row_bytes=8*(1+4*269)
        with f.open('rb') as stream:
            if side==0:stream.seek(-2*row_bytes,2)
            edge=stream.read(2*row_bytes)
        if len(edge)!=2*row_bytes:raise RuntimeError('incomplete two-row material trace')
        path=out/f'north-{j}-{side}.bin'
        path.write_bytes(edge)
        spec={'hash':digest,'northTraceHash':hashlib.sha256(edge).hexdigest()}
        (out/f'hash-{j}-{side}.json').write_text(json.dumps(spec))
        f.unlink()
        print(json.dumps({'order':j,'side':side,**spec}),flush=True)

def cross(data,work,orders,N):
    if N<=4*268:raise ValueError('insufficient angular quadrature')
    cs=root_table(N)
    scalar=Scalar(data/'meta.json',data/'jets.bin');AF=ScalarAngular(scalar,N,cs)
    raw=json.loads((data/'roots.json').read_text())
    a,b=raw[1]['root'];w=Ball.endpoints(*raw[1]['w'][0]);J=w*w
    i=int(np.searchsorted(scalar.times,a,side='right')-1)
    if b>scalar.times[i+1]:raise ValueError('uncut scalar element')
    (v,va,_,_),(p,_,_,_)=scalar_fields(AF,i,a,b,'after')
    W=2*(v+Ball(0.,8.96e-11))-(p*p+va*va)/J
    weight=Taylor.const(AF.weight/J)/(W*W.sqrt())
    field={};spec={}
    for j in orders:
        for side in (0,1):
            f=work/f'north-{j}-{side}.bin'
            info=json.loads((work/f'hash-{j}-{side}.json').read_text())
            if hashlib.sha256(f.read_bytes()).hexdigest()!=info['northTraceHash']:
                raise ValueError('wrong end trace')
            T=WaveAngular(f,268,N,cs)
            if a<T.time[0] or abs(a-T.time[1])>1e-12:raise ValueError('wrong north time')
            (h,_),(P,_)=T.at(0,a,b)
            field[j,side]=(h[0],P[0]);spec[f'{j}-{side}']=info
    d=536
    x=.04499*(N-d)
    tail=2.00001*(2*d+1)*10*(1+x/2048)**(-2048)*(1+1e-10)
    result=[]
    for jl in orders:
        for jr in orders:
            if jl==jr:continue
            h,p=field[jl,0];H,P=field[jr,1]
            raw_poly=h*P-p*H
            mean=(raw_poly*weight).rng().sum()/N
            eps=np.nextafter(np.max(raw_poly.rng().mag()),np.inf)*tail+1e-280
            lo=float(np.nextafter(mean.c-mean.r-eps,-np.inf))
            hi=float(np.nextafter(mean.c+mean.r+eps,np.inf))
            result.append({'left':jl,'right':jr,'minusTrialW':[-hi,-lo]})
    return {'state':'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
            'radiusC':8.96e-11,'orders':orders,'nodes':N,'identities':spec,'entries':result}

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('mode',choices=['extract','combine']);ap.add_argument('data',type=Path)
    ap.add_argument('work',type=Path);ap.add_argument('--notes',type=Path);ap.add_argument('--sections',type=Path)
    ap.add_argument('--side',type=int,choices=[0,1]);ap.add_argument('--orders',type=int,nargs='+',required=True)
    ap.add_argument('--out',type=Path)
    a=ap.parse_args();a.work.mkdir(exist_ok=True,parents=True)
    if a.mode=='extract':
        extract(a.data,a.notes,a.sections,a.work,a.side,a.orders)
    else:
        q=cross(a.data,a.work,a.orders,2048)
        a.out.write_text(json.dumps(q,indent=2)+'\n')
        print(json.dumps(q),flush=True)
