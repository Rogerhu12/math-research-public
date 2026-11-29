"""First actual ASQ28 reception in original natural output and model input indices.

All old scientific owners remain uncalled except the expressly allowed GRID
carrier branch. Old private finite carriers must reproduce their entire SHA.
Only the new two-band, ordered-matrix and complete-local bounds are reported.
"""
import argparse,base64,contextlib,fcntl,hashlib,importlib.util,json,os,platform
from pathlib import Path
import subprocess,sys,tempfile,time,traceback,signal
from fractions import Fraction as Q

TOP="topics/visible-flex-exact-nearby"
SOURCE=TOP+"/scripts/fourfold_codazzi_r150_natural_frequency_reception.py"
DCP_SHA="d85c0d55f82e50d9f061756a4d132db6780992654f3c01fbf5ae9a03657c44df"
RULES={"README.md":"99c5ad8d06e939e6cfbbab1afdeffa5463f15f18",
       TOP+"/README.md":"7e2b93d66ee7dc61b0962cd6f2545dceb01daf12"}
PARAMETERS={"bits":320,"grid":8192,"natural_low":[97,1023],"intermediate":2240,
            "alpha_degree":2048,"original_inputs":[97,4288],"radial_slabs":16,
            "new_high_bands":[[1024,4096],[4097,1048576]],"new_high_ratio":"9/8"}
TARGETS=["two_complete_higher_natural_source_bands",
         "ordered_927_by_4192_finite_reception",
         "complete_local_source_right_action_with_infinite_tail"]
GLW_BYTES=17192
GLW_SHA="6a3c2d3ad1e26fcc032d37124a3448083b6af1ea9effc4e18904fcb3f29b76dc"

def require(v,msg):
    if not v:raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def encode(v):return (json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)+"\n").encode()
def atomic(p,b):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    q=p.with_name(p.name+".partial");q.write_bytes(b);os.replace(q,p)
def load(p,label):
    s=importlib.util.spec_from_file_location(label,p);m=importlib.util.module_from_spec(s)
    sys.modules[label]=m;s.loader.exec_module(m);return m
def transport_env():
    e=dict(os.environ)
    if e.get("GITHUB_TOKEN"):
        e.update(GIT_CONFIG_COUNT="2",GIT_CONFIG_KEY_0="credential.helper",GIT_CONFIG_VALUE_0="",
                 GIT_CONFIG_KEY_1="http.https://github.com/.extraheader",
                 GIT_CONFIG_VALUE_1="Authorization: Basic "+base64.b64encode(("x-access-token:"+e["GITHUB_TOKEN"]).encode()).decode())
    return e
def clean_env():
    return {k:v for k,v in os.environ.items() if k!="GITHUB_TOKEN" and not k.startswith("GIT_CONFIG_")}
@contextlib.contextmanager
def transport_lock(repo):
    with (repo/".git/r150-asq28-transport.lock").open("a") as f:
        fcntl.flock(f,fcntl.LOCK_EX);yield
def git(repo,*args):
    p=subprocess.run(["git",*args],cwd=repo,env=transport_env(),stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    require(p.returncode==0,"git transport: "+p.stderr.decode(errors="replace")[-1800:])
    return p.stdout
def read(repo,commit,path,known):
    with transport_lock(repo):
        if commit not in known:
            git(repo,"fetch","--quiet","--no-tags","--depth=1","--filter=blob:none","origin",commit);known.add(commit)
        return git(repo,"show",commit+":"+path)
def checked(raw,s):
    require(len(raw)==s["bytes"] and sha(raw)==s["sha256"] and
            hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==s["git_blob_sha"],
            "whole original input: "+s["path"])
    return raw
def rules(repo):
    for p,b in RULES.items():require(git(repo,"rev-parse","HEAD:"+p).decode().strip()==b,"read changed rules before continuing: "+p)
def pull(repo):
    with transport_lock(repo):
        git(repo,"-c","gc.auto=0","pull","--rebase","--quiet","origin","main")
        rules(repo);return git(repo,"rev-parse","HEAD").decode().strip()

def stage(repo,inputs,m,head):
    known={head}
    for s in m["files"]:
        raw=checked(read(repo,head,s["path"],known),s);atomic(inputs/s["path"],raw)
    raw=(inputs/m["DCP"]["manifest"]["path"]).read_bytes()
    require(sha(raw)==DCP_SHA,"entire original DCP definition")
    dm=json.loads(raw)
    require(len(dm["files"])==269 and len(dm["historical_inputs"])==53,"all322 original DCP ancestors")
    for s in dm["files"]+dm["historical_inputs"]:
        raw=checked(read(repo,s.get("commit",head),s["path"],known),s)
        p=inputs/s["path"]
        if p.exists():require(p.read_bytes()==raw,"one unchanged original path")
        else:atomic(p,raw)
    return dm

def finite_model_checks(acb,acb_poly,arb):
    # Independent Fourier character and exact integer-convolution sign tests.
    v=[acb(0,2*arb.pi()*j/8).exp() for j in range(8)]
    z=acb.dft(v)
    require((z[1]/8).contains(1) and all(z[k].contains(0) for k in range(8) if k!=1),
            "forward DFT uses the physical negative Fourier sign")
    L,A=6,2
    row=[acb(0)]+[acb(0,4*l*l*l) for l in range(1,L+1)]
    alpha={-2:acb(2,-1),-1:acb(1,2),0:acb(0),1:acb(1,-2),2:acb(2,1)}
    conv=acb_poly([acb(0)]+[row[l]/acb(0,4*l) for l in range(1,L+1)])*acb_poly([alpha[A-i] for i in range(2*A+1)])
    for k in range(1,L+A+1):
        direct=sum((acb(l*l)*alpha.get(l-k,acb(0)) for l in range(1,L+1)),acb(0))
        require(conv[k+A]==direct,"complete reversed alpha convolution at original input k")

def glw_child(a,m,inputs):
    sys.path.insert(0,str(inputs/TOP/"scripts"))
    import fourfold_codazzi_collar_laurent_owner as O
    from flint import arb,ctx
    ctx.prec=320
    known=set()
    c,arr,major,num,tail,outer,ids=O.receive(lambda co,p:read(a.repo,co,p,known))
    require(len(ids)==112,"all112 original whole GLW inputs")
    lo_root,hi_root=map(Q,O.ROOT)
    step=O.exact((hi_root-O.CUT)/16)
    original_low=[z for z in O.bands() if z[1]<=1023]
    individual=[arb(0) for _ in range(927)]
    new_integrals=[arb(0),arb(0)]
    plans=[]
    for start,stop in PARAMETERS["new_high_bands"]:
        plan=[];lo=start
        while lo<=stop:
            hi=min(stop,lo*9//8);plan.append((lo,hi));lo=hi+1
        plans.append(plan)
    for r in range(16):
        rho=O.exact((lo_root-O.CUT)*Q(r,16)).union(O.exact((hi_root-O.CUT)*Q(r+1,16)))
        geom=O.T.geometry(arr,major,num,tail[O.WIDTH],outer,rho)
        # Necessary same-byte carrier only: no old joint block/norm is evaluated.
        for lo,hi in original_low:
            rows,_=O.T.rows(geom,c,lo,hi);weights=O.W.compress(rows)
            for j in range(lo,hi+1):
                fee=O.W.full_cost(O.W.band(weights,j,j,True))
                individual[j-97]=(individual[j-97]+step*fee).upper()
        for k,plan in enumerate(plans):
            block=O.W.zero()
            for lo,hi in plan:
                rows,_=O.T.rows(geom,c,lo,hi)
                block=O.W.merge(block,O.W.band(O.W.compress(rows),lo,hi,True))
            new_integrals[k]=(new_integrals[k]+step*O.W.full_cost(block)).upper()
        print("ASQ28_NEW_HIGH_RADIAL",r+1,16,flush=True)
    coef=O.exact(Q(719,1000))*2039*2
    carrier=O.canonical(dict(input_labels=[97,1023],reference="true terminal Ai",original_signed_norm="natural H^-4/3",
               role="per single natural input to physical waist before common right normalizers",
               physical_waist_uppers=O.enc([coef*x for x in individual])))
    require(len(carrier)==GLW_BYTES and sha(carrier)==GLW_SHA,"entire old927 input carrier, never a replacement")
    atomic(a.private/"same-original-927-columns.json",carrier)
    data={"parameters":PARAMETERS,"whole_original_inputs_sha256":sha(O.canonical(ids)),
          "new_plan_sha256":sha(O.canonical(plans)),"radial_slabs":16,
          "pre_J_Hminus5over3_integrals":[x.upper().str(90) for x in new_integrals],
          "complete":True,"old_scientific_targets_called":0,"old_individual_sha256":GLW_SHA}
    atomic(a.private/"new-high-source.json",encode(data))

def math_stage(data,private,emit,heartbeat):
    import flint
    from flint import arb,acb,acb_poly
    flint.ctx.prec,flint.ctx.cap=320,9
    bfp=data["BFP_context"];old=bfp["original_OT"];ot=bfp["UACT"]["admitted"]["owner"]
    api=ot.directed_api(flint);api.midpoint_real=lambda z:z.mid()
    api.midpoint_complex=lambda z:api.acb(z.real.mid(),z.imag.mid())
    bfp["BFP_owner"]=data["BFP_owner"]
    def progress(label,fields):print("ASQ28_CARRIER",label,json.dumps(fields,sort_keys=True),flush=True)
    grid_dir=private/"original-AS";grid_raw=(grid_dir/"complete-original-AS-grid.json").read_bytes()
    bfp["carriers"].restore_original_alpha_from_saved_grid(api,old,ot,grid_raw,grid_dir,progress)
    ab=(grid_dir/"complete-original-AS-alpha-trial.json").read_bytes()
    require(len(ab)==95675 and sha(ab)=="df6ed2ab4f3b12ecb6f3510401995291bcc989fa89f92f3712496845962d2e85",
            "same2048 exact original alpha pairs")
    alpha_pairs=json.loads(ab)["all_positive_exact_pairs"]
    original_grid,_=data["carriers"].restore_IR_grid_only(api,old,ot,private,progress)
    grid=data["pure"].complete_new_grid(api,original_grid,old["states"][1],old["prior"]["K_sines"],old["prior"]["K_cosines"])
    raw=encode({"kind":"DCP_complete_8192_inverse_density_grid_v1",
                "original4096_sha256":old["IR"]["actual"]["private_grid_receipt"]["sha256"],
                "all_balls":[x.str(110) for x in grid]})
    require(len(raw)==879740 and sha(raw)=="f42e79d60ed2cdf6d76587d7da10fd64c1eb85dec7c2d59ac27dcc3652b06225",
            "same complete8192 inverse-density lift")
    grid=[arb(s) for s in json.loads(raw)["all_balls"]]
    model,_,receipt=data["carriers"].restore_original_model(api,old,ot,bfp["UACT"]["admitted"]["actual"],private)
    require(receipt["sha256"]=="037354a0b051a4a251e0d4be858e49e897c1b924d2e92b8c7e67c4fad05f4ae1","same OT2240 carrier")
    omega=arb(old["AS"]["actual"]["global_bounds"]["complete_exact_rotation_ball"])
    mu=ot.whole_ball(api,old["AS"]["actual"]["copied_original_records"]["complete_signed_mu"])
    g=[]
    for k in range(97,4289):
        if k<=2240:reciprocal=model[k-1]
        else:
            theta=2*k*omega+arb.pi()/4;den=theta.cos()-(-mu/2)*theta.sin()/(4*k)
            require(not den.contains(0),"genuine unlisted finite input denominator")
            reciprocal=1/den
        g.append(min((abs(reciprocal)/(4*k)).upper(),arb("0.573")))
    N,L=8192,2240
    steps=[acb(0,4*x).exp() for x in grid];powers=[acb(1) for _ in grid]
    matrix=[[acb(0)]*(L+1) for _ in range(927)]
    alias_j=[(arb(j)/64).exp() for j in range(97,1024)]
    denom=1-(-arb(N)/64).exp()
    for l in range(1,L+1):
        powers=[x*y for x,y in zip(powers,steps)]
        transform=acb.dft(powers)
        common=2*((-arb(N)+arb("1.026")*l)/64).exp()/denom
        for i,j in enumerate(range(97,1024)):
            fee=(common*alias_j[i]).upper();z=transform[j]/N
            matrix[i][l]=acb(z.real+arb(0,fee),z.imag+arb(0,fee))
        if l%64==0:
            print("ASQ28_COMPLETE_K_COLUMNS",l,L,flush=True);heartbeat()
    positives=[acb(api.rational(Q(x)),api.rational(Q(y))) for x,y in alpha_pairs]
    require(len(positives)==2048,"all2048 alpha modes")
    def alpha(k):
        if k==0:return acb(0)
        z=positives[abs(k)-1];return z if k>0 else acb(z.real,-z.imag)
    alpha_reverse=acb_poly([alpha(2048-i) for i in range(4097)])
    old_raw=(private/"same-original-927-columns.json").read_bytes()
    require(len(old_raw)==GLW_BYTES and sha(old_raw)==GLW_SHA,"same entire original single-label input")
    bj=[]
    for x in json.loads(old_raw)["physical_waist_uppers"]:
        n,d=x.as_integer_ratio()
        bj.append((arb(n)/d*arb("80.58")/(arb(".719")*2039*2)).upper())
    require(len(bj)==927,"all original natural output labels")
    columns=[arb(0) for _ in range(4192)]
    for i,j in enumerate(range(97,1024)):
        row=matrix[i]
        product=acb_poly([acb(0)]+[row[l]/acb(0,4*l) for l in range(1,L+1)])*alpha_reverse
        weight=(arb(4*j)/(arb(1+16*j*j)**(arb(2)/3))*bj[i]).upper()
        for k in range(97,4289):
            z=(row[k] if k<=L else acb(0))-product[k+2048]
            columns[k-97]=(columns[k-97]+weight*abs(z).upper()).upper()
        matrix[i]=None
        if (i+1)%32==0:
            print("ASQ28_COMPLETE_NATURAL_ROWS",i+1,927,flush=True);heartbeat()
    first=sum((x*x*y*y for x,y in zip(columns,g)),arb(0)).sqrt().upper()
    GL=max((4*k*g[k-97]).upper() for k in range(97,2241))
    dj=(arb(".000053")*(1+arb("1.43")/4)*arb("1.28")
        +arb("1.013")*arb(".348")/388*arb("1.28")
        +arb(".0000064")*(1+arb(".491")/4)*arb("1.28")
        +arb("1.013")*arb(".0000002211")*(GL+arb(".491")*arb("1.28"))).upper()
    BJ=min(arb(237),sum((x*x for x in bj),arb(0)).sqrt().upper())
    low=(arb("10.611")*(first+BJ/(arb(388)**(arb(1)/3))*dj)).upper()
    colraw=encode([x.upper().str(90) for x in columns])
    emit(1,{"finite_weighted_column_square_root":first.str(90),"true_operator_error":dj.str(90),
            "natural_low_joint_bound":BJ.str(90),"physical_low_bound":low.str(90),
            "column_count":4192,"natural_rows":927,"intermediate_columns":2240,
            "all_2048_alpha_shifts":True,"both_alias_rays":True,"input_g_not_output_g":True,
            "whole_column_upper_sha256":sha(colraw)})
    return low

def high_bound(raw):
    from flint import arb
    h=json.loads(raw);require(h["complete"] and h["parameters"]==PARAMETERS,"new two complete high bands")
    bounds=[]
    for start,x in zip((1024,4097),h["pre_J_Hminus5over3_integrals"]):
        B=(arb("80.58")*arb(x)).upper()
        gain=arb(4*start)**(-arb(1)/3)
        tm=arb("1.048")*arb("1.11")*arb(".573")*(1+arb("1.43")/388)*gain
        th=min((arb("1.048")*arb("1.11")*arb("1.28")*(1+arb("1.43")/388)*gain).upper(),
               (arb("1.061")*arb("2.5")*arb("1.001")*arb("1.28")*arb(4*2**20)**(-arb(1)/3)).upper())
        fee=(arb("10.611")*B*(tm*tm+th*th).sqrt()).upper()
        bounds.append({"first_natural_mode":start,"pre_J_integral":x,"natural_operator_bound":B.str(90),
                       "complete_right_action":fee.str(90)})
    return {"bands":bounds,"same_source_sha256":sha(raw),"infinite_natural_source_right_action":"0.015",
            "original_input_windows":[[97,1048576],[1048577,"infinity"]]}

def main():
    ap=argparse.ArgumentParser()
    for key in ("repo","manifest"):ap.add_argument("--"+key,type=Path,required=True)
    ap.add_argument("--manifest-sha",required=True);ap.add_argument("--glw-only",action="store_true")
    ap.add_argument("--inputs",type=Path);ap.add_argument("--private",type=Path)
    a=ap.parse_args();a.repo=a.repo.resolve()
    raw=a.manifest.read_bytes();m=json.loads(raw)
    require(sha(raw)==a.manifest_sha and m["parameters"]==PARAMETERS and m["targets"]==TARGETS,"whole new entry")
    require(os.environ.get("GITHUB_ACTIONS")=="true" and os.environ.get("GITHUB_REPOSITORY")=="Rogerhu12/math-research-public"
            and os.environ.get("GITHUB_RUN_ATTEMPT")=="1","one first actual new ASQ28 entry")
    require(platform.python_version()=="3.12.14","original carrier Python")
    if a.glw_only:
        for s in m["files"]:checked((a.inputs/s["path"]).read_bytes(),s)
        glw_child(a,m,a.inputs);return
    require(not any(n in sys.modules for n in ("flint","numpy","scipy")),"metadata before numerical import")
    temporary=Path(tempfile.mkdtemp(prefix="R150-ASQ28-",dir=os.environ["RUNNER_TEMP"]))
    inputs=temporary/"inputs";private=temporary/"private";private.mkdir();children=[]
    state={"kind":"R150_original_order_natural_frequency_actual","manifest_sha256":a.manifest_sha,
           "parameters":PARAMETERS,"run":os.environ["GITHUB_RUN_ID"],"attempt":1,
           "event":os.environ["GITHUB_SHA"],"complete":False,"completed_targets":[],"records":{},
           "old_scientific_targets_called":0,"failure":None}
    def save():
        b=encode(state);require(len(b)<60000,"whole small scalar actual")
        atomic(temporary/"actual.json",b)
        print("R150_ASQ28_PREFIX",len(b),sha(b),b.decode().strip(),flush=True)
    def emit(i,value):
        require(len(state["completed_targets"])==i,"retain the whole new target prefix")
        state["records"][TARGETS[i]]=value;state["completed_targets"].append(TARGETS[i]);save()
    try:
        head=pull(a.repo);state["checkout"]=head;dm=stage(a.repo,inputs,m,head)
        own={s["role"]:s for s in m["files"]}
        require(sha(Path(__file__).read_bytes())==own["science"]["sha256"],"exact actual new source")
        cfc=load(inputs/own["cfc"]["path"],"_ASQ28_whole_DCP_parent")
        parent=cfc.completed_parent(inputs,m["DCP"])
        data=parent["owner"].admit_complete_inputs(parent["contents"],parent["specs"],parent["manifest"],parent["paths"])
        from importlib.metadata import version
        require({k:version(k) for k in ("python-flint","numpy","scipy")}==
                {"python-flint":"0.9.0","numpy":"2.3.5","scipy":"1.17.0"},"pinned original carrier and directed runtime")
        import flint
        flint.ctx.prec=320
        finite_model_checks(flint.acb,flint.acb_poly,flint.arb)
        state["DCP_parent_run"]="46124617641/1";state["old_carrier_targets"]=["AS_grid","alpha2048","phat8192","OT2240","GLW927"]
        require(parent["actual"]["identity"]["run_id"]=="46124617641" and parent["actual"]["saved_record_count"]==18,
                "all original successful DCP18")
        manifest_path=temporary/"entry.json";atomic(manifest_path,raw)
        original_manifest=temporary/"original-DCP.json";atomic(original_manifest,parent["manifest_raw"])
        input_map=temporary/"DCP-map.json";atomic(input_map,encode({k:str(p) for k,p in parent["paths"].items()}))
        env=clean_env();env.pop("OPENBLAS_CORETYPE",None)
        log_grid=(temporary/"GRID.log").open("wb")
        command=[sys.executable,str(parent["paths"]["science"]),"--manifest",str(original_manifest),
                 "--manifest-sha",DCP_SHA,"--input-map",str(input_map),"--output",str(temporary/"unused-DCP-output.json"),
                 "--checkout",head,"--carrier-mode","GRID","--carrier-directory",str(private/"original-AS"),
                 "--carrier-receipt",str(private/"GRID.json")]
        grid_child=subprocess.Popen(command,env=env,stdout=log_grid,stderr=subprocess.STDOUT,start_new_session=True);children.append(grid_child)
        log_glw=(temporary/"GLW.log").open("wb")
        glw=subprocess.Popen([sys.executable,str(Path(__file__).resolve()),"--repo",str(a.repo),"--manifest",str(manifest_path),
                             "--manifest-sha",a.manifest_sha,"--glw-only","--inputs",str(inputs),"--private",str(private)],
                             env=clean_env(),stdout=log_glw,stderr=subprocess.STDOUT,start_new_session=True);children.append(glw)
        started=time.monotonic();next_pull=started+1800;next_report=started;received=False
        def heartbeat():
            nonlocal next_pull
            now=time.monotonic()
            if now>=next_pull:
                state["latest_rule_checked_head"]=pull(a.repo);next_pull=now+1800
            require(now-started<20200,"preserve completed new targets before the job limit")
        while any(p.poll() is None for p in children):
            now=time.monotonic()
            if (private/"new-high-source.json").exists() and not received:
                import flint;flint.ctx.prec=320
                emit(0,high_bound((private/"new-high-source.json").read_bytes()));received=True
            heartbeat()
            if now>=next_report:
                print("ASQ28_INPUT_STATUS",int(now-started),grid_child.poll(),glw.poll(),flush=True);next_report=now+60
            require(now-started<12500,"input/new-band child budget; preserve completed scalar targets")
            time.sleep(3)
        log_grid.close();log_glw.close()
        # Both child outcomes and any complete high-band target must survive
        # an unrelated carrier failure, including completion in the last poll.
        state["child_outcomes"]={}
        for p,label,log in ((grid_child,"GRID",temporary/"GRID.log"),(glw,"GLW/new-high",temporary/"GLW.log")):
            raw_log=log.read_bytes()
            state["child_outcomes"][label]={"returncode":p.returncode,
                "log_bytes":len(raw_log),"log_sha256":sha(raw_log)}
            print("ASQ28_CHILD_OUTCOME",label,p.returncode,len(raw_log),sha(raw_log),flush=True)
            if p.returncode:
                print("ASQ28_CHILD_FAILURE",label,raw_log.decode(errors="replace")[-8000:],flush=True)
        save()
        if (private/"new-high-source.json").exists() and not received:
            import flint;flint.ctx.prec=320
            emit(0,high_bound((private/"new-high-source.json").read_bytes()));received=True
        for p,label in ((grid_child,"GRID"),(glw,"GLW/new-high")):
            require(p.returncode==0,label+" child failed; its complete outcome is retained above")
        receipt=json.loads((private/"GRID.json").read_bytes())
        require(receipt["complete"] and receipt["failure"] is None,"whole original GRID success")
        state["AS_grid_receipt"]=receipt
        if not received:
            import flint;flint.ctx.prec=320
            emit(0,high_bound((private/"new-high-source.json").read_bytes()))
        # The subsequent matrix calculation has its own progress and no old target.
        low=math_stage(data,private,emit,heartbeat)
        from flint import arb
        high=state["records"][TARGETS[0]]
        total=(low+sum((arb(z["complete_right_action"]) for z in high["bands"]),arb(".015"))).upper()
        emit(2,{"complete_local_right_action":total.str(90),"below_5p5":bool(total<arb("5.5")),
                "nonlocal_endpoint_positive_and_independent_mean_columns_separate":True})
        state["complete"]=True;save()
    except BaseException as e:
        state["failure"]={"type":type(e).__name__,"message":str(e),"traceback":traceback.format_exc()};save();raise
    finally:
        for p in children:
            if p.poll() is None:os.killpg(p.pid,signal.SIGTERM)
        for p in children:
            if p.poll() is None:
                try:p.wait(timeout=20)
                except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.wait()
        b=encode(state);print("R150_ASQ28_WHOLE",len(b),sha(b),b.decode().strip(),flush=True)

if __name__=="__main__":main()
