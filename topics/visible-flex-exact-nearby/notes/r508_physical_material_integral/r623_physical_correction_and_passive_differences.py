"""Price the two original scalar turning corrections with the actual six jets and signed inverse blocks."""
import argparse
from fractions import Fraction as Q
import json
import math
from pathlib import Path

import numpy as np

from r607_south_physical_dtn import CollarBank
from r623_adaptive_cap_wave import BANK_SHA
from r623_corrected_two_turn_trial_matrix import NATIVE,NEGATIVE,shared_row
from r623_native_reference_material_defects import EXTRA,MASS,NORMS,RAYS,SOURCES,TURN_SHA,WEIGHTS,digest,only

LD=np.longdouble
UP=LD('1.000001')
TINY=LD('1e-100')
CAND='6aaa234a831c20fa327dfacb99c3ddb9dc194c4b10890e8b663fbf1d56f7c2f6'
ALLOW='753a7cefa312b5a658b050c5b5f5a9b31d29e5200eee9b96499c19e598f647fd'
ORDER='22aeed09d0d489fcf2ff55dd4347383a4e39bd557e6d35f7f58160489008b028'
RADII='40ca2de0127ba3864cc4741b531a56dfe693d3ef02b383c91d85935758619c74'


def upper(x):
    return np.nextafter(np.asarray(np.asarray(x,dtype=LD)*UP+TINY,dtype=float),np.inf).tolist()


def qform(U,x):
    return sum(a*U[i][j]*b for i,a in enumerate(x) for j,b in enumerate(x) if a and b)


def interval(x,y):
    if x>y:raise ArithmeticError('inconsistent form bounds')
    return [math.nextafter(float(x),-math.inf),math.nextafter(float(y),math.inf)]


def signed_passive(doc):
    if len(doc['columns'])!=4 or doc['columns'][2]!='forward pressure minus reference correction':
        raise ValueError('different physical source coordinates')
    U=[[Q(x) for x in row] for row in doc['passiveInverseUpper']]
    if len(U)!=8 or any(len(row)!=8 for row in U):raise ValueError('incomplete signed dilation')
    rays=[(Q(33,64),Q(1)),(Q(1),Q(-5,8))]
    E=[[a,b,0,0] for a,b in rays]
    D=[[-a,-b,a,b] for a,b in rays]
    size=[a*a+b*b for a,b in rays]
    def self(v,n):
        return interval(-qform(U,[0]*4+v)/n,qform(U,v+[0]*4)/n)
    def mixed(x,y):
        lo=[];hi=[]
        for k in range(-12,13):
            a=Q(2)**k
            for sign in (-1,1):
                p=[a*b+sign*c/a for b,c in zip(x,y)]
                m=[a*b-sign*c/a for b,c in zip(x,y)]
                z=qform(U,p+m)/4
                (lo if sign<0 else hi).append(z*sign)
        return interval(max(lo),min(hi))
    V=E+D
    return dict(normalizedDifferenceSelf=[self(v,n) for v,n in zip(D,size)],
                normalizedOriginalSelf=[self(v,n) for v,n in zip(E,size)],
                originalAndDifferenceRaw=[[mixed(x,y) for y in V] for x in V],
                lowerUpperFieldCharges=doc['fieldCharges'],reserve=doc['reserve'],
                emittance=doc['emittance'],witnessDetLower=doc['witnessDetLower'])


def reserved_block(base,doc):
    # Rebuild the former six active coordinates so the new principal margin
    # is charged before eliminating the two original exceptional witnesses.
    from material_terminal_matched_source_merge import conditional,physical_budgets
    from material_terminal_merge_backward import inertia
    ends=[]
    for k,s in enumerate((-1,1)):
        p=only(base/('terminal'+str(s)),'ordered-terminal-'+str(s)+'.json',doc['emittance'][k])
        ends.append(json.loads(p.read_text()))
    L,H=[[[Q(x) for x in row] for row in d['matrix']] for d in ends]
    if [d['negative'] for d in ends]!=[50588,50585]:raise ArithmeticError('different physical inertia')
    li=[0,1,14,15,3,5]+list(range(10,14))+[None]*4
    ui=[0,1,6,7,None,None]+[None]*4+list(range(2,6));sign=[1,1,-1,-1,0,0]+[0]*4+[-1]*4
    A=[[Q(0) for _ in li] for _ in li]
    for i,(l,u) in enumerate(zip(li,ui)):
        for j,(m,n) in enumerate(zip(li,ui)):
            if l is not None and m is not None:A[i][j]+=L[l][m]
            if u is not None and n is not None:A[i][j]-=sign[i]*sign[j]*H[u][n]
        if l is not None:A[i][i]-=Q(float(ends[0]['portCharges'][l]))
        if u is not None:A[i][i]-=Q(float(ends[1]['portCharges'][u]))
    for i,b in enumerate(physical_budgets()):A[i][i]-=2*b
    for i,wi in enumerate((1,3),4):
        A[i][i]-=Q('1e-10')+Q('1e-16')
        for j,wj in enumerate((1,3),4):A[i][j]-=Q(6,35)*Q(float(ends[0]['gram'][wi][wj]))
    e11=(Q('5.73401e-7')+Q('1.648946e-8'))/35
    e13=(Q('5.60167e-7')+Q('1.601156e-8'))/35+Q('1e-16')
    e33=(Q('5.47765e-7')+Q('1.557460e-8'))/35
    A[4][4]-=e11+e13;A[5][5]-=e33+e13
    A=[[(A[i][j]+A[j][i])/2 for j in range(14)] for i in range(14)]
    P,T=conditional(A,4);E,S=conditional(T,2)
    if inertia(P)!=1 or inertia(E)!=0:raise ArithmeticError('active comparison changed')
    original=[[-x for x in row] for row in S]
    if original!=[[Q(x) for x in row] for row in doc['passiveInverseUpper']]:
        raise ArithmeticError('signed terminal rebuild differs from its original exact matrix')
    debit=Q('2.1e-6')/35
    A[4][4]-=debit;A[5][5]-=debit
    P,T=conditional(A,4);E,S=conditional(T,2)
    det=E[0][0]*E[1][1]-E[0][1]*E[1][0]
    good=E[0][0]>0 and E[1][1]>0 and det>0
    ac=dict(activeDiagonal=[str(E[i][i]) for i in (0,1)],determinant=str(det),
            positive=bool(good),witnessDebitPerCoordinate=str(debit))
    if good:
        ac['passiveInverseUpper']=[[str(-x) for x in row] for row in S]
        # Retain also the complete physical-parameter/gauge basis for a
        # further signed border load. Active input order is (16eta,kappa,G1,G2).
        ac['fullActiveAndPassiveLower']=[[str(x) for x in row] for row in A]
    return ac


def scalar_jets(nodes,e,row,ratio):
    a,b=nodes[e:e+2]
    inds=np.flatnonzero((row[:,0]<b)&(row[:,1]>a))
    bounds=np.unique(np.r_[a,b,row[inds,0],row[inds,1]])
    bounds=bounds[(bounds>=a)&(bounds<=b)]
    out=np.zeros(6,dtype=LD)
    for l,r in zip(bounds[:-1],bounds[1:]):
        covered=inds[(row[inds,0]<=l)&(row[inds,1]>=r)]
        if not len(covered):raise ValueError('incomplete six-jet coverage')
        out=np.maximum(out,ratio[e]*np.min(row[covered,2:8],axis=0))
    if not np.all(np.isfinite(out)) or np.any(out<0):raise ArithmeticError('invalid scalar envelope')
    return out*UP+TINY


def coefficients(jets):
    # These are old-metric orthonormal scalar first derivatives and covariant
    # Hessians, as in the R559 frame substitution, not raw partial derivatives.
    v,p,a,htt,hta,haa=jets
    eta=LD('8.449e-13')
    wmax=LD('1.726'); iw=1/LD('.898')
    dwmetric=LD('2.00001')*LD('1.2351')*eta
    du=LD('24.2')*eta
    dkmetric=LD('2502')*eta
    P=LD('1.54'); A=LD('.72')
    X=LD('8.217'); M=LD('1.476'); C=LD('12.252')
    W=LD('7.1'); K=LD('10.1'); c=LD('.242'); W0=LD('.612')
    j=W0**LD('-1.5')
    dw=2*v+dwmetric*(P**2+A**2)+(1+dwmetric)*(2*P*p+p*p+2*A*a+a*a)
    dm=dwmetric*M+(1+dwmetric)*(hta+du*iw*(A+a))
    dc=dwmetric*(1+C)+(1+dwmetric)*(haa+du*iw*(P+p))
    dx=dwmetric*(1+X)+(1+dwmetric)*(htt+du*iw*(P+p))
    dk=dwmetric*K+(1+dwmetric)*dkmetric
    dj=LD('1.5')*dw/W0**LD('2.5')
    dd=j*dc+C*dj
    ds=j*dm+M*dj
    # The defect of the old scalar solves X_b C_b - M_b^2 - K_b W_b = F_b.
    # Use chi=1 over the two entire old elements and avoid a radial Hessian
    # estimate in the angular entry. The base real F bound is 1.885e-9.
    dg=X*dj+j/c*((2*M+dm)*dm+dk*(W+dw)+K*dw+X*dc+LD('1.886e-9'))
    # w^2 K=-u', hence its metric change is exactly -gamma''. The raw
    # 3 w^2 J F/W entry is kept as a single global weak multiplier below.
    dv=2*wmax*wmax*(dkmetric*j+K*dj)
    return np.array([dd,ds,dg,dv],dtype=LD)*UP+TINY,upper([dw,dx,dm,dc,dk,dj])


def run(base,out):
    raw=only(base/'native','native-reference-and-pressure-defects.json',NATIVE)
    native=json.loads(raw.read_text())
    with np.load(only(base/'native','native-reference-defect-squares.npz',native['memberSHA'])) as f:
        nodes=f['nodes'];ex=f['fieldComponentSquared'].astype(LD)
    with np.load(only(base/'candidate','candidate-slot-comparison.npz',CAND)) as f:
        if not np.array_equal(f['nodes'],nodes) or f['ratio'].shape!=(4119,6):
            raise ValueError('different actual annular jets')
        ratio=f['ratio'].astype(LD)
    rows=np.asarray(json.loads(only(base/'candidate','jet-allowance.json',ALLOW).read_text()),dtype=LD)
    if rows.shape!=(582,10):raise ValueError('incomplete jet allowances')
    with np.load(only(base/'weights','installed-weights.npz',WEIGHTS)) as f:
        if not np.array_equal(f['nodes'],nodes):raise ValueError('different weights')
        principal=f['principal'].astype(LD)
    with np.load(only(base/'extra','extra-physical-principal-weights.npz',EXTRA)) as f:
        if not np.array_equal(f['nodes'],nodes):raise ValueError('different directional weights')
        keys=f['key'].tolist();extra=f['extra'].astype(LD)
    original=json.loads(only(base/'order','encoded-two-turn-ordered-reactions.json',ORDER).read_text())
    vis=signed_passive(original)
    reserved=reserved_block(base,original)
    joint=None
    if reserved['positive']:
        joint=signed_passive(original | {'passiveInverseUpper':reserved['passiveInverseUpper']})
    with np.load(only(base/'radius','signed-turn-row-errors.npz',RADII)) as f:
        eps=f['rowRadius'].astype(LD)
        if eps.shape!=(2,7,355,4) or list(f['elements'])!=[1216,3159]:raise ValueError('different row radii')
    weights={}
    for rho in (4.79154174e-10,2.43e-10):
        for i,k in enumerate((4,9)):
            key='%g:%g:%d:%g:%g'%(rho,2.1e-6,k,.90,.065)
            w=(principal/(2*(1+1/LD('.90')))+rho)*(1-LD('2e-12'))
            w[:,:2]+=LD('.25')*extra[keys.index(key)]*LD('.99999999')
            weights[rho,i]=w*(1-LD('1e-10'))
    minusB={key:LD(0) for key in weights}
    geom2=minusB.copy();zh1=np.zeros(2,dtype=LD);zder=zh1.copy();zeroH=zh1.copy()
    rootrows=[]
    bank=CollarBank(base/'bank',float(nodes[1216]),float(nodes[3160]))
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):
        raise ValueError('different cubic material model')
    old=json.loads(only(base/'nominal','two-meridians.json').read_text())
    if old['files']['two-body.npy']!=SOURCES:raise ValueError('different nominal field')
    sf=old['physicalSource']
    port=np.array([[sf[d]['bothPortUncertainties'],sf[d]['rootShift']] for d in ('sn','ns')],dtype=LD).T@abs(RAYS.T)
    src=np.load(only(base/'negative','two-negative-material-loads.npz',NEGATIVE),allow_pickle=False)
    if not np.array_equal(src['nodes'],nodes):raise ValueError('different high source')
    changes=np.zeros((2,2,2),dtype=LD);fees=np.zeros_like(changes)
    for side,e,k in [('south',1216,0),('north',3159,1)]:
        l,r=map(LD,nodes[e:e+2]);h=r-l
        if not (LD('4.54')<l<r<LD('6.86')) or (l<LD('6.2300') and r>LD('6.2157')):
            raise ValueError('field cutoff or compact metric was not constant on the root element')
        jets=scalar_jets(nodes,e,rows,ratio)
        physical,delta=coefficients(jets)
        headers=[hdr for hdr,_,_ in bank.rows if hdr[0]<r and hdr[1]>l]
        if not headers or headers[0][0]>l or headers[-1][1]<r:
            raise ValueError('incomplete native cubics on the full element')
        hd=np.max(np.asarray(headers,dtype=LD)[:,2:6],axis=0)*UP+TINY
        dd,ds,dg,dv=physical+hd
        with np.load(only(base/side,side+'-continuous-turn-residuals.npz',TURN_SHA[k])) as f:
            en=(abs(RAYS)@np.sqrt(f['fieldSquares'].astype(LD)))*UP+TINY
        hnorm=np.linalg.norm(en,axis=1)*UP+TINY
        cb=np.column_stack((dd*en[:,1]+ds*en[:,2],ds*en[:,1]+dg*en[:,2],dv*en[:,0]))*UP+TINY
        zh1+=hnorm**2
        zh=LD('.061151')*h
        zder+=(cb[:,0]+1062*zh*cb[:,1]+zh*cb[:,2])**2
        zeroH+=(cb[:,0]+min(1,1062*zh)*cb[:,1]+zh*cb[:,2])**2
        for key,w in weights.items():
            rho,i=key
            geom2[key]+=np.sum(cb[i]**2/w[e])
            row=(eps[k,:,:,:2]+eps[k,:,:,2:])@abs(RAYS[i])
            minusB[key]+=shared_row(nodes,w,e,np.zeros_like(row),row)
        sig=next(v for v in native['singularTrialPairing'] if v['element']==e)
        b,p,atom=np.asarray(sig['center'],dtype=LD);br,pr,ar=np.asarray(sig['radius'],dtype=LD)
        nx=np.sqrt(ex[e,[1,2,0],:].T)*UP+TINY;zr=en[:,[1,2,0]]
        zz=cb@zr.T
        g,R=np.sqrt(src['referenceDensitySquares'][e]).astype(LD)
        smooth=(g+zh*R)@abs(RAYS.T)
        high=(np.sqrt(src['physicalCoefficientSquares'][e])+np.sqrt(src['rootPadSquares'][e])).astype(LD)
        forcing=np.outer(en[:,1],smooth)+zr@high@abs(RAYS.T)
        boundary=np.outer(hnorm,port[0])+np.outer(en[:,1],port[1])
        # C(z_i) paired with X_j includes the field-independent triple
        # potential 3N/W. The pointwise quantity above excluded it purposely.
        pot=LD('13281')*LD('1.220e-15')
        eta=abs(RAYS)@np.array([9.395519e-12,6.939823e-12],dtype=LD)
        kap=abs(RAYS)@np.array([3.348250e-14,2.021529e-14],dtype=LD)
        param=np.sqrt(h)*(np.outer(1.934145*en[:,1]+188.511490*en[:,0],eta)+np.outer(66.00001*en[:,0],kap))
        for choice,cols in enumerate((slice(2,4),slice(0,2))):
            center=b[:2,:2]+b[:2,cols].T+p[:2,:2]-atom[:2,:2]-atom[:2,:2].T
            ran=br[:2,:2]+br[:2,cols].T+pr[:2,:2]+ar[:2,:2]+ar[:2,:2].T
            # Use global H1 norms for the potential multiplier on each full
            # field, never a zero extension of a nonzero element-end height.
            hX=np.array([4.495136,122.135346],dtype=LD)
            hY=hX+LD('9e-10')
            units=zz+cb@nx[:2].T+(cb@nx[cols].T).T
            weak=pot*(np.outer(hnorm,hX)+np.outer(hX if choice else hY,hnorm)+np.outer(hnorm,hnorm))
            carry=LD('2e-12')*(abs(b[:2,:2])+abs(b[:2,cols].T)+abs(p[:2,:2])+abs(atom[:2,:2])+abs(atom[:2,:2].T))
            changes[choice]+=center
            fees[choice]+=(ran+carry+units+weak+forcing+forcing.T+boundary+boundary.T+(param if choice==0 else 0))*UP+TINY
        rootrows.append(dict(side=side,jet=upper(jets),dx=[float(l),float(r)],frame=delta,
                             bankHeaders=upper(hd),trueCoefficientsBeforeRawPotential=upper(physical),
                             trueSlotNorms=upper(cb),singularH1=upper(hnorm),nativeRows=len(headers)))
    norm=NORMS[:2]
    form=[]
    olddirs=[[[.00017447153110,.00022704743343],[-.00213134912913,-.00080491385500]],
             [[.00017460684460,.00022691211993],[-.00212543606706,-.00081082691708]]]
    scale=np.sqrt(np.outer(norm,norm))
    for i in (0,1):
        low=np.nextafter(np.array((changes[i]-fees[i]*UP-TINY)/scale,dtype=float),-np.inf)
        high=np.nextafter(np.array((changes[i]+fees[i]*UP+TINY)/scale,dtype=float),np.inf)
        q=np.array(olddirs[i],dtype=LD)
        bounds=np.stack((np.nextafter(np.array(q[:,0]+low.diagonal()-1e-18,dtype=float),-np.inf),
                         np.nextafter(np.array(q[:,1]+high.diagonal()+1e-18,dtype=float),np.inf)),axis=1)
        form.append(dict(changeLower=low.tolist(),changeUpper=high.tolist(),rays=bounds.tolist()))
    # With full H1 tests this uses one supported scalar z_S+z_N and one
    # global raw-residual action for the physical potential.
    potential=LD('13281')*LD('1.220e-15')*np.sqrt(zh1)*UP+TINY
    results={}
    for rho in (4.79154174e-10,2.43e-10):
        price=np.array([geom2[rho,i] for i in (0,1)],dtype=LD)
        err=np.array([minusB[rho,i] for i in (0,1)],dtype=LD)
        results[str(rho)]=dict(geometryBeforeRawPotential=upper(price/norm),encodedRowArithmetic=upper(err/norm),
             trueGeometrySquared=upper((np.sqrt(price)+potential/np.sqrt(LD(rho)*(1-LD('2e-9'))))**2/norm))
    # On a zero-complement radial derivative test, angular and value terms
    # obey the Legendre bound separately per element. Convert full H1 for
    # the global weak-potential term using the larger of both element factors.
    # Test is globally supported: bounding its whole-H1 norm by the largest
    # Poincare factor over ALL original elements preserves the global multiplier.
    whole=LD('.061151')*max(np.diff(nodes))*UP
    ztoh=np.sqrt(1+(1+LD(1062)**2)*whole**2)*UP
    doc=dict(passive=vis,completeReservedComparison=reserved,passiveWithWitnessDebit=joint,retained=results,local=rootrows,normalizedTrial=form,
             zeroDerivativeGeometrySquared=upper((np.sqrt(zder)+ztoh*potential)**2/norm),
             zeroH1GeometrySquared=upper((np.sqrt(zeroH)+potential)**2/norm),
             sourceSHA=digest(raw),candidateSHA=CAND,orderedSHA=ORDER,scope='The two reference corrections, ordered retained differences, and actual corrected trial. The remaining inverse reaction and the finite phase/gauge rows require their separate prices.')
    out.mkdir(exist_ok=True,parents=True);p=out/'actual-root-correction-prices.json'
    p.write_text(json.dumps(doc,sort_keys=True,allow_nan=False)+'\n')
    display={k:v for k,v in doc.items() if k!='completeReservedComparison'}
    display['witnessDebitFits']=reserved['positive']
    print('R623_TRUE_CORRECTION',digest(p),json.dumps(display,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('base',type=Path);p.add_argument('out',type=Path)
    run(**vars(p.parse_args()))
