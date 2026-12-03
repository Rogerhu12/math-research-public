"""Reproduce the recorded wide-radius linear candidates, without accepting them."""
import argparse
import json
from pathlib import Path
from joint_full_shape_axis_model import build, fit, minimax


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('cap',type=Path);p.add_argument('shoulder',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();cap=json.loads(a.cap.read_bytes());sh=json.loads(a.shoulder.read_bytes())
    groups,units=build(cap,sh)
    candidates=[fit(groups,{},r) for r in [16,64,256,1024]]
    candidates.extend(minimax(groups,r) for r in [16,64,256])
    with a.out.open('w') as f:
        json.dump({'units':units.tolist(),'mode_order':sh['endpoint']['columns'],'candidates':candidates},f,indent=2)
    print(json.dumps({'selected_index':1,'radius':64,'status':'linear prediction only','norm':candidates[1]['norm']}))


if __name__=='__main__':
    main()
