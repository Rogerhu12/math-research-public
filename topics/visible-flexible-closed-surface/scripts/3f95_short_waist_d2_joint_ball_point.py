"""Bound one actual finite-footprint point by exact dyadic input arithmetic."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import struct

FIELD='13691cc25e1ba7b472141cc606398ad5dd84f79082e71b59f0d9f1c8c1fc7e19'
CONTROLS='bdeab8be6ec9b354522a3d51f0aaa50e0dfd8c6a485f07278babbd73316e323b'
def verify(directory):
    head=json.loads((directory/'identity.json').read_text())
    raw=(directory/'pva.f64le').read_bytes()
    if (hashlib.sha256(raw).hexdigest()!=FIELD or head['sha256']!=FIELD or head['source_controls']!=CONTROLS
            or head['mode']!=6 or head['radial']!=17 or head['curved']!=64 or head['flat']!=48):
        raise ValueError('the specified finite aperture and its controls are required')
    target=Q(2012,4096);ts=list(map(Q,head['knots'][2]))
    i=next(i for i,(a,b) in enumerate(zip(ts,ts[1:])) if a<=target<b)
    if i!=56:raise ValueError('wrong knot')
    h=ts[i+1]-ts[i];x=(target-ts[i])/h
    arrays=[(1,0,0,-10,15,-6),(0,1,0,-6,8,-3),(0,0,.5,-1.5,1.5,-.5),
            (0,0,0,10,-15,6),(0,0,0,-4,7,-3),(0,0,0,.5,-1,.5)]
    W=[sum(Q(v)*x**k for k,v in enumerate(a))*h**(j%3) for j,a in enumerate(arrays)]
    out=[]
    for axis in range(3):
        signs=(0,1,0,-1) if axis==1 else (1,0,-1,0)
        val=Q()
        for j,w in enumerate(W):
            row=65+49+i+j//3
            start=8*((row*3+axis)*3+j%3)*41
            cm=struct.unpack_from('<41d',raw,start)
            val+=w*sum(Q(v)*signs[k%4] for k,v in enumerate(cm))
        low=(val*10**16).__floor__()
        out.append([low,low+1])
    expected=[[167006124948,167006124949],[16670669539165854,16670669539165855],
              [-9315376651749898,-9315376651749897]]
    if out!=expected:raise ArithmeticError('independent point does not match')
    return {'field':FIELD,'chart':5,'t':'2012/4096','u':'pi/2','phase':0,'decimal_scale':'1e-16','point':out}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('directory',type=Path)
    print(json.dumps(verify(p.parse_args().directory)))
