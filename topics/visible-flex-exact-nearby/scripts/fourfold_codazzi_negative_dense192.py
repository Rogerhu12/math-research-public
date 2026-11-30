"""New continuous 192-mode physical negative evolution and complete directed residual on a contiguous window."""
import argparse,base64,gzip,hashlib,importlib.util,json,os,platform,signal,threading
from fractions import Fraction as F
from importlib.metadata import version
from pathlib import Path
from types import SimpleNamespace
T="topics/visible-flex-exact-nearby/"
VOL=T+"scripts/fourfold_codazzi_cayley_anchor_first_volume.py"
OWN=T+"scripts/fourfold_codazzi_negative_dense192.py"
RAT=T+"scripts/fourfold_codazzi_waist_receipt_arithmetic.py"
WF=".github/workflows/visible-exact-r150-negative-dense192.yml"
NOTE=T+"notes/2026-11-30-negative-dense192-continuous-waist-contract.md"
N=192
LAB=("whole","primitive","mean","low1_64","mid65_96","aux97_128","new129_192","leak193")
def mod(p,n):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def group(v,cols):
    return [str(v.rootup(sum(x*x for x in cols[:96]))),str(v.rootup(sum(x*x for x in cols[96:])))]
def pad(np,a):
    x=np.zeros((385,128));x[:128]=a[:128];x[192]=a[128];x[193:321]=a[129:];return x
def state_packet(v,np,role,ordinal,rad,y):
    raw=np.ascontiguousarray(y,dtype="<f8").tobytes();z=gzip.compress(raw,compresslevel=3,mtime=0)
    d={"role":role,"ordinal":ordinal,"physical_radius":str(rad),"shape":list(y.shape),"bytes":len(raw),"sha256":v.sha(raw),
       "gzip_bytes":len(z),"gzip_sha256":v.sha(z)}
    text=base64.b64encode(z).decode("ascii");n=(len(text)+23999)//24000
    v.emit("R150_DENSE192_STATE_HEADER",dict(d,chunks=n))
    for k in range(n):print("R150_DENSE192_STATE_CHUNK",role,ordinal,k,n,text[24000*k:24000*(k+1)],flush=True)
    return d
def centres(v,b,c,tc,op,right,h):
    """One actual original closed cell, seven new short intervals; the output endpoint is the next input."""
    proxy=SimpleNamespace(GRID=tc.GRID,HEAD=N);delta=-float(h)/7
    snap=[right]
    endfun=b.proposal_rhs(c,proxy,op,1.)
    for k in range(7):
        midfun=b.proposal_rhs(c,proxy,op,float(1-F(2*k+1,7)))
        nextfun=b.proposal_rhs(c,proxy,op,float(1-F(2*(k+1),7)))
        x=snap[-1]
        v1=endfun(x);v2=midfun(x+delta*v1/2);v3=midfun(x+delta*v2/2);v4=nextfun(x+delta*v3)
        y=x+(delta/6)*(v1+2*v2+2*v3+v4)
        v.need(c.np.isfinite(y).all(),"finite new dense physical proposal");snap.append(y);endfun=nextfun
    return snap
def fields(c,tc,weights,snap,left,right):
    base=c.Box(snap[0][:,left:right]);diff=[c.Box(q[:,left:right])-base for q in snap[1:]]
    z1,z2=(c.zeros((tc.GRID,8,right-left)) for _ in range(2))
    for j in range(8):
        x=base if j==0 else c.Box(c.np.zeros(base.lo.shape))
        for i,d in enumerate(diff,1):x=x+c.box(weights[i][j])*d
        a,b=c.sqrt_half*x[:N],c.sqrt_half*x[N+1:]
        z1[1:N+1,j,:]=c.CBox(0.,-a);z1[-N:,j,:]=c.CBox(0.,a[::-1])
        z2[1:N+1,j,:]=c.CBox(b);z2[-N:,j,:]=c.CBox(b[::-1]);z2[0,j,:]=c.CBox(x[N])
    return tuple(tc.BatchRadialFourier.from_fourier(c,z,N,0.,0) for z in (z1,z2))
def observations(v,c,tc,g):
    np=c.np;m=np.abs(c.modes)
    masks=(m<=384,m>0,m==0,(m>=1)&(m<=64),(m>=65)&(m<=96),(m>=97)&(m<=128),(m>=129)&(m<=192),m>=193)
    # Exact reciprocal-square primitive Fourier weights, with an upward/downward Box for each dyadic enclosure.
    iw=c.box(F(1,16))/c.Box(np.maximum(m,1)**2)
    ret={name:[] for name in LAB}
    for f in g:
        a=c.legendre_coefficients(f.Fourier());sq=tc._square(c,a.real)+tc._square(c,a.imag)
        for name,mask in zip(LAB,masks):
            t=sq[mask]
            if name=="primitive":t=t*iw[mask][:,None,None]
            gram=c.reduce_box(t,axis=0);s=c.Box(0.)
            for j in range(gram.lo.shape[0]):s=s+gram[j]*c.box(F(1,2*j+1))
            fee=c.mul_upper(f.error,c.box(F(1,4))) if name=="primitive" else f.error
            upper=c.add_upper(c.sqrt_upper(c.upper(s)),fee)
            p=np.atleast_1d(gram[0].lo)
            lower=[max(F(0),v.rootdown(max(F(0),F(float(a))))-F(float(e))) for a,e in zip(p,np.broadcast_to(fee.hi,p.shape))]
            ret[name].append(([F(float(x)) for x in np.atleast_1d(upper.hi)],lower))
    return {k:([v.rootup(x*x+y*y) for x,y in zip(p[0][0],p[1][0])],
               [v.rootdown(x*x+y*y) for x,y in zip(p[0][1],p[1][1])]) for k,p in ret.items()}
def advance(v,b,c,tc,angular,op,weights,right,h):
    snap=centres(v,b,c,tc,op,right,h);cost={key:[[],[]] for key in LAB}
    for begin in range(0,128,8):
        pair=fields(c,tc,weights,snap,begin,begin+8)
        deriv=[x.radial_derivative(c.exact(2/h)) for x in pair]
        applied=angular.apply(op,pair)
        g=tuple(angular.add(par,d,-a) for par,d,a in zip((-1,1),deriv,applied))
        v.need(all(x.degree<=384 and x.error_degree<=384 for x in g),"whole true degree384 differential")
        for key,(u,l) in observations(v,c,tc,g).items():
            v.need(len(u)==len(l)==8 and all(a>=z>=0 for a,z in zip(u,l)),"all signed columns")
            cost[key][0].extend(u);cost[key][1].extend(l)
    return snap,cost
def centres_waist(v,ar,np,state,original):
    def mat(x):
        return ar.Rat.from_array(np.array([[-F(z)/(4*(j+1)) for z in row] for j,row in enumerate(x[:128])],dtype=object))
    W=mat(state);Wold=mat(original);diff=W-Wold
    def lower(A):
        approx=float(np.linalg.svd(A.numeric(),compute_uv=False)[-1])
        for fac in ('.995','.97','.9','.5'):
            k=F((F(approx)*F(fac)*10**12).__floor__(),10**12)
            if k<=0:continue
            try:ar.lower(A,k);return k
            except (ValueError,np.linalg.LinAlgError):pass
        return F(0)
    blocks=[W[:96,:96],W[:96,96:],W[96:,:96],W[96:,96:]]
    A,B,C,D=blocks;wd,dd=lower(W),lower(D);schur=F(0);xf=F(0)
    if dd:
        try:
            X=ar.Rat.from_array(np.linalg.solve(D.numeric(),C.numeric()))
            xf=v.rootup((D@X-C).frob2());schur=max(F(0),lower(A-B@X)-v.rootup(B.frob2())*xf/dd)
        except (ValueError,np.linalg.LinAlgError):pass
    s=[slice(0,96),slice(96,128)]
    moves=[[str(v.rootup(diff[i,j].frob2())) for j in s] for i in s]
    return {"center_unscaled_change_block_F":moves,"center_unscaled_change_group_F":[str(v.rootup(diff[:,j].frob2())) for j in s],
            "center_unscaled_change_whole_F":str(v.rootup(diff.frob2())),"certified_sigma_A":str(lower(A)),"certified_sigma_D":str(dd),
            "certified_sigma_W":str(wd),"certified_sigma_S":str(schur),"auxiliary_solve_residual_F":str(xf)}
def work(v,b,t,old,halt):
    cap=mod(t/v.CAP,"r150_dense_donor");v.need(v.sha((t/v.CAP).read_bytes())=="6d3294f03f59d57d98c8ac8001da22209895811e98084e56618b07a1cc120508","complete donor reader")
    inp=v.get_anchors(cap,{3040,3072,3073},"negative")
    par=json.loads((t/v.PARAM).read_bytes());relay=mod(t/v.RELAY,"r150_dense_native")
    inputs,tmp,manifest,roles,admitted=relay.admitted_portable(b,old,par)
    import numpy as np
    import flint
    flint.ctx.prec=320
    c,tc,pos,_,helper,base,direction,offs,rows,read,chosen,ident=b.make_context(np,flint,inputs,tmp,manifest,roles,admitted)
    field=b.module(inputs/roles["wss_carrier"]["path"],"r150_dense_original_grid")
    full=field.partition(helper,rows,base,direction)
    v.need(len(full)==7728 and v.sha(v.canon([[i,k,str(l),str(r)] for i,k,l,r in full]))=="1d5b40e32b82f1db5e82a6a66c15b7dc9eb4f43a335c61e7ff27a5101300711f","original whole physical grid")
    neg=list(reversed(chosen));v.need(len(neg)==3073 and neg[-1][2]==0 and neg[3040][3]<=helper.NEGATIVE_CUT,"contiguous true strict window")
    arrays={i:np.frombuffer(raw,dtype="<f8").reshape(257,128) for i,raw in inp.items()}
    right=pad(np,arrays[3040]);cursor=neg[3040][3]
    v.need(np.array_equal(right[:128],arrays[3040][:128]) and np.array_equal(right[N:N+129],arrays[3040][128:])
           and not np.any(right[128:N]) and not np.any(right[321:]),"all 257 original rows and zero added 128 physical rows")
    initial=state_packet(v,np,"initial_192",3040,cursor,right)
    v.emit("R150_DENSE192_INPUT",{"original":cap.TERMINAL_SHA,"donor_provider_sha":cap.LOG_SHA,"source_sha256":v.sha((t/OWN).read_bytes()),
           "native_identity":v.sha(v.canon(ident)),"first":3040,"end":3073,"physical_start":str(cursor),"admitted_original_anchors":{str(k):v.sha(z) for k,z in inp.items()},
           "initial_dense_state":initial,"note":"all 128 extra 129:192 odd and even rows zero at this one incoming physical radius"})
    angular=b.Angular(c,tc);nodes=[1-F(2*j,7) for j in range(8)];weights=v.lagrange(nodes,F(0),F(1))
    u={k:[F(0)]*128 for k in LAB};low={k:[F(0)]*128 for k in LAB};fees=[F(0)]*128;chain=hashlib.sha256()
    checkpoints={}
    for ci in range(3040,3073):
        row,piece,l,r=neg[ci];v.need(r==cursor and l<r and not halt.is_set(),"same continuous physical direction and governance")
        h=r-l
        op=angular.coeffs(pos,helper,base,direction,offs,rows[row],piece,l,r,read)
        snaps,stats=advance(v,b,c,tc,angular,op,weights,right,h)
        v.need(np.array_equal(snaps[0],right),"exact preceding endpoint")
        right=snaps[-1];cursor=l
        # All seven new dyadic vertices are logged; the preceding right endpoint is common and stored once.
        dense=state_packet(v,np,"seven_new_vertices",ci+1,l,np.stack(snaps[1:]))
        stats_i={k:[[int(x*(1<<128)) for x in a] for a in p] for k,p in stats.items()}
        raw=v.canon(stats_i)
        rowd={"science_ordinal":ci,"cell":[row,piece,str(l),str(r)],"start_state_sha256":v.sha(np.ascontiguousarray(snaps[0],dtype="<f8").tobytes()),
              "end_state_sha256":v.sha(np.ascontiguousarray(right,dtype="<f8").tobytes()),"all_seven":dense,"cost_sha256":v.sha(raw)}
        for k,(ups,los) in stats.items():
            v.need(all(F(j,1<<128)==x for j,x in zip(stats_i[k][0],ups)) and all(F(j,1<<128)==x for j,x in zip(stats_i[k][1],los)),"exact archived charges")
            for j,(x,y) in enumerate(zip(ups,los)):u[k][j]+=h*x;low[k][j]+=h*y
        for j in range(128):
            fees[j]+=h*F("3.24")*F("1.03")*(F("1.461990")*stats["primitive"][0][j]+F(".275255")*stats["mean"][0][j])
        chain.update(v.canon(rowd));v.emit("R150_DENSE192_ROW",dict(rowd,chain=chain.hexdigest(),whole=b.packet(raw)))
        if ci+1 in (3072,3073):
            oldv=pad(np,arrays[ci+1])
            actual=(c.Box(right)-c.Box(oldv))
            au=c.absolute(actual);cols=c.reduce_box(au*au,axis=0)
            checkpoints[str(ci+1)]={"physical_radius":str(l),"new_minus_old_padded_state_HS_groups":group(v,[v.rootup(F(float(x))) for x in cols.hi]),
                                   "new_state_sha256":rowd["end_state_sha256"],"original_257_sha256":v.sha(inp[ci+1])}
    v.need(cursor==0,"full new continuous strict panel through the waist")
    end=state_packet(v,np,"whole_waist_192",3073,cursor,right)
    ar=mod(t/RAT,"r150_dense_exact_matrix")
    m=centres_waist(v,ar,np,right,arrays[3073])
    f=[min(q,F("2.055")*z) for q,z in zip(fees,u["whole"])]
    fh=[min(q,F("8.22")*z/388) for q,z in zip(f,u["whole"])]
    charges={k:{"upper_group_96_32":group(v,u[k]),"lower_single":str(max(low[k])),"lower_1based":low[k].index(max(low[k]))+1} for k in LAB}
    e=list(map(F,group(v,f)));hi=list(map(F,group(v,fh)));delta=list(map(F,m["center_unscaled_change_group_F"]))
    z={"complete":True,"cells":33,"source_sha256":v.sha((t/OWN).read_bytes()),"columns":128,"new_angular_head":N,"full_output_support":384,
       "full_primitive_support":288,"same_start":initial,"original_anchor_comparisons":checkpoints,"new_full_signed_waist":end,
       "chain":chain.hexdigest(),"integrated_source_bands":charges,"local_unscaled_error_96_32":list(map(str,e)),
       "local_high_rows_unscaled_error_96_32":list(map(str,hi)),"new_finite_center":m,
       "local_charge_against_old_center_96_32":[str(a+d) for a,d in zip(e,delta)],
       "joint_partial_against_old":str(v.rootup(sum((a+d)**2 for a,d in zip(e,delta)))),
       "remaining_radial_and_original_infinite_feedback_paid":False}
    v.emit("R150_DENSE192_TERMINAL",{"actual":z,"actual_sha256":v.sha(v.canon(z))})
def main():
    p=argparse.ArgumentParser();p.add_argument("--repo",type=Path,required=True);p.add_argument("--original",type=Path,required=True)
    a=p.parse_args()
    t=a.repo.resolve();old=a.original.resolve()
    v=mod(t/VOL,"r150_validated_anchor_method")
    v.need(v.sha((t/VOL).read_bytes())=="6549bb5ec052619a6954807bb800a49a3800252fccbca5d6aa2104e6b0920d1f","unchanged finite Fourier framework")
    b=mod(t/v.BASE,"r150_five_original_interval")
    v.need(v.sha((t/v.BASE).read_bytes())=="bd7caf54ae1b6ed219fa5e6dba6b5629005ae64ece1e3e4ca7b39e0394819e8a"
           and v.sha((t/v.RELAY).read_bytes())=="2b61774f08520ff55db2823876af44501c8e4563f1162d0d4a5cbf73b1175009","fixed original source and relay")
    v.need(os.environ.get("GITHUB_REPOSITORY")=="Rogerhu12/math-research-public" and os.environ.get("GITHUB_RUN_ATTEMPT")=="1"
           and platform.python_version()=="3.12.14" and version("numpy")=="2.3.5" and version("python-flint")=="0.9.0"
           and os.environ.get("OPENBLAS_CORETYPE")=="Haswell" and all(os.environ.get(k)=="1" for k in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS")),"authorized actual runtime")
    cpu=set(next(x.split(":",1)[1] for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("flags")).split())
    v.need({"avx2","fma"}<=cpu,"exact numerical ABI")
    paths=dict(b.RULES);ev=os.environ["GITHUB_SHA"]
    for pth in (OWN,WF,NOTE,VOL,RAT,v.BASE,v.RELAY,v.CAP,v.PARAM):paths[pth]=b.sub("rev-parse",ev+":"+pth,cwd=t).strip()
    halt=threading.Event();end=threading.Event()
    def check():
        before=b.sub("rev-parse","HEAD",cwd=t).strip();b.sub("pull","--rebase","origin","main",cwd=t)
        after=b.sub("rev-parse","HEAD",cwd=t).strip();actual={pth:b.sub("rev-parse",after+":"+pth,cwd=t).strip() for pth in paths}
        v.emit("R150_DENSE192_GOVERNING",{"before":before,"after":after,"whole_blobs":actual})
        v.need(actual==paths,"all governing and numerical sources")
    def watch():
        while not end.wait(1800):
            try:check()
            except Exception:halt.set();os.kill(os.getpid(),signal.SIGTERM);return
    check();threading.Thread(target=watch,daemon=True).start()
    try:work(v,b,t,old,halt);check()
    finally:end.set()
if __name__=="__main__":main()
