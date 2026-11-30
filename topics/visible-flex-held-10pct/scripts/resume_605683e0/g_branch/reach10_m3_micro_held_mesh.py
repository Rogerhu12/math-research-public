"""Export the fixed disk vertices inside the conservative exact flat radius using the accepted complete tensor."""
import argparse
import json
from pathlib import Path
import numpy as np

import reach10_m3_native_dn as dn
from reach10_m3_micro_phase_certify import PREF,COLLAR,read
from reach10_m3_micro_frames import frames
from reach10_m3_micro_inner_mesh import material_rings


def main(p):
    pre=dn.unique(p.phase,'micro-shoulder.npz');col=dn.unique(p.phase,'joined-micro-collar.npz')
    rec=dn.read(pre.parent/'return.json');disk=dn.unique(p.cap,'complete-disk-768.npz')
    src=dn.read(disk.parent/'response.json');row=next(q for q in src['rows'] if q['angles']==768)
    if (dn.hashfile(pre)!=PREF or dn.hashfile(col)!=COLLAR or dn.hashfile(disk)!=row['field_sha']
            or row['rim_sha']!=rec['true_cap_rim'] or src['annulus']!=rec['source']['annulus']):
        raise ValueError('The exact shoulder, collar and microscopic cap must agree')
    p.out.mkdir()
    inner,integral=material_rings(p.tensor,p.background,disk.parent/'outer-collar-jets-768.npz')
    mesh=frames(p.out,disk.parent,read(pre,'s'),read(col,'r'),np.array(rec['rotation']),np.array(rec['translation']),row,inner)
    out=dict(source_shoulder=PREF,source_collar=COLLAR,source_cap=dn.hashfile(disk),phase_inner=integral,**mesh)
    dn.dump(p.out/'return.json',out);print(json.dumps(out),flush=True)


if __name__=='__main__':
    q=argparse.ArgumentParser(description=__doc__)
    for k in ('phase','cap','tensor','background','out'):q.add_argument('--'+k,type=Path,required=True)
    main(q.parse_args())
