"""Exercise the two-archive evaluator with a nonzero fixed-position trial on the actual R453 field."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

from importlib.util import module_from_spec,spec_from_file_location
import numpy as np


def local(name):
    p=Path(__file__).with_name(name+'.py')
    sp=spec_from_file_location(name,p)
    mod=module_from_spec(sp);sp.loader.exec_module(mod);return mod


F=local('3f95_r262_fixed_waist_gram')


def main(o):
    native=F.G.D.load_field(o.factory,o.exterior,o.reference,o.discovery)
    if F.E.digest(o.discovery)!=F.G.ARCH or native.original.metric_id!=F.G.OWN:
        raise ValueError('source R453 discovery archive required for this physical trial')
    c=native.controls
    d,n,a,_=c.shape;m=(a-1)//2
    # Nonzero spatial directions from the actual selected correction, placed in
    # a genuinely different 18-span / 11-frequency / fourth-degree time space.
    nc=18;mc=m+2;jj=np.arange(nc)*n//nc
    trial=np.zeros((5,nc,2*mc+1,3))
    for i,scale in enumerate((-.03125,.046875,-.0234375,.015625,-.01171875)):
        row=np.roll(c[i%d,jj],i,axis=0)
        trial[i,:,:m+1]=scale*row[:,:m+1]
        trial[i,:,mc+1:mc+1+m]=scale*row[:,m+1:]
        trial[i,:,mc]=scale*row[:,(i+1)%m+1]
    fr=Path(__file__).with_name('3f95_r262_frozen_discovery_family.py')
    inputs=[o.factory,o.discovery,o.reference,o.exterior,o.exterior,o.reference]
    np.savez(o.fixed,c=trial,spans=nc,modes=mc,time_degree=4,periodic=True,
        roots=native.m.bs,phase_end=native.space.time_endpoint,basis_rotation_rate=1.,
        parent_kind='complete-registered-world-family-Cartesian-time',parent_archive=F.E.digest(o.discovery),
        metric_archive=F.E.digest(o.discovery),parent_physical=native.physical,metric=native.original.metric_id,
        parent_factory=F.E.digest(fr),parent_inputs=json.dumps([F.E.digest(p) for p in inputs],separators=(',',':')),
        parent_identity=json.dumps(native.identity,sort_keys=True,separators=(',',':')),
        correction_frame='Q(h) Cartesian at u-h',basis_rotation_rate_source=F.E.digest(
           Path(__file__).with_name('3f95_r262_corotating_rate.py')),fixture_only=True)
    if not np.any(trial[-1]) or not np.any(trial[:,:,mc]):raise ArithmeticError('trial missing new degrees')
    o.expected_metric=F.G.OWN;o.rad=32;o.nt=48;o.angles=288;o.arc=16000;o.levels=1;o.goal='.2';o.fixture=True
    r=F.prove(o)
    print(json.dumps(dict(stage='genuine-R453-nonzero-two-archive-position-fixture',optimized=False,
        fixture_archive=F.E.digest(o.fixed),joint_radial_spans=36,trial_time_degree=4,
        nonzero_trial_entries=int(np.count_nonzero(trial)),**r),allow_nan=False),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('factory','exterior','reference','discovery','fixed'):
        p.add_argument('--'+k,required=True,type=Path)
    main(p.parse_args())
