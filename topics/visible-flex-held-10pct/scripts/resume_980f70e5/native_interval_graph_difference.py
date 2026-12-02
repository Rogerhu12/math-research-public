"""Bound the max-entry difference of two certified finite native cut graphs."""
import argparse
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np


def sha(p):
    with p.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def run(a,b,out):
    def read(stage):
        doc=json.loads((stage/'return.json').read_text());claim=stage/'claim-graph.npy'
        assert doc['finite_certificate'] and sha(claim)==doc['claim'] and doc['contraction']<1
        g=np.load(claim,allow_pickle=False);m=doc['modes'];assert g.shape==(m,m)
        return doc,g,[Fraction(x) for x in doc['claim_row_sum_errors']]
    x,g,e=read(a);y,h,f=read(b);m=x['modes'];assert len(e)==len(f)==m
    for key in ('field','metric','modes','stages','original_port_array','native_graph'):
        assert x[key]==y[key],key
    rows=[]
    for i in range(m):
        for j in range(m):
            d=Fraction(float(h[i,j]))-Fraction(float(g[i,j]));r=e[i]+f[i]
            rows.append((max(0,abs(d)-r),abs(d)+r,i,j,d,r))
    lo,witness=max((item[0],(item[2],item[3])) for item in rows)
    hi=max(item[1] for item in rows);other=max(item[1] for item in rows if item[2:4]!=witness)
    w=next(item for item in rows if item[2:4]==witness)
    def bound(v,direction):return math.nextafter(float(v),direction)
    result=dict(source=[sha(a/'return.json'),sha(b/'return.json')],
                source_roots=[x['source_root'],y['source_root']],max_entry=[max(0,bound(lo,-math.inf)),bound(hi,math.inf)],
                witness=list(witness),physical_modes=[2*(s+1) for s in witness],
                witness_signed_later_minus_earlier=[bound(w[4]-w[5],-math.inf),bound(w[4]+w[5],math.inf)],
                all_other_entries_upper=bound(other,math.inf),certified_unique_peak=lo>other)
    out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('earlier',type=Path);p.add_argument('later',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();run(a.earlier,a.later,a.out)
