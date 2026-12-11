"""Use the actual second 1/32 integer world for its marked obstruction and continuous geometry."""
import json
from pathlib import Path

import numpy as np
from flint import ctx

import finite_physical_knot_graph as knots
import cover_released_conformal as tube
from directed_energy_pairs import integrate,distance

WORLD='6066425ec406d16f26eb038b8a27889c66fe72b4a1eb0ea14915014b55f04ec4'
OUT='continuous_geometry_of_the_actual_second_accepted_one_thirty_second_torus.json'


def actual():
    K,ts,g,layers,ref,proof,proj,spots=knots.recover()
    p=Path('previous');parent=knots.incoming
    rec=json.loads((p/parent.OUT).read_text())
    trial=rec['trials'][rec['selected']]
    if not rec['all_candidates_processed'] or trial['family']!=0 or trial['gain']!=1/32:
        raise ArithmeticError('the accepted full field is different')
    with np.load(p/parent.PAR) as f:
        if str(f['source'])!=knots.fit.digest(K) or rec['target']!=ref.sha or str(f['target'])!=ref.sha:
            raise ArithmeticError('physical field or frozen tensor mismatch')
        Y=proj.world(K,f['selected_ticks'])
        knots.fit.det_margin(f['material_ticks'],g['locks'].radius)
    if knots.fit.digest(Y)!=WORLD or rec['world_sha']!=WORLD or len(Y)!=len(ts):
        raise ArithmeticError('different accepted physical movie')
    return Y,ts,g['maps'],rec['endpoint']


def main():
    ctx.prec=188;o=Path('world');o.mkdir(exist_ok=True)
    data=actual();Y,ts,maps,ep=data
    ids=[0,164,315,len(ts)-1]
    H,counts=integrate([Y[i] for i in ids],o)
    rows=[]
    for j,h in enumerate(H):
        for k in range(j):
            lo,hi=distance(h,H[k])
            rows.append([ids[k],ids[j],str(lo),str(hi),str(((lo-1)/(lo+1)).lower())])
    tube.report(o,'directed_marked_energies_of_the_second_accepted_one_thirty_second_world.json',
                dict(world=WORLD,knots=ids,matrices=[list(map(str,h)) for h in H],leaves=counts,pairs=rows))
    print('second accepted physical marked class energy enclosures',rows,flush=True)
    tube.actual=lambda:data
    write=tube.report
    def record(o,name,info):
        info['integer_world']=WORLD
        write(o,OUT,info)
    tube.report=record
    tube.main()


if __name__=='__main__':main()
