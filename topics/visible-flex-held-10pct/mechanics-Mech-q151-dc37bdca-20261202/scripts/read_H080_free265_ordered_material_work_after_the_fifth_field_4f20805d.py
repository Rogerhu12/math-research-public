"""Audit the original 265 degree recoveries and all subsequent strict material trials."""
import argparse
from pathlib import Path
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io
HERE=Path(__file__).resolve()
PHYSICAL=["scripts/contact_H080_free265_from_the_accepted_fifth_field_with_ordered_material_work_4f20805d.py","a6197415d0d73bcb1e14cd662ffec0b741b64a30d12c5bb92596aefe6b8b6b43"]
THIRD=["scripts/read_H080_free265_replay_and_retained_pairs_after_step_0003_4f20805d.py","2b3ec72a64dbd54bc325c188f89e70c5d7e37c1dcc39ef5228438d795e2c091c"]
engine=io.module(PHYSICAL)
prior=io.module(THIRD)


def select(fn,edits,**kw):
    if kw.get('DIRECTION_PATH')=='search/directions/3.npz':
        io.require(kw['PHYSICAL']==PHYSICAL,'Different state 3 adapter')
        return prior.third(fn,edits,**dict(kw,PHYSICAL=prior.PHYSICAL))
    return engine.adapted(fn,edits,**kw)


def run(a):
    io.require(engine.prior is prior.engine and engine.audit is prior.audit,'Different registered state 3')
    audit=engine.adapted(prior.later_audit,[
        ('io.module(engine.PAIR_AUDIT)','io.module(engine.prior.PAIR_AUDIT)',1)],
        engine=engine,PHYSICAL=PHYSICAL,third=select)
    return engine.later.scoped(prior.reader.run,HERE=HERE,PHYSICAL=PHYSICAL,audit_later=audit)(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan',type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    run(a)
