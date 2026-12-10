"""Run a small range registration against the complete signed H060 material calculation."""
import argparse
from contextlib import contextmanager
from hashlib import sha1, sha256
import json
from pathlib import Path
from types import FunctionType
from unittest.mock import patch

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
BASE_REQUEST=['parameters/measure_H060_F51_original_paired_material_tiles_151_through_158_4f20805d.json','8bc0028c5922187506d8e5af47fa56bac65b842ab414321423b833d66492ef43']
MEASUREMENT=['scripts/measure_H060_F51_independent_paired_tiles_from_a_verified_physical_cursor_4f20805d.py','c0f8198452f99fdfc3d2faa34a44e40c59df8ee96cf5f9db9ca6b890ea6ab807']
SCHEMA='q151-H060-independent-paired-tile-range-registration-v1'
COMPACT_PROOF='H060_actual_range_and_effective_numerical_request.json'
measure=io.module(MEASUREMENT)
ORIGIN=measure.ORIGIN
REPORT=measure.REPORT
STOP=measure.STOP
FOLD=measure.FOLD
tiles=measure.tiles
delegate=measure.delegate
mark=measure.mark


def changed(body, old, new):
    io.require(body.count(old)==1,'Different signed registration field '+old)
    return body.replace(old,new)


def expand(ref):
    registered=io.doc(ref)
    io.require(registered['schema']==SCHEMA and registered['base']==BASE_REQUEST and
               io.signed(registered['entry'])==HERE and set(registered)==
               {'schema','base','entry','range','soft_minutes','effective_numerical_request'},
               'Different compact range registration')
    start,stop=registered['range']; soft=registered['soft_minutes']
    io.require(type(start) is int and type(stop) is int and 151<=start<stop<=4436 and stop-start<=128 and
               type(soft) is int and soft in (28,60),'Different independent material range or resource budget')
    text=io.signed(BASE_REQUEST).read_text(encoding='utf-8')
    original=json.loads(text)
    expected=dict(original,entry=registered['entry'],tile_range=dict(original['tile_range'],
                 first=start,stop=stop,soft_minutes_from_input_delivery=soft,fold_from_base=False))
    for old,new in zip(MEASUREMENT,registered['entry']):
        text=changed(text,json.dumps(old),json.dumps(new))
    for key,value in (('first',start),('stop',stop),('soft_minutes_from_input_delivery',soft),('fold_from_base',False)):
        old=original['tile_range'][key]
        text=changed(text,'    '+json.dumps(key)+': '+json.dumps(old)+',',
                          '    '+json.dumps(key)+': '+json.dumps(value)+',')
    data=text.encode('utf-8')
    identity=dict(bytes=len(data),sha256=sha256(data).hexdigest(),
                  git_blob=sha1(('blob %d\0'%len(data)).encode()+data).hexdigest())
    io.require(json.loads(text)==expected and identity==registered['effective_numerical_request'],
               'Different complete expanded numerical request')
    return registered,expected


@contextmanager
def signed_view(ref):
    # The external plan, CLI and execution marker always carry the actual small registration SHA.
    registered,expanded=expand(ref)
    plain_doc=io.doc
    original_binding=measure.binding
    def read(signed_ref):
        return expanded if signed_ref==ref else plain_doc(signed_ref)
    def bind(p):
        q=p['tile_range']
        io.require(q==expanded['tile_range'] and p['entry']==registered['entry'],
                   'Different expanded range during numerical entry')
        view=dict(p,tile_range=dict(q,soft_minutes_from_input_delivery=28))
        original_binding(view)
        return q
    with (patch.object(io,'doc',read),patch.object(measure,'binding',bind),patch.object(measure,'HERE',HERE)):
        yield registered,expanded


def binding(p):
    return measure.binding(p)


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    with signed_view(ref) as (registered,expanded):
        prior=io.module(expanded['original_worker'])
        core=prior.module(prior.CORE)
        FunctionType(core.profile.__code__,dict(core.profile.__globals__,HERE=HERE))()
        a.out.mkdir(parents=True,exist_ok=True)
        io.save(a.out/COMPACT_PROOF,dict(schema=SCHEMA,actual_plan=ref,actual_entry=registered['entry'],
                fixed_complete_base=BASE_REQUEST,effective_numerical_request=registered['effective_numerical_request'],
                requested_range=registered['range'],soft_minutes=registered['soft_minutes']))
        return measure.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,required=True)
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as error:
        import traceback
        io.save(args.out/STOP,dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-5500:]))
        raise
