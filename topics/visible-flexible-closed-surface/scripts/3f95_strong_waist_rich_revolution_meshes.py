"""Write three exact-checked decimal meshes of a literal six-chart rotational family."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


M=module('3f95_strong_waist_two_band_meshes')
R=module('3f95_strong_waist_rich_revolution_family')


class Frames:
    def __init__(self,family):
        self.family=family
        self.field_sha=family.physical

    def six(self,j,x,u,h,marks):
        result=self.family.six(j,x,u,h)
        if marks or j not in (1,4):
            return result
        native=self.family.original
        marked=native._jets(j,x,u,h,None,True)
        plain=native._jets(j,x,u,h,None,False)
        return result-np.moveaxis(marked-plain,-2,0)


def main():
    parser=argparse.ArgumentParser()
    for key in ('parent','reference','field','out'):
        parser.add_argument(key,type=Path)
    args=parser.parse_args()
    family=R.Family(args.parent,args.reference,args.field)
    frames=Frames(family)
    args.out.mkdir(exist_ok=True,parents=True)
    rows=[]
    for i in (0,50,100):
        phase=np.pi*i/300
        u=np.arange(131)*(2*np.pi/131)
        seam=max(float(np.max(abs(family.six(j,[1.],u,phase)[0]-
                               family.six((j+1)%6,[0.],u,phase)[0]))) for j in range(6))
        if seam>1e-12:
            raise ArithmeticError(('material seam positions',seam))
        row=M.mesh(frames,args.out,phase,i)
        row['seam_position_sample']=seam
        if min(row['marker_heights'])<=1e-9:
            raise ArithmeticError(('unresolved marks',row))
        rows.append(row)
        print(json.dumps(row),flush=True)
    receipt=dict(family=family.physical,identity=family.identity,meshes=rows)
    (args.out/'mesh-check.json').write_text(json.dumps(receipt,indent=2)+'\n')


if __name__=='__main__':
    main()
