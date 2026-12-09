"""Project the new closed R633 directions against the original material fields and their test norm."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r623_common_bernstein_material_forms import SOURCE
from r623_complete_scalar_source_and_root_slivers import MIX
from r623_corrected_two_turn_trial_matrix import NATIVE
from r623_native_reference_material_defects import (EXTRA,MASS,MODE,NORMS,RAYS,TURN_SHA,
                                                     WEIGHTS,only,side_files)
from r623_two_material_responses import TURN
from r633_turn_collar_negative_forms import LABEL

LD=np.longdouble
UP=LD('1.000003')
TINY=LD('1e-90')
FLAT=('f11629e0a421a020f757fceadc22184eaa896bf38d17b01181e64ba38d1b1aee',
      '903b6fef4d5c18cc7f6db99556207665e73403d27b16eff1c3361ed8f86e1fa5')
POS=('ec1960cabd9c3dfae59abfb0eb5d0b7a006ad136c97159a5c03f3a656628ac6f',
     '9b45b67889a7d8334489b38d5c50ab73c78134905e8335073736d2264ea03a92')
NEG=('4d2a08135a3e51c3700f24c8c260be75e7befa658e95be77ba7bc374be174a78',
     '3a209254eac4728ec2ced83c76e8c7f677805517b62b2322b337e6868ad1c43d')
HIGH=np.array([[.000289994,.000202285],[.000368323,.000059295]],dtype=LD)
M=np.array([[25.61,3.09,0],[3.09,21.3,0],[0,0,65.3]],dtype=LD)
CORE=np.array([[3.387552e-8,1.084239e-8],[3.629207e-13,9.588506e-14],
               [1.890324e-16,8.273984e-17]],dtype=LD)
FLOORS=(4.79154174e-10,2.43e-10)
KBRIDGE='4c63b0a019a30957613023d6fff627997ffdc98a4100de01d4c64f8530a22f20'


def put(q):
    return np.asarray(q,dtype=float).tolist()


def widen(q):
    return put(np.nextafter(np.asarray(np.abs(q)*UP+TINY,dtype=float),np.inf))


def point(a,t,b):
    """Values of the seven original shapes, evaluated at the exact fixed time."""
    u=2*(t-a)/(b-a)-1
    v=[Q(1),u]
    for k in range(2,7):
        v.append(((2*k-1)*u*v[-1]-(k-1)*v[-2])/k)
    return np.array([float(vv) for vv in ([(1-u)/2,(1+u)/2]+
                    [(v[k]-v[k-2])/(2*k-1) for k in range(2,7)])],dtype=LD)


def retained(nodes,w,ends,rad,bubble,geom):
    """One shared node per physical latitude. Each bubble uses its exact derivative norm."""
    h=np.diff(nodes.astype(LD))
    g=h[:,None]*MASS*(w[:,2,None]+MODE**2*w[:,1,None])/56
    md=np.zeros((len(nodes),355),dtype=LD);md[:-1]+=g;md[1:]+=g
    if np.min(md)<=0 or np.min(w)<=0:raise ArithmeticError('nonpositive physical comparison')
    node=np.sqrt(np.sum(ends**2/md,axis=-1))+rad/np.sqrt(md[:,0])
    b2=np.sum(bubble**2*h[:,None]*np.arange(3,12,2)/(4*w[:,:1]))
    return np.sqrt(np.sum(node**2)+b2),np.sqrt(np.sum(geom**2/w))


def part(side,base,out):
    si=int(side=='north');e=(1216,3159)[si]
    meta,field=side_files(base/'fields',side)
    lo,hi=meta['first'],meta['end'];n=hi-lo
    native=json.loads(only(base/'native','native-reference-and-pressure-defects.json',NATIVE).read_text())
    with np.load(only(base/'native','native-reference-defect-squares.npz',native['memberSHA'])) as f:
        nodes=f['nodes'];energy=f['fieldComponentSquared'][lo:hi,[1,2,0],:].astype(LD)
    if nodes.shape!=(4120,) or energy.shape!=(n,3,4) or not np.array_equal(field['nodes.npy'],nodes[lo:hi+1]):
        raise ValueError('original physical grid and ray order')
    saved=json.loads(only(base/'joined','four-true-turn-collars.json',KBRIDGE).read_text())
    entry=saved['regions'][side+'-cross-group-endpoint-forms']
    a,b=map(Q,nodes[e:e+2]);t=Q(TURN[si][1-si]);coef=point(a,t,b)
    width=LD(str(float(Q(TURN[si][1])-Q(TURN[si][0]))))+LD('1e-14')
    with np.load(only(base/'mixed',side+'-whole-bernstein-mixed.npz',MIX[si])) as f:
        K=f['kernels'].astype(LD);direct=f['directCorrection'].astype(LD);errs=f['rowErrors'][:,:,si,1].astype(LD)
    with np.load(only(base/'prior',side+'-full-high-material-pair.npz',SOURCE[side])) as f:
        if not np.array_equal(f['directCorrection'],direct) or not np.array_equal(f['kernels'],K):
            raise ValueError('different physical conormal data')
        ref=f['originalEncoded'].astype(LD);pn=f['nativePositiveTau'].astype(LD)
        pressure=ref-(1 if si else -1)*pn+direct
    Hres=np.array(([.004608234/np.sqrt(1134226),.00002999759] if not si else
                   [.000009356202,.000002433472]),dtype=LD)
    # The quoted complete (including mean) true-low bound is larger than all four
    # identified weighted rows and the original two zero-node comparisons.
    low=np.array(([17.175049+10.258100]*2+[17.431964+10.371613]*2+
                  [.000265225+.000011757]*2) if not si else
                 ([16.117]*4+[.000079301+.000010744]*2),dtype=LD)
    errs=(errs+low[:,None]*Hres[None])*UP+TINY
    # The true pressure minus the above signed center is in each K-weighted ball.
    if K.shape!=(6,355) or np.min(K)<=0:raise ValueError('missing constant or dyadic kernel')
    truep=np.linalg.norm(pressure,axis=0)+np.min(errs/np.sqrt(np.min(K,axis=1))[:,None],axis=0)
    sides=abs(RAYS)
    pRay=pressure@RAYS.T
    pe=errs@sides.T
    te=truep@sides.T
    # Complete explicit positive contribution and the two local negative differences.
    batch=[]
    specs=[('flat',side+'-closed-positive-seven-and-forms.npz',FLAT[si],
            'body','momentRadius','coefficientL2Squared','referenceZeroDerivativeSquared'),
           ('pos',side+'-joined-positive-change.npz',POS[si],'body','arithmetic',
            'coefficientL2Squared','zeroDerivativeSquared'),
           ('neg',side+'-cross-group-endpoint-forms.npz',NEG[si],'body'+LABEL,'radius'+LABEL,
            'geometry'+LABEL,'referenceZ2'+LABEL)]
    for tag,name,sha,body,rr,cg,zc in specs:
        with np.load(only(base/tag,name,sha)) as f:
            ids=f['cells'].astype(int)
            if not np.array_equal(nodes,f['nodes']) or ids.min()<lo or ids.max()>=hi or np.any(np.diff(ids)<=0):
                raise ValueError('incomplete sector mesh')
            batch.append((ids,f[body],f[rr],np.sqrt(f[cg].astype(LD)),np.sqrt(f[zc].astype(LD))))
    shape=(n,3,2)
    geom=np.zeros(shape,dtype=LD);zcoef=np.zeros((n,2),dtype=LD)
    occ=[{int(j):k for k,j in enumerate(rec[0])} for rec in batch]
    ends=np.zeros((n+1,355,2),dtype=LD);erEnd=np.zeros((n+1,2),dtype=LD)
    bubbles=np.zeros((n,5,2),dtype=LD)
    center=np.zeros((2,2,4),dtype=LD);fee=np.zeros_like(center)
    # The first matrix is positive difference relative to the original true Poisson;
    # the second is the negative shoulder difference. Continue to retain the signs.
    for i in range(lo,hi):
        k=i-lo
        raw=np.concatenate((field['values.npy'][k:k+2,:,:4],field['interiors.npy'][k,:,:,:4]),axis=0).astype(LD)
        test=np.concatenate([np.einsum('sjc,wc->sjw',raw[:,:,p:p+2],RAYS) for p in (0,2)],axis=2)
        atest=np.concatenate([np.einsum('sjc,wc->sjw',abs(raw[:,:,p:p+2]),sides) for p in (0,2)],axis=2)
        d=np.zeros((2,7,355,2),dtype=LD);dr=np.zeros((2,7,2),dtype=LD)
        gg=np.zeros((2,3,2),dtype=LD);zz=np.zeros(2,dtype=LD)
        for t0,(_,bb,ee,sg,sz) in enumerate(batch):
            j=occ[t0].get(i)
            if j is None:continue
            group=int(t0==2)
            tmp=bb[j].astype(LD)
            d[group]+=tmp@RAYS.T
            dr[group]+=ee[j].astype(LD)@sides.T+LD('5e-15')*np.max(abs(tmp)@sides.T,axis=1)+TINY
            gg[group]+=sg[j]@sides.T
            zz+=sz[j]@sides.T
        if i==e:
            port=coef[:,None,None]*np.sqrt(MASS)[None,:,None]*pRay
            d[0]-=port
            dr[0]+=LD('5e-14')*(1+np.max(abs(port),axis=1))
            gg[1]+=np.sqrt(np.array(entry['negativePadSourceSquared'],dtype=LD))@sides.T
            obs=np.einsum('s,sjk->jk',coef,test)*np.sqrt(MASS)[:,None]
            oerr=LD('8e-14')*np.einsum('s,sjk->jk',abs(coef),atest)*np.sqrt(MASS)[:,None]+TINY
            normTurn=np.linalg.norm(abs(obs)+oerr,axis=0)+np.sqrt(width*energy[k,0])
            gains=np.sqrt(np.einsum('hj,jk->hk',1/K,(abs(obs)+oerr)**2))
            fee[0]+=np.min(pe[:,:,None]*gains[:,None,:],axis=0)
            fee[0]+=np.outer(te,np.sqrt(width*energy[k,0]))
        center+=np.einsum('bsji,sjk->bik',d,test)
        fee+=np.einsum('bsi,sk->bik',dr,np.sum(atest,axis=1))+np.einsum('bpi,pk->bik',gg,np.sqrt(energy[k]))
        fee+=LD('3e-14')*np.einsum('bsji,sjk->bik',abs(d),atest)
        allrows=d.sum(axis=0);ar=dr.sum(axis=0)
        ends[k:k+2]+=allrows[:2];erEnd[k:k+2]+=np.sqrt(LD(709))*ar[:2]+TINY
        bubbles[k]=np.sqrt(np.sum(allrows[2:]**2/MASS[None,:,None],axis=1))+np.sqrt(LD(709))*ar[2:]
        geom[k]=gg.sum(axis=0);zcoef[k]=zz
    # Genuine positive energy, including its nonconstant natural cut.
    cut=field['values.npy'][-1 if si else 0,:,:4].astype(LD)
    ct=np.concatenate([cut[:,p:p+2]@RAYS.T for p in (0,2)],axis=1)
    cutnorm=np.sum(ct*ct*(MASS*np.sqrt(1+MODE**2))[:,None],axis=0)
    ix=np.arange(lo,hi);ep=energy[ix>=e if si else ix<=e].sum(axis=0)
    en=energy[ix<=e if si else ix>=e].sum(axis=0)
    sx=np.sqrt(ep);nx=np.sqrt(en)
    # Subtract the true Poisson test with the same turning height. By R614 (1)
    # its energy is bounded below by -Lturn times the squared physical trace.
    Lturn=(LD('1.718872'),LD('1.398099'))[si]
    aX=np.sqrt(np.sum(sx*(M@sx),axis=0)+(.226 if not si else .144)*cutnorm+Lturn*normTurn**2)*UP+TINY
    zpath=only(base/'zc',side+'-continuous-turn-residuals.npz',TURN_SHA[si])
    with np.load(zpath) as f:
        z=(sides@np.sqrt(f['fieldSquares'].astype(LD)))[:,[1,2,0]].T
    cellh=LD(nodes[e+1])-LD(nodes[e])
    az=np.sqrt(np.sum(z*(M@z),axis=0)+Lturn*cellh*z[0]**2)*UP+TINY
    ez=HIGH[si]@sides.T
    psd=np.outer(ez,aX);zpos=np.outer(ez,az)
    neg=np.sqrt(np.array(entry['widths'][LABEL]['shoulderSlotSquared'],dtype=LD))@sides.T
    zneg=neg.T@M@z
    # Split the unknown internal correction only once in the collect step.
    negzpad=np.sqrt(np.array(entry['negativePadSourceSquared'],dtype=LD))@sides.T
    zneg+=negzpad.T@z
    costs={}
    with np.load(only(base/'weights','installed-weights.npz',WEIGHTS)) as f:
        if not np.array_equal(nodes,f['nodes']):raise ValueError('wrong principal weights')
        pri=f['principal'].astype(LD)
    with np.load(only(base/'extra','extra-physical-principal-weights.npz',EXTRA)) as f:
        keys=f['key'].tolist();extra=f['extra'].astype(LD)
    for floor,rho in enumerate(FLOORS):
        for j,wv in enumerate(RAYS):
            key='%g:%g:%d:%g:%g'%(rho,2.1e-6,(4,9)[j],.90,.065)
            w=(pri/(2*(1+1/LD('.90')))+LD(rho))*(1-LD('2e-9'))
            w[:,:2]+=.25*extra[keys.index(key)]*(1-LD('2e-9'))
            # The trace center was inserted into the signed retained polynomial.
            # The shape value moves by at most sqrt(root-width)*||test_tau||.
            # For the old pressure's uncertainty take the complete K radius.
            h=np.diff(nodes.astype(LD))[lo:hi]
            normal=retained(nodes[lo:hi+1],w[lo:hi],ends[:,:,j],erEnd[:,j],bubbles[:,:,j],geom[:,:,j])
            trace=pe[2*floor+j,j]+te[j]*np.sqrt(width/w[e,0])
            # Poincare for each zero-node remainder. As an independent positive
            # comparison, Vnew-U is itself zero at the turn, while the material
            # zero-node test generally has NONZERO turn trace. Its natural
            # energy still controls the pairing by Cauchy on the full form.
            tail=np.linalg.norm(zcoef[:,j])
            phys=np.linalg.norm(geom[:,0,j]+np.minimum(1,1062*.061151*h)*geom[:,1,j]+.061151*h*geom[:,2,j])
            reach=np.sqrt(float(min(t-a,b-t)))+np.sqrt(width)
            atom=te[j]*reach
            # A uniform upper form for the positive test uses its actual weighted
            # H1 norm, including a genuine cap at the material cut.
            den=np.min(w[lo:hi],axis=0)
            mat=M/np.sqrt(np.outer(den,den));ev=np.max(np.sum(abs(mat),axis=1))
            from r623_positive_native_material_source_prices import cutoff_trace
            ev+=(.226 if not si else .144)*cutoff_trace(w,nodes,si)**2+Lturn*(np.sqrt(np.max(K[2*floor+j]))+np.sqrt(width/w[e,0]))**2
            pW=ez[j]*np.sqrt(ev)
            nW=np.linalg.norm((M@neg[:,j])/np.sqrt(den))
            nW+=np.linalg.norm(negzpad[:,j]/np.sqrt(w[e]))
            pZ=ez[j]*np.sqrt(65.31+Lturn*cellh)
            nZ=np.linalg.norm(M@neg[:,j])+np.linalg.norm(negzpad[:,j])
            costs[key]=dict(signedRetained=widen(normal),trace=widen(trace),alternativeEnergy=widen(pW+nW),
                            zRetainedBulk=widen(tail+phys+atom),alternativeZ=widen(pZ+nZ),minWeight=put(den))
    out.mkdir(exist_ok=True,parents=True)
    ans=dict(side=side,center=put(center),error=widen(fee),positiveEnergyMajor=widen(psd),
             positiveZMajor=widen(zpos),negativeZMajor=widen(zneg),negativeTestSlots=widen(nx),
             correctingZSlots=widen(z),sourceCosts=costs,positiveEnergyOfFourTests=widen(aX),
             data=meta['files'],width=put(width),orientation='rows: physical plus/minus; columns: normal +,-, transpose +,-')
    path=out/(side+'-closed-low-tests.json');path.write_text(json.dumps(ans,sort_keys=True,allow_nan=False)+'\n')
    print('CLOSED_PHYSICAL_MERIDIAN_FIELD_ACTION',side,hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)


def collect(base,out):
    records=[]
    for side in ('south','north'):
        q=only(base/'pieces',side+'-closed-low-tests.json')
        rec=json.loads(q.read_text())
        if rec['side']!=side:raise ValueError('different side')
        records.append(rec)
    old=json.loads(only(base/'oldscalar','both-retained-and-zero-source-radii.json',
                        '84c59ceca6d0755d588f352234e42787479eb91d1191d6a1f73df62ce65f43c1').read_text())
    joint=json.loads(only(base/'joined','four-true-turn-collars.json',KBRIDGE).read_text())
    dg=np.array(joint['combined']['negativeChange'],dtype=LD)
    dr=np.array(joint['combined']['negativeRadius'],dtype=LD)
    inc=np.zeros((2,4,2),dtype=LD);local=[]
    slot=np.zeros((3,4),dtype=LD);zs=np.zeros((3,2),dtype=LD)
    for rec in records:
        C=np.array(rec['center'],dtype=LD);E=np.array(rec['error'],dtype=LD)
        P=np.array(rec['positiveEnergyMajor'],dtype=LD)
        Z=np.array(rec['positiveZMajor'],dtype=LD)+np.array(rec['negativeZMajor'],dtype=LD)
        Z=np.concatenate([Z,Z],axis=1)
        pl=np.maximum(C[0]-E[0],-P);ph=np.minimum(C[0]+E[0],P)
        if np.any(pl>ph):raise ValueError('signed and variational positive intervals disjoint')
        inc[:,:,0]+=pl+C[1]-E[1]-Z;inc[:,:,1]+=ph+C[1]+E[1]+Z
        slot+=np.array(rec['negativeTestSlots'],dtype=LD)**2
        zs+=np.array(rec['correctingZSlots'],dtype=LD)**2
        local.append(dict(side=rec['side'],signedPositive=put(C[0]),positiveErrors=widen(E[0]),
                          positiveCauchy=widen(P),signedNegative=put(C[1]),negativeErrors=widen(E[1]),zeroNodeTest=widen(Z)))
    rad=(abs(RAYS)@CORE.T)@M@(np.sqrt(slot)+np.tile(np.sqrt(zs),(1,2)))
    rad=(rad+LD('1e-14')*(1+np.max(abs(inc),axis=-1)))*UP
    inc[:,:,0]-=rad;inc[:,:,1]+=rad
    positives=HIGH@abs(RAYS.T)
    benefit=RAYS@dg@RAYS.T
    delta=abs(RAYS)@dr@abs(RAYS.T)
    quad=[]
    for i in range(2):
        n=NORMS[i]
        dlow=(benefit[i,i]-delta[i,i]-2*inc[i,i,1])/n
        dhigh=(benefit[i,i]+delta[i,i]+np.sum(positives[:,i]**2)-2*inc[i,i,0])/n
        quad.append(dict(normalizedChangeLower=float(dlow-LD('1e-12')*(1+abs(dlow))),
                         normalizedChangeUpper=float(dhigh+LD('1e-12')*(1+abs(dhigh)))))
    Kplus=.00017326609518+quad[0]['normalizedChangeLower']-1e-13
    Kminus=-.00081005713004+quad[1]['normalizedChangeUpper']+1e-13
    prices=[]
    for f,rho in enumerate(FLOORS):
        for j,wvec in enumerate(RAYS):
            k='%g:%g:%d:%g:%g'%(rho,2.1e-6,(4,9)[j],.90,.065)
            q=[r['sourceCosts'][k] for r in records]
            den=np.min([v['minWeight'] for v in q],axis=0).astype(LD)
            cm=M@(CORE@abs(wvec))
            # Each half has a valid price for its restriction. Their sum remains
            # valid even on the common material node and for a complex test.
            ww=sum(min(sum(v['signedRetained'])+v['trace'],v['alternativeEnergy']) for v in q)
            zz=sum(min(v['zRetainedBulk'],v['alternativeZ']) for v in q)
            ww=(ww+np.linalg.norm(cm/np.sqrt(den)))/np.sqrt(NORMS[j])*UP
            zz=(zz+np.linalg.norm(cm))/np.sqrt(NORMS[j])*UP
            v=next(x for x in old['rows'] if x['ray']==j and x['rho']==rho)
            zeta=18*(1+1/.065)*LD(v['J2'])/.0998
            ch=(np.sqrt(LD(v['retainedSquared']))+ww)**2+zeta*(np.sqrt(LD(v['zeroSquared'][1]))+zz)**2
            prices.append(dict(rho=rho,ray=j,ordinaryChange=widen(ww),zeroH1Change=widen(zz),
                               priorRetained=v['retainedSquared'],priorZeroH1=v['zeroSquared'][1],
                               scalarCharge=widen(ch),sides=q))
    rules=[]
    for p in sorted((base/'pieces').rglob('*.rules.jsonl'))+sorted((base.parent/'bk-rules').glob('*.rules.jsonl')):
        rules.extend(json.loads(line) for line in p.read_text().splitlines() if line)
    if len(rules)!=3:raise ValueError('three actual checkouts required')
    result=dict(scope='Two fixed material directions and the same previous P6 fields including their zero-node corrections. Scalar changes keep original active borders and phase separate.',
                local=local,actionChange=put(inc),signedTrialChange=quad,trialPositiveLower=Kplus,
                trialNegativeUpper=Kminus,sourceBounds=prices,rules=rules)
    out.mkdir(exist_ok=True,parents=True)
    path=out/'two-closed-trial-material-changes.json';path.write_text(json.dumps(result,sort_keys=True,allow_nan=False)+'\n')
    print('TWO_CLOSED_TRIAL_MATERIAL_CHANGES',path.read_text(),hashlib.sha256(path.read_bytes()).hexdigest())


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('action',choices=('south','north','join'))
    ap.add_argument('base',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args()
    if a.action=='join':collect(a.base,a.out)
    else:part(a.action,a.base,a.out)
