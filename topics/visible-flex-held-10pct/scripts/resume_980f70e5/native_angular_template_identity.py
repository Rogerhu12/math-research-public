"""Reconstruct the exact frozen physical wire template at a new angular order without integrating new radial data."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import struct
import subprocess

import numpy as np


def sha(data):
    return hashlib.sha256(data).hexdigest()


def trigonometric_tables(m,n,s):
    # These are literal expressions in original native_batch_adapter.mjs, including the order of multiplication.
    js="""const [m,n,s]=process.argv.slice(1).map(Number);
let a=n,b=s;while(b){[a,b]=[b,a%b]};const nq=n/a,cs=[],sn=[],r=Math.sqrt(2);
for(let i=0;i<nq;i++){const t=2*Math.PI*i/n;cs.push(1);for(let j=0;j<m;j++)cs.push(r*Math.cos(((j+1)*s)*t));
 for(let j=0;j<m;j++)sn.push(r*Math.sin(((j+1)*s)*t));}
const arr=[...cs,...sn],out=Buffer.alloc(arr.length*8);for(let j=0;j<arr.length;j++)out.writeDoubleLE(arr[j],8*j);process.stdout.write(out);"""
    return subprocess.check_output(['node','-e',js,str(m),str(n),str(s)])


def read(path):
    return json.loads(path.read_bytes())


def rebuild(native,m):
    folder=native/'native-fields';raw=(folder/'static-template.bin').read_bytes()
    meta=json.loads(gzip.decompress((folder/'static-metadata.json.gz').read_bytes()))
    assert sha(raw)==meta['template']['sha256'] and raw[:8]==b'VFN4LD01'
    ver,old,n,spacing,nq,rel,bt,stages,jac=struct.unpack_from('<9i',raw,8)
    assert (ver,old,n,spacing,nq,rel,bt,stages,jac)==(1,32,512,2,256,30,20,1152,0) and m>=old
    assert raw[44:108]==b'0'*64
    header=bytearray(raw[:300]);struct.pack_into('<i',header,12,m)
    old_trig=trigonometric_tables(old,n,spacing);assert old_trig==raw[300:300+len(old_trig)]
    out=header+trigonometric_tables(m,n,spacing);records=[]
    for i,stage in enumerate(meta['stages']):
        assert stage['stage']==i;begin=stage['blockOffset'];nstep,npnt=struct.unpack_from('<2i',raw,begin)
        assert nstep==stage['nsteps'] and npnt==stage['npoints'] and begin+8==stage['initialOffset']
        start=len(out);out+=raw[begin:begin+8];initial=len(out);out+=bytes((2*m+2)*8)
        co=begin+8+(2*old+2)*8
        assert raw[begin+8:co]==bytes((2*old+2)*8)
        grid=co+npnt*(12+old)*8;stop=begin+stage['blockLength']
        coeff=raw[co:grid];grid_bytes=raw[grid:stop]
        assert len(grid_bytes)==nstep*36 and sha(grid_bytes)==stage['grid_sha256'] and sha(coeff)==stage['coefficients_sha256']
        base=np.frombuffer(coeff,'<f8').reshape(npnt,12+old)
        lifted=np.empty((npnt,12+m),dtype='<f8');lifted[:,:12]=base[:,:12]
        for j in range(m):lifted[:,12+j]=-((j+1)*spacing)*base[:,0]
        assert lifted[:,12:12+old].tobytes()==base[:,12:].tobytes()
        out+=lifted.tobytes();out+=grid_bytes
        records.append(dict(stage=i,portRatio=stage['portRatio'],blockOffset=start,initialOffset=initial,blockLength=len(out)-start))
    assert stop==len(raw)
    return bytes(out),records,sha(raw)


def main(a):
    raw,stages,old_sha=rebuild(a.lower,a.modes)
    answer=dict(lower_static=old_sha,new_modes=a.modes,stages=len(stages),reconstructed_static=sha(raw),bytes=len(raw))
    if a.reference:
        original=(a.reference/'native-fields/static-template.bin').read_bytes();assert original==raw
        rr=json.loads(gzip.decompress((a.reference/'native-fields/static-metadata.json.gz').read_bytes()))
        assert rr['scope']['M']==a.modes and rr['template']['sha256']==sha(raw)
        for x,y in zip(stages,rr['stages'],strict=True):
            assert all(v==y[k] for k,v in x.items())
        answer['all_reference_bytes_equal']=True
    if a.emit:
        a.emit.mkdir(exist_ok=False)
        (a.emit/'template.bin').write_bytes(raw);(a.emit/'offsets.json').write_text(json.dumps(stages,separators=(',',':')))
    if a.report:a.report.write_text(json.dumps(answer,indent=2)+'\n')
    print(json.dumps(answer),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--lower',type=Path,required=True)
    p.add_argument('--modes',type=int,choices=(32,40,48),required=True)
    for k in ('reference','emit','report'):p.add_argument('--'+k,type=Path)
    main(p.parse_args())
