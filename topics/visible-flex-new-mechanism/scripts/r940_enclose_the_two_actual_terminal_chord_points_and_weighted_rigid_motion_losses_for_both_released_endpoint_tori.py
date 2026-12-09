"""Certify the two individual rigid-motion margins and the actual terminal-diameter chord using only the true material witnesses of each accepted secant field."""
from pathlib import Path
from fractions import Fraction
import json
import numpy as np
from flint import arb,ctx
from directed_terminal_point import Witness,J,a,basis,layer
from coordinate_accepted_torus import inverse_map,shear
from canonical_joint_normal import report


def scalar_bound(z,shape,c):
    u,v=basis(z[0],shape[0]),basis(z[1],shape[1]);ans=a(0)
    for i,lo in u:
        for j,hi in v:
            row=a(0)
            for t in c[i,j]:row+=a(t)
            ans+=lo.x*hi.x*row
    return ans


def main():
    ctx.prec=192
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);w=Witness(p)
    spec=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())
    transformed=[]
    for mark in spec['material_sites']:
        z=[J(x) for x in mark]
        for k,cc in w.model.layers:z=layer(z,k,cc)
        transformed.append(z)
    raw=np.load(p/'forward-coordinates-and-all-composed-physical-endpoint-fields-1.npz')['witness_raw_points']
    seq=w.end['material_shear'].reshape(2,13)
    _,qq=w.model.F.forward(1.,raw)
    seed=inverse_map(qq[:,0],lambda y:shear(y,seq))
    chord_z=[];chord_X=[]
    for x,y in zip(raw,seed):
        w.raw=x;w.y=y
        W,z=w.evaluate([0.,0.],True);chord_z.append(z);chord_X.append([m.x for m in W])
    chord=sum((x-y)**2 for x,y in zip(*chord_X)).sqrt()
    diameter_upper=a(2634864521179)/10**12
    if not chord>diameter_upper:raise ArithmeticError(('wrong terminal diameter material chord',str(chord)))
    records=[]
    for name in ('two-ended-saturated-convex-material-secant-torus-physical-controls.npz','wider-convex-secant-torus-with-individually-protected-true-material-witnesses.npz'):
        f=np.load(p/name);shape=tuple(f['spatial_shape']);coef=f['coefficients']
        if coef.min()<0:raise ArithmeticError('negative physical control')
        c0=coef[0].reshape(*shape,-1);c1=coef[-1].reshape(*shape,-1)
        hs=[[scalar_bound(z,shape,c) for z in transformed] for c in (c0,c1)]
        sig=[]
        for witness in spec['measures']:
            weights=[a(x) for x in witness['weights']];den=sum(weights)
            e=[(sum(wt*row[j]**2 for j,wt in zip(witness['labels'],weights))/den).sqrt() for row in hs]
            original=a(3032418 if witness['sign']==1 else 4666755)/10**7
            lower=original-sum(e)/(a(263483209)/10**8)
            if not lower>a(3)/10:raise ArithmeticError(('marked contraction outside window',str(lower)))
            sig.append(dict(sign=int(witness['sign']),endpoint_rms_upper=[float(z.upper()) for z in e],
                            signed_ratio_strict_lower=float(lower.lower())))
        tail=[scalar_bound(z,shape,c1) for z in chord_z]
        low=(chord-sum(tail)-diameter_upper)/2
        if not low>0:raise ArithmeticError('unmarked chord window')
        records.append(dict(member=name,shape=shape,component_bounds=sig,
            recorded_parent_chord=str(chord),terminal_individual_upper=[float(x.upper()) for x in tail],
            absolute_unmarked_strict_lower=float(low.lower()),initial_diameter_upper=float(diameter_upper.upper())))
    ans=dict(raw_terminal_labels=raw.tolist(),parent_chord_lower=float(chord.lower()),families=records)
    report(out,'two-actual-terminal-chord-labels-and-individual-weighted-signed-motion-losses.json',ans)
    print('true protected signed material witnesses and actual diameter chord for each physical endpoint pair',ans,flush=True)


if __name__=='__main__':main()
