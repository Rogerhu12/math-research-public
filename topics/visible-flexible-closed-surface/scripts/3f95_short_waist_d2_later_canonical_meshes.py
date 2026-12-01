"""Write and integer-check the e7c42f or 6ad9 complete position meshes."""
from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json

BASE = ('d15d78277c3980e18f72d28f51fa2220bb3fe9c5b499d6b175a98678ba48dfc2',
        '9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e',
        'f0006a78fe6ce19f148d7635abef44cff50697e294295ed7c1dffc86cd4279f1',
        '6de70ee5f0ceebfa209c343b6b94de59555401157f38ad51261e62be81ac99a1',
        'ee6ddef003cdfcc93b7c2321c8f6061ca1d8d9903a0fea25ec7ef77abb7b4c61',
        '5bef209f288e9576f61d9226f3be48bc7c73f2607977a532b61fa1a6c3e2d61d',
        '6ad9a8302adf7febeca65e12626153ab18bfef1868e36ec6c8c5903db7060d62')
CHILD='e7c42f27594cbe0fc8d1beafb577294f9b66c03ff2e12ae2d9c9ad9a4ff97ce7'
NAMES=('new-chart','new-physical','new-full-gram-fine','new-bending-position','new-exchange-wide')


def main():
    parser=ArgumentParser()
    parser.add_argument('field_root',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('field',choices=('6ad9','e7c42f'))
    args=parser.parse_args()
    ids,names=BASE,NAMES
    if args.field=='e7c42f':
        desc=json.loads((args.field_root/'cubic-knots-rim.json').read_text())
        if not desc['inner_equator_free'] or desc['continued_from']!='06cfaff2b4b9ab92cc126ab493b2e04b14272cc6d4162ac81976be8a8b243e78':
            raise ValueError('wrong free-rim replacement')
        ids=BASE+(CHILD,)
        names=NAMES+('cubic-knots-rim',)
    path=Path(__file__).with_name('3f95_short_waist_d2_marked_meridian_meshes.py')
    spec=spec_from_file_location('canonical_mesh',path)
    mesh=module_from_spec(spec)
    spec.loader.exec_module(mesh)
    mesh.emit(args.field_root,args.out,ids,'canonical-rim',names,args.field)


if __name__=='__main__':
    main()
