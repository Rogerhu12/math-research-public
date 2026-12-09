"""Enclose the complete broadband turn loads of the two R623 fields on P355."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from r623_adaptive_terminal_matrix import ENDPOINT, INCIDENT, tent_weight
from r623_endpoint_measurements import DATA, ROWS, decimal, dyad, file_sha, sqrt_up, weight


Q=1<<100
I=tuple(map(int,ROWS))
ORDER=355


def down(x):
    return F((x*Q).__floor__(),Q)


def up(x):
    return -down(-x)


def interval_times(scale,pair):
    a,b=pair
    return (scale*a,scale*b) if scale>=0 else (scale*b,scale*a)


def gap2(a,b):
    if a>b:raise ArithmeticError('reversed signed interval')
    return max(F(0),a,-b)**2


def form_limits(side,n):
    robin=F('1.399') if side=='north' else F('1.719')
    lower=[-robin]*n
    if side=='south':
        A,B=F('.01936668'),F('.15969433')
        for j in range(1,n):
            k=3*j
            t=min(F('.0059'),dyad((float(15*A/(2*B*k*k)))**(1/3)))
            lower[j]=down(-robin+1/(8*t/(15*A)+2/(B*k*k*t*t)))
    U=[up(tent_weight(j,side)) for j in range(n)]
    W=[a-b for a,b in zip(U,lower)]
    if min(W)<=0:raise ArithmeticError('unusable upper-lower separation')
    return lower,U,W


def measure(side,ep,pc,reads,incident_ep,incident_cap,out):
    dirn='south-to-north' if side=='north' else 'north-to-south'
    if file_sha(ep)!=ENDPOINT[side] or file_sha(pc)!=DATA[side][0]:
        raise ValueError('different R623 field or cap matrix')
    d=json.loads(reads.read_text())
    if (d['trialEndpoint']!=ENDPOINT[side] or d['incidentCap']!=INCIDENT[side] or
            d['oppositeCap']!=DATA[side][0] or d['direction']!=dirn or len(d['rows'])!=17):
        raise ValueError('different true polar tests')
    with np.load(ep) as s:
        h=list(map(dyad,s['terminal'][:,0,0]))
        p=list(map(dyad,s['terminal'][:,0,1]))
        mu=dyad(s['initial'][355,0,0])
    with np.load(pc) as s:
        P=s['pressure']
        G,rad=s['gram'],s['formRadius']
        whole=np.min(s['allWhole'],axis=0)
        if P.shape!=(1100,17) or G.shape!=(17,17) or min(whole)<=0:
            raise ValueError('bad polar columns')
    sign=1 if side=='north' else -1
    ab=list(map(F,(d['quadraticTrace']['completeOppositeQuadratic']['lower'],
                   d['quadraticTrace']['completeOppositeQuadratic']['upper'])))
    cross=[(F(row['lower'])-sign*p[row['mode']],F(row['upper'])-sign*p[row['mode']])
           for row in d['rows']]
    if [row['mode'] for row in d['rows']]!=list(I):raise ValueError('wrong angular order')
    gram=[[(dyad(G[i,j])-dyad(rad[i,j]),dyad(G[i,j])+dyad(rad[i,j]))
           for j in range(17)] for i in range(17)]
    for i in range(17):
        for j in range(17):
            a,b=gram[i][j]; c,e=gram[j][i]
            a,b=max(a,c),min(b,e)
            if i==8 or j==8:
                a0,b0=map(F,DATA[side][2][j if i==8 else i]);a,b=max(a,a0),min(b,b0)
            if a>b: raise ValueError('inconsistent symmetric cap Gram')
            gram[i][j]=(a,b)
    L,U,W=form_limits(side,len(h))
    Hlow=[weight(j) for j in range(ORDER)]
    weighted=sum(x*x*w for x,w in zip(h,W))
    lform=sum(x*x*w for x,w in zip(h,L))
    # Convert each numerical candidate to a dyadic before evaluating it.
    hi=np.array([float(h[i]) for i in I])
    row_mean=np.array([float((a+b)/2) for a,b in cross])
    gr=(G+G.T)/2
    opts=[np.zeros(17),hi]
    for weights in (L,U):
        diag=np.array([float(weights[i]) for i in I])
        q=np.linalg.lstsq(gr-np.diag(diag),row_mean-diag*hi,rcond=1e-12)[0]
        if np.all(np.isfinite(q)):opts.append(q)
    candidates=[list(map(dyad,q)) for q in opts]
    modes=np.arange(ORDER)
    proj_cost=[sqrt_up(max(Hlow[j]/W[j] for j in range(c))) for c in (347,355)]
    best=[None,None];before=[None,None]
    for z in candidates:
        changed=[h[i]-a for i,a in zip(I,z)]
        new_l=lform+sum((v*v-h[i]*h[i])*L[i] for i,v in zip(I,changed))
        wx=weighted+sum((v*v-h[i]*h[i])*W[i] for i,v in zip(I,changed))
        ab0,ab1=ab
        for i,zi in enumerate(z):
            a,b=interval_times(-2*zi,cross[i]);ab0+=a;ab1+=b
            for j,zj in enumerate(z):
                a,b=interval_times(zi*zj,gram[i][j]);ab0+=a;ab1+=b
        lo=max(F(0),ab0-new_l);hi_a=min(wx,ab1-new_l)
        if not 0<=lo<=hi_a<=wx or wx<=0:raise ValueError('invalid positive-contraction interval')
        actual=[]
        for i in range(17):
            a,b=cross[i]
            for j,zj in enumerate(z):
                c,e=interval_times(-zj,gram[i][j]);a+=c;b+=e
            actual.append((a,b))
        column_error=sum(abs(zj)*dyad(f) for zj,f in zip(z,whole))
        for t in {F(0),F(1,2),F(1),down(lo/wx),up(hi_a/wx)}:
            bound=t*t*wx+(1-2*t)*(hi_a if t<=F(1,2) else lo)
            for index,cut in enumerate((347,355)):
                removed=F(0)
                for j,i in enumerate(I):
                    if i>=cut:
                        center=(L[i]+t*W[i])*changed[j]
                        a,b=actual[j]
                        removed+=gap2(a-center,b-center)/W[i]
                if bound<removed:raise ValueError('complement exceeds full energy')
                price=sqrt_up(bound-removed)+proj_cost[index]*column_error
                info=(price,list(z),t)
                if best[index] is None or price<best[index][0]:best[index]=info
                if all(v==0 for v in z) and (before[index] is None or price<before[index]):
                    before[index]=price
    result={}; values={'modes':modes}
    lw=[float(down(x)) for x in W[:ORDER]]
    # Enlarge W outwards for storage.
    upper=np.nextafter(np.array(lw),np.inf)
    if any(dyad(v)<w for v,w in zip(upper,W)): raise ArithmeticError('bad output weight')
    values['residualWeight']=upper
    for index,(price,z,t) in enumerate(best):
        cut=(347,355)[index]; centered=[]
        for m in range(cut):
            rz=h[m]-(z[m-347] if m in I else F(0))
            pcen=(L[m]+t*W[m])*rz+sum(zi*dyad(P[m,k]) for k,zi in enumerate(z))
            centered.append(sign*p[m]+pcen)
        arr=np.array(list(map(float,centered)))
        stored_error=sqrt_up(sum((dyad(x)-y)**2/W[m] for m,(x,y) in enumerate(zip(arr,centered))))
        final=price+stored_error
        values['port'+str(cut)]=arr
        values['radius'+str(cut)]=np.nextafter(float(final),np.inf)
        result[str(cut)]=dict(radius=decimal(final,1),zeroCandidate=decimal(before[index],1),
                              t=str(t),z=[float(v).hex() for v in z],
                              centerNorm=decimal(sqrt_up(sum(v*v/W[j] for j,v in enumerate(centered))),1))
    result['rows347to354']=d['rows'][:8]
    # On this same side the other wave starts on its true physical cap graph.
    other='north' if side=='south' else 'south'
    if file_sha(incident_ep)!=ENDPOINT[other] or file_sha(incident_cap)!=INCIDENT[other]:
        raise ValueError('wrong incident full physical pressure')
    with np.load(incident_ep) as d0, np.load(incident_cap) as cap:
        u=d0['initial'][:,0,:]
        phase=dyad(u[355,0])
        if np.count_nonzero(u[:,0])!=1 or phase<=0 or int(cap['mode'])!=355:
            raise ValueError('noncanonical incident height')
        pp=list(map(dyad,cap['pressure'][:ORDER]))
        pp0=list(map(dyad,u[:ORDER,1]))
    zcenter=[phase*a+sign*b for a,b in zip(pp,pp0)]
    arr=np.array(list(map(float,zcenter)))
    values['incidentPort355']=arr
    cost=F('.100210711') if side=='south' else F('.438650217')
    add=sqrt_up(sum((dyad(v)-v0)**2/W[j] for j,(v,v0) in enumerate(zip(arr,zcenter))))
    inc=phase*cost*proj_cost[1]+add
    values['incidentRadius355']=np.nextafter(float(inc),np.inf)
    result['incident']=dict(scale=str(phase),physicalHMinusThird=decimal(phase*cost,1),
                            WInverseNormRadius=decimal(inc,1))
    result['launchScale']=str(mu)
    result['basis']='orthonormal physical e_m, native conormal with north+ south-'
    out.mkdir(exist_ok=True,parents=True); dest=out/(side+'-broadband-ports.npz')
    np.savez_compressed(dest,**values)
    result['output']=file_sha(dest)
    (out/(side+'-broadband-ports.json')).write_text(json.dumps(result,sort_keys=True)+'\n')
    print('FULL_BROADBAND_TO_ORIGINAL_MATERIAL',side,json.dumps({k:result[k] for k in ('347','355')}),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('side',choices=('south','north'))
    for item in ('endpoint','pressure','measurements','incident_endpoint','incident_cap','out'):parser.add_argument(item,type=Path)
    a=parser.parse_args();measure(a.side,a.endpoint,a.pressure,a.measurements,a.incident_endpoint,a.incident_cap,a.out)
