"""Bound the signed-reference action of the interior C2 replacement on every P6 test."""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path

import numpy as np

from r607_south_physical_dtn import CollarBank
from r623_adaptive_cap_wave import BANK_SHA
from r623_native_reference_material_defects import EXTRA,RAYS,WEIGHTS,bank_slice,ld,only
from r623_remote_equilibrated_residuals import TAIL
from r633_closed_trial_meridian_changes import CORE,FLOORS,M,widen

LD=np.longdouble
UP=LD('1.0000003')
TINY=LD('1e-90')
FIRST,STOP=1216,3160


def table(base,nodes):
    mesh=list(map(Fraction,nodes))
    bank=CollarBank(base/'model',float(mesh[FIRST]),float(mesh[STOP]))
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):
        raise ValueError('signed 709 coefficient identities')
    cols=[]
    for i in range(FIRST,STOP):
        a,b=mesh[i:i+2]
        sup=np.zeros(2,dtype=LD)
        variation=sup.copy()
        representation=sup.copy()
        last=None
        total=Fraction(0)
        for j,l,r in bank_slice(bank,a,b):
            header=bank.rows[j][0]
            start,end=map(Fraction,header[:2])
            total+=r-l
            c=bank.coeff(j)[:2].astype(LD)
            c[:,:,1:]*=2
            bound=np.sum(abs(c),axis=-1)
            amplitude=np.sum(bound,axis=-1)
            sup=np.maximum(sup,amplitude*UP+TINY)
            variation+=2*ld((r-l)/(end-start))*(bound[:,1:]@np.arange(1,4,dtype=LD))*UP+TINY
            if last is not None:
                # The interval junction is an actual interior node of this element.
                # Keep the entire signed cubic end mismatch on its two sides.
                if l!=start:raise ValueError('wrong native cubic junction')
                prev,err=last
                left=c[:,0]-c[:,1]+c[:,2]-c[:,3]
                variation+=(np.sum(abs(left-prev),axis=-1)+err+LD('1e-15')*amplitude)*UP+TINY
            last=np.sum(c,axis=1),LD('1e-15')*amplitude
            representation=np.maximum(representation,11*np.array(header[2:4],dtype=LD)+2*TAIL[:2])
        if total!=b-a:raise ArithmeticError('incomplete physical element')
        # R608: D=CJ, S=-MJ up to the common shooting sign; only these two
        # coefficients multiply the radial derivative of the replacement.
        dJ=LD('1.5')*LD('.000002')/LD('.612')**LD('2.5')
        geometry=np.array([LD('2.090')*LD('.000010')+LD('12.251')*dJ,
                           LD('2.090')*LD('.000018')+LD('1.475')*dJ])
        cols.append(np.stack((sup,variation*UP+TINY,(representation+geometry)*UP+TINY)))
    return np.array(cols,dtype=LD)


def run(base,out):
    if np.finfo(LD).nmant<63:raise ArithmeticError('extended precision required')
    with np.load(only(base/'mesh','installed-weights.npz',WEIGHTS)) as f:
        nodes=f['nodes']
        principal=f['principal'].astype(LD)
    with np.load(only(base/'extra','extra-physical-principal-weights.npz',EXTRA)) as f:
        keys=f['key'].tolist()
        extra=f['extra'].astype(LD)
    if nodes.shape!=(4120,) or principal.shape!=(4119,3):raise ValueError('wrong material grid')
    h=np.diff(nodes.astype(LD))[FIRST:STOP]
    if np.min(h)<=0:raise ValueError('reversed material element')
    prices=table(base,nodes)
    D,S=prices[:,0].T
    Dt,St=prices[:,1].T
    dD,dS=prices[:,2].T
    result={}
    for rho in FLOORS:
        for j,ray in enumerate(RAYS):
            key='%g:%g:%d:%g:%g'%(rho,2.1e-6,(4,9)[j],.90,.065)
            w=(principal/(2*(1+1/LD('.90')))+LD(rho))*(1-LD('2e-9'))
            w[:,:2]+=extra[keys.index(key)]*(1-LD('2e-9'))/4
            w=w[FIRST:STOP]
            if np.min(w)<=0:raise ValueError('nonpositive true comparison weight')
            wt,wa,wv=np.sqrt(w).T
            It,Ia,Iv=CORE@abs(ray)
            # Zero extension from the two fixed wave ends is H1. On each full
            # material element use a point with height^2 <= its element average.
            # Summing the one-dimensional H1 trace inequality gives this bound
            # for the Euclidean norm over elements of the L-infinity time value.
            trace=np.sqrt(Iv**2/np.min(h)+2*Iv*It)*UP+TINY
            boundary=trace*np.array([np.max(6*(2*D+Dt)/(np.sqrt(h)*wt)),
                                     np.max(7*(2*S+St)/(np.sqrt(h)*wa)),0])
            bulk=np.array([Iv*(np.max(np.sqrt(LD(1260))*D/(h*wt))+1062*np.max(S/wt)),0,0])
            live=np.array([It*np.max(dD/wt)+Ia*np.max(M[1,0]/wt),
                           It*np.max(dS/wa)+Ia*np.max(M[1,1]/wa),Iv*np.max(M[2,2]/wv)])
            direct=(M@np.array([It,Ia,Iv]))/np.min(np.sqrt(w),axis=0)
            slots=np.minimum(direct,boundary+bulk+live)*UP+TINY
            norm=np.sqrt(np.sum(ray**2))
            result[key]=dict(boundary=widen(boundary),insideDerivative=widen(bulk),actualDifferenceAndOtherSlots=widen(live),
                             direct=widen(direct),retainedSlots=widen(slots),retained=widen(np.linalg.norm(slots)),
                             normalizedRetained=widen(np.linalg.norm(slots)/norm),sumSquaredCellSup=widen(trace**2),
                             unweightedH1ForZeroNode=widen(np.linalg.norm(M@np.array([It,Ia,Iv]))))
    out.mkdir(parents=True,exist_ok=True)
    name='signed-reference-variation.npz'
    np.savez_compressed(out/name,nodes=nodes,cells=np.arange(FIRST,STOP),coefficientSup=prices[:,0].astype(float)*(1+1e-12),
                        internalTotalVariation=prices[:,1].astype(float)*(1+1e-12),trueDifference=prices[:,2].astype(float)*(1+1e-12))
    with (out/name).open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
    records=[json.loads(x) for p in sorted((base/'rules').glob('*.jsonl')) for x in p.read_text().splitlines()]
    if not records:raise ValueError('missing pull record')
    q=dict(cells=[FIRST,STOP],materialMinWidth=float(np.min(h)),memberSHA=sha,actualPulls=records,rows=result,
           scope='interior coalescence alone; one-sided material endpoints, all native cubic jumps and true coefficients; continuous Z is independent')
    (out/'interior-coalescence-on-physical-tests.json').write_text(json.dumps(q,sort_keys=True)+'\n')
    print('INTERIOR_COALESCENCE_PHYSICAL_TESTS',json.dumps(q,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('base',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    run(args.base,args.out)
