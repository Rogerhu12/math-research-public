"""Complete geometry and opposite-test weights for one matched polar wave stream."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from moderate_wave_geometry import wave_prices
from verified_material_wave_endpoint import full_trial_norm
from r508_material_scalar import Ball

def observe(stream,metric,previous,side,order):
    ref=json.loads(previous.read_text())
    h=wave_prices(stream,ref)
    roots=json.loads((metric/'roots.json').read_text())
    rows=np.memmap(stream,dtype='<f8',mode='r').reshape(-1,1+4*269)
    if rows[0,0]>rows[-1,0]:rows=rows[::-1]
    data=SimpleNamespace(m=268,rows=rows,time=rows[:,0])
    hn,p=full_trial_norm(data,roots)
    x=Ball(hn)*3.89;y=Ball(p)*2.01
    h['dualTest']=float((x*x+y*y/.65).sqrt().mag())
    h.update(side=side,order=order,turnAndPhysicalEndExtensions=True)
    return h

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('stream',type=Path);p.add_argument('data',type=Path)
    p.add_argument('previousGeometry',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--side',required=True,type=int);p.add_argument('--order',required=True,type=int)
    a=p.parse_args();r=observe(a.stream,a.data,a.previousGeometry,a.side,a.order)
    a.out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r),flush=True)
