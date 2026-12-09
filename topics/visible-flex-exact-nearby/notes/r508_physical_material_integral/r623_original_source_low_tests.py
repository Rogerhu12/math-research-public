"""Original R607 low-source tests on the two R623 high-field corrections."""
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
import sys

import numpy as np

from r623_joint_material_reaction import RAYS, transpose_info
from r623_parameter_and_field_skew import dot, exact_matrix, get_json, sqrt_upper, upper


def one(base,name):
    p,=base.rglob(name)
    return p


def digest(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def array_file(base,name,sha):
    p=one(base,name)
    if digest(p)!=sha:
        raise ValueError(("unexpected physical array",name))
    return np.load(p,allow_pickle=False)


def run(base,out):
    native=get_json(base,"native-reference-and-pressure-defects.json",
                    "c9ccb179ce57cba118b7f2d6366263566b3d8eeb2db3abb4979daab6f42978bb")
    corners=get_json(base,"native-two-root-source-and-witness-corners.json",
                     "97cc91b99584e6c7713630771baf26412ca2f08cf9dd4fcbcb1a4d2b1467b3a5")
    six=get_json(base,"six-original-observations-on-the-shared-rays.json",
                 "ebe886c1cedb3d9cd82df94d036d184b3adc38a153de47bca87f19c0c356475e")
    scalar=get_json(base,"both-retained-and-zero-source-radii.json",
                    "84c59ceca6d0755d588f352234e42787479eb91d1191d6a1f73df62ce65f43c1")
    with array_file(base,"native-reference-defect-squares.npz",native["memberSHA"]) as n:
        energy=n["fieldComponentSquared"][:,[1,2,0],:2];nodes=n["nodes"]
    with array_file(base,"installed-weights.npz",
                    "3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231") as p:
        principal=p["principal"]
        if not np.array_equal(nodes,p["nodes"]):
            raise ValueError("different meridian")
    if energy.shape!=(4119,3,2) or principal.shape!=(4119,3) or np.min(energy)<0 or np.min(principal)<0:
        raise ValueError("incomplete unshifted material energy")
    matrices=list(map(exact_matrix,corners["corners"][str(Q("2.1e-6"))]["terminalCorners"]))
    z=np.zeros((3,2),dtype=np.longdouble)
    for k,side in enumerate(("south","north")):
        report=get_json(base,side+"-six-physical-actions.json",six["input"][k])
        z+=np.asarray(report["phaseEnergy"],dtype=np.longdouble)
    z*=np.longdouble("1.0000001")
    Z=Q("5.498117e-16")+Q("8.218105e-19")
    g=Q("2.241e-20")
    rho=Q("4.79154174e-10");N=Q("5.807254e-14")
    # Original R628 retained norm, independently of the enlarged R623 Young
    # allocation. Round its three diagonal components upwards for the test.
    w=(principal.astype(np.longdouble)/34+np.longdouble(str(float(rho))))*np.longdouble("1.0000001")
    PW=np.sqrt(np.sum(energy.astype(np.longdouble)*w[:,:,None],axis=(0,1)))*np.longdouble("1.0000001")
    roots=np.sqrt(z[0])*np.longdouble("1.0000001")
    # The original weight to the shared R623 weight ratio is <=1.0000001
    # on both directions by the complete 4119-cell phase-pair transfer.
    gamma=sqrt_upper((Q("1.0000001")*N)**2+306*Z*Z/Q(".0998"))
    prices=[]
    for i,(a,b) in enumerate(RAYS):
        rows=[d for d in scalar["rows"] if d["ray"]==i and abs(Q(d["rho"])-rho)<Q("1e-19")]
        if len(rows)!=1:
            raise ValueError("missing actual shared direction")
        debit=Q(rows[0]["scalarComparisonCharge"])*dot(RAYS[i],RAYS[i])/2
        pp=[tuple(map(Q,x)) for x in six["highMinusU"][i][:2]]
        ts,gauge=transpose_info(matrices,i,pp,debit)
        tfield=sqrt_upper(2*ts)*gamma
        tgauge=gauge*g
        low=N*Q(float(PW[i]))*Q("1.0000001")+Z*Q(float(roots[i]))*Q("1.0000001")
        prices.append(dict(Wtest=upper(Q(float(PW[i]))*Q("1.0000001")),
                       Zderivative=upper(Q(float(roots[i]))*Q("1.0000001")),transposeSquare=upper(ts),
                       gaugeTransfer=upper(gauge),inverseField=upper(tfield),inverseGauges=upper(tgauge),
                       explicitTest=upper(low),total=upper(low+tfield+tgauge)))
    # This is the actual H1 of the two original negative-band trials. Only
    # recombine norms by triangle; no sign information on a new action follows.
    fn=[]
    for side,h in (("south-to-north","825e8eafbe7ae2a9da66e69da5e06fb8aef3129acc1351c43505a09d790f096a"),
                   ("north-to-south","b13b69498d4ad3846fce5529056f8b978cea64b48c103a8fa652277c39e2c3f5")):
        with array_file(base,side+"-full-scalar-phase.npz",h) as p:
            e=p["fieldComponentSquares"]
            if e.shape!=(4119,3) or np.min(e)<0:
                raise ValueError("actual complete P7 path required")
            fn.append(np.sqrt(e.astype(np.longdouble).sum(axis=0))*np.longdouble("1.0000002"))
    out.mkdir(parents=True,exist_ok=True)
    report=dict(scope="R607 original four-border residual after the complete R628 comparison trial, on each raw unnormalized R623 direction. The two terms here are delta_r[U] and s J4^-1 delta_r; the actual high action N[H]-C[a] is separate. Both parts of the two physical gauges are included exactly once in the inverse term.",
                rays=[[str(a),str(b)] for a,b in RAYS],gamma=upper(gamma),rows=prices,
                negativeP7Norm=np.nextafter(np.asarray(fn,dtype=float),np.inf).tolist())
    p=out/"original-source-low-pairings.json"
    p.write_text(json.dumps(report,sort_keys=True,allow_nan=False)+"\n")
    print("R623_ORIGINAL_SOURCE_LOW",json.dumps(report,sort_keys=True),"sha256",digest(p),flush=True)


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
