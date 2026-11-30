"""Read original FIVENEG rows, then check the true unrestricted five-column pivot."""
import argparse
import base64
import hashlib
import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from fourfold_codazzi_waist_receipt_arithmetic import Rat,canonical,check,lower,packet,records,sha,upper

LABELS=["u_sin4","v_cos4","u_sin8","v_cos8","v_mean"]
INDEX=[0,97,1,98,96]
LOG_SHA="7d124b14104cd3b53e99cdc375eef57bf9741679175e3b97647bf8896678059d"
FINAL_SHA="6ce5c1c081e77bafc89fcb0b15c7400818fe77902b17a70c560ceb39dc153118"
CHAIN="91192c34c79fc99b0b733ea18270dfd071572bbc64acb23059195c27bcb21cf4"

def flhex(values):
    return [F(float.fromhex(x)) for x in values]

def receive(path):
    rootlo,roothi=F(1191984371497,5000000000000),F(2383968743003,10000000000000)
    cut=roothi-F(1,200)
    left=roothi
    nroot=nstrict=nchecks=0
    running={name:[F(0)]*5 for name in ("root","strict")}
    digest=bytes(32)
    source=terminal=state=None
    for kind,line in records(path,b"FIVE",LOG_SHA):
        d=json.loads(line)
        if kind.endswith("RULES"):
            check(sha(canonical(d["whole_blobs"]))=="49b3a51dd6eb87c277948ab1669cc5921d34a602430ebd9e3e0508311dc7d4a4","governing blobs")
            nchecks+=1
        elif kind.endswith("INPUT"):
            check(source is None and d["negative_cells"]==3073 and d["labels"]==LABELS and d["root_coordinates"]==INDEX,"one original input")
            check(d["source_sha256"]=="bd7caf54ae1b6ed219fa5e6dba6b5629005ae64ece1e3e4ca7b39e0394819e8a" and
                  sha(canonical(d["184_32"]))=="d502624e27842364f76b7aa1a6922b2e2f9b7598c2464bc4bb379de4f08bbfdc","scientific source and admitted inputs")
            source=d
        elif kind.endswith("COMPLETE_ROW"):
            raw=packet(d["full"])
            r=json.loads(raw)
            check(canonical(r)==raw and r["ordinal"]==d["ordinal"]==1+nroot+nstrict,"canonical ordered row")
            digest=hashlib.sha256(digest+hashlib.sha256(raw).digest()).digest()
            check(digest.hex()==d["chain"],"ordered row digest")
            a,b=map(F,r["cell"][2:])
            check(0<=a<b==left and (a>=cut or b<=cut),"both closed windows")
            left=a
            window="root" if a>=cut else "strict"
            nroot+=int(a>=cut)
            nstrict+=int(a<cut)
            check(r["window"]==window,"original window")
            charge=flhex(r["individual_L1_upper"])
            check(len(charge)==5 and min(charge)>=0,"five complete costs")
            for name in running:
                v=flhex(r[name+"_prefix"])
                check(len(v)==5,"whole sum")
                if name==window:
                    check(all(x+y<=z for x,y,z in zip(running[name],charge,v)),"outward accumulation")
                else:
                    check(v==running[name],"other window")
                running[name]=v
            state=base64.b64decode(r["left_193x5_f64le_base64"],validate=True)
            w=np.frombuffer(state,dtype="<f8").reshape(193,5)
            check(np.isfinite(w).all(),"finite complete trial")
            if a>=rootlo:
                check(np.array_equal(w[INDEX],np.eye(5)) and np.count_nonzero(w)==5,"exact uncertain root")
        elif kind.endswith("TERMINAL"):
            check(terminal is None,"unique terminal")
            terminal=d["actual"]
            check(sha(canonical(terminal))==d["actual_sha256"]==FINAL_SHA,"complete original terminal")
    check(nchecks==5 and source and terminal and left==0 and (nroot,nstrict)==(269,2804),"complete original execution")
    check(terminal["complete"] and terminal["all_closed_cells"]==3073 and terminal["source_order"]==LABELS and terminal["chain"]==digest.hex()==CHAIN,"complete terminal identities")
    check(packet(terminal["signed_waist_193x5_f64le"])==state,"last full raw state")
    e=flhex(terminal["full_infinite_raw_waist_radius"])
    check(len(e)==5 and all(F("8.22")*(x+F("6.531704")*y)<=v for x,y,v in zip(running["strict"],running["root"],e)),"strict and root receivers")
    for key,fac in {"x":".251","x_high":".025","Theta":".456","TinvTheta":".457","each_mean":".681"}.items():
        check(all(F(fac)*v<=u for v,u in zip(e,flhex(terminal["x_Theta_TinvTheta_each_physical_mean"][key]))),"complete genuine conversion")
    density=terminal["same_signed_old_circle_density_centres"]
    check(len(packet(density["centre_intervals"]))==193*5*2*2*8,"both signed old-circle fields and means")
    qlo,qhi=flhex(density["q"])
    nlo,nhi=flhex(density["ng"])
    check(2*qhi*F(".73524916")**2<nlo*nlo and nhi*nhi<2*qlo*F(".73524954")**2,"true physical waist scale")
    minor=terminal["actual_same_root_to_waist_five_coordinate_minor"]
    check(minor["passed"] and float.fromhex(minor["true_five_minor_sigma_lower"])>.3948791,"original certified five minor")
    B=np.frombuffer(packet(minor["inverse_proposal_f64le"]),dtype="<f8").reshape(5,5)
    return w,e,B

def prove(w,e,B):
    noise=F(".00000192")
    check(sum(x*x for x in e)<noise**2,"whole error")
    M=Rat.from_array(w[INDEX])
    W=Rat.from_array(w)
    QW=Rat.from_array(np.delete(w,INDEX,axis=0))
    lower(M,".67071783")
    lower(W,".67084310")
    check(F(".67071783")-noise>F(".6707159") and F(".67084310")-noise>F(".6708411"),"true lower margins")
    det=0
    for p in itertools.permutations(range(5)):
        sign=(-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))
        det+=sign*math.prod(M.a[i,p[i]] for i in range(5))
    check(F(".77903518")<F(det,M.d**5)<F(".77903520"),"exact determinant orientation")
    L=QW@Rat.from_array(B)
    upper(L,".072025")
    (QW-L@M).frobenius_upper("1e-14")
    check(1+F(".072025")**2<F("1.002591")**2 and (F("1e-14")+F("1.002591")*noise)/F(".6707159")<F(".000002871"),"actual graph comparison")
    check(F(".072025")+F(".000002871")<F(".072028") and 1+F(".072028")**2<F("1.002591")**2,"elimination norm")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("log",type=Path)
    prove(*receive(p.parse_args().log))
    print("FIVENEG full receipt, true five-column graph and true waist scalar verified.")
