"""Read all dense signed physical vertices and cell charges; certify smaller spectral changes of the 128 centre."""
from fractions import Fraction as F
from pathlib import Path
import argparse,base64,gzip,hashlib,json,os,re
import numpy as np
import fourfold_codazzi_cayley_volume_log_receipt as v
import fourfold_codazzi_cayley_anchor_first_volume as donor
import fourfold_codazzi_r150_cayley_cap_log_receipt as cap
import fourfold_codazzi_waist_receipt_arithmetic as ar
ROWS=385
N=128
S=1<<128
B=ROWS*N*8
LAB=("whole","primitive","mean","low1_64","mid65_96","aux97_128","new129_192","leak193")
def group(col):
    return [v.up(sum(x*x for x in col[:96])),v.up(sum(x*x for x in col[96:]))]
def unscaled(raw,dim):
    a=np.frombuffer(raw,dtype="<f8").reshape(dim,128)[:128,:]
    return ar.Rat.from_array(np.array([[-F(x)/(4*(j+1)) for x in z] for j,z in enumerate(a)],dtype=object))
def sharp(A):
    frob=v.up(A.frob2())
    if not frob:return F(0)
    sv=F(float(np.linalg.svd(A.numeric(),compute_uv=False)[0]))
    for radius in (F("1.0001"),F("1.01"),F("1.125")):
        n=-((-sv*radius*10**16).__floor__())
        q=F(n,10**16)
        if q>=frob:return frob
        try:ar.upper(A,q);return q
        except (ValueError,np.linalg.LinAlgError):pass
    return frob
def main():
    p=argparse.ArgumentParser();p.add_argument("manifest",type=Path);cfg=json.loads(p.parse_args().manifest.read_bytes())
    v.need(os.environ.get("GITHUB_REPOSITORY")==v.REPO and os.environ.get("GITHUB_RUN_ATTEMPT")=="1","authorized first readout")
    run=cfg["run"];job=cfg["job"];rm=v.meta("/actions/runs/"+str(run));jm=v.meta("/actions/jobs/"+str(job))
    v.need(rm["run_attempt"]==1 and rm["conclusion"]=="success" and rm["head_sha"]==cfg["event"] and jm["run_id"]==run and jm["conclusion"]=="success","actual successful new science")
    orig=donor.get_anchors(cap,{3040,3072,3073},"negative");z=bytes(64*128*8);pivot=128*128*8
    start=orig[3040][:pivot]+z+orig[3040][pivot:]+z
    pattern=re.compile(rb"^(?:\xef\xbb\xbf)?[0-9T:.\-]+Z R150_DENSE192_(STATE_HEADER|STATE_CHUNK|INPUT|ROW|TERMINAL) (.+?)\r?\n?$")
    h=hashlib.sha256();chain=hashlib.sha256();size=0;i=3040
    last=ci=head=held=after=terminal=doc=actual_sha=None
    done={};branches={k:[F(0)]*128 for k in LAB};lows={k:[F(0)]*128 for k in LAB};fees=[F(0)]*128
    with v.req("/actions/jobs/"+str(job)+"/logs") as stream:
        for line in stream:
            h.update(line);size+=len(line);m=pattern.match(line)
            if not m:continue
            name,d=m.groups()
            if name==b"STATE_HEADER":
                v.need(head is None,"previous full state was received")
                head=json.loads(d);n=head.pop("chunks");chunks=[]
                key=head["role"],head["ordinal"]
                v.need(key not in done and (key==("initial_192",3040) or key==("seven_new_vertices",i+1) or key==("whole_waist_192",3073)),"unique expected state")
            elif name==b"STATE_CHUNK":
                role,o,k,nn,text=d.split(b" ",4)
                v.need(head is not None and (role.decode(),int(o),int(k),int(nn))==(*key,len(chunks),n),"ordered state stream")
                chunks.append(text)
                if len(chunks)<n:continue
                gz=base64.b64decode(b"".join(chunks),validate=True);data=gzip.decompress(gz)
                v.need(len(gz)==head["gzip_bytes"] and v.sha(gz)==head["gzip_sha256"] and len(data)==head["bytes"] and v.sha(data)==head["sha256"],"complete dyadic vertices")
                v.need(np.isfinite(np.frombuffer(data,dtype="<f8")).all(),"all real signed coordinates")
                if key[0]=="initial_192":
                    v.need(data==start and head["shape"]==[ROWS,N],"exact original 257 with zero 129:192 at the input")
                    last=v.sha(data)
                elif key[0]=="whole_waist_192":
                    v.need(i==3073 and head["shape"]==[ROWS,N] and F(head["physical_radius"])==0 and v.sha(data)==last,"same genuine terminal vertex")
                    after=data
                else:
                    v.need(head["shape"]==[7,ROWS,N] and len(data)==7*B,"all seven new vertices")
                    held=(head,v.sha(data[-B:]))
                done[key]=head;head=None
            elif name==b"INPUT":
                v.need(doc is None,"one original input");doc=json.loads(d)
                v.need(doc["source_sha256"]==cfg["source_sha256"] and doc["original"]==cap.TERMINAL_SHA and
                    doc["admitted_original_anchors"]=={str(k):v.sha(a) for k,a in orig.items()},"same original anchor receipt")
                ci=F(doc["physical_start"])
            elif name==b"ROW":
                obj=json.loads(d);row=obj.copy();sig=row.pop("chain");data,raw=v.pkt(row.pop("whole"))
                v.need(held and row["science_ordinal"]==i and row["start_state_sha256"]==last and (row["all_seven"],row["end_state_sha256"])==held,"no discontinuity/restart in signed states")
                l,r=map(F,row["cell"][2:]);delta=r-l
                v.need(l<r==ci and l==F(held[0]["physical_radius"]) and v.sha(raw)==row["cost_sha256"] and set(data)==set(LAB),"continuous physical radii and all original bands")
                chain.update(v.can(row));v.need(chain.hexdigest()==sig,"original ordered row chain")
                for key2,(U,L) in data.items():
                    v.need(len(U)==len(L)==N and all(type(a) is int and type(b) is int and 0<=b<=a for a,b in zip(U,L)),"complete dyadic bounds")
                    for j,(a,b) in enumerate(zip(U,L)):
                        branches[key2][j]+=delta*F(a,S);lows[key2][j]+=delta*F(b,S)
                for j in range(N):
                    fees[j]+=delta*F("3.24")*F("1.03")*(F("1.461990")*F(data["primitive"][0][j],S)+F(".275255")*F(data["mean"][0][j],S))
                last=held[1];held=None;ci=l;i+=1
            else:
                v.need(terminal is None,"one scientific terminal");obj=json.loads(d);terminal=obj["actual"];actual_sha=v.sha(v.can(terminal))
                v.need(actual_sha==obj["actual_sha256"],"whole scientific terminal")
    v.need(i==3073 and ci==0 and len(done)==35 and head is None and held is None and after is not None and terminal is not None and
           terminal["complete"] and terminal["cells"]==33 and terminal["chain"]==chain.hexdigest() and not terminal["remaining_radial_and_original_infinite_feedback_paid"],"all 33 cells, 231 vertices and original terminal")
    for k in LAB:
        gp=list(map(str,group(branches[k])));t=terminal["integrated_source_bands"][k];l=lows[k]
        v.need(gp==t["upper_group_96_32"] and str(max(l))==t["lower_single"] and l.index(max(l))+1==t["lower_1based"],"full group and single-coordinate fees")
    full=[min(x,F("2.055")*g) for x,g in zip(fees,branches["whole"])]
    high=[min(x,F("8.22")*g/388) for x,g in zip(full,branches["whole"])]
    e=group(full);eh=group(high)
    v.need(list(map(str,e))==terminal["local_unscaled_error_96_32"] and list(map(str,eh))==terminal["local_high_rows_unscaled_error_96_32"],"unscaled physical receiving certificate")
    D=unscaled(after,385)-unscaled(orig[3073],257);ss=[slice(0,96),slice(96,128)]
    cm=terminal["new_finite_center"]
    v.need(str(v.up(D.frob2()))==cm["center_unscaled_change_whole_F"] and
           [[str(v.up(D[a,b].frob2())) for b in ss] for a in ss]==cm["center_unscaled_change_block_F"],"exact old and new full signed centres")
    changes=[[sharp(D[a,b]) for b in ss] for a in ss];group_change=[sharp(D[:,b]) for b in ss]
    capfee=F("1.134310e-16");pfee=[F("3.622183e-14")+capfee,F("4.164605e-33")+capfee]
    blocks=[[changes[i0][j]+(e if i0==0 else eh)[j]+pfee[j] for j in range(2)] for i0 in range(2)]
    combined=[dc+er+p for dc,er,p in zip(group_change,e,pfee)]
    aa=np.frombuffer(after,dtype="<f8").reshape(385,128);origfinal=np.frombuffer(orig[3073],dtype="<f8").reshape(257,128)
    leak=ar.Rat.from_array(np.array([[-F(x)/(4*(j+1)) for x in aa[j]] for j in range(128,192)],dtype=object))
    rawmean=ar.Rat.from_array(aa[192:193]);oldmean=ar.Rat.from_array(origfinal[128:129])
    mf=group([F(".73524954")*F("3.24")*F("1.03")*(F("1.055655")*a+F("1.163902")*b) for a,b in zip(branches["primitive"],branches["mean"])])
    out={"source_sha256":v.sha(Path(__file__).read_bytes()),"scientific_source_sha256":cfg["source_sha256"],"run":run,"job":job,"event":cfg["event"],
         "scientific_actual_sha256":actual_sha,"provider_bytes":size,"provider_sha256":h.hexdigest(),"scientific_actual":terminal,
         "new_exact_operator_changes_by_block":[list(map(str,x)) for x in changes],"exact_group_operator_changes":list(map(str,group_change)),
         "actual_pilot_unscaled_upper_by_block":[list(map(str,x)) for x in blocks],"actual_pilot_unscaled_group_upper":list(map(str,combined)),
         "new_unscaled_raw_129_to_192_waist_operator_96_32":[str(sharp(leak[:,p])) for p in ss],
         "new_independent_mean_row_norms":[str(v.up(rawmean[:,p].frob2())) for p in ss],
         "new_minus_old_independent_mean_row_norms":[str(v.up((rawmean-oldmean)[:,p].frob2())) for p in ss],
         "each_original_characteristic_mean_local_correction_96_32":list(map(str,mf)),
         "all_blocks_below_3em6":max(max(x) for x in blocks)<F("3e-6"),"all_blocks_below_8em6":max(max(x) for x in blocks)<F("8e-6"),
         "joint_partial_below_R155":sum(x*x for x in combined)<F(".0000168085")**2,
         "complete_all_cells_and_infinite_high":False}
    print("R150_DENSE192_SMALL_RECEIPT",v.can({"receipt":out,"receipt_sha256":v.sha(v.can(out))}).decode().rstrip())
if __name__=="__main__":main()
