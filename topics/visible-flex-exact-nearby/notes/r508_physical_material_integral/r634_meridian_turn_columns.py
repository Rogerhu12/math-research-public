"""Verify the stored R611 center and retain the two measured phase/pulse turn reads."""

import argparse
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np


CENTER = '5876d560da7e4c0c1c876dc0b448f57e0a8745a661fa58024b2ad0b55db89d48'
MEET = 'f0e07598aaa2824b9528e815cfe6b061247833dd23fc1ada7ae7488b447f66c9'
NODE = '83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'
PAIR = 'eebeeaf75aeffc0d706b446adbc1dd158ac80c5b6ef31728b52e290216cb6f71'
N = 355
Q = 1 << 42
# These are outward integer prices for the seven original shapes throughout
# each whole true turning interval. The material trace variables are raw cos.
SHAPES = [
    [[753508326146236,753508326581173],[246491673418827,246491673853764],
     [-371467057363484,-371467056493610],[188339983367477,188339984237351],
     [-26497621405593,-26497620535719],[-56527364830208,-56527363960334],
     [56239282675180,56239283545054]],
    [[378300309319586,378300313139197],[621699686860803,621699690680414],
     [-470378375325884,-470378367686664],[-114489806653088,-114489799013869],
     [82761155626352,82761163265572],[73997537885013,73997545524232],
     [-14364150156863,-14364142517643]]
]


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def find(root, name, sha=None):
    found = [p for p in root.rglob(name) if sha is None or digest(p) == sha]
    if len(found) != 1:
        raise ValueError((root,name,sha,len(found)))
    return found[0]


def ints(a):
    """Nearest lattice point to each exact binary64 input."""
    if not np.isfinite(a).all() or np.max(abs(a)) >= 2**18:
        raise ValueError('unsafe integer cast')
    return np.rint(np.ldexp(a,42)).astype(np.int64)


def split(a):
    # Each exact n-term product of two 13-bit-digit matrices uses <2^35.
    sg = np.sign(a)
    u = abs(a)
    parts = []
    while np.any(u):
        parts.append(((u % 8192)*sg).astype(np.float64))
        u //= 8192
    return parts


def product(a, b):
    left,right=split(a),split(b)
    c = np.zeros((a.shape[0],b.shape[1]),dtype=object)
    for i, u in enumerate(left):
        for j, v in enumerate(right):
            pij = u @ v
            if np.max(abs(pij)) >= 2**48 or not np.equal(pij,np.rint(pij)).all():
                raise ValueError('nonintegral digit product')
            c += pij.astype(np.int64).astype(object)*(8192**(i+j))
    return c


def norms(q):
    q=abs(q.astype(object))
    return int(q.sum(axis=0).max()),int(q.sum(axis=1).max())


def qvalue(frac):
    y=float(frac)
    return math.nextafter(y,math.inf) if Fraction(y)<frac else y


def square_root_up(x, digits=120):
    scale=1<<digits
    return Fraction(math.isqrt((x.numerator*scale**2)//x.denominator)+1,scale)


def svd_certificate(center):
    n=len(center)
    scaling=1<<50
    def scaled(a):
        if np.max(abs(a))>=1024 or not np.isfinite(a).all():
            raise ValueError('SVD witness outside the integer grid')
        return np.rint(a*scaling).astype(np.int64)
    u,s,vt=np.linalg.svd(center,full_matrices=False)
    ui,di,vi=map(scaled,(u,s,vt))
    ci=scaled(center)
    ident=np.eye(n,dtype=object)*scaling**2
    ug=product(ui.T,ui)-ident
    vg=product(vi,vi.T)-ident
    h=product(ui.T,ci)-di.astype(object)[:,None]*vi.astype(object)
    uc=square_root_up(Fraction(max(norms(ug)),scaling**2)+1)
    ve=Fraction(max(norms(vg)),scaling**2)
    # sqrt(1-ve) >= 1-ve. U and V denote the exact rounded witnesses.
    er=square_root_up(Fraction(math.prod(norms(h)),scaling**4))
    er+=uc*Fraction(n,2*scaling)
    low=(Fraction(min(int(x) for x in di),scaling)*(1-ve)-er)/uc
    if not low>0:raise ValueError('nonpositive reference singular gate')
    return low


def model_panel(center, bounds, record):
    wlo=Fraction(707106781186547524,10**18)
    whi=Fraction(707106781186547525,10**18)
    if not wlo*wlo < Fraction(1,2)<whi*whi:
        raise ValueError('cosine conversion')
    values=[]
    errors=[]
    for at,col,extra in ((0,1,'directPhysicalCoordinates'),(1,0,'gaugeAdjoint')):
        coeff=[];esq=Fraction(0)
        for j,(l,r) in enumerate(bounds[at,:,col]):
            w=(wlo,whi) if j else (Fraction(1),Fraction(1))
            vs=[-Fraction(float(x))*ww for x in (l,r) for ww in w]
            a,b=min(vs),max(vs)
            c=float((a+b)/2)
            esq+=max(Fraction(c)-a,b-Fraction(c))**2
            coeff.append(c)
        coeff.extend([-v for v in record[extra]]+[1.])
        values.append(np.array(coeff,dtype=np.float64));errors.append(square_root_up(esq))
    u,v=values
    eu,ev=errors
    un=square_root_up(sum((Fraction(float(x))**2 for x in u),Fraction()))
    vn=square_root_up(sum((Fraction(float(x))**2 for x in v),Fraction()))
    ss=float(record['trialPhasePivot']);pivot=abs(Fraction(ss))
    if pivot<Fraction(1,1000) or un>2 or vn>2 or np.max(abs(center))>128:
        raise ValueError('reference rank-one size')
    a=np.outer(u,v)/ss
    a[:-1,:-1]+=center
    # Three binary64 operations, normal or subnormal. The deliberately wide
    # last term bounds the entrywise perturbation in the induced two-norm.
    error=(eu*vn+ev*un+eu*ev)/pivot + Fraction(1,10**10)
    l4=svd_certificate(center)
    l5=svd_certificate(a)-error
    if not l5>0:raise ValueError('rank-one reference panel lacks a gap')
    return dict(referenceFourGapLower=-qvalue(-l4),referenceFiveGapLower=-qvalue(-l5),
                referenceFiveInverseUpper=qvalue(1/l5),uniformMatrixRadius=qvalue(error),
                trueRootPulseCenterRadius=qvalue(eu),trueRootPhaseCenterRadius=qvalue(ev),
                signedReferencePhasePivot=ss,physicalColumnTwoNorm=qvalue(un),
                gaugeRowTwoNorm=qvalue(vn))


def center_certificate(center):
    if center.shape != (357,357):
        raise ValueError(center.shape)
    # The rounded preconditioner is only a witness: multiply it back against
    # the exact stored center with an integer product and a full rounding term.
    ca=ints(center)
    cb=ints(np.linalg.solve(center,np.eye(357)))
    residual=np.eye(357,dtype=object)*(Q*Q)-product(cb,ca)
    r1,ri=norms(residual)
    b1,bi=norms(cb)
    error1=Fraction(2*r1+357*b1,2*Q**2)
    errori=Fraction(2*ri+357*bi,2*Q**2)
    eta_sq=error1*errori
    if eta_sq >= Fraction(1,10**8):
        raise ValueError('failed model backward error')
    eta=Fraction(math.isqrt((eta_sq.numerator<<200)//eta_sq.denominator)+1,1<<100)
    witness_sq=Fraction(b1*bi,Q*Q)
    inv_sq=witness_sq/(1-eta)**2
    inv=Fraction(math.isqrt((inv_sq.numerator<<200)//inv_sq.denominator)+1,1<<100)
    return dict(preconditionerScale=Q,leftErrorOne=qvalue(error1),
                leftErrorInfinity=qvalue(errori),leftErrorTwo=qvalue(eta),
                inverseTwoUpper=qvalue(inv),referenceSHA=CENTER)


def load_pair(root, pair, e, side):
    p=find(root,'part.json')
    rec=json.loads(p.read_text())
    if rec['traceSHA']!=PAIR or rec['columns']!=['adjoint phase','positive pulse']:
        raise ValueError('wrong phase or pulse trial')
    a=np.load(find(root,'interiors.npy',rec['interiorSHA']),allow_pickle=False)
    if a.shape!=(rec['end']-rec['first'],5,N,2) or not rec['first']<=e<rec['end']:
        raise ValueError('different original bubble span')
    allx=np.concatenate((pair[e:e+2],a[e-rec['first']]),axis=0)
    if not np.isfinite(allx).all():raise ValueError('nonfinite trial')
    result=np.zeros((N,2,2))
    for j in range(N):
        for k in range(2):
            lo=hi=Fraction()
            for shape,c in zip(SHAPES[side],allx[:,j,k]):
                c=Fraction(float(c))
                products=[c*Fraction(int(v),10**15) for v in shape]
                lo+=min(products);hi+=max(products)
            result[j,k]=(-qvalue(-lo),qvalue(hi))
    return result,dict(cell=e,bubbleSHA=rec['interiorSHA'],first=rec['first'],end=rec['end'])


def main():
    p=argparse.ArgumentParser()
    for name in ('matrix','pair','south','north','out'):
        p.add_argument('--'+name,required=True,type=Path)
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    center=np.load(find(a.matrix,'center.npy',CENTER),allow_pickle=False)
    meet=find(a.matrix,'meet.npz',MEET)
    pair=np.load(find(a.pair,'trace-pair.npy',PAIR),allow_pickle=False)
    mesh=np.load(find(a.pair,'nodes.npy',NODE),allow_pickle=False)
    if pair.shape!=(4120,N,2) or mesh.shape!=(4120,):
        raise ValueError((pair.shape,mesh.shape))
    rec=json.loads(find(a.pair,"two-sided.json").read_text())
    rep=center_certificate(center)
    reads=[]
    parts=[]
    for i,(data,e) in enumerate(((a.south,1216),(a.north,3159))):
        trx,pr=load_pair(data,pair,e,i)
        reads.append(trx);parts.append(pr)
    # Scalar coordinates are the stored two parameter and two gauge multipliers.
    pulses=np.asarray(rec['directPhysicalCoordinates'],dtype='<f8')
    adjoints=np.asarray(rec['gaugeAdjoint'],dtype='<f8')
    if pulses.shape!=(2,) or adjoints.shape!=(2,):raise ValueError('unexpected physical borders')
    # The two true turns have at least one full material unit on each side.
    # This supplies the uniform G_j(e,e)<.657/sqrt(1+9j^2) trace charge.
    if not all(mesh[e]-mesh[0]>1 and mesh[-1]-mesh[e+1]>1 for e in (1216,3159)):
        raise ValueError('turn covariance requires disjoint left and right intervals')
    out=a.out/'reference-turn-intervals.npz'
    np.savez(out,rawCosineBounds=np.array(reads),cell=np.array([1216,3159]),
             positivePulseParameters=pulses,adjointPhaseGauges=adjoints)
    report=dict(centerCertificate=rep,mesh=NODE,pairedNodalValues=PAIR,
                meetSHA=digest(meet),parts=parts,rawCosineBoundsSHA=digest(out),
                pulseCoordinates=pulses.tolist(),phaseGauges=adjoints.tolist(),
                jointRankOne=model_panel(center,np.array(reads),rec),
                trueFieldRadiusAboutUncalibratedTrial=dict(pulse=.034791436,phase=3459537),
                covariance='H1 norm; one turn orthonormal cos: diagonal .657/sqrt(1+9j^2) and 1 for each scalar',
                order='south,north / raw cos j / uncalibrated adjoint phase,positive pulse / lower,upper',
                scope='R497 P6 signed reference and independent R633 continuum trace ellipsoids; whole C4 model error and phase pivot not replaced')
    (a.out/'reference-turn-intervals.json').write_text(json.dumps(report,sort_keys=True)+'\n')
    print('R634_REFERENCE_TURN_INTERVALS',json.dumps(report,sort_keys=True),flush=True)


if __name__=='__main__':
    main()
