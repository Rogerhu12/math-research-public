"""Receive the first positive parameter-corner proof and recombine its original signed columns with every retained root panel."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,os,re
import fourfold_codazzi_cayley_volume_log_receipt as v

RUN,JOB=46401166306,141787710626
EVENT="56b631b7c33a230c79101b70087952ca1ca7426f"
SRC="c4cd2cca490846c283fcd17bfbd2940892d82643a1697d402769be8066cbe416"
OLD_RUN=46387338490
OLD_EVENT="4586a79d06c90da1743a606de78c5f3f5d09deea"
SIDES={"positive":(141740871753,115987107,"d3fe0b84e488648638150b625e31c3ff71257e7cca383ec664ae131cc2e376b3","d3a15a8ba523976949583377f1f3da69cf58024ea91af1035609f0b1d75eccfa","edb2007a7254970e8ac65914b1257e9c8738381650e11b73eae8e044decd24bb"),
       "negative":(141740871338,112757707,"72279e08f482a726b76f5d5731c72a1d8f9484c24ad097af695f6b598b281c47","aa724bf9fbddecc774915dc128df31de9d750d4951bc46ebbbb03ca752b1a661","36882f66b6896aff83522a88ebc442bb521e90d9c7a71d8fd57d934f9b45bc6b")}
NAMES={"whole","low64","high65","mean","tail129","tail193","mixed","tent"}
START=F(2383968743003,10**13)
CUT=F(1192029371497,5*10**12)
WIDTH=CUT-START
B=F(".73524916")


def jobmeta(job,run,event):
    x=v.meta("/actions/jobs/"+str(job))
    v.need(x["run_id"]==run and x["head_sha"]==event and x["conclusion"]=="success","qualified original job")


def receive_new():
    jobmeta(JOB,RUN,EVENT)
    pat=re.compile(rb"^(?:\xef\xbb\xbf)?[0-9T:.\-]+Z TRUE192_SHARED_FIRST_(PREFIX|COLUMNS|TERMINAL) (.+?)\r?\n?$")
    wh=hashlib.sha256();size=count=0;cols=term=None;source_sha=None
    with v.req("/actions/jobs/"+str(JOB)+"/logs") as stream:
        for line in stream:
            size+=len(line);wh.update(line);m=pat.match(line)
            if not m:continue
            kind,raw=m.groups();d=json.loads(raw)
            if kind==b"PREFIX":
                count+=4;v.need(cols is None and d=={"completed_columns":count,"support":384},"one genuine prefix per four columns")
            elif kind==b"COLUMNS":
                v.need(count==128 and cols is None,"entire complete corrected row")
                c,raw=v.pkt(d["value"]);source_sha=v.sha(raw)
                v.need(source_sha==d["sha256"] and set(c)==NAMES and all(len(y)==128 for y in c.values()),"all 8 signed source bounds on 128 physical inputs")
                cols={k:list(map(F,y)) for k,y in c.items()}
                v.need(all(x>=0 for y in cols.values() for x in y),"directed source charges")
            else:
                v.need(term is None and cols is not None,"one final source receipt");term=d["actual"]
                v.need(d["actual_sha256"]==v.sha(v.can(term)) and term["source_sha256"]==SRC and term["event"]==EVENT and term["run"]==str(RUN) and term["complete"] and term["donor_scientific_actual"]==SIDES["positive"][4] and term["root_and_exterior_interfaces_same"] and not term["whole_positive_response_and_infinite_graph_paid"],"immutable entire root/parameter proof")
    v.need(cols and term and list(map(F,term["original_cell"][2:]))==[START,CUT],"one complete genuine replaced cell")
    return cols,term,dict(bytes=size,sha256=wh.hexdigest(),column_packet_sha256=source_sha,actual_sha256=v.sha(v.can(term)))


def posdeposit(col,width,collar,J,D):
    for j in range(128):
        a,h,z,t=(col[n][j] for n in ("low64","high65","mean","tent"))
        q=(F(81,64)/F(".83")*(a*a+h*h)+F(".500576")**2*z*z/27 if collar else
           (F("2.88918")*h)**2+(F("4.62436")*a+F(".84164")*z)**2)
        J[j]+=width*q;D[j]+=width*t


def pfees(J,D):
    return [F("7.83")*(F("3.877496")*v.up(q)+d) for q,d in zip(J,D)]


def group(x):
    return [v.up(sum(t*t for t in x[s]))/B for s in (slice(0,96),slice(96,128))]


def historical(side,cols):
    job,sz,sha,chainsha,terms=SIDES[side];jobmeta(job,OLD_RUN,OLD_EVENT)
    pat=re.compile(rb"^(?:\xef\xbb\xbf)?[0-9T:.\-]+Z R150_JOINT192_ROOT_(ROW|TERMINAL) (.+?)\r?\n?$")
    cnt=size=0;oldJ,oldD,newJ,newD,w=([F(0)]*128 for _ in range(5))
    ch=hashlib.sha256();hh=hashlib.sha256();final=None;last=None
    with v.req("/actions/jobs/"+str(job)+"/logs") as stream:
        for line in stream:
            hh.update(line);size+=len(line);m=pat.match(line)
            if not m:continue
            kind,data=m.groups();d=json.loads(data)
            if kind==b"TERMINAL":
                v.need(final is None and d["actual_sha256"]==v.sha(v.can(d["actual"]))==terms,"whole original root-bands terminal")
                final=d["actual"];continue
            rec=d.pop("whole");chain=d.pop("chain");packet,raw=v.pkt(rec);ch.update(v.can(d))
            i=cnt-1 if side=="positive" else cnt
            v.need(d["index"]==i and d["partial"]==(cnt==0) and d["cost_sha256"]==v.sha(raw) and set(packet)==NAMES and ch.hexdigest()==chain,"authentic actual original row and chain")
            for U,L in packet.values():
                v.need(len(U)==len(L)==128 and all(type(x) is int and type(y) is int and 0<=y<=x for x,y in zip(U,L)),"whole per-column directed record")
            a,b=map(F,d["cell"][2:]);width=b-a
            v.need(width>0 and (last is None or (last==a if side=="positive" else last==b)),"continuous native intervals")
            last=b if side=="positive" else a
            col={k:[F(x,1<<128) for x in v0[0]] for k,v0 in packet.items()}
            if side=="negative":
                w=[x+width*y for x,y in zip(w,col["mixed"])]
            else:
                v.need(b<=CUT or a>=CUT,"exact source seam")
                posdeposit(col,width,b<=CUT,oldJ,oldD)
                if i==0:
                    v.need((a,b)==(START,CUT),"replace exactly the one shared-parameter source assertion")
                    combined={k:[min(x,y) for x,y in zip(col[k],cols[k])] for k in NAMES}
                else:combined=col
                posdeposit(combined,width,b<=CUT,newJ,newD)
            cnt+=1
    v.need(final and size==sz and hh.hexdigest()==sha and ch.hexdigest()==chainsha==final["cell_chain"] and cnt==(33 if side=="positive" else 32),"identical complete provider stream")
    old=pfees(oldJ,oldD) if side=="positive" else [F("7.83")*x for x in w]
    v.need(list(map(str,group(old)))==final["unscaled_root_corrections_96_32"],"complete original received norm")
    return pfees(newJ,newD) if side=="positive" else old


def main():
    v.need(os.environ.get("GITHUB_RUN_ATTEMPT")=="1" and os.environ.get("GITHUB_REPOSITORY")==v.REPO,"first transport")
    cols,term,prov=receive_new()
    q,d=[F(0)]*128,[F(0)]*128;posdeposit(cols,WIDTH,True,q,d)
    v.need(list(map(str,group(pfees(q,d))))==term["whole_cost_96_32"],"actual independently reassembled new corner fee")
    pc=historical("positive",cols);nc=historical("negative",cols);both=[x+y for x,y in zip(pc,nc)]
    rec=dict(run=RUN,job=JOB,event=EVENT,reader_sha256=v.sha(Path(__file__).read_bytes()),provider=prov,original_actual=term,
        same_trial_positive_root_union_96_32=list(map(str,group(pc))),same_trial_negative_root_union_96_32=list(map(str,group(nc))),
        both_root_unions_96_32=list(map(str,group(both))),whole_128_both_root_unions=str(v.up(sum(x*x for x in both))/B),
        whole_physical_wpl_or_infinite_schur_paid=False)
    print("TRUE192_CORNERS_SMALL",v.can({"receipt":rec,"receipt_sha256":v.sha(v.can(rec))}).decode().rstrip())


if __name__=="__main__":main()
