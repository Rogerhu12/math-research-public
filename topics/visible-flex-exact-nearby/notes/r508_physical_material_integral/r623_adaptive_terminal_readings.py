"""Evaluate the full opposite conormal on an archived adaptive one-column terminal."""
import argparse,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from r623_endpoint_measurements import DATA,ROWS,decimal,dyad,file_sha,sqrt_up,support
from r623_local_potential_witness import SPECS


def dyadic_up(v):
    unit=1<<112
    return F(-((-v.numerator*unit)//v.denominator),unit)


def run(endpoint,checkpoint,pressure,output,side,price=None):
    ck=json.loads(checkpoint.read_text())
    forward=side=='north'
    identity=ck['identity']
    if (ck['end']!=3930 or identity['direction']!=('south-to-north' if forward else 'north-to-south')
            or identity['cap']!=SPECS['south' if forward else 'north'][0]
            or ck['endpointSHA256']!=('2b6fb61cb17d592cc0b36c8c91004f53b8ae9cc9022c8a152a7aa23123a8e46d' if forward else 'be50f63f7960b9ee43b1cebfca7bf9b00b450d081dcc51d7f4a43753a653ecf3')
            or file_sha(endpoint)!=ck['endpointSHA256'] or file_sha(pressure)!=SPECS[side][0]):
        raise ValueError('mismatched terminal, propagator, or conormal')
    with np.load(endpoint) as f:
        h,p=f['terminal'][:,0,:].T
        if f['terminal'].shape!=(ck['K']+1,1,2) or not np.array_equal(f['order'],np.arange(len(h))) or not np.isfinite(f['terminal']).all():
            raise ValueError('incomplete angular output')
        incident=f['initial'][:,0,0]
        if np.count_nonzero(incident)!=1 or incident[355]<=0:
            raise ValueError('different height normalization')
        scale=dyad(incident[355])
    with np.load(pressure) as f:
        if int(f['mode'])!=355 or not np.array_equal(f['order'],np.arange(len(f['pressure']))):
            raise ValueError('incompatible measured pressure')
        tip=list(map(dyad,f['pressure']))
        rr=list(map(dyad,f['allResidual']))
        zz=list(map(dyad,f['freeTrace']))
        gram=dyad(float(f['gram'])); ge=dyad(float(f['gramFee']))
    if price:
        c=json.loads(price.read_text())
        if c['pressureSHA']!=file_sha(pressure):raise ValueError('different potential budget')
        rr=[min(a,dyad(b)) for a,b in zip(rr,c['allResidual'])]
    h=list(map(dyad,h))
    P=dyad(p[355])*(1 if forward else -1)
    center=P+sum(a*b for a,b in zip(tip,h))
    D,J,c,R=(F('.813586444'),F('1.004634968'),49,F('1.399')) if forward else (F('2.361861'),F('1.09360'),58,F('1.719'))
    def fee(j):
        n=3*j;top=F('.00589998')
        a=min(top,dyad((float(6*D)/(c*n*n))**(1/3))) if n else top
        return dyadic_up(J*(D/a+100*a+c*n*n*a*a/12)+R)
    weights=[fee(j) for j in range(len(h))]
    ids=set(map(int,ROWS))
    totalE=sum(w*x*x for w,x in zip(weights,h))
    totalH=sum(x*x for x in h)
    tailE=totalE-sum(weights[j]*h[j]*h[j] for j in ids)
    tailH=totalH-sum(h[j]*h[j] for j in ids)
    subW=[weights[j] for j in ROWS]
    intervals=[(F(a),F(b)) for a,b in DATA[side][2]]
    # Old and new trial Grams both bound the actual diagonal.
    mid=8
    lo,hi=intervals[mid]
    intervals[mid]=(max(lo,gram-ge-min(rr)**2-F('1e-9')),min(hi,gram+ge+F('1e-9')))
    if intervals[mid][0]>intervals[mid][1]:raise ValueError('inconsistent Gram')
    box=[(a-tip[j],b-tip[j]) for j,(a,b) in zip(ROWS,intervals)]
    reports=[]
    for sign in (1,-1):
        g=[sign*h[j] for j in ROWS]
        best=None
        for i,(rv,zv) in enumerate(zip(rr,zz)):
            _,choice=support(g,subW,tailE,box,rv)
            candidates=[[F(0)]*len(g),g,[dyad(float.fromhex(z)) for z in choice['weightHex']]]
            for z in candidates:
                de=tailE+sum(w*(a-b)**2 for w,a,b in zip(subW,g,z))
                dl=tailH+sum((a-b)**2 for a,b in zip(g,z))
                bc=sum(q*(u if q>=0 else l) for q,(l,u) in zip(z,box))
                val=bc+rv*sqrt_up(de)+zv*sqrt_up(dl)
                if best is None or val<best[0]:
                    best=(val,dict(cut=i,box=decimal(bc,1),energy=decimal(rv*sqrt_up(de),1),
                                   trace=decimal(zv*sqrt_up(dl),1),weightHex=[float(q).hex() for q in z]))
        reports.append(best)
    lower,upper=center-reports[1][0],center+reports[0][0]
    answer=dict(direction=identity['direction'],scope='complete opposite cap on the specified literal numerical endpoint',
            endpoint=ck['endpointSHA256'],K=ck['K'],cap=file_sha(pressure),launchCap=identity['cap'],
            lower=decimal(lower,-1),upper=decimal(upper,1),center=[decimal(center,-1),decimal(center,1)],
            barePressure=decimal(P,1),incidentHeight=decimal(scale,1),
            measuredAtSecondLiteralHeight=[decimal(lower*scale,-1),decimal(upper*scale,1)],
            tailHeightL2=decimal(sqrt_up(tailH),1),completeTentEnergy=decimal(sqrt_up(totalE),1),
            supports=[v[1] for v in reports])
    output.write_text(json.dumps(answer,sort_keys=True)+'\n')
    print('ACTUAL_ADAPTIVE_ENDPOINT_READING',json.dumps(answer,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('side',choices=tuple(DATA))
    for k in ('endpoint','checkpoint','pressure','output'):p.add_argument(k,type=Path)
    p.add_argument('--price',type=Path)
    a=p.parse_args();run(a.endpoint,a.checkpoint,a.pressure,a.output,a.side,a.price)
