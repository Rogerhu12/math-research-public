"""Additional material rules at a single saved displacement, without advancing it."""
import argparse
import inspect
from pathlib import Path
from unittest.mock import patch
import H080_return310_read_fifteenth_endpoint_then_apply_original_rules_4f20805d as parent

REFERENCE=["scripts/H080_return310_read_fifteenth_endpoint_then_apply_original_rules_4f20805d.py","4c2b884f333d96968136bd6306da5e2502afb416a1e50ea40e73e3386f804fa6"]
HERE=Path(__file__).resolve()
OUT='H080_return310_step15_supplemental_material_rule.json'


def run(a):
    parent.check(parent.io.signed(REFERENCE)==Path(parent.__file__).resolve(),
                 'Different registered single-field reader')
    code=inspect.getsource(parent.measure)
    for before,after in [
        ("mode in ('g5t4096','g5t2048','g3t2048')",
         "mode in ('g3t4096','g5t8192')"),
        ("dict(g5t4096=(5,4096,32),g5t2048=(5,2048,32),g3t2048=(3,2048,16))[mode]",
         "dict(g3t4096=(3,4096,16),g5t8192=(5,8192,32))[mode]")]:
        parent.check(code.count(before)==1,'Changed reference quadrature selection')
        code=code.replace(before,after)
    namespace=dict(vars(parent),HERE=HERE,OUT=OUT)
    exec(compile(code,str(HERE)+'::two-additional-quadratures','exec'),namespace)
    with patch.multiple(parent,HERE=HERE,OUT=OUT,measure=namespace['measure']):
        return parent.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
