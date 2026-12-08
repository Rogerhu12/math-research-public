"""Compose both witnessed R596 scalar comparisons and bound the three physical responses."""
import argparse
import json
import math
from fractions import Fraction as F
from pathlib import Path
import numpy as np

from material_terminal_load_budget import radial_file
from material_terminal_matched_endpoint import PhysicalSource, read_weight
from material_terminal_wave_energy import digest
from material_terminal_merge_backward import close, inertia, solve


def conditional(a, first):
    P=[row[:first] for row in a[:first]]
    Y=[row[first:] for row in a[:first]]
    D=solve(P,Y)
    return P,[[a[first+i][first+j]-sum(Y[k][i]*D[k][j] for k in range(first))
               for j in range(len(a)-first)] for i in range(len(a)-first)]


def shifted_room(eL,eU,extra):
    # First allocate both independent scaled metric loads, then the remaining
    # original-coordinate reconstruction charge. A source can reserve part of
    # the remaining field budget for its small unweighted measurement errors.
    left=F("1.3e-9")-F("3e-10")-F(eL)-extra
    right=F("1.003e-7")-F("9e-8")-F(eU)-extra
    sigma=F(((min(left,right)-F("3e-11"))*F(49,100)*10**15).__floor__(),10**15)
    if sigma<=0:raise ArithmeticError("directed field allowance exhausted")
    return sigma


def physical_budgets():
    # Both sets of published physical column prices, with conservative joint
    # Cauchy bounds on the two parameters and a sixteenth shared with a source.
    ans=[]
    for w0,w1,z0,z1,oldMu,newMu in (
            (".001839096","1.463023e-7",".00004815194","2.353897e-11","1e-9","3e-10"),
            (".002062864","1.442909e-7",".00004815199","2.353897e-11","1e-7","9e-8")):
        w0=F(w0)+F("1.6e-7")**2*(1/F(newMu)-1/F(oldMu))
        weak=(w0,F(w1));rad=(F(z0),F(z1))
        ans.append([F(17,16)*(4*x+18*y/F(".0998"))+F("1e-8") for x,y in zip(weak,rad)])
    b=[F(".025"),F(".000002"),F(".00000002"),F(".00000002")]
    if any(x>=v for row in ans for x,v in zip(row,b)):raise ValueError("physical port reserve")
    return b


def run(o):
    src=PhysicalSource(o.source_arrays,o.source_hashes,o.source_scale)
    if src.cols!=3:raise ValueError("three Bernstein sources required")
    rd=radial_file(o.radial)
    if digest(o.midpoint)!="7f5a394173eecb0a890d3274d69e83fc7491c33fc8bcc2f48122a373b3ce89a0":
        raise ValueError("different complementary radial energy")
    mid=read_weight(o.midpoint,b"MIDN0001",23,rd).reshape(-1,7,3)*1.125*(1+1e-9)
    widths=rd[:,1]-rd[:,0]
    radial_peak=0.
    for order in range(355):
        w2=(3*order)**2
        M=mid[:,:,0]+w2*(mid[:,:,1]+w2*mid[:,:,2])
        radial_peak=max(radial_peak,float(np.max(56*M[:,:2]/(widths[:,None]*(1+w2)))),
                        float(np.max(M[:,2:]*widths[:,None]*np.arange(3,12,2)/4)))
    if radial_peak>=1e12 or widths.min()<1e-7:raise ArithmeticError("radial reconstruction reserve")
    specL=dict(which=-1,scale=6,table="fcca04d56dea6bef5cc1e339709f36c147fc336091e7616230bdd19dbf64b0ff")
    specU=dict(which=1,scale=6,table="e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848")
    paths=sorted(o.folder.rglob("segment.npz"))
    L,G,nL,eL,pL=close(-1,paths,rd,o.slices,matched=(specL,src))
    H,_,nU,eU,pU=close(1,paths,rd,o.slices,matched=(specU,src))
    if not max(abs(G).flat)<.01:raise ArithmeticError("signed Gram accumulation scale")
    # The physical and source diagonals use both scalar graphs; KQ only occurs
    # in the lower graph. Physical cut loads are already in the joined graphs.
    li=[0,1,13,14,3,5,10,11,12];ui=[0,1,5,6,None,None,2,3,4]
    signs=[1,1,-1,-1,0,0,1,1,1]
    A=[[L[u][v]-(signs[i]*signs[j]*H[ui[i]][ui[j]]
          if ui[i] is not None and ui[j] is not None else 0)
          for j,v in enumerate(li)] for i,u in enumerate(li)]
    for i,(l,u) in enumerate(zip(li,ui)):
        A[i][i]-=F(float(pL[l]))+(F(float(pU[u])) if u is not None else 0)
    b=physical_budgets()
    for i in range(4):A[i][i]-=2*b[i]
    for i,j in enumerate((1,3),4):
        A[i][i]-=F("1e-10")
        for k,v in enumerate((1,3),4):A[i][k]-=F(6,35)*F(float(G[j,v]))
    scale=F(float(src.scale))
    for j in range(3):
        for i in range(2):
            g=2*F(float(src.gauges[i,j]))/scale
            A[6+j][2+i]+=g;A[2+i][6+j]+=g
    P,T=conditional(A,4)
    e=[F("5.73401e-7")/35,F("5.60167e-7")/35,F("5.47765e-7")/35]
    a,c,d=T[0][0],T[0][1],T[1][1]
    cmax=abs(c)+e[1]
    lo=(a-e[0])*(d-e[2])-cmax*cmax
    if min(a-e[0],d-e[2],lo)<=0:raise ArithmeticError("signed two-meridian margin")
    pneg=inertia(P)
    count=8773825+nL-nU+pneg-2
    if count!=8773827:raise ArithmeticError("matched complete inertia")
    cap=[[(d+e[2])/lo,cmax/lo],[cmax/lo,(a+e[0])/lo]]
    sigma=shifted_room(eL,eU,F(0))
    width=F(float(np.max(rd[:,1]-rd[:,0])))*(1+F("1e-12"))
    J2=1+(1+1062**2)*(width/11)**2
    if F(".09989084022195")-2*sigma*J2<=F(".0998"):raise ArithmeticError("shifted true complementary mass")
    print(json.dumps(dict(field="R596",completeNegative=count,scalarCounts=[nL,nU],
        physicalNegative=pneg,fieldCharges=[eL,eU],shiftedGap=str(sigma),inverseNorm=str(1/sigma),
        signedDiagonalLower=float(a-e[0])*(1-1e-12),signedDeterminantLower=float(lo)*(1-1e-12),
        stage="complete continuous material inverse")),flush=True)
    available=min(F("1.3e-9")-F("3e-10")-F(eL),F("1.003e-7")-F("9e-8")-F(eU))-F("3e-11")
    sr=available/2
    residual_sigma=shifted_room(eL,eU,sr)
    weighted=F("5.160925e-11")
    remain=[F("8.286502e-17"),F("4.169069e-18"),F("8.319772e-17")]
    zero=[F("2.021587e-15"),F("1.276904e-15"),F("2.023105e-15")]
    data=[]
    for j in range(3):
        v=[abs(T[i][2+j]) for i in (0,1)]
        doubled=T[2+j][2+j]-sum(v[i]*cap[i][k]*v[k] for i in (0,1) for k in (0,1))
        if doubled>=0:raise ArithmeticError("unexpected positive reference source Schur lower")
        base=-doubled*scale**2/2
        # These extra source prices apply only if the three measurement-error
        # columns are interpreted as their respective underlying continuous
        # reference functionals. The exactly encoded source has zero complement.
        err=(2*17*weighted**2+remain[j]**2/sr
             +18*17*zero[j]**2*J2/F(".0998"))*(1+F("1e-8"))
        data.append(dict(doubledSchurLower=float(doubled)*(1+1e-12),
            exactEncodedResponseNorm=math.sqrt(float(base/sigma))*(1+1e-12),
            referenceResponseWithMeasurementError=math.sqrt(float((base+err)/residual_sigma))*(1+1e-12)))
    print(json.dumps(dict(field="R596",fieldSize=8773825,radialPeak=radial_peak*(1+1e-9),lowerNegative=nL,upperNegative=nU,
        physicalNegative=pneg,completeNegative=count,
        signedDiagonalLower=float(a-e[0])*(1-1e-12),signedDeterminantLower=float(lo)*(1-1e-12),
        signedInverseAbsUpper=[[float(x)*(1+1e-12) for x in row] for row in cap],
        shiftedGap=str(sigma),inverseNorm=str(1/sigma),referenceSourceGap=str(residual_sigma),
        fieldCharges=[eL,eU],originalSourceScale=src.scale,referenceSource=data,
        quantity="encoded and measured signed R497 functionals under the actual R596 material inverse")),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--folder",type=Path,required=True);p.add_argument("--radial",type=Path,required=True)
    p.add_argument("--midpoint",type=Path,required=True)
    p.add_argument("--source-arrays",nargs=3,type=Path,required=True)
    p.add_argument("--source-hashes",nargs=3,required=True)
    p.add_argument("--source-scale",type=float,default=2.**-38)
    p.add_argument("--slices",type=int,default=5)
    run(p.parse_args())
