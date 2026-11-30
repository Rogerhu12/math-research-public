"""New directed bilateral volume receipts on original cells, using only archived common anchors."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from importlib.metadata import version
import platform
import argparse, base64, gzip, hashlib, importlib.util, json, os, signal, subprocess, threading

TOP="topics/visible-flex-exact-nearby"
S=TOP+"/scripts/"
OWN=S+"fourfold_codazzi_cayley_anchor_first_volume.py"
BASE=S+"fourfold_codazzi_finite_negative_root_five_columns.py"
RELAY=S+"fourfold_codazzi_finite_original_native_input_exchange.py"
CAP=S+"fourfold_codazzi_r150_cayley_cap_log_receipt.py"
PARAM=TOP+"/notes/2026-11-29-R150-finite-native-received-inputs.json"
WF=".github/workflows/visible-exact-r150-cayley-anchor-first-volume.yml"
META=TOP+"/notes/2026-11-30-e4c2-anchor-volume-contract.md"
LAB=("whole","low1_64","mean","high65","leak129")
def need(ok,msg):
    if not ok:raise ValueError(msg)
def sha(x):return hashlib.sha256(x).hexdigest()
def canon(x):return (json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
def emit(k,d):print(k,canon(d).decode().rstrip(),flush=True)
def module(p,label):
    spec=importlib.util.spec_from_file_location(label,p)
    x=importlib.util.module_from_spec(spec);spec.loader.exec_module(x);return x
def steps(n):return sorted(set(range(0,n+1,32))|{n})
def stencil(points,panel):
    i=max(0,min(panel-3,len(points)-8))
    return points[i:i+8]
def rootup(x):
    d=1<<128
    n=(x.numerator*d*d+x.denominator-1)//x.denominator
    k=isqrt(n)
    return F(k+int(k*k<n),d)
def rootdown(x):
    d=1<<128
    return F(isqrt(x.numerator*d*d//x.denominator),d)
def get_anchors(cap,names,side):
    role=side+"_state";saved={};headers=hashlib.sha256();total=hashlib.sha256();size=0
    rec=None;final=None
    with cap.request("/actions/jobs/"+str(cap.JOB)+"/logs") as stream:
        for line in stream:
            size+=len(line);total.update(line);m=cap.LINE.match(line)
            if not m:continue
            kind,data=m.groups()
            if kind.endswith(b"ARRAY_HEADER"):
                need(rec is None,"previous saved anchor complete")
                h=json.loads(data);n=h.pop("chunks");headers.update(canon(h))
                if h["role"]==role and h["index"] in names:
                    need(h["shape"]==[257,128] and h["index"] not in saved,"whole unique 128-column anchor")
                    rec=h;parts=[]
            elif kind.endswith(b"ARRAY_CHUNK") and rec is not None:
                r,i,k,njoined,encoded=data.split(b" ",4)
                need((r.decode(),int(i),int(k),int(njoined))==(role,rec["index"],len(parts),n),"ordered anchor chunks")
                parts.append(encoded)
                if len(parts)==n:
                    comp=base64.b64decode(b"".join(parts),validate=True)
                    need(len(comp)==rec["gzip_bytes"] and sha(comp)==rec["gzip_sha256"],"compressed anchor")
                    raw=gzip.decompress(comp)
                    need(len(raw)==rec["bytes"]==257*128*8 and sha(raw)==rec["raw_sha256"],"exact common anchor")
                    saved[rec["index"]]=raw;rec=None
            elif kind.endswith(b"PROPOSAL_TERMINAL"):
                obj=json.loads(data);need(final is None,"single original terminal")
                final=obj["actual"];need(sha(canon(final))==obj["actual_sha256"]==cap.TERMINAL_SHA,"proposal actual")
    need(set(saved)==set(names) and rec is None and size==134785385 and total.hexdigest()==cap.LOG_SHA
         and final["whole_header_chain"]==headers.hexdigest()==cap.HEADERS_SHA,"whole log and all requested original anchors")
    return saved
def lagrange(nodes,mid,half):
    ans=[]
    for i,x in enumerate(nodes):
        poly=[F(1)]
        for j,y in enumerate(nodes):
            if i==j:continue
            a,b=(mid-y)/(x-y),half/(x-y)
            nxt=[F(0)]*(len(poly)+1)
            for k,coeff in enumerate(poly):
                nxt[k]+=coeff*a;nxt[k+1]+=coeff*b
            poly=nxt
        ans.append(poly)
    need([sum(row[k] for row in ans) for k in range(8)]==[1]+[0]*7,"exact polynomial partition")
    return ans
def reflect128(c,tc,cs):
    n=128;k=cs[0].lo.shape[1]
    za,zb=(c.zeros((tc.GRID,len(cs),k)) for _ in range(2))
    for i,x in enumerate(cs):
        a,b=c.sqrt_half*x[:n],c.sqrt_half*x[n+1:]
        za[1:n+1,i,:]=c.CBox(0.,-a);za[-n:,i,:]=c.CBox(0.,a[::-1])
        zb[1:n+1,i,:]=c.CBox(b);zb[-n:,i,:]=c.CBox(b[::-1])
        zb[0,i,:]=c.CBox(x[n])
    return tuple(tc.BatchRadialFourier.from_fourier(c,z,n,0.,0) for z in (za,zb))
def signed_poly(c,tc,weights,data,beg,end):
    ref=c.Box(data[0][:,beg:end]);cs=[]
    differences=[c.Box(v[:,beg:end])-ref for v in data[1:]]
    for k in range(8):
        v=ref if k==0 else c.Box(c.np.zeros(ref.lo.shape))
        for j,d in enumerate(differences,1):v=v+c.box(weights[j][k])*d
        cs.append(v)
    return reflect128(c,tc,cs)
def values(c,tc,res):
    """Per-column full angular/radial RMS upper and fixed-mean-in-radius lower."""
    np=c.np;absj=np.abs(c.modes)
    bands=(absj<=320,(absj>0)&(absj<=64),absj==0,absj>=65,absj>=129)
    allout={name:[None,None] for name in LAB}
    for row,p in enumerate(res):
        ell=c.legendre_coefficients(p.Fourier())
        sq=tc._square(c,ell.real)+tc._square(c,ell.imag)
        for name,mask in zip(LAB,bands):
            ints=c.reduce_box(sq[mask],axis=0)
            ss=c.Box(0.)
            for j in range(ints.lo.shape[0]):
                ss=ss+ints[j]*c.box(F(1,2*j+1))
            upper=c.add_upper(c.sqrt_upper(c.upper(ss)),p.error)
            low=[]
            a0=np.atleast_1d(ints[0].lo)
            for a,e in zip(a0,np.broadcast_to(p.error.hi,a0.shape)):
                low.append(max(F(0),rootdown(max(F(0),F(float(a))))-F(float(e))))
            allout[name][row]=([F(float(v)) for v in np.atleast_1d(upper.hi)],low)
    return {k:([a*a+b*b for a,b in zip(v[0][0],v[1][0])],
               [a*a+b*b for a,b in zip(v[0][1],v[1][1])]) for k,v in allout.items()}
def process(b,tree,old,side,halt):
    need(sha((tree/CAP).read_bytes())=="6d3294f03f59d57d98c8ac8001da22209895811e98084e56618b07a1cc120508","completed donor reader source")
    cap=module(tree/CAP,"r150_true_cap_source")
    n=4655 if side=="positive" else 3073
    pts=steps(n)
    panel_ids=[len(pts)-2] if side=="positive" else [len(pts)-3,len(pts)-2]
    needed={k for ip in panel_ids for k in stencil(pts,ip)}
    data=get_anchors(cap,needed,side)
    desc=json.loads((tree/PARAM).read_bytes());need(sha((tree/RELAY).read_bytes())==desc["source_sha256"],"fixed native input reader")
    relay=module(tree/RELAY,"r150_volume_native")
    inputs,tmp,manifest,roles,admitted=relay.admitted_portable(b,old,desc)
    import numpy as np
    import flint
    flint.ctx.prec=320
    c,tc,positive,_,helper,base,direction,offs,rows,read,chosen,ident=b.make_context(np,flint,inputs,tmp,manifest,roles,admitted)
    field=b.module(inputs/roles["wss_carrier"]["path"],"r150_volume_carrier")
    whole=field.partition(helper,rows,base,direction)
    payload=b.canonical([[i,k,str(l),str(r)] for i,k,l,r in whole])
    need(len(whole)==7728 and sha(payload)=="1d5b40e32b82f1db5e82a6a66c15b7dc9eb4f43a335c61e7ff27a5101300711f","same whole original plan")
    plan=([x for x in whole if x[2]>=helper.ROOT[1]] if side=="positive" else list(reversed(chosen)))
    need(len(plan)==n,"same complete side")
    node=([plan[0][2]]+[x[3] for x in plan] if side=="positive" else [plan[0][3]]+[x[2] for x in plan])
    arrays={i:np.frombuffer(raw,dtype="<f8").reshape(257,128) for i,raw in data.items()}
    ng=b.Angular(c,tc);sqtot={k:[F(0)]*128 for k in LAB};lowtot={k:[F(0)]*128 for k in LAB}
    chain=hashlib.sha256();cells=0
    emit("R150_ANCHOR_VOLUME_INPUT",{"side":side,"panels":[[pts[k],pts[k+1]] for k in panel_ids],
         "source_sha256":sha(Path(__file__).read_bytes()),"anchors":{str(i):sha(raw) for i,raw in data.items()},
         "native_actual":desc["actual_sha256"],"admit_sha256":sha(canon(ident))})
    for ip in panel_ids:
        ix=stencil(pts,ip);nodes=[node[k] for k in ix];vv=[arrays[k] for k in ix]
        for ci in range(pts[ip],pts[ip+1]):
            need(not halt.is_set(),"governing source changed")
            row,piece,l,r=plan[ci];h=r-l;need(h>0 and (side=="positive" or r<=helper.NEGATIVE_CUT),"exact cell/negative strict window")
            weights=lagrange(nodes,(r+l)/2,h/2)
            for endpoint,tau in ((l,-1),(r,1)):
                if endpoint in nodes:
                    need([sum(x*tau**j for j,x in enumerate(p)) for p in weights]==[int(x==endpoint) for x in nodes],"exact common signed endpoint")
            op=ng.coeffs(positive,helper,base,direction,offs,rows[row],piece,l,r,read)
            cell={k:[[],[]] for k in LAB}
            for beg in range(0,128,8):
                trial=signed_poly(c,tc,weights,vv,beg,beg+8)
                der=[p.radial_derivative(c.exact(2/h)) for p in trial]
                applied=ng.apply(op,trial)
                residual=tuple(ng.add(par,d,-g) for par,d,g in zip((-1,1),der,applied))
                need(all(p.degree<=320 for p in residual),"true full spatial support")
                result=values(c,tc,residual)
                for name,(up,lo) in result.items():
                    need(len(up)==len(lo)==8,"all simultaneous inputs")
                    cell[name][0].extend(up);cell[name][1].extend(lo)
            prefix={};scaled={}
            for name,(ups,los) in cell.items():
                u128=[int(rootup(x)*(1<<128)) for x in ups]
                l128=[int(rootdown(x)*(1<<128)) for x in los]
                scaled[name]=[u128,l128]
                ups=[F(x,1<<128)**2 for x in u128];los=[F(x,1<<128)**2 for x in l128]
                for j,(u,v) in enumerate(zip(ups,los)):
                    if side=="positive":
                        sqtot[name][j]+=h*u;lowtot[name][j]+=h*v
                    else:
                        sqtot[name][j]+=h*rootup(u);lowtot[name][j]+=h*rootdown(v)
                prefix[name]=[str(rootup(sum(ups[:96]))),str(rootup(sum(ups[96:]))),str(rootdown(max(los)))]
            raw=canon(scaled)
            record={"index":ci,"cell":[row,piece,str(l),str(r)],"all128_RMS_upper_and_radial_average_lower_at_scale_2m128_sha256":sha(raw),"row_RMS_96_32_and_one_lower":prefix}
            chain.update(canon(record));emit("R150_ANCHOR_VOLUME_CELL",dict(record,chain=chain.hexdigest(),whole=b.packet(raw)));cells+=1
    out={}
    for name in LAB:
        costs=[x if side=="positive" else x*x for x in sqtot[name]]
        lowers=[rootdown(x) if side=="positive" else x for x in lowtot[name]]
        out[name]={"HS_upper_columns_1_96":str(rootup(sum(costs[:96]))),"HS_upper_columns_97_128":str(rootup(sum(costs[96:]))),
                   "single_column_lower":str(max(lowers)),"lower_column_1based":1+lowers.index(max(lowers))}
    result={"side":side,"completed_cells":cells,"chain":chain.hexdigest(),"input_sha256":cap.TERMINAL_SHA,"charges":out,
            "norm":"positive L2_r L2_phi; negative strict L1_r L2_phi","true_full_response_proved":False,
            "all_source_frequencies_included":True,"maximum_output_support":320,"maximum_intermediate_primitive_support":224}
    emit("R150_ANCHOR_VOLUME_TERMINAL",{"actual_sha256":sha(canon(result)),"actual":result})
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--repo",type=Path,required=True);ap.add_argument("--original",type=Path,required=True)
    ap.add_argument("--side",choices=("positive","negative"),required=True);a=ap.parse_args()
    tree=a.repo.resolve();old=a.original.resolve()
    need(platform.python_version()=="3.12.14" and version("numpy")=="2.3.5" and version("python-flint")=="0.9.0" and os.environ.get("OPENBLAS_CORETYPE")=="Haswell" and all(os.environ.get(k)=="1" for k in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS")),"same directed numerical runtime")
    flags=set(next(line.split(":",1)[1] for line in Path("/proc/cpuinfo").read_text().splitlines() if line.startswith("flags")).split())
    need({"avx2","fma"}<=flags,"true Haswell scientific kernel")
    need(os.environ.get("GITHUB_REPOSITORY")=="Rogerhu12/math-research-public" and os.environ.get("GITHUB_RUN_ATTEMPT")=="1","first attempt")
    need(sha((tree/BASE).read_bytes())=="bd7caf54ae1b6ed219fa5e6dba6b5629005ae64ece1e3e4ca7b39e0394819e8a","source algebra")
    need(sha((tree/RELAY).read_bytes())=="2b61774f08520ff55db2823876af44501c8e4563f1162d0d4a5cbf73b1175009","complete input relay")
    b=module(tree/BASE,"r150_five_algebra")
    checks=dict(b.RULES)
    for p in (OWN,BASE,RELAY,CAP,PARAM,WF,META):
        checks[p]=b.sub("rev-parse",os.environ["GITHUB_SHA"]+":"+p,cwd=tree).strip()
    halt=threading.Event();done=threading.Event()
    def current():
        b.sub("pull","--rebase","origin","main",cwd=tree)
        need(all(b.sub("rev-parse","HEAD:"+p,cwd=tree).strip()==v for p,v in checks.items()),"governing sources")
    def monitor():
        while not done.wait(1800):
            try:current()
            except Exception:
                halt.set();os.kill(os.getpid(),signal.SIGTERM);return
    current();threading.Thread(target=monitor,daemon=True).start()
    try:process(b,tree,old,a.side,halt);current()
    finally:done.set()
if __name__=="__main__":main()
