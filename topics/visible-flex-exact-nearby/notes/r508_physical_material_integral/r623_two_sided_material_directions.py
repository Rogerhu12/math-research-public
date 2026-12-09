"""Assemble the whole physical Gauss pairings after two-sided positive Dirichlet residual tests."""
import json
import math
from pathlib import Path
import numpy as np

from r623_positive_material_fields import RAYS
from r623_correlated_material_tests import DIRECTIONS,POT,UP,SMALL
from r623_material_probe_borders import (q,point,pm,plus,times,hull,value,read,apply)

def interval(table):
    a,b=map(q,table)
    if b<a:raise ValueError('negative interval width')
    return a,b

def meet(a,b):
    y=max(a[0],b[0]),min(a[1],b[1])
    if y[0]>y[1]:raise ArithmeticError('independent scalar enclosures disagree')
    return y

def main(root,correlated,old,out):
    data=[np.load(next(correlated.rglob(s+'-correlated-material-tests.npz')),allow_pickle=False) for s in ('south','north')]
    native=[np.load(next(correlated.rglob(s+'-native-flux-tests.npz')),allow_pickle=False) for s in ('south','north')]
    first,last=data
    if (int(first['first'])!=0 or first['end']!=last['first'] or int(last['end'])!=4119
        or any(not np.array_equal(d['directions'],DIRECTIONS) for d in data+native)):
        raise ValueError('different low material vectors')
    for f,n in zip(data,native,strict=True):
        if (f['first'],f['end'])!=(n['first'],n['end']):raise ValueError('different native wave observation half')
    C=first['negativeCenter']+last['negativeCenter']
    E=(first['negativeFees']+last['negativeFees'])*UP+SMALL
    J=(native[0]['upper']+native[1]['upper'])*UP+SMALL
    E[:,:,1]=np.minimum(E[:,:,1],J[:,:,0]+J[:,:,1])*UP+SMALL
    E[:,:,2]=np.minimum(E[:,:,2],J[:,:,2])*UP+SMALL
    E[:,:,2]=np.minimum(E[:,:,2],np.asarray(POT)[:,None,None]*np.maximum(first['heightSup'],last['heightSup'])[None])*UP+SMALL
    common=read(old,'complete-true-scalar-material-actions.json')
    affine=read(old,'physical-borders-on-two-material-trial-families.json')
    params=[[point(x) for x in row] for row in common['parameters']]
    scalar=[[hull(c,r) for c,r in zip(row,rads,strict=True)] for row,rads in zip(common['center'],common['radius'],strict=True)]
    g=[[pm('.000336809'),pm('.000531610')],[(q('2.074366666826659e-18'),q('2.074366666826667e-18')),
            (q('-1.615302616341709e-18'),q('-1.615302616341706e-18'))]]
    pc=[[pm('.00008548550'),pm('.00006777758')],[pm('.00003268784'),pm('.00004013333')]]
    prior=read(correlated,'two-correlated-material-directions.json')
    G=[interval(affine['retainedPhysicalDiagonals'][s]['genuineGalerkinDiagonal']) for s in ('north','south')]
    cross=(q('.0000026802109'),q('.0000069692250'))
    results=[]
    verified={}
    for name in ('half-forward-plus-reverse','forward-minus-reverse'):
        ab=RAYS[name];files=list(root.rglob('*-'+name+'-positive-material-observations.json'))
        # For 'reverse' the basename can also end in 'plus-reverse' or
        # 'minus-reverse'. Select by the saved exact direction and side.
        by={}
        for f in files:
            u=json.loads(f.read_text())
            if u['ray']!=name:continue
            if u['side'] in by or tuple(u['weights'])!=ab:raise ValueError('incompatible ray')
            by[u['side']]=u
        if set(by)!=set(('north','south')):raise ValueError('missing complete positive wing')
        verified[name]=by
    # Evaluate the original scalar material form on both complete response polynomials.
    lowGram=[point(0),point(0),point(0)]
    for side in ('south','north'):
        file,=root.rglob(side+'-material-negative-bilinears.npz')
        with np.load(file,allow_pickle=False) as n:
            if n['pairs'].tolist()!=[[0,0],[0,1],[1,1]] or n['names'].tolist()!=list(verified):
                raise ValueError('different physical low material directions')
            nc=n['center'];nr=n['coefficient']+n['arithmetic']
            for z in range(3):
                ref=math.fsum(map(float,nc[:,z].ravel()))
                er=(math.fsum(map(float,nr[:,z].ravel()))+n['pads'][z]+3e-12*np.sum(abs(nc[:,z])))*UP+SMALL
                lowGram[z]=plus(lowGram[z],hull(ref,er))
        left=verified['half-forward-plus-reverse'][side]
        right=verified['forward-minus-reverse'][side]
        for z,rec in enumerate((left['lowPhysicalSelf'],left['lowPhysicalCross'],right['lowPhysicalSelf'])):
            lowGram[z]=plus(lowGram[z],hull(rec['center'],rec['radius']))
    for i,direction in enumerate(DIRECTIONS):
        ab=tuple(float(z) for z in direction);w=[point(x) for x in ab]
        # X+=XF/2+XR, X-=XF-XR have determinant -3/2.
        change=[point(2*(q(ab[0])+q(ab[1]))/3),point((2*q(ab[0])-q(ab[1]))/3)]
        n2=q(ab[0])**2+q(ab[1])**2
        high=plus(plus(times(times(w[0],w[0]),G[0]),times(times(w[1],w[1]),G[1])),
                  times(times(point(2),times(w[0],w[1])),cross))
        diff=math.sqrt(first['normalTransposeDifferenceSquared'][i]+last['normalTransposeDifferenceSquared'][i])*UP+SMALL
        # True signed rows on exact normal trial ray. Transfer the result
        # to the separately recovered transposed ray by the full material dual.
        ar=[]
        for k,d in enumerate(('F','R')):
            v=hull(C[k,0,i],E[k,0,:,i].sum()*UP+3e-13*(abs(first['negativeCenter'][k,0,i])+abs(last['negativeCenter'][k,0,i]))+SMALL)
            for s in ('south','north'):
                polar=[]
                for observed in ('half-forward-plus-reverse','forward-minus-reverse'):
                    p=verified[observed][s]['pairings'][d]
                    polar.append(hull(p['center'],p['radius']))
                v=plus(v,apply(polar,change))
            ar.append(v)
        u,v=change
        lowSelf=plus(plus(times(times(u,u),lowGram[0]),times(times(v,v),lowGram[2])),
                     times(times(point(2),times(u,v)),lowGram[1]))
        scalarRay=times(plus(plus(high,lowSelf),times(point(-2),apply(ar,w))),point(1/n2))
        comp=[]
        for ix,(c1,c2,u0) in enumerate(((g,pc,4),(pc,g,6))):
            A=[plus(v,pm((.221400,.142606)[k]*diff*UP+SMALL)) for k,v in enumerate(ar)] if ix else ar
            action=apply(A,w)
            c=[apply(r,w) for r in c1];d=[apply(r,w) for r in c2]
            for k in range(2):
                action=plus(action,times(apply([scalar[n][u0+k] for n in range(2)],w),c[k]))
                pp=plus(apply(params[k][2*ix:2*ix+2],w),apply(params[k][u0:u0+2],c))
                action=plus(action,times(d[k],pp))
            key=('normal','transpose')[ix]
            action=meet(action,interval(prior[i][key]['action']))
            R=times(plus(high,times(point(-1),action)),point(1/n2))
            comp.append(dict(action=value(action),afterPhysicalTrial=value(R)))
        results.append(dict(ray=ab,exactHigh=value(high),physicalActionsOnUnborderedNormal=[value(v) for v in ar],
                  normal=comp[0],transpose=comp[1],originalLowScalarSelf=value(lowSelf),physicalScalarRayleighAfterLiteralLowSubtraction=value(scalarRay),
                  completeScalarGramOnTwoMaterialRays=[value(v) for v in lowGram],positiveResiduals={key:{s:v['energyError'] for s,v in wing.items()} for key,wing in verified.items()},
                  negativeRadii=E[:,0,:,i].tolist(),normalTransposeDifference=diff))
    out.mkdir(parents=True,exist_ok=True);(out/'complete-physical-rows-on-two-sided-rays.json').write_text(json.dumps(results,sort_keys=True)+'\n')
    print('COMPLETE_TWO_SIDED_PHYSICAL_PAIRINGS',json.dumps(results,sort_keys=True),flush=True)

if __name__=='__main__':
    import sys
    main(*(Path(p) for p in sys.argv[1:]))
