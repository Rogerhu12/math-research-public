"""Evaluate the R618 phase and compact-control trials on R623's common normal and transpose residual."""
import hashlib
import json
import math
from fractions import Fraction as Q
from pathlib import Path
import sys

import numpy as np

from r623_parameter_and_field_skew import exact_matrix, get_json, interval, sqrt_upper, upper


TURNS = (("south",1216,4.67141821484573,"e5f68a866442b081f29af9bfefe2548fc904ca0d1988079b104aeb3b761f4221"),
         ("north",3159,6.23092033107630,"646b90d740e7c9e0cfdf3b58aec72effe4c71e3b3dade4d0b43d7452d1fd8ce9"))
RAYS = ((Q(33,64),Q(1)),(Q(1),Q(-5,8)))
PHASE = "7ecfc831ec643a20785ef4708ceeba6bcc0e27bad791c89b902999c705a07b6f"
TRACE = "eebeeaf75aeffc0d706b446adbc1dd158ac80c5b6ef31728b52e290216cb6f71"
PRINCIPAL = "3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231"
EXTRA = "1565cfd18968f640b66f16a3e8f6bfced380b670fb4d16260928bb5f0fa37bd3"
MU = Q("4.79154174e-10")
# These are one-sided certified norm bounds from R618 and its two real-label refinements.
Q_ADJUST = Q(".029194208")
P_ADJUST = (Q("3.358096e-11"),Q("1.002192e-11"))
Q_UNIT = Q("532.702421")
P_UNITS = (Q("31.433103"),Q("95.329815"))
INFLATE = Q("1.000002")


def member(folder, name, expected):
    files = list(folder.rglob(name))
    if len(files)!=1 or hashlib.sha256(files[0].read_bytes()).hexdigest()!=expected:
        raise ValueError(("different measurement",name))
    return files[0]


def rat(x):
    return Q(float(x))


def shapes(left, t, right):
    v = (2*t-left-right)/(right-left)
    pol = [Q(1),v]
    for i in range(2,7):
        pol.append(((2*i-1)*v*pol[-1]-(i-1)*pol[-2])/i)
    return [(1-v)/2,(1+v)/2]+[(pol[i]-pol[i-2])/(2*i-1) for i in range(2,7)]


def encoded_tests(base, nodes, energy, trace):
    # The center used by the native comparisons is a binary64 functional:
    # round each complete port first, then subtract it exactly as a dyadic.
    c = [[Q(0),Q(0)] for _ in RAYS]
    err = [[Q(0),Q(0)] for _ in RAYS]
    h2 = [Q(0),Q(0)]
    center_mass = (rat(math.nextafter(math.sqrt(.5),0))+rat(math.nextafter(math.sqrt(.5),1)))/2
    for side,cell,t,expected in TURNS:
        with np.load(member(base,side+"-continuous-turn-residuals.npz",expected),allow_pickle=False) as f:
            p,change=f["ports"],f["weakMomentChange"]
        if p.shape!=(355,2) or change.shape!=(7,355,2):
            raise ValueError(("turn arrays",side,p.shape,change.shape))
        a,b=map(rat,nodes[cell:cell+2]);h=b-a
        phi=shapes(a,rat(t),b)
        bubble = [Q(0),Q(0)]
        node = [Q(0),Q(0)]
        for j in range(355):
            mass=Q(1,2) if j else Q(1)
            sm=center_mass if j else Q(1)
            for k,shape in enumerate(phi):
                parts=[]
                for wave in range(2):
                    raw=shape*rat(p[j,wave])*sm
                    parts.append(rat(float(raw+rat(change[k,j,wave])))-rat(float(raw)))
                for n,w in enumerate(RAYS):
                    d=w[0]*parts[0]+w[1]*parts[1]
                    if k<2:
                        for z in range(2):
                            c[n][z]+=d*rat(trace[cell+k,j,z])
                        st=rat(nodes[cell+k+1])-rat(nodes[cell+k-1])
                        node[n]+=56*d*d/(st*mass*(1+9*j*j))
                    else:
                        bubble[n]+=h*(2*k-1)*d*d/(4*mass)
        for n in range(2):
            h2[n]+=node[n]+bubble[n]
            for z in range(2):
                err[n][z]+=INFLATE*sqrt_upper(bubble[n]*rat(energy[cell,0,z]))
    pc=sum(a*b for a,b in zip(P_ADJUST,P_UNITS,strict=True))
    result=[]
    for i in range(2):
        guards=[Q_ADJUST*Q_UNIT,pc]
        result.append(dict(
            encodedDifferenceOnCalibratedPhaseAdjoint=interval(c[i][0]-err[i][0]-guards[0]*sqrt_upper(h2[i]),
                                                            c[i][0]+err[i][0]+guards[0]*sqrt_upper(h2[i])),
            encodedDifferenceOnCalibratedPulse=interval(c[i][1]-err[i][1]-guards[1]*sqrt_upper(h2[i]),
                                                       c[i][1]+err[i][1]+guards[1]*sqrt_upper(h2[i])),
            encodedP6H1Dual=upper(sqrt_upper(h2[i]))))
    return result


def psd(a):
    rows = [row.copy() for row in a]
    for i in range(len(rows)):
        if rows[i][i] <= 0:
            return False
        for j in range(i+1,len(rows)):
            fac = rows[j][i]/rows[i][i]
            for k in range(i+1,len(rows)):
                rows[j][k] -= fac*rows[i][k]
    return True


def skew_factor(base):
    probe = get_json(base,"actual-parameter-and-field-skew-readers.json",
                     "75b33a678791e50f21a09292166ef5e3dd74e0972ff73a8738af0f081f1b2236")
    forms = [exact_matrix([r[:4] for r in a[:4]]) for a in probe["exactRationalUpperForms"]]
    # A positive diagonal enlargement also covers a singular upper corner.
    inflation=Q(0)
    while not all(psd([[v+(inflation if i==j else 0) for j,v in enumerate(row)]
                       for i,row in enumerate(a)]) for a in forms):
        inflation=Q(1,10**20) if not inflation else inflation*10
    for a in forms:
        for i in range(4):
            a[i][i]+=inflation
    # The ellipsoid is 2 sqrt(Gamma/2) times S^1/2. The norm of the skew
    # product is separately convex after squaring and extremizing the other
    # endpoint. A real 8 by 8 Schur test avoids any spectral rounding.
    ix=[2,3,0,1];sg=[1,1,-1,-1]
    def good(b):
        for a in forms:
            for c in forms:
                h = [[Q(0) for j in range(8)] for i in range(8)]
                for i in range(4):
                    for j in range(4):
                        h[i][j] = b*a[i][j]
                        h[i+4][j+4] = b*c[i][j]
                        x=sum(a[i][k]*sg[k]*c[ix[k]][j] for k in range(4))
                        h[i][j+4]=h[j+4][i]=x
                if not psd(h):
                    return False
        return True
    lo,hi=Q(0),Q(1)
    while not good(hi):
        hi*=2
    for _ in range(35):
        mid=(lo+hi)/2
        if good(mid):hi=mid
        else:lo=mid
    return hi,inflation


def main(base,out):
    with np.load(member(base,"phase-pair-prices.npz",PHASE),allow_pickle=False) as f:
        nodes,old,energy=f["nodes"],f["commonWeight"],f["energy"]
    trace=np.load(member(base,"trace-pair.npy",TRACE),mmap_mode="r",allow_pickle=False)
    with np.load(member(base,"installed-weights.npz",PRINCIPAL),allow_pickle=False) as f:
        principal=f["principal"]
        if not np.array_equal(nodes,f["nodes"]):raise ValueError("different 4119 physical cells")
    with np.load(member(base,"extra-physical-principal-weights.npz",EXTRA),allow_pickle=False) as f:
        keys,extra=f["key"].tolist(),f["extra"]
        if not np.array_equal(nodes,f["nodes"]):raise ValueError("different recovered weight mesh")
    if energy.shape!=(4119,3,2) or trace.shape!=(4120,355,2) or old.shape!=(4119,3):
        raise ValueError("incomplete original phase pair")
    if min(old.min(),energy.min(),principal.min(),extra.min())<0:
        raise ValueError("negative energy entry")
    encoded=encoded_tests(base,nodes,energy,trace)
    costs={}
    pc=sum(a*b for a,b in zip(P_ADJUST,P_UNITS,strict=True))
    for rho in (MU,Q("2.43e-10")):
        for r,direction in enumerate((4,9)):
            label="%g:%g:%d:%g:%g"%(float(rho),2.1e-6,direction,.90,.065)
            ex=extra[keys.index(label)]
            maxw=Q(0)
            ratio=Q(1)
            en=[Q(0),Q(0)]
            for i in range(4119):
                for k in range(3):
                    v=rat(principal[i,k])/(2*(1+1/Q(".90")))+rho
                    if k<2:v+=rat(ex[i,k])/4
                    wlo=v*Q(".999999");whi=v*Q("1.000001")
                    maxw=max(maxw,whi)
                    wold=max(rat(old[i,k]),rat(principal[i,k])/34+MU)*Q("1.000001")
                    ratio=max(ratio,wold/wlo)
                    for z in range(2):
                        en[z]+=whi*rat(energy[i,k,z])
            # Use the derivative-dual complementary form for the R618 phase pair.
            # The beta_z=.065 coefficient is below the former 306. If the
            # high-source complement is given as H1', J2 remains in its own debit.
            if 18*(1+1/Q(".065"))>=306:raise ArithmeticError("zero-node allocation")
            transfer=sqrt_upper(ratio)
            qnorm=INFLATE*sqrt_upper(en[0])+Q_ADJUST*Q_UNIT*sqrt_upper(maxw)
            pnorm=INFLATE*sqrt_upper(en[1])+pc*sqrt_upper(maxw)
            costs[label]=dict(directionIndex=r,weightMaximum=upper(maxw),
                oldToNewSquaredWeightRatio=upper(ratio),
                calibratedPhaseTrialWeighted=upper(qnorm),calibratedPulseTrialWeighted=upper(pnorm),
                phaseResidualDiagonalRoot=upper(Q("345.951078")*transfer),
                pulseResidualDiagonalRoot=upper(Q(".000003479143")*transfer))
    omega,enlargement=skew_factor(base)
    scalar = get_json(base,"both-retained-and-zero-source-radii.json",
                      "84c59ceca6d0755d588f352234e42787479eb91d1191d6a1f73df62ce65f43c1")
    tails = {}
    for rho in (MU,Q("2.43e-10")):
        ws=sorted((r for r in scalar["rows"] if abs(float(r["rho"])-float(rho))<1.e-19),key=lambda r:r["ray"])
        if [int(r["ray"]) for r in ws]!=[0,1]:raise ValueError("missing material ray budget")
        tails[str(rho)] = upper(omega*sqrt_upper(rat(ws[0]["scalarComparisonCharge"])*rat(ws[1]["scalarComparisonCharge"])))
    report=dict(upperFormDiagonalEnlargement=str(enlargement),skewEllipsoidGain=upper(omega),ordinaryAndZeroOnlySkew=tails,rays=[[str(x) for x in w] for w in RAYS],encoded=encoded,weights=costs,
          pulseFieldAndCoordinatesUpper=upper(Q(".000012361136")+pc),
          phaseFieldAndCoordinatesUpper=upper(Q("6.754583")+Q_ADJUST*Q_UNIT),
          phaseKappaResidualUpper=1.012397e-7,pulseGaugeResidualUpper=3.075e-18,
          absTruePhaseSchurLower=.0047141229,
          scope="Unnormalized encoded physical rays, both R618 original continuous trials, shared physical receipts. The remaining actual common high-field load and its six gauge, parameter and phase observations enter the final two-by-two reduction.")
    out.mkdir(parents=True,exist_ok=True)
    target=out/"original-phase-trials-on-the-two-material-rays.json"
    target.write_text(json.dumps(report,sort_keys=True,allow_nan=False)+"\n")
    print("R623_SKEW_PHASE_TRIALS",hashlib.sha256(target.read_bytes()).hexdigest(),json.dumps(report,sort_keys=True))


if __name__=="__main__":
    main(Path(sys.argv[1]),Path(sys.argv[2]))
