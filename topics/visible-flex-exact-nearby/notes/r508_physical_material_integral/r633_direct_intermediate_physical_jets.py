"""Evaluate the unchanged reverse core directly on the two narrower physical contours."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

import r633_coalesced_negative_waves as core
from r607_negative_wave_trials import NORTH,SOUTH
from r607_south_physical_dtn import CollarBank
from r623_adaptive_cap_wave import BANK_SHA
from r623_native_reference_material_defects import ld,only
from r633_conforming_negative_waves import LD,bins
from r633_physical_turn_jet_choices import ROOT
from r633_turn_collar_negative_forms import SIGMA,SHA,LABEL,bridge,bridge_peaks,modal,targets

BASE='d5a47adca9f409681d5781b29122bf37e1dd66cb1e8065c424f78c959fb060f4'
POS={'north':'9b45b67889a7d8334489b38d5c50ab73c78134905e8335073736d2264ea03a92',
     'south':'ec1960cabd9c3dfae59abfb0eb5d0b7a006ad136c97159a5c03f3a656628ac6f'}


def connected(indices):
    acc=[]
    for j in sorted(indices):
        if acc and j==acc[-1][-1]+1:acc[-1].append(j)
        else:acc.append([j])
    return acc


def proposal(pins,work,start,first,last):
    """Regroup the original selected archives at a proven common reset."""
    pending=[];width=Q(0);prior=None;carry=None
    aligned=first
    for rec in pins:
        for c in bins(rec,work,False,start):
            if prior is not None and prior!=c.c0:raise ValueError('gap between selected native cells')
            prior=c.c1
            if not aligned:
                # Every possible prefix finishes at the end of a cell whose
                # own width reaches the threshold. Skip it and use this reset.
                if c.width>=core.FLOOR:aligned=True
                continue
            pending.append(c);width+=c.width
            if width>=core.FLOOR:
                if carry is not None:yield core.Group(carry)
                carry=pending;pending=[];width=Q(0)
        start=int(rec[0].split('-')[4])
    if last and carry is not None:yield core.Group(carry+pending)


def run(base,pins,out):
    with np.load(only(base/'joined','joined-closed-wave-physical-jets.npz',BASE)) as f:
        nodes=f['nodes'];prior=f['physical']
        if not np.array_equal(f['sigma'],SIGMA):raise ValueError('wrong original contours')
    if prior.shape!=(4119,5,8,2):raise ValueError('wrong complete field array')
    with np.load(only(base/'old','ns-coalesced-end-jets.npz',SHA[1])) as f:
        before=f['unflattened'];edges={s:float(f[s+'Node']) for s in ROOT}
        if not np.array_equal(f['nodes'],nodes):raise ValueError('different negative meridian')
    p2=np.sqrt(np.sum(prior[:,2:4]**2,axis=-1)).max(axis=(1,2))
    use=np.flatnonzero(p2>1.35e7)
    if not len(use):raise ValueError('no outstanding interpolated elements')
    qn=list(map(Q,nodes));sb=Q(float(SOUTH[1]));nb=Q(float(NORTH[0]))
    if (edges['south'],edges['north'])!=(float(sb),float(nb)) or nb<=sb:raise ValueError('different physical root')
    # put() deliberately touches the original material cells adjoining either
    # dyadic boundary. Demand coverage of one extra actual cell on either side.
    wanted=[]
    for group in connected(use):
        l=max(sb,qn[max(0,group[0]-1)])
        r=min(nb,qn[min(4119,group[-1]+2)])
        if l>=r:continue
        if wanted and l<=wanted[-1][1]:wanted[-1]=(wanted[-1][0],max(wanted[-1][1],r))
        else:wanted.append((l,r))
    stretched=[(float(l)-1e-12,float(r)+1e-12) for l,r in wanted]
    bank=CollarBank(base/'model',float(sb),float(nb))
    if len(bank.rows)!=3930 or set(bank.files.values())!=set(BANK_SHA):raise ValueError('wrong native clock')
    records=json.loads(pins.read_text())['ns']
    ranges=[];selected=set();old=0
    for k,p in enumerate(records):
        end=int(p[0].split('-')[4]);il=3930-end;ir=3930-old-1
        l=max(sb,Q(bank.rows[il][0][0]));r=min(nb,Q(bank.rows[ir][0][1]))
        ranges.append((old,end))
        if any(max(l,a)<min(r,b) for a,b in wanted):
            selected.update(range(max(0,k-1),min(len(records),k+2)))
        old=end
    if old!=3930 or not selected:raise ValueError('wrong reverse archive chain')
    work=base/'native-temp';work.mkdir(exist_ok=True)
    fresh=np.zeros((4119,5,8))
    digest=hashlib.sha256();priced=0;checked=0;cover=[]
    core.SIGMA=SIGMA
    def add(g):
        nonlocal priced
        a,b=sorted((float(g.c0),float(g.c1)))
        if any(l<b and a<r for l,r in stretched):
            core.put(fresh,nodes,a,b,core.physical(core.weighted_peaks(g),a,b))
            priced+=1
    for cc in connected(selected):
        st=ranges[cc[0]][0]
        first=cc[0]==0;last=cc[-1]==len(records)-1
        prev=None;seen=0;spans=[]
        for g in proposal([records[i] for i in cc],work,st,first,last):
            if prev is not None:
                core.shared(prev,g,digest)
                if first or seen>=2:
                    add(prev);spans.extend((prev.c0,prev.c1))
            prev=g;seen+=1;checked+=1
        if last and prev is not None:
            add(prev);spans.extend((prev.c0,prev.c1))
        if spans:cover.append((min(spans),max(spans)))
    if not all(any(x<=l<r<=y for x,y in cover) for l,r in wanted):raise ValueError('missing adjacent shared jet')
    # The identical three stored profiles verify reconstruction of the same
    # polynomial, common dyadic targets, and all material-cell boundary bins.
    orig=fresh[:,[0,1,4]][use];saved=before[use]
    compare=np.max(abs(orig-saved)/(abs(orig)+abs(saved)+1e-80))
    if not np.allclose(orig,saved,rtol=2e-12,atol=1e-80):raise ValueError(('old full angular profiles disagree',compare))
    refined=fresh.copy()
    opt=Q(LABEL)
    for side,edge0 in edges.items():
        face=Q(edge0);sign=1 if side=='south' else -1
        y,er,_,height,d,c=targets(side,base,opt,0)
        _,_,_,_,pk,_=modal(y,er,ld(opt),sign)
        addendum=np.zeros_like(refined)
        core.put(addendum,nodes,float(face),float(face+sign*opt),core.physical(pk[:,:,1],float(face),float(face+sign*opt)))
        refined=(refined+addendum)*1.00000031
        dd,_,_=bridge(side,face,height,d,c)
        pp=bridge_peaks(height,d,c,dd)
        a,b=map(Q,ROOT[side]);l=float(min(a,face));r=float(max(b,face))
        core.put(refined,nodes,l,r,core.physical(pp[:,:,1],l,r))
    for side,sha in POS.items():
        with np.load(only(base/'positive',side+'-joined-positive-change.npz',sha)) as f:
            if not np.array_equal(nodes,f['nodes']):raise ValueError('positive-grid mismatch')
            refined=np.maximum(refined,f['wholePositive'][:,:,:,1])
    updated=prior.copy()
    updated[use,2:4,:,1]=np.minimum(prior[use,2:4,:,1],refined[use,2:4])*1.00000031
    combined=np.sqrt(np.sum(updated**2,axis=-1))*1.00000031
    peak=combined.max(axis=(0,2))
    ix=[list(map(int,np.unravel_index(np.argmax(combined[:,k]),(4119,8)))) for k in range(5)]
    out.mkdir(exist_ok=True,parents=True)
    path=out/'direct-intermediate-closed-wave-jets.npz'
    np.savez_compressed(path,nodes=nodes,sigma=SIGMA,physical=updated,repriced=use)
    result=dict(unitRays=peak.tolist(),maxAt=ix,repricedCount=len(use),repricedGroups=priced,
                coveredGroups=checked,archives=[records[i] for i in sorted(selected)],oldRelativeDiscrepancy=float(compare),
                remaining=1.35e7,samePhysicalRepresentative=True,
                memberSHA=hashlib.sha256(path.read_bytes()).hexdigest())
    receipt=next((base/'joined').rglob('four-true-turn-collars.json'))
    old=json.loads(receipt.read_text())
    if old['combined']['profileMember']!=BASE or len(old['rules'])!=7:raise ValueError('original checkouts')
    result['rules']=old['rules']+[json.loads(line) for f in (base.parent/'bk-rules').glob('*.jsonl')
                                  for line in f.read_text().splitlines()]
    if len(result['rules'])!=8:raise ValueError('current checkout')
    doc=out/'direct-intermediate-closed-wave-jets.json'
    doc.write_text(json.dumps(result,sort_keys=True,allow_nan=False)+'\n')
    print('DIRECT_INTERMEDIATE_PHYSICAL_JETS',json.dumps(result,sort_keys=True),hashlib.sha256(doc.read_bytes()).hexdigest())


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for name in ('base','pins','out'):ap.add_argument(name,type=Path)
    run(**vars(ap.parse_args()))
