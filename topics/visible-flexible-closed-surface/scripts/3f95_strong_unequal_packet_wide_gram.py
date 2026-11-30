"""Scale-aware positive-blend error accounting for larger physical packet responses."""
import argparse
import importlib.util
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('signed',HERE/'3f95_strong_unequal_packet_correlated_sixth.py');C=importlib.util.module_from_spec(s);s.loader.exec_module(C)
original=C.transform
def wide(src):
    src=original(src)
    for a,b in [
      ('if max(bd)>4e-4:', 'if max(bd)>.004:'),
      ('if len(gens)>3 or max(maxrad.ravel())>.0004:', 'if len(gens)>8 or max(maxrad.ravel())>.004:'),
      ('pre_error=Q(2800)*eps*(delta+Q(1,1000000))+Q(1,10**21)', 'pre_error=Q(3200)*eps*(delta+Q(1,1000000))+Q(1,10**21)')]:
        if src.count(a)!=1:raise ValueError(('accumulation accounting',a))
        src=src.replace(a,b)
    return src
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');p.add_argument('--sub',type=int,default=1);p.add_argument('--phase',type=int,default=88)
    o=p.parse_args();C.transform=wide;print(json.dumps(dict(C.run(o),wide_consumer=C.U.N.J.filehash(__file__))))
