import json,sys,hashlib
from fractions import Fraction as F
from pathlib import Path
from zipfile import ZipFile
from itertools import product,combinations
from math import isqrt

def upperroot(x):
    n=10**51
    a=isqrt(x.numerator*n*n//x.denominator)
    return F(a+int(a*a*x.denominator<x.numerator*n*n),n)
def inverse(A):
    n=len(A)
    B=[row+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        pivot=B[i][i]
        if pivot<=0:raise ValueError('Gram is not positive definite')
        B[i]=[a/pivot for a in B[i]]
        for j in range(n):
            if j!=i:
                p=B[j][i]
                B[j]=[x-p*y for x,y in zip(B[j],B[i])]
    return [r[n:] for r in B]
def checked(path,sha):
    b=path.read_bytes()
    if hashlib.sha256(b).hexdigest()!=sha:raise ValueError(path)
    return b
def calc(result,base):
    a=json.loads(checked(base/'four-original-correlated-source-actions.json','444d8808b9c63b582c5c0a626b47bb37f0db02b0cb0b5c0a961190c7c9f30cad'))
    hist=json.loads(checked(base/'correlated-material-section.json','01c5e38703c1b40eee7ebd591c3617434494715a0b835eaa1bcd3f8ea7fd511d'))
    paid=list(map(F,hist['iterations'][-1]['remaining']))
    zp=base/'domain-lower.zip';checked(zp,'1cc3feb0d8e179176d758708a0e8279187cd73c44ebd84452385121cbf180f0e')
    with ZipFile(zp) as z:
        data=json.loads(z.read('domain-lower-global-observations.json'))
    G=[[F(x) for x in row[:4]] for row in data['gram'][:4]]; inv=inverse(G)
    out={}
    for c in range(6):
        planes=[]
        for q in result['rows']:
            x,y=map(F,q['direction'])
            a1=[F(v) for v in q['centers']]
            bb=[F(v)*F('1.00001')+F('1e-80') for v in q['halfWidths']]
            rad=F(q['winner']['error'])*F('1.00001')+F('1e-80')
            lo=[z-d-rad for z,d in zip(a1,bb)];hi=[z+d+rad for z,d in zip(a1,bb)]
            planes+= [(x,y,max(hi) if c==5 else hi[c]),(-x,-y,-(min(lo) if c==5 else lo[c]))]
        verts=set()
        for (x,y,p),(u,v,j) in combinations(planes,2):
            det=x*v-u*y
            if det==0:continue
            n,m=(p*v-y*j)/det,(x*j-p*u)/det
            if all(a*n+b*m<=k for a,b,k in planes):verts.add((n,m))
        if not verts:raise ValueError('empty common true source hull')
        E=[]
        for j in range(4):
            lo=[F(v[j])-F(r[j])-paid[j] for v,r in zip(a['center'],a['radius'])]
            hi=[F(v[j])+F(r[j])+paid[j] for v,r in zip(a['center'],a['radius'])]
            E.append((min(lo),max(hi)) if c==5 else (lo[c],hi[c]))
        ymax=F(0)
        for s in verts:
            for e in product(*E):
                n=[e[j]+sum(F(d[j])*s0 for d,s0 in zip(a['coefficientMatrix'],s)) for j in range(4)]
                k=sum(x*sum(z*y for y,z in zip(n,rr)) for x,rr in zip(n,inv))
                ymax=max(ymax,k)
        whole=upperroot(F('7.082200e-11')**2+F('36.927315')*ymax)
        unheld=whole+F('1.870001e-14');held=unheld+F('.0036')*F('1.503783e-9')
        out[c]=dict(vertices=len(verts),y=str(upperroot(ymax)),whole=str(whole),held=str(held),heldFloat=float(held),unheldFloat=float(unheld))
    return out

def audit(inputs, original, out):
    from r633_direct_wave_loads_on_the_original_state import calc as wave_prices
    out.mkdir(exist_ok=True,parents=True)
    initial='5.812770e-10'
    weights,surplus=original/'weights.zip',original/'extra.zip'
    eleven=wave_prices(inputs,weights,surplus,initial,11)
    prior=calc(eleven,original)
    (out/'eleven-header-source.json').write_text(json.dumps(eleven,sort_keys=True)+'\n')
    (out/'eleven-header-vertices.json').write_text(json.dumps(prior,sort_keys=True)+'\n')
    energy=initial
    history=[]
    for step in range(6):
        rows=wave_prices(inputs,weights,surplus,energy,1)
        vertex=calc(rows,original)
        unheld=max(F(a['whole']) for a in vertex.values())+F('1.870001e-14')
        held=unheld+F('.0036')*F('1.503783e-9')
        history.append(dict(step=step,initial=energy,s=[rows['rows'][i]['complete'] for i in range(2)],
            lambda32=[q['winner']['lambda32'] for q in rows['rows']],unheld=str(unheld),held=str(held),allVertices=vertex))
        scale=10**18
        energy=format(float((-(-unheld*scale//1))/scale),'.18g')
        if F(energy)<unheld:raise ValueError('inward interpolation bound')
        print('WAVE_STATE',step,history[-1]['s'],float(unheld),float(held),flush=True)
    (out/'full-price-history.json').write_text(json.dumps(history,sort_keys=True,separators=(',',':'))+'\n')
    (out/'final-source.json').write_text(json.dumps(rows,sort_keys=True)+'\n')

if __name__=='__main__':
    audit(*map(Path,sys.argv[1:]))
