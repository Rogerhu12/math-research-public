"""Independent whole-log and exact-rational verification of the full physical mean/positive certificate."""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import base64, gzip, hashlib, json, math, os, subprocess, sys, tempfile, urllib.request

S=1<<80
MARGIN=F(1,4096)
LOW=F(32794211686594758428,S)
ROOT=(F(1191984371497,5000000000000),F(2383968743003,10000000000000))
EVENT="471f254a6b5a992ff8697eabceb632ee7b3d2588"
RUN=46264391898
NATIVE="1f3e5fa630f39a667a96102f103ac8977d00e580f698a83904f361c5a05c6f3c"
SCOPE="Rogerhu12/math-research-public"
def require(v,s):
    if not v:raise ValueError(s)
def sha(b):return hashlib.sha256(b).hexdigest()
def one(xs,why):
    ys=set(xs);require(len(ys)==1,why);return ys.pop()
def Fhex(s):return F.from_float(float.fromhex(s))
def up(x):return -((-x.numerator)//x.denominator)
def down(x):return x.numerator//x.denominator
def git(*args):
    return subprocess.run(["git",*args],check=True,capture_output=True,text=True).stdout.strip()
def recanon(x):return json.dumps(x,separators=(",",":"),sort_keys=True,allow_nan=False).encode()
def api(op):
    # Keep credentials within the runner. External signed log URLs need no bearer token.
    class Redirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            ret=super().redirect_request(req,fp,code,msg,headers,newurl)
            if ret is not None:ret.remove_header("Authorization")
            return ret
    opener=urllib.request.build_opener(Redirect)
    url="https://api.github.com/repos/"+SCOPE+"/actions/"+op
    req=urllib.request.Request(url,headers={"Authorization":"Bearer "+os.environ["GH_READ_TOKEN"],"X-GitHub-Api-Version":"2022-11-28","User-Agent":"finite-mean-verifier"})
    with opener.open(req,timeout=120) as f:return f.read()
def read_all(params):
    run=json.loads(api("runs/"+str(RUN)+"/attempts/1"))
    require(run["id"]==RUN and run["run_attempt"]==1 and run["head_sha"]==EVENT and run["status"]=="completed" and run["conclusion"]=="success","original MATRIX complete first attempt")
    js=json.loads(api("runs/"+str(RUN)+"/attempts/1/jobs?per_page=100"));jobs={j["id"]:j for j in js["jobs"]}
    require(js["total_count"]==len(jobs)==len(params["jobs"])==12,"all twelve original jobs")
    rows=[]; raw_all=hashlib.sha256()
    for sh,(jobid,logsha,logbytes) in enumerate(params["jobs"]):
        j=jobs[jobid]
        require(j["run_id"]==RUN and j["head_sha"]==EVENT and j["conclusion"]=="success" and j["status"]=="completed","actual shard terminal")
        log=api("jobs/"+str(jobid)+"/logs")
        observed=sha(log)
        require(len(log)==logbytes and observed==logsha,"whole original log bytes and SHA256 "+str(jobid)+" "+str(len(log))+" "+observed)
        lines=log.decode("utf-8-sig").splitlines()
        def parts(k):return [l.split(" "+k+" ",1)[1] for l in lines if " "+k+" " in l]
        def single(k):return one(parts(k),k)
        result=single("R150_PHYSICAL_FULL_SCHUR")
        require(sha(result.encode())==single("R150_PHYSICAL_FULL_SCHUR_SHA256"),"whole scientific object")
        record=json.loads(result);rec=json.loads(single("R150_MATRIX_SAVED_ROWS"))
        a,b=4650*sh//12,4650*(sh+1)//12
        require(record["native"]==rec["native"]==NATIVE and rec["complete"] and rec["reason"] is None and
             (record["shard"],record["first"],record["end"],record["rows"])==(sh,a,b,b-a) and record["continuous_mean_grams"]==rec and
             (rec["first"],rec["end_completed"],rec["end_planned"])==(a,b,b),"same complete signed carrier")
        groups={}
        for s in parts("R150_MATRIX_GRAM_CHUNK"):
            k,l,h,hr,hg,idx,total,tok=s.split();require(int(k)==sh,"same shard")
            group=groups.setdefault((int(l),int(h),hr,hg,int(total)),{});idx=int(idx)
            require(idx not in group or group[idx]==tok,"identical repeated mirror");group[idx]=tok
        rawparts=[];pos=a
        for (lo,hi,hr,hg,nn),g in sorted(groups.items()):
            require(lo==pos and 0<hi-lo<=8 and sorted(g)==list(range(nn)),"all ordered logged pieces")
            gz=base64.b64decode("".join(g[i] for i in range(nn)),validate=True);raw=gzip.decompress(gz)
            require(sha(gz)==hg and sha(raw)==hr and raw.count(b"\n")==hi-lo,"original compressed and inflated group")
            rawparts.append(raw);pos=hi
        raw=b"".join(rawparts);require(pos==b and len(raw)==rec["bytes"] and sha(raw)==rec["sha256"],"original whole raw shard")
        # Verify the actual pinned GNU/Linux Python3.12 whole gzip even on Python versions
        # that use 255 for the OS-byte of the deterministic stream.
        gz=gzip.compress(raw,compresslevel=9,mtime=0)
        require(len(gz)==rec["compressed_bytes"] and any(sha(gz[:9]+bytes([i])+gz[10:])==rec["compressed_sha256"] for i in (3,255)),"whole canonical gzip")
        raw_all.update(raw);local=[json.loads(l) for l in raw.splitlines()]
        chain=hashlib.sha256(b"R150-physical-signed-infinite-complete-schur-v1").digest()
        for i,r in enumerate(local,a):
            require(len(r)==7 and r[0]==i and len(r[6])==32 and all(len(v)==7 for g in r[4:6] for v in g.values()),"complete ordered row")
            chain=hashlib.sha256(chain+recanon([i,r[6]])).digest()
        require(chain.hex()==record["chain"],"whole original fixed-result chain")
        rows.extend(local)
    require(sum(len(recanon(row))+1 for row in rows)==params["whole_rows_bytes"] and raw_all.hexdigest()==params["whole_rows_sha256"] and len(rows)==4650 and all(F(x[2])==F(y[1]) for x,y in zip(rows,rows[1:])) and
            F(rows[0][1])==F(1192029371497,5000000000000) and F(rows[-1][2])==F(25,8),"one actual physical body union")
    return rows
def exp_up(x):
    require(0<=x<=32,"exponential domain")
    def ceil128(v):return F(up(v*(1<<128)),1<<128)
    a=x/128;s=t=F(1)
    for k in range(1,29):t=t*a/k;s+=t
    e=ceil128(s+t*a/29/(1-a/30))
    for k in range(7):e=ceil128(e*e)
    return e
def verify(rows,mask,params):
    require(len(mask)==len(rows)==4650,"complete original mask")
    lo=32*(F(rows[0][1])-ROOT[1]);hi=32*(F(rows[0][1])-ROOT[0])
    gl=gh=mn=mx=F(0);peak=hi;minimum=F(1);pieces=0;gauges=[0,0]
    for r,line in zip(rows,mask):
        i,slopes,cert=line;require(i==r[0] and slopes in (0,1),"same signed gauge");gauges[slopes]+=1
        vals=r[4+slopes]["1"]
        A,B,D,rate,eps,g,tail=map(Fhex,vals);A=max(A,0);D=max(D,0)
        require(g>0 and tail>0 and eps>=0 and len(cert) in (1,2,4,8,16,32,64,128,256,512),"positive complete finite and tail and subintersection")
        leng=F(r[2])-F(r[1]);ds=leng/len(cert)
        for step in cert:
            v,a,b=(F(int(t),S) for t in step);nl,nh=lo+ds*v,hi+ds*v
            require(0<=a<=min(lo,nl)<=max(hi,nh)<=b<=1,"true affine mean and both uncertain roots")
            upper=max(A+(2*B-rate)*q+D*q*q for q in (a,b))+eps+MARGIN
            require(v>=upper,"entire actual convex mean differential inequality")
            sq=max(0,max(A+2*B*q+D*q*q for q in (a,b)))
            j=1
            while j*j*g<sq:j*=2
            sl=min(tail,min(g,MARGIN)/(1+j)**2);require(sl>=LOW,"uniform complete unweighted signed matrix lower")
            minimum=min(minimum,sl);peak=max(peak,hi,nh);lo,hi=nl,nh;pieces+=1
        if slopes:
            l,h=(F(x)*leng for x in r[3]);mn=min(mn,gl+min(0,l));mx=max(mx,gh+max(0,h));gl+=l;gh+=h
    require(0<=lo<=hi<1 and peak<F(".081") and LOW>F(".0000271267"),"positive global mean profile")
    require(exp_up(-mn)*F("3.55e-13")<1 and exp_up(mx)<F("1.041") and exp_up(mx-mn)<2930000000000 and
            exp_up(gh-mn)<84,"all physical unweighting comparisons")
    require(F("1.43e11")**2*LOW**2>(F(9,4))**2*2930000000000,"ordinary volume operator bound")
    D=F("9.44231e-6");l=F("1.083805e-6");g=F("4.1e-6")
    term=(D+l*g)**2/F(".14")+g*g
    require(84*term<LOW*F(".046")**2 and term<F(".14")*F(".000070")**2,"selected-height physical volume and endpoint")
    return dict(cells=len(rows),verified_subpieces=pieces,selected_gauges=gauges,certified_lower=str(LOW),
       exact_verified_lower=str(minimum),mean_range_peak=str(peak),terminal_q=[str(lo),str(hi)],
       exact_log_range=[str(mn),str(mx)],exact_terminal_log=[str(gl),str(gh)],
       original_whole_rows_sha256=params["whole_rows_sha256"],original_mask_sha256=params["mask_sha256"],
       original_matrix_targets_called=0,new_mask_selection_targets_called=0)

PARAMETERS={"jobs":[[141350979366,"b92fd23529101f5a657645dc2b2abce7344b56000244b81809fa6436ba85aa8b",430862],[141350979380,"35e12f7ed5b3b41f2e0d3dfb7011cda9f2e2da20d33b63c29aebb1b525621995",451752],[141350979431,"68ecb7e93343883da98362469f1bd93337e026dd03db6b124f0d580c6c6684e5",460642],[141350979387,"5a7a4b0595676aba9f70b54cb3d18b85d8ac26bf638b0fcaf3e06a4c790b4d48",456215],[141350979409,"ac786d3383c9527f911c29d045f742e1be21ba63d5f264e38c6331d422feddc2",427163],[141350979271,"ba123321d9403672ec8eafe8f6c1f6f6e946ae7bb62bf0a0b5d70f0761204086",430773],[141350979427,"17ec8f93385bba75f3081ffcfc5129f605c2773bf3c451f34544fe75612c7f1b",446820],[141350979466,"aed79d48556a55344088f5cf39b996e050c99fef195c7ee0f45100be090784b3",434613],[141350979382,"16c6668691d55e38d9891c714345d7a52e956ec7880b8cad41ec06ae5fd3b1c7",434848],[141350979377,"19072c1ad3e21037feff2304726b7f92a1ed10fbd38fa142f625570b60e1bf77",423512],[141350979388,"736703e7d957841d4913220de20e487c8898a028e825f3802a6969dcf846809a",435545],[141350979390,"0c93b88da51da58c1e8b03e9f015c46758758d44a4d806726c95ac045223d084",422398]],"whole_rows_bytes":17525848,"whole_rows_sha256":"4e484ea66cee635b83b022d75839ab371e4d4b445d36e267ce5cada6248c36fe","mask_bytes":418664,"mask_sha256":"95b8839379543e7e9323953eb9b818d6a8753ffb7047e8eaa49807d5719f5502"}
CARRIER_JS=r'''
(()=>{
const S=1n<<80n, POS=1n<<170n;
function down(n,d){return n>=0n?n/d:-((-n+d-1n)/d)}function up(n,d){return -down(-n,d)}
function frac(s,upper){const aa=s.split('/').map(BigInt);return (upper?up:down)(aa[0]*S,aa[1]??1n)}
function hex(s,upper){let m=/^([+-]?)0x([0-9a-f]+)\.([0-9a-f]*)p([+-]?\d+)$/.exec(s);if(!m)throw Error('bad dyadic'+s);let v=BigInt('0x'+m[2]+m[3])*(m[1]==='-'?-1n:1n),n=+m[4]-4*m[3].length+80;return n>=0?v<<BigInt(n):(upper?up:down)(v,1n<<BigInt(-n))}
const min=(a,b)=>a<b?a:b, max=(a,b)=>a>b?a:b;
const mul=(a,b)=>up(a*b,S), md=(a,b)=>down(a*b,S), scale=(a,d)=>up(a,d);
function one(qlo,qhi,L,U,GG,mu){let [A,B,D,R,E,g,t]=GG.map((v,k)=>hex(v,![3,5,6].includes(k)));A=max(A,0n);D=max(D,0n);
 const qa=q=>A+2n*mul(B,q)+mul(D,mul(q,q));const vF=q=>A+E+mu+mul(2n*B-R,q)+mul(D,mul(q,q));
 for(let subdiv of [1,2,4,8,16,32,64,128,256,512]){let l=qlo,h=qhi,lower=min(g,t),cert=[];
 for(let j=0;j<subdiv;j++){let dl=down(L,BigInt(subdiv)),du=up(U,BigInt(subdiv)),dq=1n<<32n,hit=false;
 for(let i=0;i<42&&!hit;i++,dq*=2n){let a=max(0n,l-dq),b=min(S,h+dq);
 let v=max(vF(a),vF(b));if(v<0n&&l<=dq)v=0n;
 let nl=l+md(v,v>=0n?dl:du),nh=h+mul(v,v>=0n?du:dl);
 if(nl<a||nh>b)continue;
 let bound=max(0n,max(qa(a),qa(b))),m=1n;while(m*m*g<bound)m*=2n;
 lower=min(lower,down(min(g,mu),(1n+m)*(1n+m)));
 cert.push([String(v),String(a),String(b)]);l=nl;h=nh;hit=true}
 if(!hit){cert=[];break}}
 if(cert.length===subdiv&&lower>0n)return {l,h,lower,cert}
 }return null}
function solve(rows,n,marginPower,start,initial,allowG=[0,1]){let cut=rows.find(r=>r[0]===start);if(!cut)throw Error('missing start');let l,h;
 if(initial==='fixed32'){let ll=frac(cut[1],false)-frac('2383968743003/10000000000000',true),hh=frac(cut[1],true)-frac('1191984371497/5000000000000',false);
 l=down(32n*ll*S,S+32n*ll);h=up(32n*hh*S,S+32n*hh)}
 else if(initial==='collar32'){l=(frac(cut[1],false)-frac('2383968743003/10000000000000',true))*32n;h=(frac(cut[1],true)-frac('1191984371497/5000000000000',false))*32n}
 else {l=BigInt(initial[0]);h=BigInt(initial[1])}
 let mu=S>>BigInt(marginPower),low=POS,peak=h,mask=[],log=[0n,0n,0n,0n];for(let row of rows){if(row[0]<start)continue;let [i,lo,hi,tau,g0,g1]=row,L=frac(hi,false)-frac(lo,true),U=frac(hi,true)-frac(lo,false),opts=[];
 for(let k of allowG){let gg=[g0,g1][k][String(n)];if(gg){let w=one(l,h,L,U,gg,mu);if(w)opts.push([k,w])}}
 if(!opts.length)return {fail:i,q:[Number(l)/Number(S),Number(h)/Number(S)],prev:mask.length,peak:Number(peak)/Number(S)};
 opts.sort((a,b)=>a[1].h<b[1].h?-1:a[1].h>b[1].h?1:a[0]-b[0]);let [k,w]=opts[0];l=w.l;h=w.h;low=min(low,w.lower);peak=max(peak,h);
 let tl=frac(tau[0],false),th=frac(tau[1],true),dl=k?md(tl,tl<0n?U:L):0n,dh=k?mul(th,th>0n?U:L):0n;
 log[0]=min(log[0],log[2]+min(0n,dl));log[1]=max(log[1],log[3]+max(0n,dh));log[2]+=dl;log[3]+=dh;
 mask.push([i,k,w.cert]);}
 return {lower:String(low),q:[String(l),String(h)],scale:String(S),peak:String(peak),log:log.map(String),mask}}
 return {solve,one,frac,hex,S}
})()
'''

def rules(event):
    git("pull","--rebase","origin","main")
    paths=("README.md","topics/visible-flex-exact-nearby/README.md",str(Path(__file__).resolve().relative_to(Path.cwd())),
           ".github/workflows/visible-exact-r150-finite-global-mean-audit.yml")
    for path in paths:
        require(git("rev-parse",event+":"+path)==git("rev-parse","HEAD:"+path)==git("hash-object",path),"unchanged rules/source "+path)
def main():
    require(os.environ.get("GITHUB_ACTIONS")=="true" and os.environ.get("GITHUB_REPOSITORY")==SCOPE and
            os.environ.get("GITHUB_RUN_ATTEMPT")=="1" and sys.version_info[:3]==(3,12,14),"original public rule and exact audit runtime")
    event=os.environ["GITHUB_SHA"]
    git("fetch","--quiet","--depth=1","--no-tags","origin",event)
    rules(event)
    rows=read_all(PARAMETERS)
    carrier_js="const t=("+CARRIER_JS+"); const fs=require('node:fs');"+\
        "const r=JSON.parse(fs.readFileSync(process.argv[1],'utf8'));const x=t.solve(r,1,12,0,'collar32');"+\
        "if(!Array.isArray(x.mask)||x.mask.length!==4650)throw Error('wrong carrier');"+\
        "fs.writeFileSync(process.argv[2],JSON.stringify(x.mask)+'\\n',{flag:'wx'});"
    with tempfile.TemporaryDirectory() as dest:
        rpath=Path(dest)/"rows.json";mpath=Path(dest)/"mask.json"
        rpath.write_bytes(recanon(rows))
        subprocess.run(["node","-e",carrier_js,str(rpath),str(mpath)],check=True)
        raw=mpath.read_bytes()
        require(len(raw)==PARAMETERS["mask_bytes"] and sha(raw)==PARAMETERS["mask_sha256"],"the one original whole choice carrier before any new scientific audit")
        mask=json.loads(raw)
        require(recanon(mask)+b"\n"==raw,"original canonical ordered integer certificate")
        out=verify(rows,mask,PARAMETERS)
    rules(event)
    out.update(kind="R150_complete_physical_positive_mean_exact_rational_inequalities",original_matrix_run=RUN,
       restored_same_mask_carriers=1,original_mask_bytes=PARAMETERS["mask_bytes"],event=event,
       run=os.environ["GITHUB_RUN_ID"],attempt=1,source_sha256=sha(Path(__file__).read_bytes()),complete=True)
    raw=recanon(out)
    print("R150_FULL_POSITIVE_MEAN_AUDIT",raw.decode(),flush=True)
    print("R150_FULL_POSITIVE_MEAN_AUDIT_SHA256",sha(raw),flush=True)
if __name__=="__main__":main()
