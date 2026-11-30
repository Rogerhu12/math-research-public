"""Subdivide only transition rows, carrying the other pending rows literally."""
import argparse
import importlib.util
import json
import tempfile
from fractions import Fraction as Q
from pathlib import Path

spec=importlib.util.spec_from_file_location('physical',Path(__file__).with_name('3f95_strong_waist_rolled_child_gram.py'))
X=importlib.util.module_from_spec(spec)
spec.loader.exec_module(X)

def width(rows):
    return sum((Q(b)-Q(a) for _,a,b in rows),Q(0))

def run(seed,child,prior,angles):
    old=json.loads(Path(prior).read_text())
    active=[]
    carry=[]
    for k,a,b in old['unresolved']:
        (active if k!='outer' or Q(a)<Q(21,100) else carry).append((k,a,b))
    assert active
    total=Q(old['total_width'])
    assert Q(old['paid_width'])+width(active)+width(carry)==total
    # The temporary restricted forest treats the carried rows as outside its
    # computation. Every one of them is reinserted verbatim in the returned forest.
    tmp={**old,'unresolved':active,'paid_width':str(total-width(active))}
    with tempfile.NamedTemporaryFile(mode='w',suffix='.json') as f:
        json.dump(tmp,f);f.flush()
        out=X.run(seed,child,old['radial'],angles,old['identity']['arc'],old['threshold'],f.name)
    assert out['identity']==old['identity'] and out['rows']==2*len(active)
    assert width(out['unresolved'])+Q(out['paid_width'])==total
    out['unresolved']+=carry
    out['paid_width']=str(total-width(out['unresolved']))
    assert Q(out['paid_width'])>=Q(old['paid_width'])
    out.update(complete=not out['unresolved'],carried=len(carry),parent_receipt=X.digest(prior),transition_source=X.digest(__file__))
    return out

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for key in ('seed','child','prior','out'):parser.add_argument(key)
    parser.add_argument('--angles',type=int,required=True)
    a=parser.parse_args()
    result=run(a.seed,a.child,a.prior,a.angles)
    Path(a.out).write_text(json.dumps(result)+'\n')
    print(json.dumps({**result,'unresolved':len(result['unresolved'])}),flush=True)
