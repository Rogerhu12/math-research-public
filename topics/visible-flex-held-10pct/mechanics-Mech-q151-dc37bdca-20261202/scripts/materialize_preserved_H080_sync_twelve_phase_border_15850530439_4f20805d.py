"""Restore only the registered H080 twelve-phase border ZIP from its exact saved byte chunks."""
import importlib
from pathlib import Path
from types import FunctionType
import hashlib

BASE=Path(__file__).resolve().parents[1]
HERE=Path(__file__).resolve()
SOURCE=['scripts/materialize_preserved_H040_original_archives_from_signed_byte_chunks_4f20805d.py',
        'f691520e8493956b8e9fba2d3df3818e20430771b9fe49d96ad29982ae8969b0']
SCHEMA='q151-H080-sync-twelve-phase-border-original-zip-from-preserved-chunks-v1'
ORIGINALS={15850530439:dict(
    run_id=47320763566,source_commit='fd7863319bf491defe59ea05dc396ce506d311a6',
    archive_id=15850530439,
    archive_name='q151-extension-47320763566-1-contact-H080-fixed-sync-return310-M20-twelve-real-material-directions',
    archive_bytes=707117,
    archive_sha256='9c001870062ffac807cc519b91c83aacdd2053c8a93f856b4cd9e7fdd6e701d1')}
REQUESTS={15850530439:[
    'parameters/preserve_H080_twelve_phase_border_and_exact_native_geometry_4f20805d.json',
    'c269077f249a88f595ef2b2a83df5d218897fd45ad36204c43962c9c327f09f4']}
FUNCTIONS=('original_identity','settings','check_backup','materialize')


def check(ok,message):
    if not ok:raise ValueError(message)


def bound_materializer():
    path=(BASE/SOURCE[0]).resolve()
    check(path.is_relative_to(BASE) and
          hashlib.sha256(path.read_bytes()).hexdigest()==SOURCE[1],
          'Different signed byte-chunk materializer')
    original=importlib.import_module(path.stem)
    check(Path(original.__file__).resolve()==path and
          hashlib.sha256(Path(original.__file__).read_bytes()).hexdigest()==SOURCE[1],
          'Different loaded byte-chunk implementation')
    scope=dict(original.materialize.__globals__,HERE=HERE,SCHEMA=SCHEMA,
               ORIGINALS=ORIGINALS,REQUESTS=REQUESTS)
    for name in FUNCTIONS:
        function=getattr(original,name)
        check(function.__globals__ is original.materialize.__globals__,
              'Different original materializer function namespace')
        clone=FunctionType(function.__code__,scope,function.__name__,
                           function.__defaults__,function.__closure__)
        clone.__kwdefaults__=function.__kwdefaults__
        scope[name]=clone
    return scope['materialize']


def materialize(plan_ref,original_spec,target_zip,work_dir):
    """Keep all ZIP/container reads and reconstruction in the caller's Actions job."""
    return bound_materializer()(plan_ref,original_spec,target_zip,work_dir)
