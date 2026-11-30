"""Certify curvature at radius .369 while retaining the original stronger support and offset gates."""
import argparse
import importlib.util
import json
import sys
from fractions import Fraction as Q
from pathlib import Path


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


V=module('3f95_short_waist_rolled_geometry_frontier')
G=V.G
U=G.U


def run(o):
    physical_sources=[G.sha(m.__file__) for m in (U,G,V)]
    assert physical_sources==['e865aeaf82461e3d22b44984cae17f422136c2cbc2eee46b9bee53fdee4d443e',
                              '5a122959f9f763fd92ad5daa80bafee786b1fbff4f03dc9aabe4c17344eeea20',
                              '4da6b944f4e611862b4acc2f900908f366a6f5d4b79c9d48b17e2f9c9926078a']
    source=G.sha(__file__)
    budget=dict(reach='369/1000',physical_sources=physical_sources,source=source)
    with G.np.load(o.field,allow_pickle=False) as f:
        import hashlib
        field=hashlib.sha256(f['c'].tobytes()).hexdigest()
    size=json.loads(o.size.read_text())
    assert size['complete'] and size['paid_width']=='13/5' and not size['unresolved']
    assert size['ident']['goal']=='369/100' and size['ident']['field']==field
    assert size['ident']['archive']==G.sha(o.field) and size['ident']['seed']==G.sha(o.seed)
    assert size['ident']['sources'][-1]=='19a440ad617758805618e41fcea90fd7c96715498fb529ea84639994424d2215'
    assert Q(float(size['paid_norm2_upper']))<Q(369,200)**2
    budget['size_receipt']=G.sha(o.size)
    if o.prior:assert json.loads(o.prior.read_text())['budget']==budget
    # Exact identity: normal curvatures of z -> a z are k/a, so the old .370
    # Sylvester test on this auxiliary jet certifies .369 on the original jet.
    a=G.rat(Q(370,369))
    scaled=lambda jets:[U.scales(a,v) for v in jets]
    old=U.features
    def feature(jets,orient):
        original=old(jets,orient)
        original[0]=old(scaled(jets),orient)[0]
        return original
    U.features=feature
    old_vector=V.values
    def tight(jets,base,orient):
        original=old_vector(jets,base,orient)
        original[:,0]=old_vector(scaled(jets),scaled([base[0]]),orient)[:,0]
        return original
    V.values=tight
    # The shared stage records the active evaluation module's hash. Binding
    # this new evaluator there prevents either old runner from consuming this forest.
    U.__file__=__file__
    V.__file__=__file__
    if o.mode=='base':
        sys.argv=[__file__,str(o.seed),str(o.field),'--out',str(o.out),'--rad',str(o.rad),
                  '--angles',str(o.angles),'--arc',str(o.arc)]
        if o.prior:sys.argv+=['--prior',str(o.prior)]
        G.main()
    else:
        if o.prior is None:raise ValueError('a geometry frontier requires a named prior')
        V.main(o)
    out=json.loads(o.out.read_text())
    out['budget']=budget
    o.out.write_text(json.dumps(out)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=('base','front'))
    for k in ('seed','field','size','out'):p.add_argument(k,type=Path)
    p.add_argument('--prior',type=Path);p.add_argument('--rad',type=int,default=192);p.add_argument('--angles',type=int,required=True)
    p.add_argument('--arc',type=int,default=32768);run(p.parse_args())
