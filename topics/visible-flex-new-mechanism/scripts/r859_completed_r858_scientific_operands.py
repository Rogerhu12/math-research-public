"""Exact R858 scientific operand adoption and local cache for subsequent numerical fields."""
from collections import Counter
from pathlib import Path
import json
import numpy as np
from r851_native_paid_book import aid,plain,rebuild,sha
from r858_book_and_completed_donor import digest_file
from r858_shared_paid_Fourier_meridian_jets import shared_mode


class Source:
    def __init__(self,root,pin,parent,net,q):
        self.root=Path(root)
        self.transport=json.loads((self.root/'r859-administrative-receipt.json').read_bytes())
        if self.transport['archive']!=pin:raise ValueError('different original R858 archive')
        self.pin=pin;self.net=net
        for name,meta in self.transport['documents'].items():
            f=self.root/name
            if f.stat().st_size!=meta['bytes'] or digest_file(f)!=meta['sha256']:
                raise ValueError('different completed R858 document')
        old=json.loads((self.root/'input-identity.json').read_bytes())
        self.fp=sha(plain(old).encode())
        if (old['q']!=aid(q) or old['frozen']!=parent['frozen_g'] or old['donor']!=parent['fingerprint']):
            raise ValueError('R858 geometry was constructed on a different parent')
        self.units={(v['kind'],plain(v['key'])):(name,v)
                      for name,v in self.transport['donor_units'].items()}
        events=Counter();seconds=Counter()
        for line in (self.root/'cost.jsonl').read_bytes().splitlines():
            row=json.loads(line);events[row['event']]+=1
            if row['event'] in ('saved','failed'):seconds[row['event']]+=row['seconds']
        self.account=dict(artifact=pin,identity=self.fp,source_q=aid(q),frozen=parent['frozen_g'],
                          all_events=dict(events),exclusive_seconds=dict(seconds),
                          complete_admin_report=self.transport['documents'])
        finalname=self.root/'final.json'
        if finalname.exists():
            oldfinal=json.loads(finalname.read_bytes())
            self.account.update(scientific_status=oldfinal.get('status'),new_units=oldfinal.get('new_units'),
                recorded_exclusive_scientific_seconds=oldfinal.get('new_exclusive_scientific_seconds'),
                first_strict_exclusion=oldfinal.get('first_strict_exclusion'),
                original_remaining_frontier=oldfinal.get('remaining_global_tests'))
        self.used=0;self.new_modes=0

    def get(self,kind,key):
        addr=(kind,plain(key))
        if addr not in self.units:return None
        file,record=self.units[addr];path=self.root/file
        if path.stat().st_size!=record['bytes'] or digest_file(path)!=record['sha256']:
            raise ValueError('different saved R858 operand')
        with np.load(path,allow_pickle=False) as data:
            m=json.loads(bytes(data['meta']).decode())
            if (m['id'],m['kind'],m['key'])!=(self.fp,kind,key):
                raise ValueError('R858 native unit does not bind its own scientific identity')
            self.used+=1
            return rebuild(m['data'],data)

    def all_modes(self,book):
        result=[]
        for k in range(self.net['coefficients'].shape[0]):
            for c in (0,1):
                for im in (False,True):
                    addr=[self.fp,k,c,im]
                    row=self.get('R858_exact_shared_fourier_mode',addr)
                    if row is None:
                        row=book.unit('R859_missing_donor_endpoint_mode',[self.fp,k,c,im],
                                 lambda k=k,c=c,im=im:shared_mode(self.net,k,c,im))
                        self.new_modes+=1
                    result.append(row)
        return result
