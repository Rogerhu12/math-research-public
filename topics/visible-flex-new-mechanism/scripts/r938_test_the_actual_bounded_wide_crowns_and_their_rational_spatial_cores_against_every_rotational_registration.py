"""Measure anchored neighborhoods and exact exposed meridian patches with directed hard boundary enclosures."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r938_certify_the_two_free_rim_geodesics_of_an_interior_anchor_and_a_transverse_short_chain as legs


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['anchor_test']
    out=args.out;out.mkdir(exist_ok=True)
    def read(slot,key):
        p=cfg[slot][key];raw=(args.input/slot/p['name']).read_bytes()
        if len(raw)!=p['bytes'] or hashlib.sha256(raw).hexdigest()!=p['sha256']:
            raise ValueError('The hard geometric data or stored spatial control changed')
        if p['name'].endswith('.json'):return json.loads(raw)
        with np.load(args.input/slot/p['name'],allow_pickle=False) as ar:
            return {k:ar[k] for k in ar.files}
    doc=dict(status='reading the exact donors and retained positive control nets',old_shape_trials=0,bodies=[])
    start=time.perf_counter_ns()
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        (out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    save()
    try:
        ctx.prec=144
        M=o['rim_angles'];budget=o['charged_cells'];E=legs.a(Q(1,10**6))
        left=legs.rim_cells(read('native','samples'),cfg['shifted']['ring'],M)
        old=read('bounded_return','summary');report=read('meridian_return','summary')
        for i,b in enumerate(report['bodies']):
            word=str(i)+'_';pose=read('pose_return',word+'state')
            g=read('bounded_return',word+'full1')
            rod=legs.beam.Beam(g['beam'],g['speed'],cfg['section_beam'])
            upper,r=legs.polar_cells(M,pose['cap'].tolist(),pose['shift'],g['old_pose'],rod)
            if not r>0:raise ValueError('The reflected hard poles do not give a positive radius')
            rims=[left,upper]
            rep=dict(cap=b['cap'],height=b['pose_height'],reach_from_true_poles=str(r),
                     rim_cells_per_side=M,archived_anchors=[],exposed_patches=[]);doc['bodies'].append(rep);save()
            def verify_stored(name,h,chain):
                p=[legs.a(float(v)) for v in h['position']]
                points=[[legs.a(float(y)) for y in x] for x in chain['points']]
                r0=legs.certificate(p,points,rims,r,E,budget)
                rep['archived_anchors'].append(dict(selection=name,stored_point=h['position'],
                    crossing_indices=chain['indices'],certificate=r0))
                save()
            verify_stored('previous complete bounded body',b['initial']['sampled_through_point'],
                          old['bodies'][i]['held'][1]['path'])
            seen=set()
            for item in b['retained']:
                h=item['held'][1]
                verify_stored(item['selection'],h['physical']['through'],h['best_chain'])
                field=item['field']
                if field in seen:continue
                seen.add(field)
                v=read('meridian_return',word+'field'+str(field))
                spec=cfg['whole_meridians'];join=spec['joins'][0]
                if join['amplitude']!=1. or v['net'].shape[1:]!=(9,3):
                    raise ValueError('The selected geometry must expose the complete eight-degree field')
                core=legs.Core(v['net'],int(v['clock_intervals']),float(v['speed_floor']),join['lock'],join['transition'])
                z=core.select(rims,r,o['levels'])
                if z['available']:
                    pos=z.pop('anchor');chain=z.pop('chain')
                    cert=legs.certificate(pos,chain,rims,r,E,budget)
                    z.update(certificate=cert)
                rep['exposed_patches'].append(dict(field=field,join=0,control_sha256=item['controls']['sha256'],spatial=z))
                save()
        doc.update(status='complete',scope='The stored-position exclusions apply to any completion carrying the specified positional neighborhoods. For the full-amplitude exposed patches the anchor and every interior chain point are evaluated as exact rationals on the actual stored tensor control net, and their positive clock ranges are rigorously inside the full-amplitude region. The two whole free rim distances are lower bounded with their annular conormals. Each certificate reports its own strictness.');save()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));save();raise
if __name__=='__main__':main()
