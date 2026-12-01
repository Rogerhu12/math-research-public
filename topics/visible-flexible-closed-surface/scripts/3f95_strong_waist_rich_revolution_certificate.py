"""Collect audited whole-domain, material and mesh receipts of one physical family."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def main():
    p=argparse.ArgumentParser()
    for name in ('native','reference','field','parent_point','gram','tube','mesh','out'):
        p.add_argument(name,type=Path)
    args=p.parse_args()
    family=module('3f95_strong_waist_rich_revolution_family').Family(args.native,args.reference,args.field)
    M=module('3f95_strong_waist_rich_revolution_material')
    physical=family.identity
    old,gram,tube,mesh=map(read,(args.parent_point,args.gram,args.tube,args.mesh))
    ids=sha(args.native),sha(args.reference),physical['metric']
    for record in (old,gram):
        if (record['parent'],record['reference_archive'],record['metric'])!=ids:
            raise ValueError('different native source or reference')
    if old.get('corrected_archive') is None:
        if family.base.cap!=1.069 or family.base.outside!=1.17 or family.base.identity['height_signs']!=[1,-1]:
            raise ValueError('uncorrected point uses the fixed original rotational cap')
    elif old.get('physical')!=physical['base']:
        raise ValueError('different previous corrected physical family')
    if not (gram['whole'] and gram['history'][-1]['paid']=='4' and gram['history'][-1]['unpaid']==0 and
            gram['upper']<old['lower'] and gram['physical']==physical['base'] and
            gram['corrected_archive']==physical['archive']):
        raise ValueError('insufficient complete Gram or mismatch')
    if ((tube['parent'],tube['metric'],tube['field'],tube['archive'],tube['base'])!=
            (ids[0],ids[2],physical['correction'],physical['archive'],physical['base']) or
            not tube['whole'] or tube['radius']!='.370' or not tube['static_gap']>0):
        raise ValueError('geometry belongs to a different physical family')
    last=tube['history'][-1]
    if last['paid']!='8' or last['unpaid']!=0:
        raise ValueError('incomplete radial/angle cover')
    if mesh['family']!=family.physical or mesh['identity']!=physical or len(mesh['meshes'])!=3:
        raise ValueError('meshes belong to different physical family')
    for time,row in zip([0,.5,1],mesh['meshes'],strict=True):
        path=args.mesh.parent/row['file']
        if not (row['phase_pi_over_3']==time and sha(path)==row['sha256'] and
                path.stat().st_size==row['bytes']<5000000 and row['euler']==0 and
                row['positive_facet_transversality'] and row['oriented_regular_ray_hits']==1):
            raise ValueError(('physical mesh',str(path)))
    with np.load(args.field,allow_pickle=False) as f:
        material=M.Triangle(args.native).lower(f['c'],family.s)
    # Pick decimal upper grid with an exact rational check, including the two
    # unchanged inner charts and the four tiny stationary marker patches.
    norm2=max(Q(last['bounds'][3]),Q(3))
    bound=Q(int(2*float(norm2)**.5*10**8)+2,10**8)
    if bound**2<4*norm2 or Q('.370')/bound<Q('.1') or material/bound<Q('.05'):
        raise ArithmeticError(('full motion gate',str(bound),str(material)))
    result=dict(family=family.physical,identity=physical,previous_archive=old['corrected_archive'],
                previous_lower=old['lower'],lower=gram['lower'],upper=gram['upper'],
                radius='.370',diameter_upper=str(bound),material_lower=str(material),
                reach_relative_lower=str(Q('.370')/bound),material_relative_lower=str(material/bound),
                sources={k:sha(getattr(args,k)) for k in ('parent_point','gram','tube','mesh')})
    args.out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)


if __name__=='__main__':
    main()
