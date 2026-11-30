"""Two shared parameters in the first regular positive-cell residual of the retained true192 trial."""
import argparse,base64,gzip,hashlib,json,os,platform,re,signal,threading
from fractions import Fraction as F
from pathlib import Path
from importlib.metadata import version
import fourfold_codazzi_complete192_first_root_residual as old

TOP=old.TOP
OWN=TOP+"/scripts/fourfold_codazzi_true192_first_positive_parameter_corners.py"
NOTE=TOP+"/notes/2026-11-30-true192-first-positive-common-parameters.md"
WF=".github/workflows/visible-exact-true192-first-positive-common-parameters.yml"
PHASE="270366cd50e7204853ada2da2d10452b74e465e35d9536a3bfc880e16b84e1ea"
RUN,JOB=46387338490,141740871753
EVENT="4586a79d06c90da1743a606de78c5f3f5d09deea"
LOG="d3fe0b84e488648638150b625e31c3ff71257e7cca383ec664ae131cc2e376b3"
TERM="edb2007a7254970e8ac65914b1257e9c8738381650e11b73eae8e044decd24bb"
NAMES=("whole","low64","high65","mean","tail129","tail193","mixed","tent")


def first_vertices(v,lib):
    info=lib.meta("/actions/jobs/"+str(JOB))
    v.need(info["run_id"]==RUN and info["head_sha"]==EVENT and info["conclusion"]=="success","one complete first-root donor")
    pat=re.compile(rb"^(?:\xef\xbb\xbf)?[0-9T:.\-]+Z (R150_DENSE192_STATE_HEADER|R150_DENSE192_STATE_CHUNK|R150_JOINT192_ROOT_TERMINAL) (.+?)\r?\n?$")
    wh=hashlib.sha256();size=0;head=raw=terminal=None
    with lib.req("/actions/jobs/"+str(JOB)+"/logs") as stream:
        for line in stream:
            wh.update(line);size+=len(line);m=pat.match(line)
            if not m:continue
            name,data=m.groups()
            if name.endswith(b"_HEADER"):
                rec=json.loads(data)
                if rec["ordinal"]!=1:continue
                v.need(head is None and raw is None and rec["role"]=="positive_local_vertices" and rec["shape"]==[7,385,128],"unique first polynomial")
                head=rec;parts=[]
            elif name.endswith(b"_CHUNK") and head is not None:
                role,ordinal,i,n,p=data.split(b" ",4)
                v.need((role.decode(),int(ordinal),int(i),int(n))==("positive_local_vertices",1,len(parts),head["chunks"]),"entire signed packet order")
                parts.append(p)
                if len(parts)==head["chunks"]:
                    packed=base64.b64decode(b"".join(parts),validate=True);raw=gzip.decompress(packed)
                    v.need(len(raw)==head["bytes"]==7*385*128*8 and len(packed)==head["gzip_bytes"] and v.sha(raw)==head["sha256"] and v.sha(packed)==head["gzip_sha256"],"all first signed polynomial vertices")
                    head=None
            elif name.endswith(b"_TERMINAL"):
                d=json.loads(data);terminal=d["actual"]
                v.need(d["actual_sha256"]==v.sha(v.canon(terminal))==TERM and terminal["complete"] and terminal["side"]=="positive","same complete scientific terminal")
    v.need(raw is not None and head is None and terminal and size==115987107 and wh.hexdigest()==LOG,"complete archival input")
    return raw


def true_gap(v,c,lo,hi,mid):
    np=c.np
    v.need(np.array_equal(lo[:96],hi[:96]) and np.array_equal(lo[192:],hi[192:]) and np.array_equal((lo+hi)/2,mid),"prescribed exact ordinary and mean root coordinates")
    low=np.zeros(mid.shape);high=np.zeros(mid.shape)
    for j in range(97,193):
        factor=(c.exact(4*j).log()*(-c.exact(1)/3)).exp()
        for k in range(128):
            given=F(lo[192+j,k])-int(j-1==k)
            v.need((4*j)*F(lo[j-1,k])**3<=given**3<=(4*j)*F(hi[j-1,k])**3,"same exact signed algebraic root")
            ball=c.arb_box(factor*c.exact(given)-c.exact(F(mid[j-1,k])))
            low[j-1,k],high[j-1,k]=float(ball.lo),float(ball.hi)
    return c.Box(low,high)


def shifts(v,c,nodes,states,gap,zmax,width):
    # P(start+x*width)=sum(T_l x^l); avoid a separate interval for the same small x in 7 cardinal terms.
    mat=v.lagrange(nodes,nodes[0],width)
    diff=[c.Box(s)-c.Box(states[0]) for s in states[1:]]
    powers=[]
    for l in range(1,8):
        y=c.Box(c.np.zeros(states[0].shape))
        for k,d in enumerate(diff,1):y=y+c.box(mat[k][l])*d
        powers.append(y)
    cap=c.absolute(gap)+c.absolute(powers[0])+c.absolute(powers[1])
    for l,y in enumerate(powers[2:],3):cap=cap+c.box(zmax**(l-2))*c.absolute(y)
    fee=(c.box(2*zmax*zmax/width)*cap).hi
    extra=c.Box(-fee,fee)
    y=gap
    for l,x in enumerate(powers,1): y=y+c.box((-1)**(l+1)*zmax**l)*x
    return (gap/c.box(width)+extra,y/c.box(width*(1+zmax))+extra),float(c.np.max(fee))


def full_ops(ang,c,tc,positive,helper,base,direction,offs,row,piece,lo,hi,read):
    if lo<helper.CONTROL[1]:raise ValueError("root support shares only the fixed intrinsic coefficients")
    ss={k:ang.center(tc.scalar_taylor(c,row["intrinsic_midpoint_jets"],row["intrinsic_whole_third_jets"],k,*row["interval"],lo,hi,read),1) for k in ("beta","K","gamma","s")}
    be,K,ga,s=(ss[k] for k in ("beta","K","gamma","s"))
    (u0,v0),_=positive.cubic_pair(c,tc,helper,base,offs["base"],piece,lo,hi,"base")
    (du,dv),_=positive.cubic_pair(c,tc,helper,direction,offs["direction"],piece,lo,hi,"direction")
    P,A=ang.prod,ang.add
    weight=ang.scalar(c.exact(helper.DELTA))
    du=P(weight,du,-1);dv=P(weight,dv,1);v0=A(1,v0,s)
    def build(u,w,quadratic):
        b=-be;kw=P(K,w,1);u2=P(u,u,1);kv2=P(kw,w,1);uw=P(u,w,-1)
        z=ang.scalar(0);one=z if quadratic else ang.scalar(1)
        up=ang.center(u.derivative(),1);wp=ang.center(w.derivative(),-1)
        speed=z if quadratic else P(ga,ang.center(w.mean(),1),1)
        return dict(d=P(b,A(1,u2,kv2).primitive(),-1),speed12=P(speed,K,1),speed21=-speed,
            l11=P(b,A(1,3*u2,kv2,one),1),l12=P(2*b,P(K,uw,-1),-1),
            l21=P(2*b,uw,-1),l22=P(be,A(1,one,-u2,-3*kv2),1),
            inner1=u,inner2=kw,nonlocal1=P(2*b,up,1),nonlocal2=P(2*b,wp,-1),
            mean1=z if quadratic else P(P(ga,K,1),wp,-1),mean2=z if quadratic else P(-ga,up,1))
    return [build(A(-1,u0,-du),A(1,v0,-dv),False),build(A(-1,u0,du),A(1,v0,dv),False),build(du,dv,True)]


def work(v,b,t,original):
    import numpy as np
    import flint
    flint.ctx.prec=320
    lib=v.module(t/old.LIB,"corner192_read")
    archive,rec=old.receive(v,lib,json.loads((t/old.CFG).read_bytes()),"positive",1)
    v.need(rec["sha256"]=="9639a88473373dd1e670fa2541af7a1d0bf2c29f5ff769ef14864ebcdd425eac" and rec["scientific_actual_sha256"]=="ca88bfb6f3dfe464ac4bc7d31577a4435c2bcad7f4148b997d2c1e493a9381b0","same entire original mixed graph")
    raw=first_vertices(v,lib)
    vertex=np.frombuffer(raw,dtype="<f8").reshape(7,385,128)
    saved={key:np.frombuffer(x,dtype="<f8").reshape(385,128) for key,x in archive.items()}
    left=saved["positive_state_192",0];right=saved["positive_state_192",1]
    v.need(np.isfinite(vertex).all() and np.array_equal(vertex[-1],right),"every original signed vertex and exterior joint")
    states=[left,*vertex]
    relay=v.module(t/v.RELAY,"corner192_native");par=json.loads((t/v.PARAM).read_bytes())
    inp,tmp,manifest,roles,admitted=relay.admitted_portable(b,original,par)
    c,tc,pos,_,helper,base,direction,offs,rows,read,chosen,ident=b.make_context(np,flint,inp,tmp,manifest,roles,admitted)
    field=b.module(inp/roles["wss_carrier"]["path"],"corner192_partition")
    whole=field.partition(helper,rows,base,direction)
    v.need(v.sha(v.canon([[i,t0,str(a),str(z)] for i,t0,a,z in whole]))=="1d5b40e32b82f1db5e82a6a66c15b7dc9eb4f43a335c61e7ff27a5101300711f","true full radial chart")
    row,piece,l,r=next(g for g in whole if g[2]>=helper.ROOT[1])
    v.need((l,r)==(F(2383968743003,10**13),F(1192029371497,5*10**12)) and l==helper.ROOT[1],"exact original R218 first regular panel")
    length=r-l;h=length/2;mid=(r+l)/2
    nodes=[l+length*F(j,7) for j in range(8)]
    gap=true_gap(v,c,saved["common_root_lower_192",0],saved["common_root_upper_192",0],left)
    zmax=(l-helper.ROOT[0])/length;sh,rad=shifts(v,c,nodes,states,gap,zmax,length)
    v.need(0<zmax<F(101,10**9),"entire positive root parameter")
    ang=b.Angular(c,tc);ops=full_ops(ang,c,tc,pos,helper,base,direction,offs,rows[row],piece,l,r,read)
    masks=old.modal_masks(c)
    def weights(p):
        a=[c.arb_box((c.exact(1+16*int(j)**2).log()*p).exp()) for j in c.modes]
        return c.Box(np.array([float(x.lo) for x in a]),np.array([float(x.hi) for x in a]))
    wt=[weights(-c.exact(2)/3),weights(c.exact(-1))]
    mat=v.lagrange(nodes,mid,h)
    stats={k:[] for k in NAMES};tags={str(z)+":"+str(s):{k:[] for k in NAMES} for z in range(2) for s in range(3)}
    for j in range(0,128,4):
        group={k:[F(0)]*4 for k in NAMES}
        for zi,shift in enumerate(sh):
            y=old.poly(c,tc,mat,states,h,mid,r,shift,j,j+4)
            der=[p.radial_derivative(c.exact(1/h)) for p in y]
            samples=[]
            for oi,op in enumerate(ops):
                f=ang.apply(op,y)
                res=f if oi==2 else tuple(ang.add(parity,dy,-a) for parity,dy,a in zip((-1,1),der,f))
                v.need(all(x.degree<=384 and x.error_degree<=384 for x in res),"entire original physical support")
                vals={k:pair[0] for k,pair in old.modal_costs(v,c,tc,res,masks,wt).items()}
                for k in NAMES:tags[str(zi)+":"+str(oi)][k].extend(vals[k])
                samples.append(vals)
            for k in NAMES:
                for col in range(4):
                    ck=max(samples[0][k][col],samples[1][k][col])+samples[2][k][col]
                    group[k][col]=max(group[k][col],ck)
        for k in NAMES:stats[k].extend(group[k])
        v.emit("TRUE192_SHARED_FIRST_PREFIX",{"completed_columns":j+4,"support":384})
    def results(cols):
        allj=[];ds=[]
        for i in range(128):
            l0,hi,me=(cols[k][i] for k in ("low64","high65","mean"))
            q=length*(F(81,64)/F(".83")*(l0*l0+hi*hi)+F(".500576")**2*me**2/27)
            d=length*cols["tent"][i];ds.append(d);allj.append(F("7.83")*(F("3.877496")*v.rootup(q)+d))
        return [str(v.rootup(sum(x*x for x in allj[z]))/F(".73524916")) for z in (slice(0,96),slice(96,128))]
    payload=v.canon({k:[str(x) for x in stats[k]] for k in NAMES})
    packets={"value":b.packet(payload),"sha256":v.sha(payload)}
    v.emit("TRUE192_SHARED_FIRST_COLUMNS",packets)
    obj=dict(run=os.environ["GITHUB_RUN_ID"],event=os.environ["GITHUB_SHA"],source_sha256=v.sha((t/OWN).read_bytes()),
        original_vertex_sha256=v.sha(raw),donor_scientific_actual=TERM,original_cell=[row,piece,str(l),str(r)],true_root_bracket=[str(x) for x in helper.ROOT],
        selected_delta_absolute=str(helper.DELTA),common_root_variable_upper=str(zmax),root_chord_entry_error_max_hex=rad.hex(),
        whole_cost_96_32=results(stats),corner_costs_96_32={s:results(d) for s,d in tags.items()},
        complete=True,root_and_exterior_interfaces_same=True,whole_positive_response_and_infinite_graph_paid=False)
    v.emit("TRUE192_SHARED_FIRST_TERMINAL",{"actual":obj,"actual_sha256":v.sha(v.canon(obj))})


def main():
    pp=argparse.ArgumentParser();pp.add_argument("--repo",type=Path,required=True);pp.add_argument("--original",type=Path,required=True)
    args=pp.parse_args();tree=args.repo.resolve()
    v=old.module(tree/old.VOL,"corner192_volume");b=v.module(tree/v.BASE,"corner192_original")
    v.need(v.sha((tree/old.OWN).read_bytes())==PHASE and os.environ.get("GITHUB_RUN_ATTEMPT")=="1" and os.environ.get("GITHUB_REPOSITORY")=="Rogerhu12/math-research-public","pinned genuine first computation")
    v.need(platform.python_version()=="3.12.14" and version("numpy")=="2.3.5" and version("python-flint")=="0.9.0" and os.environ.get("OPENBLAS_CORETYPE")=="Haswell" and all(os.environ.get(x)=="1" for x in ("OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS")),"fixed directed backend")
    flags=set(next(s.split(":",1)[1] for s in Path("/proc/cpuinfo").read_text().splitlines() if s.startswith("flags")).split())
    v.need({"avx2","fma"}<=flags,"original Haswell arithmetic")
    deps=[OWN,WF,NOTE,old.OWN,old.VOL,old.LIB,old.CFG,v.BASE,v.RELAY,v.PARAM]
    paths=dict(b.RULES);event=os.environ["GITHUB_SHA"]
    for k in deps:paths[k]=b.sub("rev-parse",event+":"+k,cwd=tree).strip()
    def check():
        before=b.sub("rev-parse","HEAD",cwd=tree).strip();b.sub("pull","--rebase","origin","main",cwd=tree)
        after=b.sub("rev-parse","HEAD",cwd=tree).strip();v.emit("TRUE192_COMMON_PULL",{"before":before,"after":after})
        v.need({k:b.sub("rev-parse",after+":"+k,cwd=tree).strip() for k in paths}==paths,"all actual governed science files")
    done=threading.Event()
    def watch():
        while not done.wait(1500):
            try:check()
            except BaseException:os.kill(os.getpid(),signal.SIGTERM);return
    check();threading.Thread(target=watch,daemon=True).start()
    try:work(v,b,tree,args.original.resolve());check()
    finally:done.set()


if __name__=="__main__":main()
