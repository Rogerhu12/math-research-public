#!/usr/bin/env python3
"""Run159 closed labelled sphere, independent quadrature and whole-word bounds."""
import argparse
import hashlib
from fractions import Fraction as Fr
import json
import math
import os
from pathlib import Path
import time
import traceback
import numpy as np
import torch
from run159_free_cap_geometry import (sampled_constraint_report,Geometry,Layout,STAGES,A0,R_CORE,PI,DT,ZONES,
    MARKS,MARK_W,PORTAL,FREE_BEGIN,FREE_END,BLEND_END,WIDTH,JET_NAMES,JET_IJ,
    material_clock,manifest,metric_descriptor,tt,sha_json,five_bounds,marker_labels)
from run159_free_cap_solver import (atomic_json,source_identity,validate_state,
    load_state,environment_identity,guards_inactive)
from run158_spindle_audit import (npv,gauss_cheb,periodic_derivative,file_identity,
    finite_json,maximum_defined,AUDIT_LEVELS,MESH_TIMES)

class CompleteTimeSeries:
    """Only complete, immutable, consecutively indexed original time slices."""
    def __init__(self,out,kind,state_binding,budget,times):
        self.out=Path(out)
        self.directory=self.out.with_name(self.out.stem+".times")
        self.times=[float(t) for t in times]
        self.header={"schema":"run159-original-audit-time-series-v1",
                     "kind":kind,"actual_state_binding":state_binding,
                     "original_budget":budget,
                     "original_time_hex":[t.hex() for t in self.times]}
        self.digest=sha_json(self.header)
        self.rows=[]
        self.directory.mkdir(parents=True,exist_ok=True)
        header=self.directory/"series-identity.json"
        files=sorted(self.directory.glob("time-*.json"))
        if header.exists():
            if json.loads(header.read_text())!=self.header:
                raise RuntimeError("Audit resume changed source, input, stage, state , budget or time grid")
        else:
            if files or self.out.exists():
                raise RuntimeError("Existing audit data lack the original complete time-series identity")
            atomic_json(header,self.header)
        for index,path in enumerate(files):
            if index>=len(self.times) or path.name!=f"time-{index:05d}.json":
                raise RuntimeError("Audit time slices are not a continuous original prefix")
            record=json.loads(path.read_text())
            if (record.get("time_series_identity_sha256")!=self.digest or
                type(record.get("time_index")) is not int or record["time_index"]!=index or
                record.get("original_time_hex")!=self.times[index].hex() or
                record.get("complete_original_time") is not True):
                raise RuntimeError("Completed audit time has a different identity or incomplete budget")
            row=record["row"]
            if record.get("row_sha256")!=sha_json(row):
                raise RuntimeError("Completed original audit row bytes changed")
            self.validate_row(index,row)
            self.rows.append(row)
        if self.out.exists() and len(self.rows)!=len(self.times):
            raise RuntimeError("A completed audit-level report is missing original time slices")
        print(json.dumps({"event":"restore_original_audit_times","kind":kind,
                          "time_series_identity_sha256":self.digest,
                          "completed_original_prefix":len(self.rows),
                          "declared_original_times":len(self.times)}),flush=True)

    def validate_row(self,index,row):
        if (type(row.get("actual_time_index")) is not int or row["actual_time_index"]!=index or
            not isinstance(row.get("t"),(int,float)) or
            float(row["t"]).hex()!=self.times[index].hex()):
            raise RuntimeError("Audit row has a different original time label")
        budget=self.header["original_budget"]
        if self.header["kind"]=="quadrature":
            if row["zone_nodes"] != [budget["ns"]*budget["nq"],budget["nu"]*budget["nq"],
                                     budget["nu"]*budget["nq"],budget["ns"]*budget["nq"]] or row["mark_nodes"]!=20:
                raise RuntimeError("Four independently evaluated whole zones and all marks are required")
        elif self.header["kind"]=="normal_pairs":
            n=budget["actual_vertices"]
            if row["vertices"]!=n or row["ordered_pairs_evaluated"]!=n*(n-1):
                raise RuntimeError("Incomplete ordered pair array")
        else:
            raise ValueError("Unknown time-series kind")

    def append(self,index,row):
        if index!=len(self.rows) or index>=len(self.times):
            raise RuntimeError("Audit cannot skip, duplicate or rewrite an original time slice")
        row=finite_json(row)
        self.validate_row(index,row)
        path=self.directory/f"time-{index:05d}.json"
        if path.exists():
            raise RuntimeError("Completed audit times are immutable")
        record={"time_series_identity_sha256":self.digest,"time_index":index,
                "original_time_hex":self.times[index].hex(),"complete_original_time":True,
                "row_sha256":sha_json(row),"row":row,
                "actual_completion_environment":environment_identity(),
                "actual_completed_utc":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())}
        atomic_json(path,record)
        self.rows.append(row)

    def complete(self,result):
        if len(self.rows)!=len(self.times):
            raise RuntimeError("A partial audit time series cannot become a completed level")
        result=finite_json({**result,
            "time_series_identity_sha256":self.digest,
            "actual_state_binding":self.header["actual_state_binding"],
            "original_time_checkpoint_directory":self.directory.name,
            "complete_original_time_slices":len(self.rows)})
        if self.out.exists():
            saved=json.loads(self.out.read_text())
            if saved!=result:
                raise RuntimeError("Completed audit-level report differs from its actual original time slices")
            return saved
        atomic_json(self.out,result)
        return result

def make_geom(state,frozen,freeze_identity):
    x,meta=load_state(state)
    stage=next(s for s in STAGES if s.name==meta["stage"])
    if stage not in STAGES[3:] or Path(state).parent.name!=stage.name:
        raise RuntimeError("Audit requires the actual selected frozen stage directory")
    m=np.array([float.fromhex(v) for v in frozen["descriptor"]["coeff_hex"]])
    x,meta=validate_state(state,stage,frozen["chosen_seed"],frozen["sha256"],m,complete=True)
    actual=x[Layout(stage).slices["metric"]]
    if (sha_json(frozen["descriptor"])!=frozen["sha256"] or
        sha_json(metric_descriptor(m))!=frozen["sha256"] or
        not np.array_equal(actual,m)):
        raise RuntimeError("Audit metric descriptor and actual coefficient bytes disagree")
    geom=Geometry(stage,frozen_metric=m)
    geom.audit_state_binding={
        "schema":"run159-actual-complete-audit-state-v1",
        "stage":stage.name,"seed":meta["seed"],
        "completed_steps":meta["completed_steps"],"declared_steps":meta["declared_steps"],
        "original_scientific_source_commit":os.environ.get("RUN159_SOURCE_COMMIT"),
        "original_root_run":os.environ.get("RUN159_ROOT_RUN"),
        "manifest_hash":sha_json(manifest()),"source_identity":source_identity(),
        "actual_complete_state_file":file_identity(state),"actual_state_x_sha256":meta["x_sha256"],
        "frozen_metric_sha256":frozen["sha256"],
        "actual_metric_vector_sha256":hashlib.sha256(np.asarray(actual,dtype="<f8").tobytes()).hexdigest(),
        "actual_frozen_input_identity":freeze_identity}
    return geom,x,meta


def pairwise_marks(geom,x,shift):
    mr,mq=marker_labels()
    ur,ri=np.unique(mr,return_inverse=True);uq,qi=np.unique(mq,return_inverse=True)
    J=geom.evaluate(x,ur,uq,shift)
    return {k:npv(J[k])[ri,qi] for k in ("F","normal","area","curvature","relop","actual_area2")}

def physical_row(geom,x,lev,it,t):
    nq=lev["nq"];q=np.arange(nq)*2*PI/nq
    sh=float(material_clock([t])[0])
    gx,gw=np.polynomial.legendre.leggauss(lev["nmetric"]);gx=(gx+1)/2;gw=gw/2
    totals=np.zeros(7); regions=[]; jets={}
    for i,(a,b) in enumerate(ZONES):
        n=lev["ns"] if i in (0,3) else lev["nu"]
        gu,w,Dr=gauss_cheb(n);u=a+(b-a)*gu;w=w*(b-a)
        J=geom.evaluate(x,u,q,sh)
        p,du,dq,duu,duq,dqq=(npv(J[k]) for k in JET_NAMES)
        N=npv(J["normal"]);ar=np.sqrt(npv(J["actual_area2"]));K=npv(J["K"]);H=npv(J["H"])
        full=npv(J["relop"]); hit=np.unravel_index(np.argmax(full),full.shape)
        integrals=(ar,np.sum(p*np.cross(du,dq),axis=-1)/3,ar*H**2,ar*K,
                   ar*np.sum(p*p,axis=-1),np.sqrt(npv(J["target_det"])),ar*H)
        totals+=np.array([np.sum(w[:,None]*v)*2*PI/nq for v in integrals])
        regions.append({"nodes":n*nq,"gram":[float(v.abs().max()) for v in J["gram"]],
            "relop":float(np.max(full)),"station":[float(u[hit[0]]),float(q[hit[1]])],
            "curvature":float(npv(J["curvature"]).max()),"area_ratio":float(npv(J["area"]).min()),
            "minimum_actual_area_squared":float(np.min(npv(J["actual_area2"]))),
            "world_radius":float(np.linalg.norm(p,axis=-1).max()),
            "du_check":float(np.max(np.abs(np.einsum("ij,jqc->iqc",Dr/(b-a),du)-duu))),
            "mixed_check":float(np.max(np.abs(periodic_derivative(du)-duq))),
            "dqq_check":float(np.max(np.abs(periodic_derivative(dq)-dqq)))})
        if i in (0,3):
            s=u if i==0 else PI-u; qq=q+sh if i==0 else q+sh-PI/2
            lat=np.arcsin(np.sin(s)[:,None]*np.sin(qq)[None,:])
            # Independently evaluate the same analytical seed integral on all
            # core positions, including the free fitted disk support.
            import scipy.special
            acc=np.zeros_like(lat)
            for node,weight in zip(gx,gw):acc+=weight*np.sqrt(1-A0*A0*np.sin(lat*node)**2)
            regions[-1]["seed_elliptic_integral_disagreement"]=float(np.max(np.abs(lat*acc-scipy.special.ellipeinc(lat,A0*A0))))
            regions[-1]["baseline_elliptic_integral_disagreement"]=float(np.max(np.abs(lat*acc-scipy.special.ellipeinc(lat,A0*A0))))
        geom.clear()
    cart={}
    for north,name in ((True,"north"),(False,"south")):
        p=geom.polar_jet(x,north,sh)
        cart[name]={k:npv(p[k]).tolist() for k in ("F","X","Y","XX","XY","YY","normal","relgram","area2","curvature")}
    marks=pairwise_marks(geom,x,sh); geom.clear()
    # Record six actual finite jets from each side of every named seam.
    from run159_free_cap_geometry import HERMITE, _cap, _upper
    from numpy.polynomial import polynomial as pol
    seam={}
    for name,z in (("north_rim",R_CORE),("south_rim",PI-R_CORE)):
        left=_cap(np.array([R_CORE]),q+sh,False); right=_cap(np.array([R_CORE]),q+sh,True)
        true=left if name=="north_rim" else _upper(np.array([R_CORE]),q+sh)
        f=0. if name=="north_rim" else 1.
        err={}
        for key,(di,dj) in zip(JET_NAMES,JET_IJ):
            Hs=np.array([pol.polyval(f,pol.polyder(p,di))/WIDTH**di for p in HERMITE])
            v=np.stack([left[0,dj][0],WIDTH*left[1,dj][0],WIDTH**2*left[2,dj][0],
                right[0,dj][0],-WIDTH*right[1,dj][0],WIDTH**2*right[2,dj][0]])
            got=np.einsum("i,iqk->qk",Hs,v)
            want=true[di,dj][0]
            dx=(float(x[geom.layout.slices["center"]][0])*
                ((-Hs[0]+Hs[3])-((-1 if name=="north_rim" else 1) if di==0 else 0)) if dj==0 else 0)
            got=got.copy();got[:,0]+=dx
            err[key]=float(np.max(np.abs(got-want)))
        seam[name]=err
    for name,z in (("blend_start",PI-PORTAL),("blend_end",PI-BLEND_END),
                   ("free_start",PI-FREE_BEGIN),("free_end",PI-FREE_END),("equator",PI/2)):
        test=geom.jet(x,[np.nextafter(z,-np.inf),np.nextafter(z,np.inf)],q,sh)
        seam[name]={key:float((test[key][0]-test[key][1]).abs().max()) for key in JET_NAMES}
    gl=[float(np.linalg.norm(item["relgram"],ord=2)) for item in cart.values()]
    maxima=[reg["relop"] for reg in regions]+gl+[float(np.max(marks["relop"]))]
    finite=all(np.isfinite(maxima)) and np.isfinite(totals).all() and all(reg["minimum_actual_area_squared"]>0 for reg in regions) and all(p["area2"]>0 for p in cart.values()) and (marks["actual_area2"]>0).all()
    return {"actual_time_index":it,"t":float(t),"shift":sh,"zone_nodes":[r["nodes"] for r in regions],
            "regions":regions,"mark_nodes":len(marks["F"]),"marked_points":{k:v.tolist() for k,v in marks.items()},
            "polar_cartesian_two_jets":cart,"seam_two_jets":seam,"maximum_gram_operator":float(np.max(maxima)),
            "maximum_curvature":max([r["curvature"] for r in regions]+[float(marks["curvature"].max())]+[p["curvature"] for p in cart.values()]),
            "area":totals[0],"signed_volume":totals[1],"willmore":totals[2],"integral_K":totals[3],
            "origin_second_moment":totals[4],"target_area":totals[5],"integral_H":totals[6],
            "defined":bool(finite),"core_gram_max":np.max([regions[i]["gram"] for i in (0,3)],axis=0).tolist(),
            "shoulder_gram_max":np.max([regions[i]["gram"] for i in (1,2)],axis=0).tolist()}

def full_quadrature(geom,x,lev,out):
    T=(1-np.cos(np.arange(lev["nt"])*PI/(lev["nt"]-1)))/2
    series=CompleteTimeSeries(out,"quadrature",geom.audit_state_binding,lev,T)
    for i in range(len(series.rows),len(T)):
        geom.clear()
        with torch.no_grad():series.append(i,physical_row(geom,tt(x),lev,i,T[i]))
        print(json.dumps({"event":"run159_full_quadrature","stage":geom.stage.name,"level":lev["name"],"time":i}),flush=True)
    return series.complete({"level":lev,"stage":geom.stage.name,"all_time_samples":series.rows,
        "all_sampled_geometry_defined":all(r["defined"] for r in series.rows),
        "max_gram":maximum_defined(r["maximum_gram_operator"] for r in series.rows),
        "max_curvature":maximum_defined(r["maximum_curvature"] for r in series.rows)})

def node_union(values):
    vals=np.sort(np.asarray(values,dtype=float))
    return np.array([v for j,v in enumerate(vals) if not j or abs(v-vals[j-1])>1e-13])

def mesh_grid():
    mu,mq=marker_labels()
    uu=[]
    for (a,b),n in zip(ZONES,(33,17,17,33)):
        uu.extend(a+(b-a)*(1-np.cos(np.arange(n)*PI/(n-1)))/2)
    u=node_union([*uu,*mu,PI-PORTAL,PI-BLEND_END,PI-FREE_BEGIN,PI-FREE_END])
    u=u[(u>1e-13)&(u<PI-1e-13)]
    q=node_union([*(np.arange(192)*2*PI/192),*mq]);q=q[q<2*PI-1e-13]
    faces=[];cols=len(q); end=1+len(u)*cols
    for j in range(cols):
        jj=(j+1)%cols
        faces.append((0,1+j,1+jj))
        for i in range(len(u)-1):
            p=1+i*cols
            faces.extend(((p+j,p+cols+j,p+cols+jj),(p+j,p+cols+jj,p+jj)))
        faces.append((end-cols+j,end,end-cols+jj))
    U,Q=np.meshgrid(u,q,indexing="ij")
    labels=np.vstack(([0.,0.],np.stack((U.ravel(),Q.ravel()),axis=1),[PI,0.]))
    return u,q,np.array(faces,dtype=np.int64),labels

def mesh_points(geom,x,t,grid):
    u,q,faces,labels=grid
    sh=float(material_clock([t])[0]);Ps=[];Ns=[]
    Z=geom.polar_jet(x,True,sh);Ps.append(npv(Z["F"])[None,:]);Ns.append(npv(Z["normal"])[None,:])
    for i in range(0,len(u),16):
        Z=geom.jet(x,u[i:i+16],q,sh)
        Ps.append(npv(Z["F"]).reshape(-1,3))
        cross=np.cross(npv(Z["Fu"]),npv(Z["Fq"])).reshape(-1,3)
        norm=np.linalg.norm(cross,axis=1,keepdims=True)
        Ns.append(np.divide(cross,norm,out=np.full_like(cross,np.nan),where=norm>0))
        geom.clear()
    Z=geom.polar_jet(x,False,sh);Ps.append(npv(Z["F"])[None,:]);Ns.append(npv(Z["normal"])[None,:])
    return np.vstack(Ps),np.vstack(Ns),faces,labels

def ordered_pairs(geom,x,out):
    grid=mesh_grid();n=len(grid[-1]); ts=np.linspace(0.,1.,17)
    b={"times":17,"core_meridian_nodes":33,"shoulder_meridian_nodes":17,"angular_nodes":192,
       "actual_vertices":n,"row_block":128,"extra_stations":"all seams and all twenty marker labels"}
    series=CompleteTimeSeries(out,"normal_pairs",geom.audit_state_binding,b,ts)
    d0=series.rows[0]["diameter_sample_max"] if series.rows else None
    for it in range(len(series.rows),len(ts)):
        geom.clear()
        with torch.no_grad():F,N,faces,lab=mesh_points(geom,tt(x),ts[it],grid)
        dist2=0.; qmin=math.inf; zeros=0; arg=None;nprobed=0
        def_ok=bool(np.isfinite(F).all() and np.isfinite(N).all() and (np.linalg.norm(N,axis=1)>.999999).all())
        for k in range(0,n,128):
            stop=min(k+128,n)
            delta=F[None,:,:]-F[k:stop,None,:]
            d2=np.einsum("ijk,ijk->ij",delta,delta)
            dot=np.abs(2*np.einsum("ijk,ik->ij",delta,N[k:stop]))
            selfrows=np.arange(stop-k);ids=np.arange(k,stop)
            dist2=max(dist2,float(np.max(d2)))
            d2[selfrows,ids]=np.inf
            zeros+=int(np.count_nonzero(d2==0))
            rat=np.divide(d2,dot,out=np.full_like(d2,np.inf),where=dot>0)
            rat[d2==0]=0.
            jj=np.unravel_index(np.argmin(rat),rat.shape)
            if rat[jj]<qmin:qmin=float(rat[jj]);arg=[k+int(jj[0]),int(jj[1])]
            nprobed+=(stop-k)*(n-1)
        diam=math.sqrt(dist2) if def_ok else None
        if it==0:d0=diam
        ok=def_ok and zeros==0 and qmin!=math.inf
        series.append(it,{"actual_time_index":it,"t":float(ts[it]),"vertices":n,
            "ordered_pairs_evaluated":nprobed,"diameter_sample_max":diam,
            "phase0_diameter_sample":d0,"minimum_sample_normal_quotient":qmin if ok else None,
            "minimizer_vtx":arg,"zero_chords":zeros,"sample_normal_geometry_defined":bool(ok),
            "passes_sample_radius_using_fixed_D0":bool(ok and d0 and qmin>=.1*d0)})
    return series.complete({"times":series.rows,"all_sampled_pair_geometry_defined":all(r["sample_normal_geometry_defined"] for r in series.rows),
        "number_of_ordered_pairs_per_time":n*(n-1),"finite_mesh_only":True})

def frames(geom,x,out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    grid=mesh_grid();records=[]
    for i,t in enumerate(MESH_TIMES):
        with torch.no_grad():F,N,faces,labels=mesh_points(geom,tt(x),t,grid)
        geom.clear()
        if not np.isfinite(F).all() or not np.isfinite(N).all():
            records.append({"t":t,"delivered":False,"reason":"Nonfinite original material vertex/normal"});continue
        npz=out/f"whole-t{i}.npz"; obj=out/f"whole-t{i}.obj"; png=out/f"whole-t{i}.png"
        np.savez_compressed(npz,vertices=F,normals=N,faces=faces,material_labels=labels,t=t)
        with obj.open("w") as f:
            f.write("# complete Run159 labelled sphere\n")
            for xyz in F:f.write("v %.17g %.17g %.17g\n"%tuple(xyz))
            for ids in faces:f.write("f %d %d %d\n"%tuple(ids+1))
        fig=plt.figure(figsize=(10,5),dpi=160)
        col=plt.get_cmap("twilight")(np.angle(np.exp(1j*labels[faces,1]).sum(axis=1))%(2*PI)/(2*PI))
        radius=max(1.30,float(abs(F).max())*1.02)
        for side,az in enumerate((35.,125.)):
            ax=fig.add_subplot(1,2,side+1,projection="3d")
            ax.add_collection3d(Poly3DCollection(F[faces],linewidths=0,facecolors=col))
            for setter in (ax.set_xlim,ax.set_ylim,ax.set_zlim):setter(-radius,radius)
            ax.set_box_aspect((1,1,1));ax.view_init(22,az)
        fig.suptitle(f"Run159 actual free-cap field at T={t:.2f}");fig.tight_layout();fig.savefig(png);plt.close(fig)
        records.append({"t":t,"delivered":True,"vertices":len(F),"faces":len(faces),
            "npz":file_identity(npz),"obj":file_identity(obj),"png":file_identity(png),
            "raw_files":[npz.name,obj.name,png.name],"raw_under_five_MB":max(npz.stat().st_size,obj.stat().st_size)<5_000_000})
    atomic_json(out/"mesh_manifest.json",{"frames":records,"fixed_material_labels":["u","q"],
        "all_five_material_frames_delivered":all(r["delivered"] for r in records)})
    return records

def whole_word_enclosure(geom,x):
    """Enclose the real analytic input evaluated at the saved binary coefficient word.

    Interval elementary functions and a monotone integral bound handle the seed.
    Chebyshev/Fourier coefficient contractions use signed boxes and an explicit
    forward-error allowance for binary64 dot products. A dyadic fallback covers
    the full word even when the numerical enclosure is too wide.
    """
    from mpmath import iv
    iv.dps=40
    d=geom.layout.split(np.asarray(x,dtype=float))
    c=float(d["center"][0]); exact=Fr.from_float
    # Exact rational fallback. The middle quintic is a degree-five Bezier.
    # Both second endpoint derivatives are <=3 in Euclidean norm and both
    # first derivatives are unit vectors; the farthest inner control has
    # offset <= 2W/5 + 3W^2/20. Entire shifted cores have norm <1.34+|c|.
    coarse=2*(Fr(134,100)+abs(exact(c))+Fr(2,5)*Fr(842,1000)+
              Fr(3,20)*Fr(842,1000)**2+Fr(8,10**6)+
              sum(abs(exact(float(v))) for k in ("cosine","sine") for v in d[k].flat))
    def hi(v):return float(np.nextafter(float(v.b),np.inf))
    def lo(v):return float(np.nextafter(float(v.a),-np.inf))
    def point(x):
        if isinstance(x,(int,np.integer)):return iv.mpf(int(x))
        n,m=float(x).as_integer_ratio();return iv.mpf(n)/m
    def bounds(x,y):return iv.mpf([x.a,y.b])
    def mx(x,y):return x if hi(x)>=hi(y) else y
    def boxfix(lo_,hi_):return iv.mpf([min(lo_,hi_),max(lo_,hi_)])
    raw={"coarse_rational_numerator":str(coarse.numerator),"coarse_rational_denominator":str(coarse.denominator),
         "coarse_D0_upper":float(np.nextafter(float(coarse),np.inf)),
         "scope":"normalized closed north/free caps, full Hermite return, overlapping flat portal, four marks; real formula at the saved binary word"}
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
    npair=len(qs);m=2*geom.stage.nm; nr=geom.stage.nr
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
    best=0.;zone_bounds=[0.]*len(counts)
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
                if iz==6:B[0]+=iv.mpf([-1,1])*iv.mpf(8)/10**6
            B=[b+point(v)+iv.mpf([-1,1])*point(e) for b,v,e in zip(B,C[:,j],E[:,j])]
            norm=iv.sqrt(sum(b**2 for b in B)); zone_bounds[iz]=max(zone_bounds[iz],hi(norm))
    maxrad=max(zone_bounds); tight=hi(point(maxrad)*2)
    raw.update({"rectangles":len(cells)*nq,"radial_cells_by_zone":counts,"angular_cells":nq,
        "elliptic_mesh_denominator":N,"precision_decimal_digits":iv.dps,"radius_uppers_by_zone":zone_bounds,
        "all_world_radius_upper":maxrad,"D0_upper":min(tight,raw["coarse_D0_upper"])})
    # True five labels: north pole followed by four q=0,pi/2,pi,3pi/2.
    # Quarter time permutes the four rim labels and fixes the pole.
    pts=[]
    for j in range(5):
        u=iv.mpf(0) if j==0 else R;q=iv.mpf(0) if j==0 else (j-1)*p/2
        B=cap(u,q);B[0]-=point(c)
        h=iv.sin(u)/iv.sqrt(iv.sin(u)**2+rho**2)
        # At q=k*pi/2 use exact integer trigonometric values, including zero.
        C4=(1,0,-1,0);S4=(0,1,0,-1); radial=[iv.cos(i*u) for i in range(nr+1)]
        for k in range(m+1):
            co=C4[((j-1)*k)%4] if j else (1 if k==0 else 0)
            si=S4[((j-1)*k)%4] if j else 0
            if not co and not si:continue
            for axis in range(3):
                term=sum(rv*(co*point(d["cosine"][l,k,axis])+(si*point(d["sine"][l,k-1,axis]) if k else 0)) for l,rv in enumerate(radial))
                B[axis]+=h**k*term
        pts.append(B)
    nxt=[pts[0],pts[2],pts[3],pts[4],pts[1]]; table=[[],[]]
    for i in range(19):
        w0=iv.mpf(i)/20;wt=[w0]+[(1-w0)/4]*4
        def centered(pts):
            avg=[sum(w*v[j] for w,v in zip(wt,pts)) for j in range(3)]
            return [[v[j]-avg[j] for j in range(3)] for v in pts]
        X,Y=centered(pts),centered(nxt)
        cov=[[sum(w*v[j]*z[k] for w,v,z in zip(wt,X,Y)) for k in range(3)] for j in range(3)]
        var=sum(w*sum(i*i+j*j for i,j in zip(v,z)) for w,v,z in zip(wt,X,Y))
        u0,s0,vh=np.linalg.svd(np.array([[(lo(v)+hi(v))*.5 for v in row] for row in cov]))
        U=[[point(z) for z in row] for row in u0];V=[[point(z) for z in row] for row in vh.T]
        sv=[point(z) for z in s0]
        def defect(A):
            return max(sum(hi(abs(sum(A[k][i]*A[k][j] for k in range(3))-int(i==j))) for j in range(3)) for i in range(3))
        # Row-sum accumulation outward, with 1e-14 conservative slack.
        du=point(defect(U)+1e-14);dv=point(defect(V)+1e-14)
        E=iv.sqrt(sum((cov[i][j]-sum(U[i][k]*sv[k]*V[j][k] for k in range(3)))**2 for i in range(3) for j in range(3)))
        upper=sum(sv)*iv.sqrt((1+du)*(1+dv))+3*E
        small=sv[-1]*iv.sqrt((1-du)*(1-dv))-E
        sig=(cov[0][0]*(cov[1][1]*cov[2][2]-cov[1][2]*cov[2][1])-cov[0][1]*(cov[1][0]*cov[2][2]-cov[1][2]*cov[2][0])+cov[0][2]*(cov[1][0]*cov[2][1]-cov[1][1]*cov[2][0]))
        for k,par in enumerate((-1,1)):
            tr=upper
            if hi(par*sig)<0 and lo(small)>0:tr-=2*small
            v=max(0.,lo(var-2*tr))
            table[k].append(max(0.,lo(iv.sqrt(point(v)))))
    low=min(max(v) for v in table)
    raw.update({"weights_i_over_20":list(range(19)),"parities":[-1,1],"certified_RMS_lower_by_weight":table,
                "actual_material_lower":low,"certified_macro_versus_whole_D0":5*exact(low)>=exact(raw["D0_upper"])})
    return raw
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--frozen",required=True);p.add_argument("--refinements",required=True)
    p.add_argument("--out",required=True)
    a=p.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    torch.set_num_threads(max(1,min(4,os.cpu_count() or 1)))
    fd=Path(a.frozen);fp=fd/"frozen_metric.json";sp=fd/"frozen_input.npz"
    frozen=json.loads(fp.read_text())
    if frozen["manifest_hash"]!=sha_json(manifest()):raise RuntimeError("Changed original manifest")
    m=np.array([float.fromhex(v) for v in frozen["descriptor"]["coeff_hex"]])
    if (sha_json(frozen["descriptor"])!=frozen["sha256"] or
        sha_json(metric_descriptor(m))!=frozen["sha256"]):
        raise RuntimeError("Changed actual frozen metric")
    original,om=validate_state(sp,STAGES[2],frozen["chosen_seed"],frozen["sha256"],m,complete=True)
    freeze_identity={"actual_frozen_record_file":file_identity(fp),
                     "actual_frozen_input_file":file_identity(sp),
                     "actual_frozen_input_x_sha256":om["x_sha256"],
                     "frozen_metric_sha256":frozen["sha256"]}
    del original
    ref=Path(a.refinements);done=json.loads((ref/"refinement_complete.json").read_text())
    if (done.get("frozen_metric_hash")!=frozen["sha256"] or
        done.get("manifest_hash")!=sha_json(manifest()) or
        done.get("stages_complete")!=[s.name for s in STAGES[3:]]):
        raise RuntimeError("The complete original F1,F2,F3 budget is required before this audit")
    records=[];completed=[]
    for stage in STAGES[3:]:
        geom,x,meta=make_geom(ref/stage.name/"complete.npz",frozen,freeze_identity)
        records.append(full_quadrature(geom,x,AUDIT_LEVELS[0],out/f"{stage.name}-A1.json"))
        completed.append(meta)
    finalgeom,finalx,finalmeta=make_geom(ref/"F3"/"complete.npz",frozen,freeze_identity)
    dense=full_quadrature(finalgeom,finalx,AUDIT_LEVELS[1],out/"F3-A2.json")
    pairs=ordered_pairs(finalgeom,tt(finalx),out/"normal_pairs.json")


    with torch.no_grad():
        f=tt(finalx); one=finalgeom.labels(f,0.); late=finalgeom.labels(f,PI/2)
        lb,pro=five_bounds(one,late)
    witness={"label_order":["north pole","R at 0","R at pi/2","R at pi","R at 3pi/2"],
             "source":finalgeom.audit_state_binding,"point_cloud_initial":npv(one).tolist(),"point_cloud_quarter":npv(late).tolist(),
             "weights_pole_i_over_20":list(range(19)),"orthogonal_determinants":[-1,1],
             "floating_weighted_RMS_table":npv(pro).tolist(),"floating_five_point_lower":float(lb),
             "late_phase_interval":[.25,1]}
    mesh=frames(finalgeom,finalx,out)
    try:
        interval=whole_word_enclosure(finalgeom,finalx)
    except (ArithmeticError,ValueError,OverflowError,TypeError) as exc:
        # Keep the actual quadratures, ordered pairs, frames and measured witness.
        # Every fitted coefficient is a dyadic rational, so this independent
        # Bernstein-control plus coefficient bound still covers every chart.
        dd=finalgeom.layout.split(finalx); exact=Fr.from_float; W=Fr(842,1000)
        bound=2*(Fr(134,100)+abs(exact(float(dd["center"][0])))+2*W/5+3*W**2/20+Fr(8,10**6)
                 +sum(abs(exact(float(v))) for key in ("cosine","sine") for v in dd[key].flat))
        interval={"enclosure_error":type(exc).__name__+": "+str(exc),"whole_word_fallback":True,
                  "coarse_rational_numerator":str(bound.numerator),"coarse_rational_denominator":str(bound.denominator),
                  "D0_upper":float(np.nextafter(float(bound),np.inf)),"actual_material_lower":0.,
                  "certified_macro_versus_whole_D0":False}
    witness["whole_word_interval"]=interval
    atomic_json(out/"material_witness.json",witness)
    trend=[r["max_gram"] for r in records]
    pair_rows=pairs["times"];sample_quot=[p["minimum_sample_normal_quotient"] for p in pair_rows]
    defined=all(v is not None for v in sample_quot)
    d0=pair_rows[0]["diameter_sample_max"];dhi=interval["D0_upper"]
    qmin=min(sample_quot) if defined else None
    checks={"actual_complete_refinement_masks_and_guards":all(guards_inactive(v["quality"]) for v in completed),
        "strict_common_grid_gram_decrease":all(a is not None and b is not None and a>b for a,b in zip(trend,trend[1:])),
        "full_dense_sample_gram":dense["max_gram"] is not None and dense["max_gram"]<=1e-6,
        "all_quadratures_defined":all(v["all_sampled_geometry_defined"] for v in [*records,dense]),
        "all_complete_ordered_pairs_defined":defined,
        "all_sampled_pairs_against_continuous_D0_upper":bool(defined and qmin>=.1*dhi),
        "all_dense_focal_samples_against_continuous_D0_upper":bool(dense["max_curvature"] is not None and
                                                                   .1*dhi*dense["max_curvature"]<=1),
        "actual_five_material_labels_against_continuous_D0_upper":interval["certified_macro_versus_whole_D0"],
        "frozen_holdout_sampled_inequalities":all(v==0 for v in
            sampled_constraint_report(finalmeta["quality"])["violations"].values()),
        "all_five_full_meshes_delivered":all(r["delivered"] for r in mesh),
        "original_per_mesh_file_limit":all(r.get("raw_under_five_MB",False) for r in mesh)}
    audit={"run":159,"metric_sha256":frozen["sha256"],"manifest_hash":sha_json(manifest()),
        "source_identity":source_identity(),"environment":environment_identity(),"actual_frozen_input_identity":freeze_identity,
        "actual_completed_state_bindings":[r["actual_state_binding"] for r in records],
        "all_original_time_series_identities":[r["time_series_identity_sha256"] for r in records]+[
            dense["time_series_identity_sha256"],pairs["time_series_identity_sha256"]],
        "full_budget":{"designs":12,"stages":[s.name for s in STAGES],"levels":AUDIT_LEVELS,
                       "normal_times":17,"mesh_times":MESH_TIMES},
        "closed_C2_world_map_is_built_into_the_finite_representation":True,
        "all_charts_actually_evaluated":True,"same_frozen_metric_in_all_refinements":True,
        "common_grid_refinement_errors":trend,"dense_gram_operator":dense["max_gram"],
        "dense_gram_component_max":[max(max(v["core_gram_max"][j],v["shoulder_gram_max"][j]) for v in dense["all_time_samples"]) for j in range(3)],
        "normal_chord_mesh_infimum":qmin,"phase0_sample_diameter_lower":d0,
        "continuous_phase0_diameter_upper":dhi,"fitted_word_material_lower":interval["actual_material_lower"],
        "actual_material_ratio_meets_prescribed_bound":interval["certified_macro_versus_whole_D0"],
        "all_phase_gram_reduction":"exterior shift sweeps a full q-circle of the same static field; marked planar portal rotates rigidly",
        "noncongruence_mechanism":"Four distinct Holder singularities identify four affinely independent marked points. Under embedding and exact common metric they force the designated orthogonal motion. On the connected exterior uniqueness from the open planar collar then forces an exact material rigid correspondence, incompatible with a positive certified quarter material distance.",
        "delta_E_proved":False,"global_reach_lower_bound":None,"continuous_gram_certificate":False,
        "continuous_all_time_certificate":False,"machine_floor_established":False,"topic_complete":False,
        "sampled_numerical_checks":checks,"failed_sampled_checks":[k for k,passed in checks.items() if not passed],
        "all_reported_sampled_checks_pass":all(checks.values()),"mesh_frames":mesh,
        "status":"NUMERICAL_CANDIDATE_AUDITED_NOT_TOPIC_COMPLETE" if all(checks.values()) else "NUMERICAL_GATES_FAILED_AUDITED_NOT_TOPIC_COMPLETE"}
    atomic_json(out/"audit.json",finite_json(audit))
    atomic_json(out/"artifact_identity.json",[{"name":str(p.relative_to(out)),**file_identity(p)} for p in sorted(out.rglob("*"))
            if p.is_file() and p.name!="artifact_identity.json" and not p.name.endswith(".tmp")])
    print(json.dumps({"event":"full_run159_audit_complete","status":audit["status"],"dense_gram_max":dense["max_gram"]}),flush=True)

if __name__=="__main__":
    try:main()
    except BaseException as exc:
        import sys
        if "--out" in sys.argv:
            directory=Path(sys.argv[sys.argv.index("--out")+1]);directory.mkdir(parents=True,exist_ok=True)
            atomic_json(directory/"audit_failure.json",{"status":"FAILED_NO_COMPLETENESS_CLAIM","error_type":type(exc).__name__,
                "error":str(exc),"traceback":traceback.format_exc(),"source_identity":source_identity(),
                "manifest_hash":sha_json(manifest()),"environment":environment_identity()})
        raise
