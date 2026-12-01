"""Small, independent grid-transfer check of relaxed Ritz states.
Use the same normalized spherical harmonics on independently refined quadrature.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from q151_ritz import Grid,Ritz


def transfer(cache,path,hold,natural,grids,width,oversample,same_preload,preload):
    with np.load(path) as d:
        coeff=d['coeff']
        x=d['x']
    M=(coeff.shape[0]-1)//2;K=coeff.shape[1]
    row=[]
    for nr,nt in grids:
        grid=Grid(cache,nr,nt,width,oversample)
        s=Ritz(grid,K,M,hold,natural,cache,np.deg2rad(preload) if same_preload and hold!='both' else None)
        if len(x)!=s.size:raise ValueError('mode count differs from input; check same-preload flag')
        row.append(dict(radialSpansPerShoulder=nr,angles=nt,**s.value(x,True)))
    return row


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',required=True);p.add_argument('--input',required=True)
    p.add_argument('--out',required=True);p.add_argument('--hold',default='free')
    p.add_argument('--natural',default='q151');p.add_argument('--width',type=float,default=.05)
    p.add_argument('--oversample',type=int,default=2);p.add_argument('--same-preload',action='store_true')
    p.add_argument('--preload',type=float,default=0)
    p.add_argument('--grids',default='12x48,20x64,28x96,56x192,112x384')
    args=p.parse_args();grids=[list(map(int,v.split('x'))) for v in args.grids.split(',')]
    values=transfer(args.cache,args.input,args.hold,args.natural,grids,args.width,args.oversample,args.same_preload,args.preload)
    print(json.dumps(values,indent=2));Path(args.out).write_text(json.dumps(values,indent=2)+'\n')
