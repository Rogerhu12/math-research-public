"""Combine directed full-band norms with the true material energy prices."""
import argparse,json
from decimal import Decimal,localcontext,ROUND_CEILING
from pathlib import Path

def collect(directory,pilot):
    bins=[json.loads(p.read_text()) for p in directory.glob('part-*.json')]
    both=[]
    for side in (0,1):
        rows=sorted([r for r in bins if r['side']==side],key=lambda v:v['part'])
        assert rows and len({r['hash'] for r in rows})==1
        n=len(rows)
        assert all(r['part']==j and r['parts']==n for j,r in enumerate(rows))
        assert [rows[0]['indices'][0],rows[-1]['indices'][1]]==[0,rows[0]['steps']]
        assert all(r['indices'][1]==s['indices'][0] and r['times'][1]==s['times'][0] for r,s in zip(rows,rows[1:]))
        item=dict(hash=rows[0]['hash'],count=rows[0]['steps'],completeSubcells=sum(r['subcells'] for r in rows),
                  priorSubcells=sum(r['reusedCertifiedSubcells'] for r in rows))
        for k in ['integral','southReciprocal','northSqrt','southSqrt']:
            item[k]=sum(Decimal.from_float(r[k]) for r in rows)
        item['peak']=max(Decimal.from_float(r['peak']) for r in rows)
        if all('northReciprocal' in r for r in rows):
            item['northReciprocal']=sum(Decimal.from_float(r['northReciprocal']) for r in rows)
        both.append(item)
    old=json.loads(pilot.read_text())['observations'];new=directory/'new-endpoint.json'
    if new.exists():endpoint=json.loads(new.read_text())
    else:
        assert [r['hash'] for r in both]==[old[3]['sha256'],old[4]['sha256']]
        endpoint=old[2]
    L,R=both;D=Decimal
    ES=D('58.236')*L['southReciprocal']
    EN=D('138.726')*(D('.395')*ES+L['northSqrt'])
    product=D('3.89')*(ES*R['southSqrt']*D('1.241')+EN*R['northSqrt']*D('28.575'))
    product+=D('3.89')*D('1.241')*L['northSqrt']*R['northSqrt']
    north_test=R.get('northReciprocal',D('4.45')*R['peak'])
    instantaneous=D('3.89')*D('1.241')*(ES*R['southSqrt']+EN*north_test)
    uniform=D(157683)*L['peak']*R['peak']
    linear=D.from_float(endpoint['boundOnTestOfDisplacementAndMomentumResidual'])*L['integral']
    # Allows old endpoint receipts before both infinitesimal clock extensions were charged.
    linear*=D('1.000001')
    fee=linear+min(product,instantaneous,uniform)
    lo,hi=map(D.from_float,endpoint['minusTerminalWronskian'])
    return dict(waves=both,southEnergy=ES,northEnergy=EN,linear=linear,localProduct=product,instantaneousProduct=instantaneous,uniformProduct=uniform,
                minusExactWronskianLower=(lo.copy_negate()+fee).copy_negate(),minusExactWronskianUpper=hi+fee,
                convention='exact propagation with the recorded dyadic southern and northern material Cauchy data')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('directory',type=Path);p.add_argument('pilot',type=Path)
    p.add_argument('out',type=Path);a=p.parse_args()
    with localcontext() as ctx:
        ctx.prec=60;ctx.rounding=ROUND_CEILING
        r=collect(a.directory,a.pilot)
    text=json.dumps(r,default=str,indent=2);a.out.write_text(text+'\n');print(json.dumps(r,default=str),flush=True)
