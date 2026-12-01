"""Use the native angular oscillation of the real R447 field in a frozen-target comparison."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec,spec_from_file_location
import json
from pathlib import Path

import numpy as np


def local(name):
    path=Path(__file__).with_name(name+'.py')
    spec=spec_from_file_location(name,path)
    m=module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


whole=local('3f95_r262_frozen_waist_all_phase_comparison')
rank=whole.rank


def cover(path,rad,n,arc,directions):
    native=local('3f95_short_waist_cooriented_correlated')
    B,M,S,I=native.B,native.M,native.S,native.I
    with np.load(path,allow_pickle=False) as z:
        if str(z['physical_parent'])!='13b7ec9a' or str(z['target'])!='R395-original-angular-mean':
            raise ValueError('different exterior source')
    if n%12 or directions<8:raise ValueError('need pi/6 sample and signed Rayleigh directions')
    co=B.T.Coeff(path,arc)
    M.exact_at(co.arc)
    root=S.F.Bound()
    table=M.table(n,co.ks)
    cn,sn=[M.trig(n,3,k) for k in (True,False)]
    degree=2*max(4,len(co.ks))
    pi=Q(355,113)
    angle_factor=1-(pi*degree/n)**2/2
    ray_factor=1-(pi/directions)**2/2
    if angle_factor<=0:raise ValueError('insufficient angular norming')
    cs,ss=[M.trig(2*directions,1,k)[0,:directions] for k in (True,False)]
    weights=[(cs[i].square(),2*cs[i]*ss[i],ss[i].square()) for i in range(directions)]
    edges=sorted({Q(i,rad) for i in range(rad+1)}|
                 {S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4),Q(21,100),Q(706,1000),Q(906,1000)})
    largest=Q();witness=Q();seen=Q();sites=0
    for up,flat in ((False,False),(True,False),(False,True),(True,True)):
        groups={}
        for l,h in zip(edges,edges[1:]):
            key=(h<=S.d,h<=Q(21,100),l>=Q(706,1000) and h<=Q(906,1000))
            groups.setdefault(key,[]).append((l,h))
        for (early,low,cap),rows in groups.items():
            for j in range(0,len(rows),8):
                sub=rows[j:j+8]
                seen+=sum(h-l for l,h in sub)
                sites+=len(sub)*n
                mid=[((l+h)/2,(l+h)/2) for l,h in sub]
                vals=[]
                for der,spans in enumerate((mid,sub)):
                    v=S.rows([B.box(l,h) for l,h in spans])
                    ph=M.parts(root,spans,up,flat,early)
                    extra=B.T.jets(co.params(spans,ph,up,flat),table)
                    diff=B.physical(B.extra(ph,v,flat,low,cap),cn,sn)
                    full=[B.H.plus(a,b) for a,b in zip(extra,diff)]
                    vals.append(M.sheet(ph,cn,sn,full,None,der==1))
                (center,e0,g0),(der,e,g)=vals
                width=S.rows([B.rat((h-l)/2) for l,h in sub])
                displacement=I(-width.h,width.h)
                a,b,c=[c+displacement*d for c,d in zip(center,der)]
                a,b,c=a/e,b/(e*g).sqrt(),c/g
                for w0,w1,w2 in weights:
                    form=w0*a+w1*b+w2*c
                    ranges=I(np.max(form.h,axis=1))-I(np.min(form.l,axis=1))
                    largest=max(largest,Q(float(np.max(ranges.h))))
                if not flat:
                    shift=n//12
                    pair=lambda z:I(np.roll(z.l,shift,axis=1),np.roll(z.h,shift,axis=1))-z
                    point=[pair(z) for z in (center[0]/e0,center[1]/(e0*g0).sqrt(),center[2]/g0)]
                    witness=max(witness,Q(M.raylow(*point)))
    if seen!=4:raise ArithmeticError('incomplete radial cover')
    exhaustive=largest/angle_factor/ray_factor
    # The unchanged inner walls have zero pair difference. The four local
    # disks each cost twice their own whole R447 local distortion.
    return max(exhaustive,Q(116,10**8)),witness,dict(
        field=co.sha,archive=sha256(path.read_bytes()).hexdigest(),source=sha256(Path(__file__).read_bytes()).hexdigest(),
        full_original_active_radial_width=str(seen),angular_radial_nodes=sites,
        sampled_rayleigh_directions=directions,angular_degree=degree,
        lower_witness_phase='pi/6',lower_witness_on_unmarked_nonflat=True)


def prove(factory,exterior,reference,candidate,rad,angles,arc,norm_angles,time_panels,directions):
    receipt=whole.prove(factory,exterior,reference,candidate,rad,angles,arc,norm_angles,time_panels)
    info=receipt['rank']
    osc,lower,scope=cover(exterior,rad,angles,arc,directions)
    if info['native_archive']!=scope['archive'] or info['native_coefficient']!=scope['field']:
        raise ValueError('native rotation field does not match the frozen comparison')
    e=Q(info['native_whole_error_upper'])
    b,b0=Q(receipt['old_units_C1_upper']),Q(info['correction']['old_metric_operator_upper'])
    perturb=2*rank.sqrt_bounds(1+e)[1]*(b+b0)+b*b+b0*b0
    upper=min(Q(receipt['fixed_target_error_upper']),(osc+perturb)/Q(info['lower_factor']))
    child_lower=max(Q(),lower-perturb)/Q(info['upper_factor'])
    return dict(rank=info,field=info['field'],frozen_metric=info['frozen_metric'],
        native=scope,all_phases=True,all_material=True,
        native_oscillation_upper=rank.decimal(osc,True),native_true_pair_lower=rank.decimal(lower),
        all_phase_perturbation_allowance=rank.decimal(perturb,True),
        fixed_target_error_lower=rank.decimal(child_lower),fixed_target_error_upper=rank.decimal(upper,True),
        first_complete_upper=receipt['fixed_target_error_upper'])


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('factory','exterior','reference','candidate'):
        p.add_argument('--'+key,required=True,type=Path)
    for key,default in (('rad',256),('angles',192),('arc',4096),('norm-angles',256),
                         ('time-panels',4),('directions',32)):
        p.add_argument('--'+key,type=int,default=default)
    print(json.dumps(prove(**vars(p.parse_args())),sort_keys=True,allow_nan=False),flush=True)
