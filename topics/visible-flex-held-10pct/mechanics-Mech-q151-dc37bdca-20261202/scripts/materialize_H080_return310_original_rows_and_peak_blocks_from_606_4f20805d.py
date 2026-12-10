"""Read the measured seven controls and both return-310 peak extension archives."""
import importlib
from pathlib import Path
from types import FunctionType
import hashlib

BASE=Path(__file__).resolve().parents[1]
HERE=Path(__file__).resolve()
SOURCE=['scripts/materialize_preserved_H040_original_archives_from_signed_byte_chunks_4f20805d.py',
        'f691520e8493956b8e9fba2d3df3818e20430771b9fe49d96ad29982ae8969b0']
SCHEMA='q151-H080-return310-original-peak-block-archives-v1'
ORIGINALS={row['archive_id']:row for row in [
  {
    "run_id": 47624028778,
    "source_commit": "6dd20860b8e5f536912d8dbaaedd588a25d10f2d",
    "archive_id": 15987570927,
    "archive_name": "q151-extension-47624028778-1-contact-H080-fixed-sync-return310-three-peak-windows-12-Cartesian-directions",
    "archive_bytes": 799267,
    "archive_sha256": "f1b781f39f7ce27dc7ecdce41a0211c94d725c696382e0155bb015f4910ddf69"
  },
  {
    "run_id": 47660587248,
    "source_commit": "bf894037cf58adbc23fd1bc63273035df4fd2505",
    "archive_id": 16001217240,
    "archive_name": "q151-extension-47660587248-1-contact-H080-return310-half-radius-after-recovering-the-four-measured-windows",
    "archive_bytes": 174389,
    "archive_sha256": "3482e427e404188c705c8f66c78ff985bd5631768be79e4062ee54cd6fe7f05f"
  },
  {
    "run_id": 47550075227,
    "source_commit": "f7927a16266e27a72a383c3d15c2a167c4c09de7",
    "archive_id": 15953569350,
    "archive_name": "q151-extension-47550075227-1-contact-H080-actual-seven-rows-size-property-and-2048-terminal-spectrum",
    "archive_bytes": 361914,
    "archive_sha256": "7a0158becfb39c56d82b5b53c31f5aae574acfa6ba9c84923fa4b116ca47a26f"
  }
]}
REQUESTS={k:["parameters/preserve_H080_return310_original_twelve_and_three_direction_inputs_4f20805d.json","274130ab82374a17a7c050b713514b0640bf54a756cad503d09f536f0b78d1ea"] for k in ORIGINALS}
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
