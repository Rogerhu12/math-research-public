"""Measure the original finite control and phase budget on a closed ray pair.

Both field sources are fully debited. A diagnostic can override their certified
radii to display the finite budget required at a proposed residual size.
"""
import argparse
import json
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

import r623_joint_material_reaction as joint
from r623_parameter_and_field_skew import dot, exact_matrix, get_json, interval, sqrt_upper, upper

Z=Q(0)
OBS='75b33a678791e50f21a09292166ef5e3dd74e0972ff73a8738af0f081f1b2236'
CAL='65c3e93578bd12cdbd861684167fdedf8a9f2e3abff0ba188ff6220bd078320c'
NAT='97cc91b99584e6c7713630771baf26412ca2f08cf9dd4fcbcb1a4d2b1467b3a5'
DUAL='f61a6030846a8fab3b681fe5fafeb6579a9d5c01aff0af2878714d498279bcb4'
RAW='632f48b7bbe35560818b76a4ab2a723dcaac8af4dd0effdb8f6763c154bec680'
TURN='f3fb9949c30fe00bfd786b88cd0762253170152ff9373a8d1750112ca5906334'


def block(a,idx):
    return [[a[i][j] for j in idx] for i in idx]


def box(c,r):
    return Q(c)-Q(r),Q(c)+Q(r)


def magnitude(x):
    return max(map(abs,x))


def abs_quad_upper(A,b):
    # This expression also covers every interior point when A is indefinite.
    m=[(a+c)/2 for a,c in b]
    r=[(c-a)/2 for a,c in b]
    return (joint.quad(A,m)+2*sum(x*abs(dot(row,m)) for x,row in zip(r,A))
            +sum(ri*rj*abs(a) for ri,row in zip(r,A) for rj,a in zip(r,row)))


def read_sources(path, response_name='two-turn-complete-material-responses.json', response_hash=TURN):
    obs=get_json(path,'actual-parameter-and-field-skew-readers.json',OBS)
    phase=get_json(path,'original-phase-trials-on-the-two-material-rays.json',CAL)
    nat=get_json(path,'native-two-root-source-and-witness-corners.json',NAT)
    dual=get_json(path,'complete-two-ray-material-skew.json',DUAL)
    raw=get_json(path,'physical-closed-scalar-posterior.json',RAW)
    turns=get_json(path,response_name,response_hash)
    slabs=list(map(exact_matrix,nat['corners'][str(Q('2.1e-6'))]['terminalCorners']))
    eye=[[Q(i==j) for j in range(4)] for i in range(4)]
    active=[joint.direct_ports(a,[[Z]*14 for i in range(4)],eye) for a in slabs]
    forms=list(map(exact_matrix,obs['exactRationalUpperForms']))
    for A,U in zip(active,forms,strict=True):
        if block(A,[2,3])!=block(U,[6,7]):
            raise ArithmeticError('different original gauge form')
    joint.OMEGA_LO=Q(dual['physicalPhaseMagnitudeLower'])
    return active,forms,raw,turns,phase,dual


def finite_ray(A,U,raw,row,phase,dual,i,key,override):
    v=joint.RAYS[i]; norm=dot(v,v); B=row['originalBorders']
    pt=[box(*e) for e in zip(B['pi']['center'],B['pi']['radius'])]
    gamma=[box(*e) for e in zip(B['gamma']['center'],B['gamma']['radius'])]
    direct=[box(B[k]['center'],B[k]['radius']) for k in ('compact','phase')]
    # The transpose uses P(H-Y), the skew uses P(H-X). A common zero-node
    # correction cancels in Y-X. X and Y can carry different parameters.
    pn=[]
    for j in range(2):
        low=list(map(Q,raw['lowPhysicalRows'][j]))
        err=list(map(Q,raw['lowPhysicalRadii'][j]))
        change=dot([a-b for a,b in zip(low[2:],low[:2])],v)
        radius=dot([a+b for a,b in zip(err[2:],err[:2])],list(map(abs,v)))
        pn.append(joint.add(pt[j],box(change,radius)))
    p0=[dot(list(map(Q,c[:2])),v) for c in raw['parameterCoordinates']]
    if override is None:
        gr2,gs2=[Q(a)*norm for a in row['charges']]
        nr,ns=[Q(vv[0]) for vv in row['ordinaryAndDerivative']]
    else:
        gr2=gs2=override**2
        nr=ns=override
    p_sign=1 if i==0 else -1
    bdiag=max(abs_quad_upper(a,[(min(p_sign*x,p_sign*y),max(p_sign*x,p_sign*y)) for x,y in pt]+gamma) for a in A)/norm
    k=row['trial'][i];bare=(Q(k) if i==0 else -Q(k))-(gr2+gs2)/(2*norm)-bdiag-Q('1e-12')
    normE=gr2/2+max(Z,max(abs_quad_upper(block(a,[2,3]),gamma) for a in A))
    transE=gs2/2+max(Z,max(abs_quad_upper(block(a,[0,1]),pt) for a in A))
    centers=[]
    ck=[]
    for u in U:
        for g in product(*gamma):
            m=[2*dot(row[6:8],g) for row in u[:4]]
            ck.append(m[1])
            for p in product(*pn):
                centers.append([p0[0]+m[0],p0[1]+m[1],m[2]-p[0],m[3]-p[1]])
    shape=(centers,2*sqrt_upper(normE),normE)
    dkap=max(map(abs,ck))+2*sqrt_upper(normE*max(u[1][1] for u in U))
    ggmax=max(max(a[i][i]+abs(a[2][3]) for i in (2,3)) for a in A)
    gc=max(sqrt_upper(sum(dot(a[i][:2],p)**2 for i in (2,3))) for a in A for p in product(*pt))
    gauge_multiplier=2*(gc+sqrt_upper(max(Z,ggmax)*transE))
    w=phase['weights'][key];d=dual['physicalDualWeights'][key]
    sQ=Q(d['adjointResidual']);sP=Q(d['pulseResidual'])
    qport,pport=joint.original_trial_ports(pt+gamma)
    cd=joint.add(direct[0],joint.neg(pport));pd=joint.add(direct[1],joint.neg(qport))
    cm=joint.add(cd,joint.symmetric(Q(w['calibratedPulseTrialWeighted'])*ns+Q(phase['pulseGaugeResidualUpper'])*gauge_multiplier))
    pm=joint.add(pd,joint.symmetric(Q(w['calibratedPhaseTrialWeighted'])*nr+Q(phase['phaseKappaResidualUpper'])*dkap))
    c=joint.add(cm,joint.symmetric(sP*sqrt_upper(2*transE)))
    ph=joint.add(pm,joint.symmetric(sQ*sqrt_upper(2*normE)))
    ratio=joint.sx_div(joint.mul(c,ph))
    floor=bare-(ratio[1] if i==0 else -ratio[0])/norm
    return dict(shape=shape,transposeSquare=transE,sigPulse=sP,sigPhase=sQ,centerPulse=cm,
                centerPhase=pm), (c,ph), (bare,floor,bdiag)


def calculate(inputs,rho,override):
    A,U,raw,turns,phase,dual=inputs
    shapes=[]; fh=[];fs=[]
    for i,ray in enumerate((4,9)):
        local=override[i] if isinstance(override,tuple) else override
        key=f'{rho}:2.1e-06:{ray}:0.9:0.065'
        d,f,v=finite_ray(A,U,raw,turns['rows'][key]['best'],phase,dual,i,key,local)
        shapes.append(d);fh.append(f);fs.append(v)
    norms=[dot(v,v) for v in joint.RAYS]; den=sqrt_upper(1/(norms[0]*norms[1]))
    k=joint.fourport(U,[d['shape'] for d in shapes],Q(phase['skewEllipsoidGain']))[0]
    (cp,fp),(cm,fm)=fh
    ph=joint.sx_div(joint.neg(joint.add(joint.mul(cp,fm),joint.neg(joint.mul(cm,fp)))))
    triangle=magnitude(joint.add(k,(ph[0]/2,ph[1]/2)))*den
    kk,detail=joint.joint_six(U,shapes,Q(phase['skewEllipsoidGain']),den)
    kraw=min(kk,triangle)
    pp,nn=[a[1] for a in fs]
    # Fractions above are exact for the enclosed binary inputs.
    down=lambda x:interval(x,x)[0]
    return dict(Gamma=None if override is None else str(override),pre=[down(a[0]) for a in fs],
                post=[down(pp),down(nn)],skew=upper(kraw),det=down(pp*nn-kraw**2) if min(pp,nn)>0 else None,
                active=[upper(a[2]) for a in fs],pulse=[upper(magnitude(c)) for c,p in fh],
                phase=[upper(magnitude(p)) for c,p in fh])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('directory',type=Path);p.add_argument('--gamma',nargs='*',default=[])
    p.add_argument('--responses',nargs=2,metavar=('NAME','SHA256'),default=('two-turn-complete-material-responses.json',TURN))
    args=p.parse_args();inputs=read_sources(args.directory,*args.responses)
    for rho in ('4.79154e-10','2.43e-10'):
        for fee in [None]+[tuple(map(Q,s.split(','))) if ',' in s else Q(s) for s in args.gamma]:
            print(rho,json.dumps(calculate(inputs,rho,fee),sort_keys=True),flush=True)
