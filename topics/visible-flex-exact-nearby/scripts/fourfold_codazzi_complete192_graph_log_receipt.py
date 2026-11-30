"""Read the complete full-192 scientific stream once, certify its signed finite waist centre and physical terminal."""
import argparse,base64,gzip,hashlib,json,os,re
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import fourfold_codazzi_cayley_volume_log_receipt as v
import fourfold_codazzi_cayley_anchor_first_volume as source
import fourfold_codazzi_r150_cayley_cap_log_receipt as cap
import fourfold_codazzi_negative_dense192 as dense
import fourfold_codazzi_dense192_log_receipt as old_receipt
import fourfold_codazzi_waist_receipt_arithmetic as ar

def rad(A):
    return v.up(A.frob2())

def full_archive(cfg):
    run,job=cfg["run"],cfg["job"]
    rm=v.meta("/actions/runs/"+str(run));jm=v.meta("/actions/jobs/"+str(job))
    v.need(rm["head_sha"]==cfg["event"] and rm["conclusion"]=="success" and rm["run_attempt"]==1 and
           jm["conclusion"]=="success" and jm["run_id"]==run,"authentic complete producer")
    pat=re.compile(rb"^(?:\xef\xbb\xbf)?[0-9T:.\-]+Z (R150_CAYLEY_ARRAY_(?:HEADER|CHUNK)|R150_COMPLETE192_(?:INPUT|POSITIVE|REVERSE|TERMINAL)) (.+?)\r?\n?$")
    seen={};keep={};selected={("common_root_lower_192",0),("common_root_upper_192",0),("positive_state_192",0),("negative_state_192",0),
                              ("positive_state_192",4655),("negative_state_192",3073)}
    h=hashlib.sha256();headhash=hashlib.sha256();phash=hashlib.sha256();rev=hashlib.sha256();n=0;rawbytes=0
    d=inp=pos=term=term_sha=None
    with v.req("/actions/jobs/"+str(job)+"/logs") as stream:
        for line in stream:
            h.update(line);n+=len(line);m=pat.match(line)
            if not m:continue
            kind,p=m.groups()
            if kind.endswith(b"_HEADER"):
                v.need(d is None,"complete preceding payload");d=json.loads(p);nchunks=d.pop("chunks");headhash.update(v.can(d))
                key=d["role"],d["index"];v.need(key not in seen,"unique archived payload");parts=[]
            elif kind.endswith(b"_CHUNK"):
                a,i,k,nc,dd=p.split(b" ",4)
                v.need(d is not None and (a.decode(),int(i),int(k),int(nc))==(*key,len(parts),nchunks),"order of every archived chunk")
                parts.append(dd)
                if len(parts)<nchunks:continue
                z=base64.b64decode(b"".join(parts),validate=True);raw=gzip.decompress(z);shape=tuple(d["shape"])
                v.need(shape in ((192,192),(193,192),(385,128)) and len(z)==d["gzip_bytes"] and v.sha(z)==d["gzip_sha256"] and
                       len(raw)==np.prod(shape)*8==d["bytes"] and v.sha(raw)==d["raw_sha256"],"full compressed and true dyadic matrix")
                v.need(np.isfinite(np.frombuffer(raw,dtype="<f8")).all(),"all actual entries are finite")
                if key[0]=="positive_state_192":phash.update(raw)
                if key in selected:keep[key]=np.frombuffer(raw,dtype="<f8").reshape(shape)
                rawbytes+=len(raw);seen[key]=d["raw_sha256"];d=None
            elif kind.endswith(b"_INPUT"):
                v.need(inp is None,"one original input");inp=json.loads(p)
            elif kind.endswith(b"_REVERSE"):
                obj=json.loads(p);sig=obj.pop("chain");rev.update(v.can(obj));l=obj["left"];r=obj["right"]
                v.need(rev.hexdigest()==sig and l<r and seen["positive_chart_192",l]==obj["chart"] and
                       seen["forward_link_192",l]==obj["link"] and ("positive_chart_192",r) in seen,"one complete chained reverse cell group")
            elif kind.endswith(b"_POSITIVE"):
                v.need(pos is None,"unique positive completion");pos=json.loads(p)
                v.need(pos["signed_physical_chain"]==phash.hexdigest() and pos["reverse_chain"]==rev.hexdigest(),"genuine positive state and reverse chains")
            else:
                v.need(term is None,"unique bilateral actual");obj=json.loads(p);term=obj["actual"];term_sha=v.sha(v.can(term))
                v.need(term_sha==obj["actual_sha256"],"canonical complete scientific terminal")
    v.need(d is None and set(keep)==selected and inp and pos and term and inp["source_sha256"]==cfg["source_sha256"] and
           inp["event"]==cfg["event"] and term["scientific_source_sha256"]==cfg["source_sha256"] and term["complete_proposal"] and
           term["negative_midcourse_resets"]==0 and term["head"]==192 and term["inputs"]==128 and not term["infinite_feedback_paid"] and
           term["positive"]==pos and term["whole_array_header_chain"]==headhash.hexdigest() and term["number_full_arrays"]==len(seen),"whole actual, every array and shared root")
    pc=pos["cuts"];nc=term["negative_cuts"]
    expected={("positive_chart_192",i) for i in pc}|{("forward_link_192",i) for i in pc[:-1]}|{("positive_state_192",i) for i in pc}|{("negative_state_192",i) for i in nc}|{("common_root_lower_192",0),("common_root_upper_192",0)}
    v.need(set(seen)==expected and pc[0]==nc[0]==0 and pc[-1]==4655 and nc[-1]==3073,"full planned node sets")
    return keep,dict(cfg,provider_bytes=n,provider_sha256=h.hexdigest(),actual_sha256=term_sha,scientific_actual=term,
                      array_uncompressed_bytes=rawbytes,checked_arrays=len(seen),kept_sha={a+":"+str(i):seen[a,i] for a,i in sorted(selected)})

def main():
    ap=argparse.ArgumentParser();ap.add_argument("manifest",type=Path);cfg=json.loads(ap.parse_args().manifest.read_bytes())
    v.need(os.environ.get("GITHUB_REPOSITORY")==v.REPO and os.environ.get("GITHUB_RUN_ATTEMPT")=="1","first read-only public reception")
    a,rec=full_archive(cfg)
    old=source.get_anchors(cap,{3073},"negative")
    old=np.frombuffer(old[3073],dtype="<f8").reshape(257,128)
    root=a["positive_state_192",0];lo=a["common_root_lower_192",0];hi=a["common_root_upper_192",0]
    v.need(np.array_equal(root,a["negative_state_192",0]) and np.array_equal(root,(lo+hi)/2) and np.array_equal(lo[193:289],np.eye(128)[:96]) and
           np.array_equal(lo[192:],hi[192:]) and (lo<=hi).all(),"all shared mixed and independent ports")
    for j in range(97,193):
        for k in range(128):
            val=F(lo[192+j,k])-int(j-1==k)
            v.need((4*j)*F(lo[j-1,k])**3<=val**3<=(4*j)*F(hi[j-1,k])**3,"exact algebraic high port")
    w=a["negative_state_192",3073];end=a["positive_state_192",4655]
    center=dense.centres_waist(source,ar,np,w,old)
    def primitive(field,n):
        return ar.Rat.from_array(np.array([[-F(x)/(4*(j+1)) for x in field[j]] for j in range(n)],dtype=object))
    W=primitive(w,192);O=primitive(old,128);dx=W[:128]-O
    ss=[slice(0,96),slice(96,128)]
    groups=[str(old_receipt.sharp(dx[:,p])) for p in ss]
    crosses=[[str(old_receipt.sharp(dx[i,j])) for j in ss] for i in ss]
    A,Bc,C,D=W[:96,:96],W[:96,96:],W[96:128,:96],W[96:128,96:]
    dr=F(center["certified_sigma_D"])
    graphs=None
    if dr:
        X=ar.Rat.from_array(np.linalg.solve(D.numeric(),C.numeric()))
        Z=ar.Rat.from_array(np.linalg.solve(D.numeric().T,Bc.numeric().T).T)
        gl=old_receipt.sharp(X)+rad(D@X-C)/dr
        gr=old_receipt.sharp(Z)+rad(Z@D-Bc)/dr
        graphs={"D_inverse_C":str(gl),"B_D_inverse":str(gr)}
    terminal=[]
    for section in ss:
        V=ar.Rat.from_array(end[193:,section]);U=ar.Rat.from_array(end[:192,section]);Z=ar.Rat.from_array(end[192:193,section])
        vv=rad(V);br=[]
        for p in (F(".1428571428570"),F(".171097772394")):
            br.append(rad(U-ar.Rat(-p.numerator*V.a,p.denominator*V.d)))
        ell=F(".000001083805");D=max(br)+F(".000002522949")*vv;g=rad(Z)+ell*vv
        B=v.up((D+ell*g)**2/F(".14")+g*g)
        fee=F("7.83")*F("1.938748")*F(".000005422")*B/F(".73524916")
        terminal.append(dict(nonmean_robin=str(D),independent_mean=str(g),B=str(B),unscaled_waist=str(fee)))
    leak=[str(old_receipt.sharp(W[128:,j])) for j in ss]
    rawmean=ar.Rat.from_array(w[192:193])
    rec.update(receiver_sha256=v.sha(Path(__file__).read_bytes()),new_finite_center=center,
                  old_center_operator_change_groups=groups,old_center_operator_change_blocks=crosses,
                  new_raw_129_to_192_waist_96_32=leak,new_graph_norms=graphs,
                  independent_waist_mean=[str(rad(rawmean[:,j])) for j in ss],true_terminal_groups=terminal,
                  positive_and_negative_volume_paid=False,original_infinite_feedback_paid=False)
    print("R150_COMPLETED192_SMALL_RECEIPT",v.can({"receipt":rec,"receipt_sha256":v.sha(v.can(rec))}).decode().rstrip())
if __name__=="__main__":main()
