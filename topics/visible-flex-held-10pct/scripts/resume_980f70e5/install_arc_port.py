"""Install sampled arclength/Frenet rim data into both finite Cartesian charts, retaining one common exact two-jet."""
import argparse
import json
from pathlib import Path
import numpy as np
from arc_port_jet import sha
from arc_port_lift_trial import profile


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('shoulder','cap','port','shoulder-lift','cap-lift','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    a=parser.parse_args()
    read=lambda p:json.loads(p.read_bytes())
    with np.load(a.port) as z:port=z['jets'];odd=z['odd'];even=z['even'];rs=z['radius_s'].item()
    a.out.mkdir(parents=True,exist_ok=True)
    with np.load(a.shoulder) as z:sh={key:z[key] for key in z.files}
    with np.load(a.cap) as z:cap={key:z[key] for key in z.files}
    assert np.array_equal(odd,sh['odd']) and np.array_equal(even,sh['even'])
    assert np.array_equal(sh['jets'][:,:,-1],cap['terminal_shoulder'])
    assert rs==sh['radius_jets'][1,0,-1]==cap['rs'] and sh['radius_jets'][2,0,-1]==0
    assert np.array_equal(odd,cap['odd']) and np.array_equal(even,cap['even'])
    edge=np.stack([port[b]*rs**b for b in range(3)])
    shpath=a.out/'shoulder.npz'
    for side,data,L,base,out,goal in [
            ('shoulder',sh,a.shoulder_lift,a.shoulder,shpath,edge),
            ('cap',cap,a.cap_lift,a.cap,a.out/'cap.npz',np.stack([edge[b]/rs**b for b in range(3)]))]:
        spec=read(L);meta=read(base.with_suffix('.json'));assert meta['arrays']==sha(base)
        assert spec['side']==side and spec['projection']==sha(a.port) and spec['cap']==sha(a.cap)
        k=data['knots'];j=data['jets'];delta=goal-j[:,:,-1].copy();ws=spec['physical_widths']
        for d in range(3):
            value=sum(delta[b,:,None]*profile(k,w,b,d)[None,:] for b,w in enumerate(ws))
            j[d]+=value
        j[:,:,-1]=goal
        if side=='cap':data['terminal_shoulder']=edge
        np.savez_compressed(out,**data)
        meta.update(arrays=sha(out),prior=sha(base),arc_jet=sha(a.port),arc_source=sha(Path(__file__)),
                    width_source=sha(L),widths=ws,scope='Finite material chart with three independent compact radial Hermite lifts of the changed whole-circle endpoint.')
        if side=='cap':meta.update(shoulder=sha(shpath))
        out.with_suffix('.json').write_text(json.dumps(meta,indent=2)+'\n')
        print(side,sha(out))

if __name__=='__main__':main()
