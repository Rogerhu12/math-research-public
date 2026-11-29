"""Journal and authenticated completed source data for the recovered nonlinear cap and R792 consumer."""
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from r734_true_dyadic_tail import I,ZERO
from r745_completed_source_and_paid_units import Donor
from r785_saved_bridge_rows import B,L0,RHO


def pack(x):
    return json.dumps(x,ensure_ascii=True,allow_nan=False,separators=(',',':')).encode()


class Pause(Exception):pass


class Journal:
    def once(self,key,fn):
        if key in self.data:return self.data[key]
        if time.monotonic()-self.start>=self.limit:
            self.next=key
            raise Pause(key)
        begun=time.monotonic()
        if not hasattr(self,'active_frames'):self.active_frames=[]
        self.active_frames.append(0.)
        try:
            value=fn()
        finally:
            nested=self.active_frames.pop();wall=time.monotonic()-begun
            if self.active_frames:self.active_frames[-1]+=wall
        seconds=max(0.,wall-nested);row={'fingerprint':self.identity,'key':key,'seconds':seconds,'data':value}
        self.file.write(pack(row).decode()+'\n');self.file.flush()
        self.data[key]=value;self.costs[key]=seconds;return value


def authenticated(path,n,h):
    raw=Path(path).read_bytes()
    if len(raw)!=n or hashlib.sha256(raw).hexdigest()!=h:raise ValueError('Incorrect completed original '+str(path))
    return raw


def amplitudes(source_dir):
    r=Path(source_dir)/'r773'
    obj=json.loads(authenticated(r/'final.json',84389,'dcf5c8694573b90e467bd74e40957bd292c6689b8b625688ac4a517aa1c74edc'))
    ledger=json.loads(authenticated(r/'ledger.json',641194,'7f96de063798d5c8d56fa76dc50eacc4981a414cdc7a16e50ede20d55c98cb3b'))
    x=np.asarray(obj['x'],dtype='<f8')
    if len(x)!=501 or obj['fingerprint']!='37087ee985a0009bc70706ec67a7aca98dd196c9096d3613d204f553feac41dd':raise ValueError('Wrong actual original fixed material.')
    d=Donor(r,ledger).load('prepared_8_32_5_1_6');co=x[8:].reshape(-1,17);answers={}
    for m,j in enumerate((2,3)):
        # This is the same marked coefficient and exact recorded positive-side cut
        # used by Prepared.evaluate and common_profile, including its outer sign.
        dot=sum((I(float(a))*I(float(v)) for a,v in zip(d['bc'],co[:,2*j-1])),ZERO)
        scale=(I(float(x[6+m]))-dot/I(float(d['cut'][m])))/I(float(d['peak'][m]))
        for side in (-1,1):
            pos=float(RHO[side]*(B-side*L0));ix=np.flatnonzero(d['r']==pos)
            if len(ix)!=1:raise ValueError('Missing original exact native-cut normalization.')
            answers[str((side,j))]=(scale*I(float(d['mode'][m,0,ix[0]]))).bounds()
    return dict(amplitudes=answers,x501_sha256=hashlib.sha256(x.tobytes()).hexdigest(),original_counts=obj['counts'],
                original_exclusive_seconds=obj['cumulative_seconds'],original_fingerprint=obj['fingerprint'],
                source=obj['source'],fixed_material_parameters=x[:8].tolist())


def originals(path):
    p=Path(path);root=p/'r738';stream=authenticated(root/'r734-original-tail.jsonl',7643515,'4db22d7323c1ba41df6ad28bfb5c8fd5bc1f81f738050b97b6d472c5afccd2cc')
    complete=json.loads(authenticated(root/'r734-original-final.json',144011,'a220b21fab92536d5a50bedc6d69b43c301b2eeda9827bdacadf663b2313134c'))
    original={}
    for l in stream.splitlines():
        v=json.loads(l);k=v['key']
        if v['scientific_fingerprint']!=complete['source_fingerprint'] or k in original:raise ValueError('Different or duplicated R734 record.')
        original[k]=v['value']
    if len(original)!=8558:raise ValueError('Incomplete original R734 ray journal.')
    final=json.loads(authenticated(p/'r735-final.json',15187,'4de0d3e4487d963923d9bc5ee557ba33271ee0139137115fe312484048f8bf22'))
    # The individual journal bytes were verified from the archived R745 request by the upstream receiver.
    prior={}
    for line in authenticated(p/'r735-central.jsonl',28837685,'82cff0ff51929dfc604951198655b268267bd795513f6cd5296bff3e8563f894').splitlines():
        z=json.loads(line);k=z['key']
        if k in prior or z['fingerprint']!=final['new_fingerprint']:
            raise ValueError('Different or duplicated R735 source.')
        prior[k]=z['value']
    if len(prior)!=32370:raise ValueError('Incomplete signed original R735 work.')
    return original,prior
