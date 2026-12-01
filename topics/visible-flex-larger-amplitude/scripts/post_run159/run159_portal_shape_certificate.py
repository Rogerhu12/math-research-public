#!/usr/bin/env python3
"""Post159: original F3 only. Exact collar columns and full continuous support.
The parent Run159 sources, solver, target, budget and results are read-only.
"""
import argparse
from fractions import Fraction as Fr
import hashlib
import json
import math
import os
from pathlib import Path
import sys
import traceback
import numpy as np
from mpmath import iv

ORIGINAL_S="bab735a6d7d488932ee7488bfeceec4d433ee1fb"
ORIGINAL_DESIGN_RUN="46596944893"
ORIGINAL_FILES={
    "topics/visible-flex-larger-amplitude/scripts/run159_free_caps/run159_free_cap_geometry.py": [
        22521,
        "ace1c299edf23f91bf1778dc433a67c1355357e0",
        "9ce528e1738f6da814262f2e0b5b85d7a170f24ea633b3d05f992d4a3276c322"
    ],
    "topics/visible-flex-larger-amplitude/scripts/run159_free_caps/run159_free_cap_solver.py": [
        6403,
        "3acf25e5abd1e1fe4c65f64272d9b45f345fe4f0",
        "705c7d7ff56b4d0e189f3d14e93e3f47a3ca207e6c899dc11659160775e01086"
    ],
    "topics/visible-flex-larger-amplitude/scripts/run159_free_caps/run159_free_cap_audit.py": [
        39305,
        "ab35908df58abd7511fdb83273b4ddaaf16dc7d2",
        "7ebc943837386daa941c2e8bf78c67e76db34278f777a0a97a08114c6d642a45"
    ],
    "topics/visible-flex-larger-amplitude/computations/run159-free-cap-joint-frozen-metric.md": [
        16169,
        "6bf4f5bba3cfd9bac178e02e5e19dbb07755bd2b",
        "c9aee4526f0e0fdf60753e872e9d0c0ad3264f40de94e65ad22fb9c1e30144fb"
    ],
    "topics/visible-flex-larger-amplitude/computations/run159-free-cap-parameters.json": [
        12674,
        "b535ffa523e2995b954ff35d2ead3429e7a7d196",
        "1654064da80aa2835473344a346f28d6c810249d9cea434e1775cbf36de6f71a"
    ],
    "topics/visible-flex-larger-amplitude/scripts/run158_spindle_cores/run158_spindle_geometry.py": [
        23003,
        "9d7d7bff8232d145894ab5a0aeab41b636b95a54",
        "ef57246d599a3d268fd21537b04c68ec1968d57bdcc209e5f061e5cbf03f2739"
    ],
    "topics/visible-flex-larger-amplitude/scripts/run158_spindle_cores/run158_spindle_solver.py": [
        23548,
        "7a54ccdbe9ccae269e7a718439dcc8aea6daad9a",
        "185bd23d96919fcb20179b54f0b7d660c6f34f1663169a7ecddafab7a1c0a3e7"
    ],
    "topics/visible-flex-larger-amplitude/scripts/run158_spindle_cores/run158_spindle_audit.py": [
        44142,
        "88613a4b24d9eb508d7486fa4ecc5be0bb129f74",
        "3c57e844e9cf513e5a2408e48c2b23121328cf89c630edb0f9a305967243c1db"
    ],
    "topics/visible-flex-larger-amplitude/computations/run159-free-cap-request.json": [
        24172,
        "416b01788533dbf4ecdc52b365760b31ae4c4512",
        "64fda085d17032ba54acd3f7f0c3a12d1f0ea35be90212337e7c7eb27687f0a5"
    ]
}
DECIMALS=(40,160,640)
PROOF="topics/visible-flex-larger-amplitude/results/R1255-a-fourth-order-world-portal-germ-detects-image-change-in-free-cap-words.md"

def digest(path):
    path=Path(path)
    data=path.read_bytes()
    return {"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest(),
            "git_blob":hashlib.sha1(b"blob "+str(len(data)).encode("ascii")+b"\0"+data).hexdigest()}

def require_hash(path,expected):
    bound=digest(path)
    if len(expected)!=64 or expected!=bound["sha256"]:raise ValueError("Incorrect original artifact identity: "+str(path))
    return bound

def qexpected(n):
    # Q rotates world yz by -pi/2. Q^T(n_x,n_y,n_z)=(n_x,-n_z,n_y).
    return (int(n[0]),-int(n[2]),int(n[1]))

def original_source(repo):
    for key,(size,blob,h) in ORIGINAL_FILES.items():
        current=digest(repo/key)
        if current!={"bytes":size,"git_blob":blob,"sha256":h}:raise RuntimeError("Original source mismatch: "+key)

def write(path,record):
    data=json.dumps(record,ensure_ascii=False,sort_keys=True,allow_nan=False,indent=2)+"\n"
    if path.exists():
        if path.read_text()!=data:raise RuntimeError("Immutable post result already differs: "+str(path))
        return
    tmp=path.with_name(path.name+".tmp")
    tmp.write_text(data);os.replace(tmp,path)

def exact_scan_and_germ(geom,x):
    d=geom.layout.split(x);n,m=geom.stage.nr,2*geom.stage.nm
    rows=[]
    for k in range(1,m+1):
        if k%4==0:continue
        for bank,idx in (("cosine",k),("sine",k-1)):
            ar=np.array(d[bank][:,idx,0],dtype="<f8",copy=True)
            if len(ar)!=n+1 or not np.isfinite(ar).all():raise ValueError("Undefined angular column")
            nz=np.flatnonzero(ar!=0.)
            rows.append({"frequency":k,"bank":bank,"radial_coefficients":len(ar),
                         "coefficient_bytes_sha256":hashlib.sha256(ar.tobytes()).hexdigest(),
                         "exact_nonzero_entries":len(nz),
                         "first_nonzero":None if not len(nz) else {"j":int(nz[0]),"value_hex":float(ar[nz[0]]).hex()}})
    exact=any(row["exact_nonzero_entries"] for row in rows)
    def ipoint(v):
        p,q=float(v).as_integer_ratio();return iv.mpf(p)/q
    def endpoint_tuple(v):
        # Binary mpmath endpoint: (-1)^sign * mantissa * 2^exponent.
        return [[int(k) for k in w[:3]] for w in v._mpi_]
    levels=[]
    for prec in DECIMALS:
        iv.dps=prec;r=iv.mpf(9)/100; b=iv.mpf(21)/100
        s=iv.sin(r);h=s/iv.sqrt(s**2+(iv.mpf(12)/100)**2)
        T=[(-1)**j*iv.cos(j*r) for j in range(n+1)]
        values=[]
        for k in range(1,m+1):
            if k%4==0:continue
            co=sum(ipoint(v)*t for v,t in zip(d["cosine"][:,k,0],T))*h**k
            si=sum(ipoint(v)*t for v,t in zip(d["sine"][:,k-1,0],T))*h**k
            # Orthogonality gives sup|U-Uquarter| >= amplitude of this harmonic / sqrt(2).
            rms=iv.sqrt(co**2+si**2)
            if k%4==2:rms*=iv.sqrt(iv.mpf(2))
            limit=35/b**4*rms
            values.append({"m":k,"cosine":endpoint_tuple(co),"sine":endpoint_tuple(si),
                           "world_fourth_coefficient_RMS_enclosure":endpoint_tuple(limit),
                           "strict_positive_lower":bool(limit.a>0)})
        levels.append({"decimal_precision":prec,"frequencies":values,
                       "positive_uniform_circle_germ_support":any(v["strict_positive_lower"] for v in values)})
    return {"stage":"F3","radial_degree":n,"maximum_angular_mode":m,
            "all_original_tested_column_count":len(rows),"tested_scalar_entries":len(rows)*(n+1),
            "columns":rows,"finite_nonzero_column":exact,
            "all_three_original_interval_levels":levels,
            "noncongruence_if_two_phase_embeddings":exact,
            "proof":PROOF,"conditional_on_independently_established_embeddings":True,
            "whole_embedding_verified_by_this_post":False,"exact_common_gram_hypothesis":False}

def directions():
    from itertools import product
    return np.asarray([n for n in product(range(-2,3),repeat=3)
        if math.gcd(math.gcd(abs(n[0]),abs(n[1])),abs(n[2]))==1],dtype=np.int64)
def whole_support(geom,x):
    """Enclose the real analytic input evaluated at the saved binary coefficient word.

    Interval elementary functions and a monotone integral bound handle the seed.
    Chebyshev/Fourier coefficient contractions use signed boxes and an explicit
    forward-error allowance for binary64 dot products. An inconclusive sign is
    reported on its original direction without changing any enclosure budget.
    """
    from mpmath import iv
    iv.dps=40
    d=geom.layout.split(np.asarray(x,dtype=float))
    c=float(d["center"][0])
    def hi(v):return float(np.nextafter(float(v.b),np.inf))
    def lo(v):return float(np.nextafter(float(v.a),-np.inf))
    def point(x):
        if isinstance(x,(int,np.integer)):return iv.mpf(int(x))
        n,m=float(x).as_integer_ratio();return iv.mpf(n)/m
    def bounds(x,y):return iv.mpf([x.a,y.b])
    def boxfix(lo_,hi_):return iv.mpf([min(lo_,hi_),max(lo_,hi_)])
    p=iv.pi; R=iv.mpf(23)/20;a=iv.mpf(27)/40;W=p-2*R; one=iv.mpf(1)
    N=16384; max_table=15*N//16
    al=[iv.mpf(0)];au=[iv.mpf(0)]
    def integr(z):return iv.sqrt((1-a*a*z**2)/(1-z**2))
    old=one
    for i in range(1,max_table+1):
        new=integr(iv.mpf(i)/N);al.append(al[-1]+old/N);au.append(au[-1]+new/N);old=new
    def Jpoint(v):
        v=float(v);av=abs(v)
        j=int(math.floor(av*N))
        if j>=max_table:raise ArithmeticError("Integral argument exceeds its enclosing chart")
        rem=point(av)-iv.mpf(j)/N
        r=bounds(al[j]+rem*integr(iv.mpf(j)/N),au[j]+rem*integr(iv.mpf(j+1)/N))
        return r if v>=0 else -r
    def ellipt(z):return bounds(Jpoint(lo(z)),Jpoint(hi(z)))
    def cap(s,q,up=False,get_two=False):
        if up:q=q-p/2
        sn,cs=iv.sin(s),iv.cos(s);sq,cq=iv.sin(q),iv.cos(q)
        z=sn*sq;zs=cs*sq;norm=iv.sqrt(1-z**2)
        angle=iv.atan2(sn*cq,cs)/a
        co,si=iv.cos(angle),iv.sin(angle)
        A=[-a*norm*co,a*norm*si,-ellipt(z)]
        if up:turn=lambda v:[-v[0],v[2],-v[1]]
        else:turn=lambda v:v
        if not get_two:return turn(A)
        dr=-z*zs/norm;ddr=-(zs**2-z**2)/norm-z**2*zs**2/norm**3
        v=cq/(a*norm**2);dv=2*cq*z*zs/(a*norm**4)
        E1=integr(z);E2=z*(1-a*a)/(norm**3*iv.sqrt(1-a*a*z**2))
        B=[-a*(dr*co-norm*si*v),a*(dr*si+norm*co*v),-E1*zs]
        C=[-a*((ddr-norm*v**2)*co-2*dr*si*v-norm*si*dv),
            a*((ddr-norm*v**2)*si+2*dr*co*v+norm*co*dv),-E2*zs**2+E1*z]
        return turn(A),turn(B),turn(C)
    def sat7(v):
        l=max(0.,min(1.,lo(v)));h=max(0.,min(1.,hi(v)))
        def S(t):return t**4*(35+t*(-84+t*(70-20*t)))
        return bounds(S(point(l)),S(point(h)))
    def mix(v,w,t):
        # True weights sum to one. Each endpoint is affine in t.
        tl=point(max(0.,lo(t)));th=point(min(1.,hi(t)))
        vl,vh,wl,wh=(point(f(o)) for o in (v,w) for f in (lo,hi))
        L=[(1-z)*vl+z*wl for z in (tl,th)];H=[(1-z)*vh+z*wh for z in (tl,th)]
        return boxfix(min(map(lo,L)),max(map(hi,H)))
    def hull_controls(q):
        X,V,B=cap(R,q,get_two=True); Y,U,C=cap(R,q,True,True)
        X[0]-=point(c);Y[0]+=point(c)
        return [[x,x+W*v/5,x+2*W*v/5+W**2*b/20,
                 y+2*W*u/5+W**2*h/20,y+W*u/5,y]
                for x,v,b,y,u,h in zip(X,V,B,Y,U,C)]
    def bez(v,t):
        while len(v)>1:v=[mix(i,j,t) for i,j in zip(v,v[1:])]
        return v[0]
    # Real unmarked base on whole rectangles, then an interval Fourier sum
    # representing the actual fitted series on the SAME rectangles.
    nq=192;qs=[bounds(2*p*i/nq,2*p*(i+1)/nq) for i in range(nq)]
    cuts=[iv.mpf(0),R,p-R,p-iv.mpf(3)/5,p-iv.mpf(3)/10,
          p-iv.mpf(1)/10,p-iv.mpf(9)/100,p]
    counts=(48,48,24,20,12,4,12)
    cells=[]
    for iz,n in enumerate(counts):
        left,right=cuts[iz:iz+2]
        for i in range(n):cells.append((iz,bounds(left+(right-left)*i/n,left+(right-left)*(i+1)/n)))
    controls=[hull_controls(q) for q in qs]
    m=2*geom.stage.nm; nr=geom.stage.nr
    def center_radius(ll,hh):
        l=np.asarray(ll);h=np.asarray(hh);cc=(l+h)/2
        return cc,np.nextafter(np.maximum(cc-l,h-cc),np.inf)
    def interval_products(C,R,D,S):
        # For length k dot in binary64 a fused multiply/add or k ordinary
        # rounded multiplications plus a sum has error <= gamma_(2k).
        # Every center/radius input encloses its exact interval; account
        # separately for each floating sum, product, absolute and difference.
        k=C.shape[-1];bound=(abs(C)+R)@(abs(D)+S)
        mid=C@D; rad=abs(C)@S+R@(abs(D)+S)
        rad=rad+4096*np.finfo(float).eps*(k+1)*bound+1e-200
        if not np.all(np.isfinite(rad+abs(mid))):raise ArithmeticError("Nonfinite interval contraction")
        return mid,np.nextafter(rad,np.inf)
    def endpoints(table):
        return center_radius([[lo(v) for v in row] for row in table],[[hi(v) for v in row] for row in table])
    qbasis=[([iv.cos(k*q) for k in range(m+1)]+[iv.sin(k*q) for k in range(1,m+1)]) for q in qs]
    ang,ar=map(np.transpose,endpoints(qbasis))
    coeff=np.concatenate([d["cosine"],d["sine"]],axis=1)
    rho=one*12/100
    normals=directions()
    if len(normals)!=98:raise AssertionError("Changed complete direction bank")
    L=np.full(len(normals),-np.inf);U=L.copy()
    argL=np.full(len(normals),-1,dtype=np.int64);argU=argL.copy()
    rectangles=0
    for row,(iz,u) in enumerate(cells):
        s=p-u;mask=sat7((s-iv.mpf(9)/100)/(iv.mpf(21)/100))
        sn=iv.sin(u);h=sn/iv.sqrt(sn**2+rho**2)
        # The ratio is in [0,1] everywhere including both poles.
        h=boxfix(max(0.,lo(h)),min(1.,hi(h)))
        cm=[iv.cos(j*u) for j in range(nr+1)]
        dc,dr=endpoints([cm]); S0,Sr=interval_products(dc,dr,coeff.reshape(nr+1,-1),np.zeros((nr+1,coeff.shape[1]*3)))
        S0=S0.reshape(-1,3);Sr=Sr.reshape(-1,3)
        ww=[mask*h**i for i in [*range(m+1),*range(1,m+1)]]
        wm,wr=endpoints([ww]);wm=wm.reshape(-1,1);wr=wr.reshape(-1,1)
        rad=abs(S0)*wr+Sr*(abs(wm)+wr)+2e-13*(abs(S0)+Sr)*(abs(wm)+wr)+1e-200
        val=S0*wm;C,E=interval_products(val.T,rad.T,ang,ar)
        if iz==1:t=(u-R)/W
        if iz>=2:bl=sat7((s-iv.mpf(1)/10)/(iv.mpf(1)/2))
        for j,q in enumerate(qs):
            if iz==0:
                B=cap(u,q);B[0]-=point(c)
            elif iz==1:
                B=[bez(v,t) for v in controls[j]]
            else:
                planar=[a,s*iv.cos(q),-s*iv.sin(q)]
                true=cap(s,q,True) if iz<6 else planar
                B=[mix(v,w,bl) for v,w in zip(planar,true)]; B[0]+=point(c)
                # Fill the common marked portal by its original circular plane in both images.
            B=[b+point(v)+iv.mpf([-1,1])*point(e) for b,v,e in zip(B,C[:,j],E[:,j])]
            # Whole rectangle, not only its sampled corners. A lower support
            # bound follows since this nonempty rectangle contains material.
            lower=np.zeros(len(normals)); upper=np.zeros(len(normals))
            for axis in range(3):
                n=normals[:,axis];xlo,xhi=lo(B[axis]),hi(B[axis])
                low=np.where(n>=0,xlo,xhi);high=np.where(n>=0,xhi,xlo)
                lower=np.nextafter(lower+np.nextafter(n*low,-np.inf),-np.inf)
                upper=np.nextafter(upper+np.nextafter(n*high,np.inf),np.inf)
            if not np.isfinite(lower).all() or not np.isfinite(upper).all():raise ArithmeticError("Nonfinite directional box")
            argL=np.where(lower>L,rectangles,argL);argU=np.where(upper>U,rectangles,argU)
            L=np.maximum(L,lower);U=np.maximum(U,upper);rectangles+=1
    if rectangles!=sum(counts)*nq:raise RuntimeError("Original whole rectangular cover incomplete")
    ids={tuple(v):i for i,v in enumerate(normals)};reported=[]
    for i,n in enumerate(normals):
        other=ids[qexpected(n)]
        width=Fr.from_float(float(L[i]))-Fr.from_float(float(U[other]))
        full=width-abs(int(n[0]))*Fr(16,10**6)
        norm_upper=math.isqrt(int(n@n))
        if norm_upper**2<int(n@n):norm_upper+=1
        def rat(z):return [str(z.numerator),str(z.denominator)]
        reported.append({"direction":n.tolist(),"quarter_preimage":list(qexpected(n)),
            "filled_support_lo_hex":float(L[i]).hex(),"filled_support_hi_hex":float(U[i]).hex(),
            "max_low_cell":int(argL[i]),"max_high_cell":int(argU[i]),
            "filled_support_minus_rotated_upper":rat(width),
            "marked_actual_forced_pose_distance_lower":rat(max(Fr(0),full)/norm_upper)})
    return {"unmarked_rectangles":rectangles,"angular_cells":nq,"radial_cells_by_zone":counts,
            "all_primitive_cube_directions":len(normals),"interval_decimal_precision":40,
            "all_directional_bounds":reported,
            "filled_support_detects_forced_motion":any(int(v["filled_support_minus_rotated_upper"][0])>0 for v in reported),
            "true_marked_support_detects_forced_motion":any(int(v["marked_actual_forced_pose_distance_lower"][0])>0 for v in reported),
            "bound_only_at_the_marker_forced_rigid_motion":True,
            "does_not_give_lower_bound_over_every_rigid_motion":True}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for option in ("repo","frozen","refinements","out","original-freeze-run",
                   "original-refine-run","expected-frozen-record-sha256",
                   "expected-frozen-state-sha256","expected-refinement-record-sha256",
                   "expected-f3-state-sha256"):
        ap.add_argument("--"+option,required=True)
    args=ap.parse_args()
    repo=Path(args.repo).resolve(); fd=Path(args.frozen).resolve()
    ref=Path(args.refinements).resolve(); out=Path(args.out).resolve()
    if any(out==p or p in out.parents for p in (repo,fd,ref)):
        raise ValueError("The posterior writes to a separate result directory")
    out.mkdir(parents=True,exist_ok=True)
    try:
        import subprocess
        commit=subprocess.check_output(["git","-C",str(repo),"rev-parse","HEAD"],text=True).strip()
        if commit!=ORIGINAL_S:raise RuntimeError("Expected the original Run159 scientific checkout")
        original_source(repo)
        for run_id in (args.original_freeze_run,args.original_refine_run):
            if not run_id.isdecimal() or int(run_id)<=0:raise ValueError("Actual original workflow run ID required")
        os.environ["RUN159_SOURCE_COMMIT"]=ORIGINAL_S
        os.environ["RUN159_ROOT_RUN"]=ORIGINAL_DESIGN_RUN
        sys.path.insert(0,str(repo/"topics/visible-flex-larger-amplitude/scripts/run159_free_caps"))
        from run159_free_cap_geometry import STAGES,Layout,Geometry,manifest,metric_descriptor,sha_json
        from run159_free_cap_solver import validate_state,environment_identity,source_identity
        fp=fd/"frozen_metric.json"; fs=fd/"frozen_input.npz"
        rp=ref/"refinement_complete.json"; final=ref/"F3"/"complete.npz"
        originals={k:require_hash(p,h) for k,p,h in (
            ("frozen_metric.json",fp,args.expected_frozen_record_sha256),
            ("frozen_input.npz",fs,args.expected_frozen_state_sha256),
            ("refinement_complete.json",rp,args.expected_refinement_record_sha256),
            ("F3/complete.npz",final,args.expected_f3_state_sha256))}
        f=json.loads(fp.read_text());receipt=json.loads(rp.read_text()); mh=sha_json(manifest())
        if sorted(row["seed"] for row in f["all_design_scores"])!=list(range(12)):
            raise ValueError("Incomplete original twelve-seed selection")
        metric=np.asarray([float.fromhex(v) for v in f["descriptor"]["coeff_hex"]],dtype=np.float64)
        if (not np.isfinite(metric).all() or f["manifest_hash"]!=mh or
            f["sha256"]!=sha_json(f["descriptor"]) or f["sha256"]!=sha_json(metric_descriptor(metric)) or
            receipt.get("manifest_hash")!=mh or receipt.get("frozen_metric_hash")!=f["sha256"] or
            receipt.get("stages_complete")!=[s.name for s in STAGES[3:]]):
            raise ValueError("Different metric or incomplete refinement selection")
        seed=f["chosen_seed"]; frozen_hash=f["sha256"]
        parent_x,parent_meta=validate_state(fs,STAGES[2],seed,frozen_hash,metric,complete=True)
        if not np.array_equal(Layout(STAGES[2]).split(parent_x)["metric"],metric):
            raise ValueError("Frozen metric is different in the selected D3 word")
        del parent_x
        lineage=[]
        for stage in STAGES[3:]:
            path=ref/stage.name/"complete.npz"
            x,meta=validate_state(path,stage,seed,frozen_hash,metric,complete=True)
            if not np.array_equal(Layout(stage).split(x)["metric"],metric):
                raise ValueError("Changed metric in a fixed-target stage")
            lineage.append({"stage":stage.name,"completed_steps":meta["completed_steps"],
                "declared_steps":meta["declared_steps"],"whole_state":digest(path),
                "full_word_sha256":meta["x_sha256"]})
        if stage.name!="F3" or stage.nr!=88 or 2*stage.nm!=176:
            raise ValueError("Changed terminal coefficient budget")
        geom=Geometry(stage,frozen_metric=metric)
        binding={"original_scientific_commit":commit,"original_design_run":ORIGINAL_DESIGN_RUN,
                 "original_freeze_workflow":args.original_freeze_run,
                 "original_refine_workflow":args.original_refine_run,"original_files":originals,
                 "original_manifest_hash":mh,"original_scientific_source_identity":source_identity(),
                 "selected_seed":seed,"actual_frozen_metric_sha256":frozen_hash,
                 "frozen_input_word_sha256":parent_meta["x_sha256"],
                 "full_refinement_lineage":lineage,"executed_script":digest(Path(__file__)),
                 "posterior_environment":environment_identity(),
                 "proof":{"path":PROOF,"bytes":11526,"git":"f8fd24e0351c3801cc50e6515a0c6326208db3a7",
                          "sha256":"c6b7f99d6d38f32bb2e90ffaf7ca91eeff8378d1cdcd694459befc9cb5887669"}}
        write(out/"original-word-binding.json",binding)
        exact=exact_scan_and_germ(geom,x)
        if (exact["tested_scalar_entries"]!=23496 or exact["all_original_tested_column_count"]!=264):
            raise RuntimeError("Incomplete exact test")
        write(out/"all-portal-columns.json",exact)
        support=whole_support(geom,x)
        write(out/"all-continuous-supports.json",support)
        contributors={v:digest(out/v) for v in ("original-word-binding.json","all-portal-columns.json",
                      "all-continuous-supports.json")}
        obtained=exact["finite_nonzero_column"] or support["filled_support_detects_forced_motion"]
        write(out/"posterior-result.json",{
            "all_declared_posterior_operations_completed":True,
            "actual_terminal_input_state_sha256":originals["F3/complete.npz"]["sha256"],
            "actual_whole_inputs_and_outputs":contributors,"coefficient_criterion":exact["finite_nonzero_column"],
            "filled_support_criterion":support["filled_support_detects_forced_motion"],
            "strict_positive_image_distance_conditional_on_both_phase_embeddings":bool(obtained),
            "embedding_was_not_certified_by_this_program":True,
            "unconditional_positive_image_distance_claim":False,"common_gram_required":False,
            "task_completion_claim":False,"unresolved_if_both_criteria_negative":not obtained})
    except Exception as exc:
        write(out/"posterior-failure.json",{"type":type(exc).__name__,"error":str(exc),
              "traceback":traceback.format_exc(),"all_declared_posterior_operations_completed":False,
              "completed_receipts":{p.name:digest(p) for p in sorted(out.glob("*.json"))
                                    if p.name!="posterior-failure.json"}})
        raise

if __name__=="__main__":
    main()
