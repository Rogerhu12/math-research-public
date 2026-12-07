"""Price a distributed material source against a boundary L2 impulse."""
from decimal import Decimal,localcontext,ROUND_CEILING
import argparse,json
from pathlib import Path

def price(report):
    with localcontext() as ctx:
        ctx.prec=70
        ctx.rounding=ROUND_CEILING
        d=lambda x:Decimal.from_float(x) if isinstance(x,float) else Decimal(x)
        inp=next(x for x in report['weak'] if x['weight']==1.)
        out={}
        if len(inp['bands'])!=30:raise ValueError('expected mean and 29 dyadic bands')
        # For p>=29 use 2^(-4*29/3)/(1-2^(-4/3)) < 4.2e-12.
        # 2^(4*29/3)>2^38 and the geometric denominator exceeds .6;
        # the sharper stated comparison follows after cubing positive rationals.
        tail=Decimal('4.2e-12')
        assert (Decimal('0.4')**3)*16>1
        assert 2**116*(tail*Decimal('0.6'))**3>1
        for start in [0,1,2,3,4,5,6,7,8]:
            b=sum(d(v[0])**2 for v in inp['bands'][start:])
            out[str(start)]=str((b+d(inp['tail'])**2*tail).sqrt().next_plus())
        return {'side':report['side'],'all':out['0'],'withoutMean':out['1'],
                'fromMaterialIndex8':out['4'],
                'strong4':next(x['fullGain'] for x in report['strong'] if x['weight']==4.)}

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('reports',type=Path,nargs='+')
    a=p.parse_args()
    for f in a.reports:print(json.dumps(price(json.loads(f.read_text()))))
