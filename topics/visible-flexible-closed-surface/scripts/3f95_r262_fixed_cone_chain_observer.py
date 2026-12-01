"""Evaluate another physical enrichment on the exact ordered predecessor chain."""
import argparse
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
import sys

O=import_module('3f95_r262_enriched_fixed_waist_observer')
G=import_module('3f95_r262_fixed_all_signed_waist_cone')

if __name__=='__main__':
    p=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    p.add_argument('--earlier-definition',nargs='+',type=Path,required=True)
    p.add_argument('--earlier-direction',nargs='+',type=Path,required=True)
    p.add_argument('--enrichment',type=Path,required=True)
    p.add_argument('--expect-metric',required=True)
    p.add_argument('--fifth-enriched',action='store_true')
    a,rest=p.parse_known_args()
    first=O.X.load_family
    def family(*args):
        return G.extend(first(*args),a.earlier_definition,a.earlier_direction)
    O.X.load_family=family
    def adapter(C,o,geometry,ceiling):
        if o.sequential_scalar is None or o.continue_parent is None:
            raise ValueError('the physical scale and ordered predecessor are required')
        o.enrichment=a.enrichment;o.expect_metric=a.expect_metric;o.fifth=a.fifth_enriched
        result=O.run(C,o,geometry,ceiling)
        if not a.fifth_enriched:
            out=Path(rest[rest.index('--out')+1])/'enriched-definition.json'
            if out.is_file():
                info=json.loads(out.read_bytes())
                info['full_earlier_definition_shas']=[sha256(q.read_bytes()).hexdigest() for q in a.earlier_definition]
                info['native_composition_definition_sha']=info.pop('parent_definition_sha')
                info['parent_definition_sha']=info['full_earlier_definition_shas'][-1]
                out.write_text(json.dumps(info,sort_keys=True,indent=2)+'\n')
        return result
    O.O.run=adapter
    sys.argv[1:]=rest
    O.O.main()

