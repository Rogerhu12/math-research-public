"""Evaluate the original physical observations on the two closed, shared-jet material waves."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r607_negative_wave_reference_residual import bernstein
from r623_native_reference_material_defects import WEIGHTS,gauss,ld,only
from r623_original_wave_phase import extended
from r623_zero_turn_observation_trials import Sources
from r633_closed_trial_meridian_changes import CORE
from r633_coalesced_negative_waves import POSITIVE
from r633_joined_positive_turn_forms import polynomial
from r633_physical_turn_jet_choices import ROOT
from r633_turn_collar_negative_forms import TARGETS,bridge,modal,targets

LD=np.longdouble
UP=LD('1.000001')
SMALL=LD('1e-85')
W=Q('0.00003')
SIG=('1a64d4c96f6b7a72be96e0e7494ae91aaacc2832acd0659b99b7b3ea3692255a',
     '98bfa1994ad2aa1f49d796bbf5ddde7997e127e7e8d9babe74efc14022884537',
     '44a3bb4b85a223491d8256e586c00eb1f8911287b8ef6d44583c6512e7e04783',
     '34a33a8415ead330758eef245df6a678385ee628931b7f042767433e3b4c18c3')


def result(x):
    return np.asarray(x,dtype=float).tolist()


def upward(x):
    return result(np.nextafter(np.asarray(np.abs(x)*UP+SMALL,dtype=float),np.inf))


def quadrature(shape,u):
    b,bt=shape[:2]
    return (np.einsum('qi,ifk->qfk',bernstein(6,np.asarray(u,dtype=float)),bt,optimize=True),
            np.einsum('qi,ifk->qfk',bernstein(7,np.asarray(u,dtype=float)),b,optimize=True))


def coefficients(q,er,h,sign):
    derivative,norm,sup,arith,_,_=modal(q,er,h,sign)
    return q,derivative,norm,sup,arith


def parameters(side,base):
    models=[p.parent for p in (base/'model').rglob('banks') if p.is_dir()]
    if len(models)!=1:raise ValueError('expected the original signed bank and border bundle')
    comps=Sources(models[0],side,base/'geometry')
    with np.load(only(base/'positive',side+'-quintic-wing-node-jets.npz',POSITIVE[side])) as f:
        t=f['nodes'];jets=f['physicalJets'].copy()
    with np.load(only(base/'trial',side+'-physical-turn-targets.npz',TARGETS[side])) as f:
        pos=f['positiveFaceJets'];edge=Q(float(f['edges'][1]))
    si=-1 if side=='south' else 0
    if np.any(jets[si,1:]) or not np.array_equal(jets[si,0],pos[0]) or Q(t[si])!=edge:
        raise ValueError('different positive turning trace')
    jets[si]=pos
    sign=-1 if side=='south' else 1
    B,er,fr,height,u,acc=targets(side,base,W,1);n=len(fr)
    shoulder=coefficients(B,er,ld(W),sign)
    end=edge+sign*W
    nodes=list(map(Q,t));stops=sorted(set(map(Q,comps.breaks))|{end,edge}|set(nodes))
    lengths=[np.diff(b.starts) for b in comps.border]+[np.diff(comps.bank.starts),np.diff(comps.bank.clock[:,0])]
    dtmin=min(np.min(h[h>0]) for h in lengths)
    # Include the very last intervals and the conversion of rational collar ends.
    dtmin=min(dtmin,*(b.rows[-1][1]-b.rows[-1][0] for b in comps.border),
              comps.bank.rows[-1][0][1]-comps.bank.rows[-1][0][0],comps.bank.clock[-1,1]-comps.bank.clock[-1,0])
    if dtmin<=0:raise ValueError('invalid native coefficient length')
    x,w,_=gauss()
    centers=np.zeros((2,2),dtype=LD);fees=np.zeros((2,2,4),dtype=LD)
    for i,(left,right) in enumerate(zip(nodes,nodes[1:])):
        H,r=polynomial(jets[i:i+2],left,right,n)
        original=coefficients(H,r,ld(right-left),1)
        br=[s for s in stops if left<=s<=right]
        for a,b in zip(br,br[1:]):
            s=ld((a-left)/(right-left))+ld((b-a)/(right-left))*x
            shapes=[(original,s)]
            if min(edge,end)<=a<b<=max(edge,end):
                shapes.append((shoulder,sign*(ld((a-edge)/W)+ld((b-a)/W)*x)))
            val=[quadrature(z,p) for z,p in shapes]
            ht=sum(z[0] for z in val);hv=sum(z[1] for z in val)
            mag=sum(z[2] for z,p in shapes)*UP
            num=sum(z[4]+LD('3e-9')*z[3] for z,p in shapes)*UP
            for k,key in enumerate(('scaledMetric','frozenCurvature')):
                P,V,rem=comps.at(key,float(a),float(b),np.asarray(x,dtype=float),n)
                dp,dv,_,tail,cut,um=rem
                h=ld(b-a)
                drift=64*(abs(ld(a-Q(float(a))))+abs(ld(b-Q(float(b))))+LD('1e-15')*h)/LD(dtmin)
                centers[k]+=h*(np.einsum('q,qm,qfm->f',w,P,ht,optimize=True)+
                               np.einsum('q,qm,qfm->f',w,V,hv,optimize=True))
                fees[k,:,0]+=h*(dp*mag[0]+dv*mag[2])
                vtail=sum(np.linalg.norm(np.max(abs(z[0][:,:,cut:]),axis=0),axis=-1)
                          for z,p in shapes)+num[2]
                fees[k,:,1]+=h*tail*vtail
                fees[k,:,2]+=h*(um+dp+dv+tail)*(num[0]+num[2]+(LD('3e-9')+drift)*(mag[0]+mag[2]))
    dist,pad,_=bridge(side,edge,height,u,acc)
    fees[0,:,3]=dist*(LD('1.934145')*pad[0]+LD('188.511490')*pad[2])
    fees[1,:,3]=dist*66*pad[2]
    return dict(center=result(centers),fees=upward(fees),error=upward(fees.sum(axis=2)))


def phase(side,base):
    with np.load(only(base/'trial',side+'-physical-turn-targets.npz',TARGETS[side])) as f:
        edge=Q(float(f['edges'][0]))
    B,er,fr,height,u,acc=targets(side,base,W,0);k=len(fr)
    sign=1 if side=='south' else -1
    shape=coefficients(B,er,ld(W),sign)
    lo,hi=sorted((edge,edge+sign*W))
    x,w,_=gauss()
    cells=np.zeros((4119,3,2),dtype=LD);E=np.zeros((4119,3),dtype=LD)
    ds=np.zeros(3,dtype=LD);cent=np.zeros(2,dtype=LD);ar=np.zeros(2,dtype=LD)
    nxt=1216
    with np.load(only(base/'mesh','installed-weights.npz',WEIGHTS)) as f:
        mesh=f['nodes']
    for j,pin in enumerate(SIG):
        p=only(base/'phase','phase-piece-%d.npz'%j,pin)
        with np.load(p) as f:
            if not np.array_equal(f['nodes'],mesh) or int(f['first'])!=nxt:raise ValueError('phase partition')
            last=int(f['end']);E[nxt:last]=f['densitySquare'];nxt=last
            ts,ids,tab,pe=(f[v] for v in ('interval','physicalCell','spectrum','compression'))
        for (af,bf),e,coeff,fee in zip(ts,ids,tab,pe,strict=True):
            a,b=Q(af),Q(bf);size=ld(b-a)
            # Parseval for all rectangle frequencies. Doubling the Nyquist
            # and mean terms as well gives a valid outward bound.
            amp=np.sqrt(2*np.einsum('ij,ij->i',coeff,coeff))*UP+fee+SMALL
            ds+=size*amp**2
            l=max(a,lo);r=min(b,hi)
            if l>=r:continue
            n=r-l;arg=sign*(ld((l-edge)/W)+ld(n/W)*x)
            ht,hv=quadrature(shape,arg);P,A,V=extended(coeff,k)
            hbar=np.einsum('q,qfk->fk',w,hv)
            tbar=np.einsum('q,qfk->fk',w,ht)
            cent+=ld(n)*(tbar@P+hbar@(A*fr+V))
            sp=np.stack((ht,hv*fr,hv),axis=0)
            norm=np.sqrt(np.einsum('q,bqfm,bqfm->bf',w,sp,sp,optimize=True))
            num=shape[4]+LD('3e-9')*shape[3]+SMALL
            ar+=ld(n)*(amp@num+fee@norm+LD('3e-9')*(amp@norm))
    if nxt!=3160:raise ValueError('incomplete phase density')
    # The real three-slot error E is integrated over a complete physical cell,
    # including any region outside the centre-grid. Cover the whole shoulder
    # in the field norm even when no rectangle centre is present.
    for e in np.flatnonzero((mesh[:-1]<float(hi)+1e-12)&(mesh[1:]>float(lo)-1e-12)):
        l,r=max(lo,Q(mesh[e])),min(hi,Q(mesh[e+1]))
        if l<r:cells[e]+=ld(r-l)*shape[2]**2
    dist,pad,_=bridge(side,edge,height,u,acc)
    h0=np.sqrt(np.sum(np.stack((np.zeros_like(height),fr*height,height))**2,axis=-1))*UP
    cells[mesh.searchsorted(float(edge))-1]+=dist*(pad+h0)**2
    # A fixed rectangle can cross the tiny moving-turn pad. Its centre also
    # costs the true pad width, independently of the square-error ledger.
    roots=list(map(Q,ROOT[side]));a=min(*roots,edge);b=max(*roots,edge)
    for j,pin in enumerate(SIG):
        with np.load(only(base/'phase','phase-piece-%d.npz'%j,pin)) as f:
            times=f['interval'];sel=np.flatnonzero((times[:,0]<float(b)+1e-12)&(times[:,1]>float(a)-1e-12))
            if len(sel):
                c=f['spectrum'][sel];fee=f['compression'][sel]
                maxc=np.max(np.sqrt(2*np.sum(c*c,axis=-1))*UP+fee,axis=0)
                ar+=dist*(maxc@(pad+h0))
    bound=np.sqrt(E[:,:,None]*cells).sum(axis=(0,1))*UP
    density=(np.sqrt(ds)+np.sqrt(E.sum(axis=0)))*UP
    return dict(center=result(cent),densityNorm=upward(density),shoulderError=upward(bound+ar),
                coreChange=upward(density@CORE))


def main(side,base,out):
    if np.finfo(LD).nmant<63:raise ArithmeticError('extended precision required')
    par=parameters(side,base)
    ph=phase(side,base)
    B,er,fr,h,u,acc=targets(side,base,W,0)
    neg=coefficients(B,er,ld(W),1 if side=='south' else -1)
    with np.load(only(base/'trial',side+'-physical-turn-targets.npz',TARGETS[side])) as f:
        dist,pad,_=bridge(side,Q(float(f['edges'][0])),h,u,acc)
    h0=np.sqrt(np.sum(np.stack((np.zeros_like(h),fr*h,h))**2,axis=-1))*UP
    volume=ld(W)*neg[2]+dist*(pad+h0)
    errors=np.stack((LD('1.934145')*volume[0]+LD('188.511490')*volume[2],66*volume[2]))
    a=dict(side=side,parameterOnPositive=par,negativeShoulderParameterError=upward(errors),
           phaseChange=ph,scope='two material observations; complete disks vanish with both cut jets')
    out.mkdir(exist_ok=True,parents=True)
    f=out/(side+'-closed-observations.json');f.write_text(json.dumps(a,allow_nan=False)+'\n')
    print('CLOSED_ORIGINAL_OBSERVATIONS',f.read_text(),hashlib.sha256(f.read_bytes()).hexdigest())


def join(base,out):
    raw=[json.loads(only(base/'pieces',v+'-closed-observations.json').read_text()) for v in ('south','north')]
    assert [r['side'] for r in raw]==['south','north']
    # These are bounds on the original negative P7 applications only; the two
    # positive domains are represented by the measured signed integrals below.
    pc=sum(np.array(r['parameterOnPositive']['center'],dtype=LD) for r in raw)
    rad=sum(np.array(r['parameterOnPositive']['error'],dtype=LD)+np.array(r['negativeShoulderParameterError'],dtype=LD) for r in raw)
    rad+=np.array([[.000061044498,.000043813578],[4.327588e-11,2.351687e-11]],dtype=LD)
    length=np.sqrt(LD('1.560'))
    rad[0]+=length*(LD('1.934145')*CORE[0]+LD('188.511490')*CORE[2])
    rad[1]+=length*66*CORE[2]
    phase=sum(np.array(r['phaseChange']['center'],dtype=LD) for r in raw)
    phase_error=sum(np.array(r['phaseChange']['shoulderError'],dtype=LD) for r in raw)
    p0,p1=[np.array(r['phaseChange']['coreChange'],dtype=LD) for r in raw]
    if np.any(p0!=p1):raise ValueError('different full original phase density norms')
    phase_error+=p0+np.array([.008962676,.004577118],dtype=LD)
    # Original fractional linear anchor, both .43 conventions covered. The remote
    # height is retained at both turns and neither collar can meet the anchor.
    h=np.zeros((6,2),dtype=LD);e=np.zeros_like(h)
    h[:2]=pc;e[:2]=rad
    h[3]=[LD('2.074366666826663e-18'),LD('-1.6153026163417075e-18')]
    e[3]=[LD('6.1031e-12'),LD('2.2841e-12')]
    e[4]=np.array([2.550527e-9,3.447339e-9])+np.array([8.751e-10,2.802e-10])
    h[5]=phase;e[5]=phase_error
    rays=np.array([[LD(33)/64,1],[1,-LD(5)/8]],dtype=LD)
    ce=h@rays.T;er=(e@abs(rays.T)+LD('3e-14')*(abs(h)@abs(rays.T)))*UP+SMALL
    er[2]=0;ce[2]=0
    rsp=dict(originalBasisCenter=result(h),originalBasisRadius=upward(e),normalized=False,
             rayCenter=result(ce.T),rayRadius=upward(er.T),exactSouthMinusNorthCutMean=[0,0],
             components=['scaledMetric','frozenCurvature','cutMeanDifference','amplitudeAnchor','compactPulse','cycles'],
             parts=raw,scope='Applications to the high fields only. The low response must use its own signed physical rows.')
    rules=[]
    for f in list((base/'pieces').rglob('*.rules.jsonl'))+list((base.parent/'bk-rules').glob('*.rules.jsonl')):
        rules.extend(json.loads(row) for row in f.read_text().splitlines() if row)
    if len(rules)!=3:raise ValueError('missing actual checkout record')
    rsp['rules']=rules
    out.mkdir(exist_ok=True,parents=True);path=out/'six-original-physical-rows-on-the-closed-directions.json'
    path.write_text(json.dumps(rsp,sort_keys=True,allow_nan=False)+'\n')
    print('SIX_CLOSED_HIGH_FIELD_ROWS',path.read_text(),hashlib.sha256(path.read_bytes()).hexdigest())

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('side',choices=('south','north','join'))
    p.add_argument('base',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args()
    if args.side=='join':join(args.base,args.out)
    else:main(args.side,args.base,args.out)
