"""Separate the partial bracket, first ordinary and remaining true192 positive source charges."""
import hashlib, json, os, re
from fractions import Fraction as F
from pathlib import Path
import fourfold_codazzi_cayley_volume_log_receipt as v

JOB = 141740871753
RUN = 46387338490
EVENT = "4586a79d06c90da1743a606de78c5f3f5d09deea"
SHA = "d3fe0b84e488648638150b625e31c3ff71257e7cca383ec664ae131cc2e376b3"
TERMINAL = "edb2007a7254970e8ac65914b1257e9c8738381650e11b73eae8e044decd24bb"
CELLS = "d3a15a8ba523976949583377f1f3da69cf58024ea91af1035609f0b1d75eccfa"
NAMES = {"whole","low64","high65","mean","tail129","tail193","mixed","tent"}
UNIT = 2**128


def fresh():
    return {k:[F(0)]*128 for k in ("dual","direct","low","high","mean","cross")}


def deposit(b, width, data, collar):
    for j in range(128):
        l,h,z,t = (F(data[k][0][j],UNIT) for k in ("low64","high65","mean","tent"))
        if collar:
            low,high,mean,cross = F(81,64)/F(".83")*l*l, F(81,64)/F(".83")*h*h, F(".500576")**2*z*z/27, F(0)
        else:
            low,high,mean,cross = (F("4.62436")*l)**2,(F("2.88918")*h)**2,(F(".84164")*z)**2,2*F("4.62436")*F(".84164")*l*z
        for name,x in zip(("dual","direct","low","high","mean","cross"),(low+high+mean+cross,t,low,high,mean,cross)):
            b[name][j] += width*x


def cap(x):
    s = 10**17
    return str(F((x.numerator*s+x.denominator-1)//x.denominator,s))


def summary(group):
    fees = [F("7.83")*(F("3.877496")*v.up(j)+t)/F(".73524916") for j,t in zip(group["dual"],group["direct"])]
    state = {}
    for label,g in (("96",slice(0,96)),("32",slice(96,128))):
        local = {}
        for key in ("dual","low","high","mean","cross"):
            local[key+"_HS"] = cap(v.up(sum(group[key][g])))
        local["direct_HS"] = cap(v.up(sum(x*x for x in group["direct"][g])))
        local["whole_unscaled"] = cap(v.up(sum(x*x for x in fees[g])))
        state[label] = local
    return state


def main():
    v.need(os.environ.get("GITHUB_RUN_ATTEMPT")=="1" and os.environ.get("GITHUB_REPOSITORY")==v.REPO,"first read-only entry")
    meta = v.meta("/actions/jobs/"+str(JOB))
    v.need(meta["run_id"]==RUN and meta["head_sha"]==EVENT and meta["conclusion"]=="success","qualified source")
    store = {n:fresh() for n in ("all","bridge","first_regular","other_regular","all_regular","collar","bulk")}
    pat = re.compile(rb"^(?:\xef\xbb\xbf)?[0-9T:.\-]+Z R150_JOINT192_ROOT_(ROW|TERMINAL) (.+?)\r?\n?$")
    chain = hashlib.sha256(); wh = hashlib.sha256(); size = idx = 0
    last = None; actual = None; ranked = []
    with v.req("/actions/jobs/"+str(JOB)+"/logs") as stream:
        for line in stream:
            size += len(line); wh.update(line)
            m = pat.match(line)
            if not m: continue
            kind,raw = m.groups(); d = json.loads(raw)
            if kind==b"TERMINAL":
                v.need(actual is None and d["actual_sha256"]==v.sha(v.can(d["actual"]))==TERMINAL,"complete terminal")
                actual = d["actual"]; continue
            blob = d.pop("whole"); sig = d.pop("chain")
            packet,binraw = v.pkt(blob); chain.update(v.can(d))
            v.need(sig==chain.hexdigest() and d["cost_sha256"]==v.sha(binraw) and set(packet)==NAMES and d["index"]==idx-1 and d["partial"]==(idx==0),"ordered complete physical row")
            v.need(all(len(u)==len(l)==128 and all(type(x) is int and type(y) is int and 0<=y<=x for x,y in zip(u,l)) for u,l in packet.values()),"every upper and lower")
            lo,hi = map(F,d["cell"][2:]); width=hi-lo
            cut = F(1192029371497,5000000000000); collar=hi<=cut
            v.need(width>0 and (last is None or lo==last) and (collar or lo>=cut),"true physical widths")
            tag=("bridge" if idx==0 else "first_regular" if idx==1 else "other_regular")
            one=fresh(); deposit(one,width,packet,collar)
            for name in ["all",tag,"collar" if collar else "bulk"]+(["all_regular"] if idx else []):
                for k, xs in one.items():
                    store[name][k] = [a+b for a,b in zip(store[name][k],xs)]
            ranked.append((sum(one["dual"][:96]),sum(one["dual"][96:]),idx-1,str(lo),str(hi)))
            idx+=1; last=hi
    v.need(idx==33 and actual and size==115987107 and wh.hexdigest()==SHA and chain.hexdigest()==CELLS and actual["cell_chain"]==CELLS,"complete recorded world")
    for lo,hi,want in ((0,96,0),(96,128,1)):
        allq=store["all"]
        x=[F("7.83")*(F("3.877496")*v.up(j)+t) for j,t in zip(allq["dual"][lo:hi],allq["direct"][lo:hi])]
        v.need(v.up(sum(y*y for y in x))/F(".73524916")==F(actual["unscaled_root_corrections_96_32"][want]),"same certified scientific whole fee")
    out = {k:summary(b) for k,b in store.items()}
    top = [[(p[2],p[3],p[4],cap(v.up(p[col]))) for p in sorted(ranked,key=lambda t:t[col],reverse=True)[:4]] for col in (0,1)]
    doc = dict(run=RUN,job=JOB,source_sha256=v.sha(Path(__file__).read_bytes()),provider_sha256=SHA,cell_chain=CELLS,
               fees=out,top_four_by_group=top,common_delta_and_midpoint_separated=False)
    print("TRUE192_POSITIVE_SOURCE_PARTS",v.can({"receipt":doc,"receipt_sha256":v.sha(v.can(doc))}).decode().rstrip())


if __name__=="__main__": main()
