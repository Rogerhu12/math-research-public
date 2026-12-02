"""Transfer only exact same-two-jet slabs to a released C3 field at its own tube radius."""
import argparse
from fractions import Fraction as Q
import importlib
import importlib.util
import json
from pathlib import Path
import numpy as np

p=Path(__file__).with_name('2f975-closure-three-sector-angle-time.py');sp=importlib.util.spec_from_file_location('az',p);M=importlib.util.module_from_spec(sp);sp.loader.exec_module(M)
A,C,F,S,T=M.A,M.C,M.F,M.S,M.T


def run(o):
    scalar=json.loads(o.scalar.read_text());shoulder=json.loads(o.shoulder.read_text());ids=[F.sha(v) for v in (o.native,o.reference,o.original,o.overlay)];base=scalar['identity']
    if ids!=[base[k] for k in ('native','reference','original','overlay')] or base['source']!=F.sha(A.__file__):raise ValueError('foreign seed coverage')
    if not 0<o.radius<=Q('.36976') or not shoulder['whole_both_shoulders'] or Q(shoulder['radius'])<o.radius:raise ValueError('unpaid shoulders or excessive radius')
    tri=importlib.import_module('3f95_strong_waist_rich_revolution_sector_gram')
    for item in (o.native,o.reference,o.overlay):tri.threefold(item)
    Z=importlib.import_module('2026-12-02-2f975-fixed-c3-five-time-columns');family=Z.load(o.native,o.reference,o.overlay,o.packet)
    if (family.base.physical!='e6e2a96d50810408540daacbd823e58d59bb289fd8682ae74e873e4a4b8610a5' or family.physical!=shoulder['physical'] or family.metric_id!=shoulder['g'] or F.sha(o.packet)!=shoulder['archive']):raise ValueError('foreign five-time packet')
    with np.load(o.packet,allow_pickle=False) as z:n=int(z['spans']);raw=z['c'];ix=np.flatnonzero(family.ix)[np.any(raw!=0,axis=(0,2))]+3
    knot=sorted([Q(0)]*5+[Q(k,n) for k in range(n+1)]+[Q(1)]*5+[Q(1,2)]*2);ranges=[]
    if not np.array_equal(np.array(knot,float),family.s.bs.t):raise ValueError('foreign meridian knots')
    for i in ix:
        l,h=knot[i],knot[i+6]
        if ranges and l<=ranges[-1][1]:ranges[-1][1]=max(h,ranges[-1][1])
        else:ranges.append([l,h])
    cut=Q(shoulder['cut']);edges=sorted({Q(i,o.rad) for i in range(o.rad+1)}|{S.d,cut});arc=T.Arc(o.arc);C.exact_at(arc)
    old=[(s,fl,hh,Q(l),Q(h)) for s,fl,hh,l,h in scalar['pending']];pending=[];same=Q(0);exact=4*cut
    for side in [False,True]:
        for flat in [False,True]:
            for l,h in zip(edges,edges[1:]):
                if flat and h<=cut:continue
                v=C.box(l,h);q=(v*C.rat(Q(1,10)) if flat else arc.at(l,h)+C.rat(Q(1,10)))/arc.L
                if side:q=1-q
                maybe=any(q.l<=C.rat(b).h and q.h>=C.rat(a).l for a,b in ranges)
                # All active sheets obey C3. A possible unresolved interval on either
                # former half-circle conservatively sends the entire orbit to the new reader.
                if maybe or any((s,fl)==(side,flat) and a<=h and l<=b for s,fl,k,a,b in old):
                    pending.append([side,flat,0,str(l),str(h),'0','2/3','0','1'])
                else:same+=2*(h-l)
    miss=sum((3*(Q(h)-Q(l))*(Q(b)-Q(a)) for _,_,_,l,h,a,b,_,_ in pending),Q(0))
    if same+exact+miss!=8:raise ArithmeticError('failed whole chart partition')
    ident=dict(field=family.physical,metric=family.metric_id,archive=F.sha(o.packet),scalar=F.sha(o.scalar),shoulder=F.sha(o.shoulder),source=F.sha(__file__),radius=str(o.radius),arc=o.arc,rad=o.rad,copies=3,symmetry=F.sha(tri.__file__))
    res=dict(identity=ident,support=[[str(l),str(h)] for l,h in ranges],shoulder=str(exact),paid=str(same),history=[dict(stage='identical two-jets and both new shoulders',paid=str(same),remaining=str(miss),rows=len(pending))],whole=not pending,pending=pending);o.out.write_text(json.dumps(res));print(json.dumps({k:v for k,v in res.items() if k!='pending'}),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('native','reference','original','overlay','packet','scalar','shoulder','out'):p.add_argument(n,type=Path)
    p.add_argument('--arc',type=int,default=4096);p.add_argument('--rad',type=int,default=128);p.add_argument('--radius',type=Q,default=Q('.36718'));run(p.parse_args())
