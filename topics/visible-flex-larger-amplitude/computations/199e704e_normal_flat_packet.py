"""Build the Cartesian interior for the certified R1324 collar construction on a spatial dual state."""
import argparse
import hashlib
import importlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from c9e73f4a_cartesian_packet import packet
from c9e73f4a_mobile_embedding import Spline

p = importlib.import_module('199e704e_normal_packet')
f = importlib.import_module('199e704e_normal_flat_target')
v = f.v


def main():
    args = argparse.ArgumentParser(description=__doc__)
    for key in ('directory','seed','state','output','partition'):
        args.add_argument(key,type=Path)
    a = args.parse_args()
    expected = {a.seed:f.FIRST,a.directory/'physics-2.npz':v.PHYSICAL,
                a.directory/'axial-local.npz':v.AXIAL,a.directory/'frozen-reference.json':v.METRIC,
                Path(__file__).with_name('c9e73f4a_cap_profile.json'):v.CAP}
    if any(v.digest(path)!=ident for path,ident in expected.items()):
        raise ValueError('altered input state')
    target = hashlib.sha256(json.dumps(f.extended.PARAMS,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    if target != f.TARGET:
        raise ValueError('wrong collar design')
    material = a.directory/'normal'/'model'/'direction.npz'
    cart = p.Additions(material,[a.seed])
    with np.load(a.state,allow_pickle=False) as z:
        if tuple(str(z[k]) for k in ('metric','transfer','transfer_recipe','normal','material')) != (
                f.TARGET,f.FIRST,'blend_complete_5a0b',v.NORMAL,v.AXIAL) or Q(z['normal_step'].item())!=Q(1,4):
            raise ValueError('wrong collar state or witness')
        harmonics = z['harmonics']
        basis = f.ShoulderBasis(harmonics)
        knots = z['knots']
        C = z['physical_coefficients']
        if (not np.array_equal(knots,basis.spline.t) or
            not np.array_equal(C,(z['coordinates'].reshape(3,-1)*basis.scale).reshape(3,basis.radials,basis.modes))):
            raise ValueError('inconsistent physical Fourier controls')
        # Every retained cubic radial basis #j has exact support [K[j+3],K[j+7]].
        rows = np.any(C!=0,axis=(0,2))
        if np.any(knots[7:-3][rows]>=.99):
            raise ArithmeticError('physical increment touches the R1324 transition')
        knots = [Q(r) for r in knots]
        dense = np.full((len(knots)-4,3,int(harmonics[-1])//2+1),Q(0),dtype=object)
        for j,k in enumerate(harmonics):
            dense[3:-3,:,int(k)//2] = p.rational(C[:,:,j].T)
    cart.vectors.append((Spline(knots,dense),knots[3],knots[-4]))
    cart.edges.update(knots)
    cart.check_six_jets()
    a.lower_diameter='2.56921';a.diameter='2.56925';a.curvature='3.89207';a.reach='.256926'
    a.witness_t='.375418427508';a.witness_cell='12.02';a.state_sha=p.WIDE
    d=a.directory
    packet(d/'step3.json',d/'shape4.json',d/'collar.json',d/'wide-final.json',a.output,a,d/'physics-2.npz',
           extra_edges=sorted(cart.edges),cartesian_tail=cart.tail)
    a.partition.write_text(json.dumps([str(q) for q in cart.grid])+'\n')
    v.report('cartesian_interior_for_extended_collar',state=v.digest(a.state),metric=f.TARGET,
             packet=v.digest(a.output),partition=v.digest(a.partition),pieces=len(cart.grid)-1)


if __name__ == '__main__':
    main()
