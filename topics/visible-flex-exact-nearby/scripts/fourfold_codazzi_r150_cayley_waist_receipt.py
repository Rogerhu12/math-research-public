"""Read the original 128-column proposal and check the finite Schur thresholds."""
import argparse
import base64
import gzip
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from fourfold_codazzi_waist_receipt_arithmetic import Rat,canonical,check,identity,lower,records,sha,upper

LOG_SHA="00c4068ff226a8995d83f4bc13f34541e488887ab8ecb53966ae6366450ab114"
ACTUAL_SHA="113133afe041acd3abdde5a333614ab2697646ce085b87e9160089294f30300d"
CAP=128

def receive(path):
    positive=set(range(0,4656,32))|{4655}
    negative=set(range(0,3074,32))|{3073}
    roles={"positive_chart":(positive,(129,128)),
           "positive_forward_panel_link":(positive-{4655},(128,128)),
           "positive_state":(positive,(257,128)),"root_lower":({0},(257,128)),
           "root_upper":({0},(257,128)),"negative_state":(negative,(257,128)),
           "low_raw_proposed_left_inverse":({0},(96,96))}
    needed={("root_lower",0),("root_upper",0),("positive_state",0),("negative_state",0),
            ("negative_state",3073),("low_raw_proposed_left_inverse",0)}
    done,saved={},{}
    descriptors,reverse=hashlib.sha256(),hashlib.sha256()
    pending=terminal=source=None
    nchecks=panels=rawsize=0
    right=4655
    reverse_done=False
    for kind,line in records(path,b"CAYLEY",LOG_SHA):
        if kind.endswith("ARRAY_CHUNK"):
            role,idx,order,num,data=line.split(b" ",4)
            check(pending==(role.decode(),int(idx)) and int(num)==chunks and int(order)==len(parts),"ordered whole array")
            parts.append(data)
            if len(parts)==chunks:
                gz=base64.b64decode(b"".join(parts),validate=True)
                check(len(gz)==rec["gzip_bytes"] and sha(gz)==rec["gzip_sha256"],"compressed array")
                raw=gzip.decompress(gz)
                check(len(raw)==rec["bytes"] and sha(raw)==rec["raw_sha256"],"uncompressed array")
                array=np.frombuffer(raw,dtype="<f8").reshape(rec["shape"])
                check(np.isfinite(array).all(),"finite coordinates")
                done[pending]=rec["raw_sha256"]
                rawsize+=len(raw)
                if pending in needed:
                    saved[pending]=array
                pending=None
            continue
        d=json.loads(line)
        if kind.endswith("RULES"):
            check(sha(canonical(d["whole_blobs"]))=="7b45cba35e1a2aab9dc6d4077bdf171569212cc88fd5743fed61779d7bda3080","governing blobs")
            nchecks+=1
            continue
        check(pending is None,"array complete before scientific record")
        if kind.endswith("INPUT"):
            check(source is None and d["source_sha256"]=="cb8e3e5e30658f45a147db0ff825f3fc81b04bf45507d191607d548d48b4e569" and
                  sha(canonical(d["original_184_32"]))=="d502624e27842364f76b7aa1a6922b2e2f9b7598c2464bc4bb379de4f08bbfdc","whole source and inputs")
            check((d["pos_strict"],d["negative_including_shared_bracket"],d["indices"])==(4655,3073,128)
                  and d["plan_sha256"]=="1d5b40e32b82f1db5e82a6a66c15b7dc9eb4f43a335c61e7ff27a5101300711f","original cover")
            source=d
        elif kind.endswith("ARRAY_HEADER"):
            rec=d.copy()
            chunks=rec.pop("chunks")
            role,idx=rec["role"],rec["index"]
            ids,shape=roles[role]
            pending=(role,idx)
            check(pending not in done and idx in ids and tuple(rec["shape"])==shape and chunks>0 and rec["bytes"]==np.prod(shape)*8,"complete descriptor")
            descriptors.update(canonical(rec))
            parts=[]
        elif kind.endswith("REVERSE_PANEL"):
            val=d.copy()
            prefix=val.pop("prefix_sha256")
            i,j=val["left"],val["right"]
            check(j==right and i==val["complete_saved_from"]==32*((j-1)//32) and val["original_positive_pieces"]==4655,"reverse panel order")
            check(val["chart_sha256"]==done["positive_chart",i] and val["panel_link_sha256"]==done["positive_forward_panel_link",i],"two original arrays")
            reverse.update(canonical(val))
            check(prefix==reverse.hexdigest(),"reverse panel hash")
            panels+=1
            right=i
        elif kind.endswith("REVERSE_COMPLETE"):
            check(right==0 and panels==146 and d=={"panels":146,"cells":4655,"full_prefix_sha256":reverse.hexdigest()},"whole reverse sweep")
            reverse_done=True
        elif kind.endswith("PROPOSAL_TERMINAL"):
            check(terminal is None,"unique canonical terminal")
            terminal=d["actual"]
            check(sha(canonical(terminal))==d["actual_sha256"]==ACTUAL_SHA,"original terminal")
            check(terminal["whole_header_chain"]==descriptors.hexdigest()=="30e140cfde9a5ba7ee889cde4408e89f80435938bd43647d3b5166a9e193ef6d"
                  and terminal["group_count"]==len(done)==541 and terminal["positive_breaks"]==sorted(positive)
                  and terminal["negative_breaks"]==sorted(negative),"complete groups and anchor breaks")
            check(terminal["complete_input_only"] and terminal["proposed_left_inverse_stored"]
                  and not terminal["actual_finite_inverse_proved"] and not terminal["original_full_high_gate_proved"],"scope")
    check(source and terminal and nchecks==2 and reverse_done and pending is None and rawsize==103630848,"full original proposal")
    check(set(done)=={(r,i) for r,(ids,_) in roles.items() for i in ids},"complete arrays")
    lo,hi=saved["root_lower",0],saved["root_upper",0]
    r=saved["positive_state",0]
    check((lo<=hi).all() and np.array_equal(.5*(lo+hi),r) and np.array_equal(r,saved["negative_state",0])
          and np.array_equal(r[129:225],np.eye(128)[:96]),"same original nominal root")
    for j in range(97,129):
        for k in range(128):
            t=int(k==j-1)
            vv=F(lo[128+j,k])-t
            check(lo[128+j,k]==hi[128+j,k] and (4*j)*F(lo[j-1,k])**3<=vv**3<=(4*j)*F(hi[j-1,k])**3,
                  "exact non-dyadic true root enclosure")
    return saved["negative_state",3073],saved["low_raw_proposed_left_inverse",0]

def prove(waist,inv):
    W=Rat.from_array(np.array([[-F(v)/(4*(j+1)) for v in row] for j,row in enumerate(waist[:128])],dtype=object))
    A,B,C,D=W[:96,:96],W[:96,96:],W[96:,:96],W[96:,96:]
    I,J=identity(1,96),Rat.from_array(inv)
    lower(A,".0000969232")
    lower(D,".0000181355")
    lower(W,".0000168085")
    (I-J@A).frobenius_upper("1e-13")
    J.frobenius_upper("15940")
    B.frobenius_upper(".000519")
    X=Rat.from_array(np.linalg.solve(D.numeric(),C.numeric()))
    (D@X-C).frobenius_upper("3e-17")
    S0=A-B@X
    lower(S0,".00013648316")
    ds=F(".000519")*F("3e-17")/F(".0000181355")
    check(ds<F("9e-16") and F(".00013648316")-ds>F(".00013648315"),"exact trial Schur lower")
    Q0=I-J@S0
    v=Rat.from_array(np.linalg.svd(Q0.numeric(),full_matrices=False)[2][0][:,None])
    check((Q0@v).frob2()>F("22.9987")**2*v.frob2() and F("22.9987")-F("15940")*ds>F("22.9986"),"true old preconditioner defect for the reduced proposal")
    upper(X,"12.267")
    Z=Rat.from_array(np.linalg.solve(D.numeric().T,B.numeric().T).T)
    (Z@D-B).frobenius_upper("3e-17")
    upper(Z.T,"1.588")
    check(F("12.267")+F("3e-17")/F(".0000181355")<F("12.268")
          and F("1.588")+F("3e-17")/F(".0000181355")<F("1.589"),"crossing transfers")
    eps=F(".000003")
    error=eps*(1+F("12.268"))*(1+F("1.589"))*(1+eps/(F(".0000181355")-eps))
    check(F(".00013648315")-error>F(".00001300"),"sharper structured gate")
    check(F(".0000168085")-2*F(".000008")>=F(".0000008085"),"joint gate")
    check(F(".73524916")*F(".00013648315")>F(".00010034912"),"physical odd primitive scaling")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("log",type=Path)
    prove(*receive(p.parse_args().log))
    print("Complete rational trial, both signed crosses, frame scaling and perturbation thresholds verified.")
