"""Restore only the registered H080 synchronous geometry-capture ZIP from its exact saved byte chunks."""
import importlib
from pathlib import Path
from types import FunctionType
import hashlib

BASE=Path(__file__).resolve().parents[1]
HERE=Path(__file__).resolve()
SOURCE=['scripts/materialize_preserved_H040_original_archives_from_signed_byte_chunks_4f20805d.py',
        'f691520e8493956b8e9fba2d3df3818e20430771b9fe49d96ad29982ae8969b0']
SCHEMA='q151-H080-sync-geometry-capture-original-zip-from-preserved-chunks-v1'
ORIGINALS={15857421710:dict(
    run_id=47350839421,source_commit='eee8f81fe52866a9e148b4eec0503c0db5d3f720',
    archive_id=15857421710,
    archive_name='q151-extension-47350839421-1-contact-H060-soft-free-out270-checked-phase-saved-G5-readback-spectrum',
    archive_bytes=86712983,
    archive_sha256='fdad838b95a34c68aa7b7a922cb8f649d7bca7b0f72657b79013bda49b171ef6')}
REQUESTS={15857421710:[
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
