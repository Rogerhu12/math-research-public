"""Enclose the four material observations with the same two unknown signed wave errors."""
import argparse
import hashlib
import json
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from zipfile import ZipFile

from r633_global_material_observation_certificate import inverse
from r633_distributed_adjoint_native_defects import upward_sqrt


def extrema(C, bounds, errors, G):
    best=F(-1)
    count=0
    for i,j in combinations(range(4),2):
        a,b=C[i]
        c,d=C[j]
        det=a*d-b*c
        if not det:
            continue
        for vi,ei,vj,ej in product(bounds[i],errors[i],bounds[j],errors[j]):
            r,s=vi-ei,vj-ej
            t=((d*r-b*s)/det,(a*s-c*r)/det)
            intercept=[u*t[0]+v*t[1] for u,v in C]
            intervals=[(max(lo,x+el),min(hi,x+eh)) for (lo,hi),(el,eh),x in
                       zip(bounds,errors,intercept,strict=True)]
            if any(lo>hi for lo,hi in intervals):
                continue
            for y in product(*intervals):
                count+=1
                val=sum(G[k][l]*y[k]*y[l] for k in range(4) for l in range(4))
                best=max(best,val)
    if count==0:
        raise ValueError('empty section or dimension not verified')
    return best,count


def run(root,out):
    def one(pattern):
        p,=root.rglob(pattern)
        return p
    old=json.loads(one('distributed-four-scalar-defects.json').read_text())
    original=one('actual-controlled-distributed-source.json')
    data=json.loads(original.read_text())
    pending=one('mixed-material-observation-feedback.json')
    mix=json.loads(pending.read_text())
    if (hashlib.sha256(original.read_bytes()).hexdigest()!=mix['completeOriginal'] or
            data['defect']!=hashlib.sha256(one('distributed-four-scalar-defects.json').read_bytes()).hexdigest()):
        raise ValueError('different original sources')
    with ZipFile(one('domain-lower.zip')) as z:
        member,=[p for p in z.namelist() if p.endswith('-global-observations.json')]
        gram=json.loads(z.read(member))
    if gram['key']!='domain' or gram['proposal']!=old['source']:
        raise ValueError('different domain Gram')
    G=inverse([[F(y) for y in r[:4]] for r in gram['gram'][:4]])
    C=list(zip(*mix['selectedCoefficients'],strict=True))
    if C!=[(6098764,-93810),(-526766,1035693),(1672,2044),(6,2623)]:
        raise ValueError('different signed four-field decomposition')
    # For every case nu_i=e_i + C_i^T t with the same two real t, including both caps.
    # The independent error bound leaves the original center in its physical orientation.
    saved=[]
    for case,cert in zip(data['boxes'],mix['boxes'],strict=True):
        ctr=list(map(F,case['center'])); rad=list(map(F,case['radii']))
        lim=list(map(F,cert['observation']))
        extra=[v-F(float(u))+F(float(w)) for v,u,w in zip(rad,old['feedback'],mix['remaining'],strict=True)]
        if min(extra)<0:
            raise ValueError('negative physical error')
        bounds=[(max(-h,a-r),min(h,a+r)) for a,r,h in zip(ctr,rad,lim,strict=True)]
        errors=[(a-r,a+r) for a,r in zip(ctr,extra,strict=True)]
        v,n=extrema(C,bounds,errors,G)
        y=upward_sqrt(v)
        if y>F(cert['norm']):
            raise ArithmeticError('vertex exceeds its enclosing four-box')
        saved.append(dict(square=str(v),y=str(y),corners=n))
    y=max(F(row['y']) for row in saved)
    bare=F('2.259636e-12')+upward_sqrt(F('7.082200e-11')**2+F('36.927315')*y**2)
    result=dict(mixed=hashlib.sha256(pending.read_bytes()).hexdigest(),sections=saved,
                y=str(y),candidate=str(bare),unheld=str(min(bare,F('7.104796e-10'))),
                held=str(min(bare+F('.0036')*F('1.503783e-9'),F('7.158933e-10'))))
    out.mkdir(parents=True,exist_ok=True)
    p=out/'common-wave-error-observations.json'
    p.write_text(json.dumps(result,sort_keys=True)+'\n')
    print('COMMON_DISTRIBUTED_WAVE_ERRORS',float(y),float(bare),[r['corners'] for r in saved],
          hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('inputs',type=Path);ap.add_argument('out',type=Path)
    o=ap.parse_args();run(o.inputs,o.out)
