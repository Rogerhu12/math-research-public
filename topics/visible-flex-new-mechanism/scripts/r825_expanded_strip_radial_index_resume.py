"""Resume the original R825 schedule using its 962 paid units and the radial-axis correction."""
import hashlib
import inspect
import json
import os
from pathlib import Path

import numpy as np
import r825_actual_design_and_full_material_solve_20261129 as original
import r825_paid_cap_and_material_carrier as carrier
from r825_paid_cap_and_material_carrier import (
    BASE_LENGTH, RATIOS, REFERENCE, anchored, combine, gram_jets, masked, rotation,
    smooth, target_metric,
)

FINGERPRINT = '7129cd0f713aafd153524b077c874e0b0ac59d2d62221db4c4cafa802f04a577'
ORIGINAL_REQUEST = '85bf47b0135b36a1c620554889b6e350859202189aea95dad47f3f2a12a91197'
ORIGINAL_CARRIER = '69c9cdc76e2438985273b2cf6ad6b273026affa53fa65abbc56048191d0a155c'


def digest(data):
    return hashlib.sha256(data).hexdigest()


class RadialIndexBase(carrier.MaterialBase):
    def at(self,r,phi,c,amp,level):
        r=np.asarray(r,float);phi=np.asarray(phi,float);z=self.native_basis(r,phi);known=z['in_original_domain']
        f0=z['original'];e=z['E'];ep=z['Ep'];target=target_metric(r,e,ep,len(phi))
        if self.previous is not None:
            if level!=1.:raise ValueError('An expanded cap strip is already at the prescribed fixed target.')
            old=f0.copy()
            for k,s in enumerate((-1,1)):
                ids=z[f'indices{k}'];bs=z[f'basis{k}']
                native=bs[0]+np.einsum('q,qdrpc->drpc',self.base_amp[k].ravel(),bs[1:])
                if k==0:native=anchored(native,self.axis,self.C)
                new=~known[ids];old[:,ids[new]]=native[:,new,:,:]
            f0=old
        if np.any(~known) and self.previous is None:raise ValueError('Initial variable-metric band extends beyond the physical mother.')
        # Use the whole old proper motion only near the inner cap, tapering its displacement to the fixed exterior.
        gauged=self.axis@rotation(2,(1-level)*self.spin);turn=gauged@self.Qold.T
        mask=smooth(r,self.edges[0]+.02,self.edges[1]-.02,True)
        shift=self.C+c-turn@self.C
        delta=anchored(f0,turn-np.eye(3),shift)
        if (level==0. or self.spin==0.) and not np.any(c):delta[:]=0.
        predictor=f0+masked(delta,mask);collars=[]
        for k,s in enumerate((-1,1)):
            ids=z[f'indices{k}'];bs=z[f'basis{k}']
            if not len(ids):continue
            native=bs[0]+np.einsum('q,qdrpc->drpc',(self.base_amp[k]+amp[k]).ravel(),bs[1:])
            installed=anchored(native,gauged,self.C+c) if k==0 else native
            oldpose=anchored(native,self.Qold,self.C) if k==0 else native
            rho=float(RATIOS[s]);d=np.array([float(s*(REFERENCE-self.native.exact(v)/RATIOS[s])) for v in r[ids]])
            # Fixed first overlap stays available in the native positive interval; after expansion the
            # newly added controls act throughout the old cut seam. Their cap lift tapers at the NEW edge.
            end_dist=float(BASE_LENGTH)/(4*2**self.strict)
            left=end_dist;right=min(.76*float(BASE_LENGTH),1.9*end_dist)
            q=smooth(d,left,right,True);q[1]*=-s/rho;q[2]/=rho*rho
            w=np.zeros((3,len(r)));w[:,ids]=q
            dif=np.zeros_like(f0);dif[:,ids]=installed-predictor[:,ids]
            predictor+=level*masked(dif,w)
            dc=np.zeros_like(f0);dc[:,ids]=oldpose-f0[:,ids]
            collars.append((w[0],w[1],dc))
        design=target if level==1. else combine(gram_jets(f0),target,collars,level)[0]
        return predictor,design,e,ep


def check_patch():
    source = Path(carrier.__file__).read_bytes()
    before = inspect.getsource(carrier.MaterialBase.at)
    after = inspect.getsource(RadialIndexBase.at)
    wrong, right = 'old[:,ids[new]]=native[:,:,new]', 'old[:,ids[new]]=native[:,new,:,:]'
    if digest(source)!=ORIGINAL_CARRIER or before.count(wrong)!=1 or after!=before.replace(wrong,right):
        raise ValueError('The correction must differ from the original method solely in its radius selector.')


def write(path,obj):
    data = json.dumps(obj,sort_keys=True,ensure_ascii=True,allow_nan=False,indent=2).encode()+b'\n'
    tmp=path.with_name(path.name+'.writing')
    tmp.write_bytes(data)
    tmp.replace(path)


def main():
    original.public()
    check_patch()
    req=Path(os.environ['R825_REQUEST']).read_bytes()
    if digest(req)!=ORIGINAL_REQUEST:
        raise ValueError('The original request must define the paid fingerprint.')
    root=Path(os.environ['RUNNER_TEMP'])/'r825-paid'
    history=root/'first-failed-962'
    pin=json.loads(Path(os.environ['R825_FIRST_FAILED_PIN']).read_bytes())
    for name,record in pin['documents'].items():
        raw=(history/name).read_bytes()
        if len(raw)!=record['bytes'] or digest(raw)!=record['sha256']:
            raise ValueError('Different saved original document '+name)
    before=(history/'units.jsonl').read_bytes()
    if (root/'units.jsonl').read_bytes()!=before or pin['identity']!=FINGERPRINT:
        raise ValueError('The original 962-unit working prefix was not restored exactly.')
    evidence={'identity':FINGERPRINT,'original_request_sha256':digest(req),
              'original_carrier_sha256':ORIGINAL_CARRIER,
              'execution_adapter_sha256':digest(Path(__file__).read_bytes()),
              'source_run':pin['source'],'opening_units':962,
              'opening_columns':154,'opening_spectra':1,'opening_accepts':0,
              'opening_scientific_seconds':pin['exclusive_science_seconds'],
              'original_failed_final_sha256':pin['documents']['final.json']['sha256'],
              'original_units_sha256':digest(before),'old_native_functions_reexecuted':0,
              'first_requested_unpaid_key':None,'first_newly_completed_key':None}
    class ResumedBook(original.Book):
        def __init__(self,*args):
            super().__init__(*args)
            if self.identity!=FINGERPRINT or self.opening!=962:
                raise ValueError('Wrong input identity or opening count.')
        def once(self,key,fn):
            if key in self.data:
                return self.data[key]
            if evidence['first_requested_unpaid_key'] is None:
                evidence['first_requested_unpaid_key']=key
                write(root/'execution-adapter.json',evidence)
            result=super().once(key,fn)
            if evidence['first_newly_completed_key'] is None:
                evidence['first_newly_completed_key']=key
                write(root/'execution-adapter.json',evidence)
            return result
    original.MaterialBase=RadialIndexBase
    original.Book=ResumedBook
    write(root/'execution-adapter.json',evidence)
    try:
        original.main()
    finally:
        with (root/'units.jsonl').open('rb') as f:
            if f.read(len(before))!=before:
                raise ValueError('A paid byte in the original journal changed.')
            seen={json.loads(line)['key'] for line in before.splitlines()}
            added=0
            for line in f:
                rec=json.loads(line)
                if rec['key'] in seen or rec['fingerprint']!=FINGERPRINT:
                    raise ValueError('Repeated or differently identified native result after restore.')
                added+=1
                seen.add(rec['key'])
        evidence.update(new_completed_units=added,exact_original_prefix_bytes=len(before),
                        final_sha256=digest((root/'final.json').read_bytes()))
        write(root/'execution-adapter.json',evidence)


if __name__=='__main__':
    main()
