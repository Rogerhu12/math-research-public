"""Receive both whole 192-mode true-root science logs, verify all signed panels and recompute the root fees."""
import base64,gzip,hashlib,json,os,re,struct
from fractions import Fraction as F
from pathlib import Path
import fourfold_codazzi_cayley_volume_log_receipt as v

RUN=46387338490
EVENT="4586a79d06c90da1743a606de78c5f3f5d09deea"
JOBS={"positive":141740871753,"negative":141740871338}
SRC="270366cd50e7204853ada2da2d10452b74e465e35d9536a3bfc880e16b84e1ea"
DONOR="ca88bfb6f3dfe464ac4bc7d31577a4435c2bcad7f4148b997d2c1e493a9381b0"
LOG="9639a88473373dd1e670fa2541af7a1d0bf2c29f5ff769ef14864ebcdd425eac"
NAMES=("whole","low64","high65","mean","tail129","tail193","mixed","tent")
S=1<<128
B=385*128*8

def side_receipt(side):
    job=JOBS[side]
    jm=v.meta("/actions/jobs/"+str(job))
    v.need(jm["run_id"]==RUN and jm["head_sha"]==EVENT and jm["conclusion"]=="success","authentic original side")
    ids=list(range(-1,32)) if side=="positive" else list(range(32))
    nodes=list(range(1,33)) if side=="positive" else list(range(2,33))
    pattern=re.compile(rb"^(?:\xef\xbb\xbf)?[0-9T:.\-]+Z (R150_DENSE192_STATE_HEADER|R150_DENSE192_STATE_CHUNK|R150_JOINT192_ROOT_INPUT|R150_JOINT192_ROOT_ROW|R150_JOINT192_ROOT_TERMINAL) (.+?)\r?\n?$")
    whole=hashlib.sha256();headchain=hashlib.sha256();chain=hashlib.sha256();size=ni=ri=rawbytes=0
    count={n:[F(0)]*128 for n in NAMES};lower={n:[F(0)]*128 for n in NAMES}
    dual=[F(0)]*128;direct=[F(0)]*128;weak=[F(0)]*128
    head=last=inp=term=None;newrad={};rootrange=None
    with v.req("/actions/jobs/"+str(job)+"/logs") as stream:
        for line in stream:
            whole.update(line);size+=len(line);m=pattern.match(line)
            if not m:continue
            k,data=m.groups()
            if k.endswith(b"_HEADER"):
                v.need(head is None and ni<len(nodes),"unique full packet for each local polynomial")
                head=json.loads(data);chunks=head.pop("chunks")
                v.need(head["ordinal"]==nodes[ni] and head["role"]==side+"_local_vertices" and head["shape"]==[7,385,128],"seven complete signed vertices")
                parts=[]
            elif k.endswith(b"_CHUNK"):
                a,o,i,n,t=data.split(b" ",4)
                v.need(head is not None and (a.decode(),int(o),int(i),int(n))==(head["role"],head["ordinal"],len(parts),chunks),"strict byte chunk order")
                parts.append(t)
                if len(parts)<chunks:continue
                z=base64.b64decode(b"".join(parts),validate=True);raw=gzip.decompress(z)
                v.need(len(raw)==head["bytes"]==7*B and v.sha(raw)==head["sha256"] and len(z)==head["gzip_bytes"] and v.sha(z)==head["gzip_sha256"],"all signed dyadic bytes")
                v.need(all(((x[0]>>52)&2047)!=2047 for x in struct.iter_unpack("<Q",raw)),"finite original signed coefficients")
                newrad[nodes[ni]]=F(head["physical_radius"]);rawbytes+=len(raw);headchain.update(v.can(head));ni+=1;head=None
            elif k.endswith(b"_INPUT"):
                v.need(inp is None,"one joint-root input");inp=json.loads(data);rootrange=tuple(map(F,inp["exact_root"]))
                r=inp["received"];v.need(inp["actual_common_port"] and inp["side"]==side and inp["source_sha256"]==SRC and
                     r["run"]==46383399073 and r["job"]==141727666083 and r["bytes"]==385060616 and r["sha256"]==LOG and
                     r["scientific_actual_sha256"]==DONOR,"same complete mixed producer and exact original root")
            elif k.endswith(b"_ROW"):
                row=json.loads(data);payload=row.pop("whole");sig=row.pop("chain");d,b=v.pkt(payload)
                v.need(ri<len(ids) and row["index"]==ids[ri] and row["partial"]==(ri==0) and set(d)==set(NAMES) and v.sha(b)==row["cost_sha256"],"all directed bands in each actual row")
                chain.update(v.can(row));v.need(chain.hexdigest()==sig,"signed descriptor order")
                l,r=map(F,row["cell"][2:]);width=r-l;v.need(width>0,"positive original volume")
                if ri==0:v.need((l,r)==rootrange,"same original uncertain bracket on both sides")
                else:
                    v.need((l==last if side=="positive" else r==last) and newrad[ids[ri]+1]==(r if side=="positive" else l),"genuine contiguous physical domain and agreed signed endpoint")
                last=r if side=="positive" else l
                for name,(U,L) in d.items():
                    v.need(len(U)==len(L)==128 and all(type(x) is int and type(y) is int and 0<=y<=x for x,y in zip(U,L)) and
                           (ri!=0 or not any(L)),"128 exact outward upper/lower columns with honest partial-bracket lower")
                    for j,(x,y) in enumerate(zip(U,L)):
                        a,b=F(x,S),F(y,S)
                        count[name][j]+=width*(a*a if side=="positive" else a)
                        lower[name][j]+=width*(b*b if side=="positive" else b)
                for j in range(128):
                    a,h,me,te,we=(F(d[n][0][j],S) for n in ("low64","high65","mean","tent","mixed"))
                    if side=="positive":
                        cut=F(1192029371497,5000000000000)
                        if r<=cut:q=F(81,64)/F(".83")*(a*a+h*h)+F(".500576")**2*me*me/27
                        else:v.need(l>=cut,"exact positive source seam");q=(F("2.88918")*h)**2+(F("4.62436")*a+F(".84164")*me)**2
                        dual[j]+=width*q;direct[j]+=width*te
                    else:weak[j]+=width*we
                ri+=1
            else:
                v.need(term is None,"one genuine side actual");o=json.loads(data);term=o["actual"];actual_sha=v.sha(v.can(term));v.need(actual_sha==o["actual_sha256"],"entire canonical terminal")
    v.need(inp and term and not head and ri==len(ids) and ni==len(nodes) and term["complete"] and term["common_true_root"] and not term["whole_response_proved"]
        and term["side"]==side and term["received"]==inp["received"] and term["cells"]==ri and term["independent_jumps"]==0 and term["cell_chain"]==chain.hexdigest(),"whole true side")
    for n in NAMES:
        upp=count[n] if side=="positive" else [x*x for x in count[n]]
        lows=[v.down(x) for x in lower[n]] if side=="positive" else lower[n]
        check={"HS_96_32":[str(v.up(sum(x))) for x in (upp[:96],upp[96:])],"single_lower":str(max(lows)),"column":lows.index(max(lows))+1}
        v.need(check==term["bands"][n],"original complete per-band units and lower witness")
    fees=[F("7.83")*(F("3.877496")*v.up(q)+t) for q,t in zip(dual,direct)] if side=="positive" else [F("7.83")*q for q in weak]
    receive=[v.up(sum(y*y for y in g))/F(".73524916") for g in (fees[:96],fees[96:])]
    v.need(list(map(str,receive))==term["unscaled_root_corrections_96_32"],"whole independently reconstructed physical costs")
    return dict(side=side,job=job,provider_bytes=size,provider_sha256=whole.hexdigest(),vertex_packets=ni,verified_vertex_bytes=rawbytes,
                vertex_header_chain=headchain.hexdigest(),last_physical_radius=str(last),scientific_actual_sha256=actual_sha,scientific_actual=term),receive

def main():
    v.need(os.environ.get("GITHUB_RUN_ATTEMPT")=="1" and os.environ.get("GITHUB_REPOSITORY")==v.REPO,"first public receipt")
    r=v.meta("/actions/runs/"+str(RUN))
    v.need(r["head_sha"]==EVENT and r["run_attempt"]==1 and r["conclusion"]=="success","both original root computations complete")
    actual={};fees=[]
    for side in ("negative","positive"):
        record,received=side_receipt(side);actual[side]=record;fees.append(received)
    x=dict(run=RUN,event=EVENT,receiver_sha256=v.sha(Path(__file__).read_bytes()),science_sha256=SRC,received=actual,
           unscaled_sum_96_32=[str(a+b) for a,b in zip(*fees)],whole_radial_or_infinite_feedback_paid=False)
    print("R150_TRUE192_ROOT_SMALL_RECEIPT",v.can({"receipt":x,"receipt_sha256":v.sha(v.can(x))}).decode().rstrip())
if __name__=="__main__":main()
