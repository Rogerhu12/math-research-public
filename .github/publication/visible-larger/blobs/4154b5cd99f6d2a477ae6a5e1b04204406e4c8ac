#!/usr/bin/env python3
"""Laurent independent whole-torus holdouts, normal chords, and finite material evidence."""
import argparse,hashlib,json,math,os,time,traceback
from pathlib import Path
import numpy as np
import torch
from numpy.polynomial.legendre import leggauss
import laurent_geometry as G
import laurent_solver as S
from laurent_solver import (STAGES,Layout,atomic_json,source_identity,sha_json,
    environment_identity,manifest,metric_descriptor,guards_inactive)
from run158_spindle_solver import validate_state,load_state
PI=np.pi; TAU=2*PI; MESH_TIMES=(0.,.25,.5,.75,1.)
def file_identity(p):
    p=Path(p); raw=p.read_bytes()
    return {"name":p.name,"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest(),
            "git_blob_sha":hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()}
def finite_json(x):
    if isinstance(x,np.ndarray):return finite_json(x.tolist())
    if isinstance(x,dict):return {str(k):finite_json(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [finite_json(v) for v in x]
    if isinstance(x,(float,np.floating)):return float(x) if np.isfinite(x) else None
    if isinstance(x,(np.integer,)):return int(x)
    if isinstance(x,np.bool_):return bool(x)
    return x
def arr(x):return x.detach().cpu().numpy()

def finite_block(title, *arrays):
    for z in arrays:
        ok=(bool(torch.isfinite(z).all()) if isinstance(z,torch.Tensor)
            else bool(np.isfinite(z).all()))
        if not ok:raise FloatingPointError("Undefined original "+title)

class CompleteTimeSeries:
    """Only complete, immutable, consecutively indexed original time slices."""
    def __init__(self,out,kind,state_binding,budget,times):
        self.out=Path(out)
        self.directory=self.out.with_name(self.out.stem+".times")
        self.times=[float(t) for t in times]
        self.header={"schema":"laurent-original-audit-time-series-v1",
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
            if (row["actual_grid_nodes"]!=budget["q_nodes"]*budget["v_nodes"] or
                row["actual_integral_nodes"]!=4*budget["integral_order"]*budget["v_nodes"] or
                row["mark_nodes"]!=4 or row["material_probe_nodes"]!=8):
                raise RuntimeError("Incomplete whole-torus original quadrature, integral, four anchors or eight material probes")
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

def frozen_state(path,rec,fr):
    xx,meta=load_state(path)
    stage=next(s for s in STAGES if s.name==meta["stage"])
    if path.parent.name!=stage.name or stage not in STAGES[3:]:
        raise RuntimeError("Incorrect refinement level")
    m=np.array([float.fromhex(v) for v in rec["descriptor"]["coeff_hex"]])
    if sha_json(metric_descriptor(m))!=rec["sha256"]:raise RuntimeError("Altered actual F0")
    xx,meta=validate_state(path,stage,rec["chosen_seed"],rec["sha256"],m,complete=True)
    if rec["manifest_hash"]!=sha_json(manifest()):raise RuntimeError("Changed science input")
    l=Layout(stage); parts=l.split(G.tt(xx))
    binding={"stage":stage.name,"seed":rec["chosen_seed"],"original_scientific_source_commit":os.getenv("LAURENT_SOURCE_COMMIT"),
        "original_root_run":os.getenv("LAURENT_ROOT_RUN"),"manifest_hash":rec["manifest_hash"],
        "source_identity":source_identity(),"actual_complete_state_file":file_identity(path),
        "actual_state_x_sha256":meta["x_sha256"],"frozen_metric_sha256":rec["sha256"],
        "actual_frozen_input_identity":fr,"completed_steps":meta["completed_steps"]}
    return l,parts["time"],parts["metric"].reshape(S.N0,S.N0,3),binding,meta
def world(state,q,v,t,moment_report=False):
    l,m,f,*_=state
    return G.Data(q,v,t,l.n,l.m).eval(m,f,moment_report=moment_report)
def labels(state,t):
    F=world(state,G.MARK_Q,G.MARK_V,t)[0][0]
    return arr(F)
def probes(state,t):
    return arr(world(state,G.PROBE_Q,G.PROBE_V,t)[0][0])
def gaussian_nodes(n):
    a,w=leggauss(n)
    x=np.concatenate([(j+(a+1)/2)*PI/2 for j in range(4)])
    return x,np.tile(w*PI/4,4)
def expanded(n):
    q,_=gaussian_nodes(n)
    widths=(1/512)*np.array([0,.125,.25,.375,.5,.75,1,1.5,2,3,4,6,8,12,16,24,32,48,64])
    extra=np.mod((G.PROBE_Q[:,None]+np.r_[widths,-widths[1:]][None,:]).ravel(),TAU)
    return np.unique(np.r_[q,extra])
def integral(state,t,n,v):
    x,w=gaussian_nodes(n); volume=area=mean=gauss=0.
    for a in range(0,len(x),20):
        xx=x[a:a+20]; ww=w[a:a+20]
        J,J0=world(state,xx,v,t)
        _,_,N,da,op,H,K=G.gram_and_shape(J)
        finite_block("integral six-jets and actual geometry",*J,*J0,N,da,op,H,K)
        weight=G.tt(ww)[:,None]*TAU/len(v)
        volume+=float((weight*da*(N*J[0]).sum(-1)/3).sum())
        area+=float((weight*da).sum());mean+=float((weight*da*H).sum())
        gauss+=float((weight*da*K).sum())
    finite_block("physical volume, area and integrated curvatures",volume,area,mean,gauss)
    return {"signed_volume":volume,"absolute_signed_volume":abs(volume),"area":area,
            "signed_total_mean_curvature":mean,"signed_total_gauss_curvature":gauss}
def fourier_enclosure(J, J0, degree, m):
    # Bounds for exact finite trig data in exact arithmetic. This implementation
    # uses unrounded binary64 FFT, so reports a posterior estimate, no certificate.
    if m<4*degree+1:
        raise RuntimeError("The complete unnormalized Gram bandwidth was not retained")
    X,Y=arr(J[1]),arr(J[2]); U,V=arr(J0[1]),arr(J0[2])
    dot=lambda x,y:np.sum(x*y,axis=-1)
    d=np.stack((dot(X-U,X+U),dot(X-U,Y)+dot(U,Y-V),dot(Y-V,Y+V)),axis=-1)
    spectrum=np.fft.rfft(d,axis=1,norm="forward")
    finite_block("complete raw Gram angular series",d,spectrum)
    good=spectrum[:,:2*degree+1]
    noise=float(np.max(np.abs(spectrum[:,2*degree+1:]),initial=0.))
    k=np.arange(1,good.shape[1])[None,:,None]
    env=np.minimum(np.abs(good[:,0])+2*np.sum(abs(good[:,1:]),axis=1),
                   np.max(abs(d),axis=1)+(2*np.pi/m)*np.sum(k*abs(good[:,1:]),axis=1))
    xx,xy,yy=env.T
    rel=max(float(np.max(xx/.552**2+xy/(.552*G.RHO))),
            float(np.max(yy/G.RHO**2+xy/(.552*G.RHO))))
    finite_block("whole-phi Gram estimate and above-degree roundoff",env,rel,noise)
    return rel,noise


def quadrature(state,out,n,m,nt,integ):
    original_m=m
    # Every F-level A1 uses the same actual stations/time/angles, including
    # the original 384 angles. A2 includes its original 640-angle grid.
    degree=G.degrees(state[0].m)
    final_degree=G.degrees(2*STAGES[-1].nm)
    ratio=math.ceil(((6 if nt==65 else 4)*final_degree+1)/m)
    m=original_m*ratio
    X=expanded(n); v=S.nodes(m,.314159*ratio); times=S.chebt(nt)
    spec={"q_nodes":len(X),"v_nodes":m,"original_transverse_nodes":original_m,"actual_position_bandwidth_upper":degree,
          "actual_gram_bandwidth_upper":2*degree,"per_quarter_gauss_nodes":n,"integral_order":integ,
          "physical_phases":nt,"extra":"four material quadrant banks, four exact anchors and eight full-quadrant material probes"}
    series=CompleteTimeSeries(out,"quadrature",state[3],spec,times)
    for it in range(len(series.rows),nt):
        t=float(times[it]); high=-1.;minimum=np.inf;kmax=0.;peak=None
        comp=np.zeros(3); err_round=0.;normal_min=np.inf; whole_phi=0.;beyond_degree=0.
        moment_peaks={"mean":0.,"anchor_mean":0.,"anchor_half_minus_mean":0.}
        for a in range(0,len(X),16):
            x=X[a:a+16];q=x; J,J0,mr=world(state,q,v,t,moment_report=True)
            for key in moment_peaks:moment_peaks[key]=max(moment_peaks[key],mr[key])
            xx,xy,yy,val,N,da,da0,kap,H,K=S.differential(J,J0)
            finite_block("quadrature six-jets and every metric, normal, area and curvature",*J,*J0,xx,xy,yy,val,N,da,da0,kap,H,K)
            finite_block("original pre-repair angular moments",*mr.values())
            hphi,excess=fourier_enclosure(J,J0,degree,m)
            whole_phi=max(whole_phi,hphi);beyond_degree=max(beyond_degree,excess)
            r=np.unravel_index(int(torch.argmax(val)),val.shape)
            if float(val[r])>high:
                high=float(val[r]); peak={"time":t,"q":float(q[r[0]]),"v":float(v[r[1]]),
                    "gram_difference_in_target_frame":[float(y[r]) for y in (xx,xy,yy)],
                    "actual_world_six_jet":[arr(y[r]).tolist() for y in J],
                    "frozen_F0_six_jet":[arr(y[r]).tolist() for y in J0]}
            comp=np.maximum(comp,[float(y.abs().max()) for y in (xx,xy,yy)])
            minimum=min(minimum,float(da.min()),float(da0.min()))
            normal_min=min(normal_min,float(torch.linalg.vector_norm(N,dim=-1).min()))
            kmax=max(kmax,float(kap.max()))
            # Independent extended accumulator on these same computed position derivatives.
            X0,Y0=[arr(y).astype(np.longdouble) for y in J0[1:3]]
            X1,Y1=[arr(y).astype(np.longdouble) for y in J[1:3]]
            dot=lambda a,b:np.sum(a*b,axis=-1)
            a0=np.sqrt(dot(X0,X0));p=dot(X0,Y0)/a0
            d0=np.sqrt(dot(Y0-p[...,None]*X0/a0[...,None],Y0-p[...,None]*X0/a0[...,None]))
            with np.errstate(divide="ignore",invalid="ignore",over="ignore"):
                ex=dot(X1-X0,X1+X0)/a0**2
                mix=dot(X1-X0,Y1)+dot(X0,Y1-Y0)
                ey=(mix/a0-p*ex)/d0
                ez=(dot(Y1-Y0,Y1+Y0)-p*p*ex-2*p*d0*ey)/d0**2
                finite_block("extended direct-metric cross-check",a0,p,d0,ex,ey,ez)
                dif=max(float(np.max(np.abs(e-arr(y)))) for e,y in zip((ex,ey,ez),(xx,xy,yy)))
                finite_block("extended Gram disagreement",dif)
            err_round=max(err_round,dif)
        marks=labels(state,t)
        full_probes=probes(state,t)
        finite_block("all original four marks and eight probes",marks,full_probes)
        mids=marks.mean(axis=1)
        series.append(it,{"actual_time_index":it,"t":t,"actual_grid_nodes":len(X)*m,
            "actual_integral_nodes":4*integ*m,"mark_nodes":4,"material_probe_nodes":8,"max_gram":high,"gram_components":comp,
            "max_operator_curvature":kmax,"minimum_area":minimum,"min_unit_normal_length":normal_min,
            "finite_nondegenerate":bool(np.isfinite(high+minimum+kmax+err_round) and minimum>1e-15 and normal_min>.999999),
            "worst":peak,"long_double_same_jet_disagreement":err_round,
            "four_anchor_positions":marks.tolist(),"pair_midpoints":mids.tolist(),
            "pair_midpoint_distance":float(np.linalg.norm(mids[0]-mids[1])),
            "all_phi_gram_upper_at_sampled_q_time_float":whole_phi,"above_proved_degree_fft_roundoff":beyond_degree,
            "actual_pre_repair_tangent_moment_maxima":moment_peaks,"eight_world_probes":full_probes.tolist(),
            "integrals":integral(state,t,integ,v)})
    rows=series.rows
    ok=all(r["finite_nondegenerate"] for r in rows)
    def maximum(key):
        return max(r[key] for r in rows) if all(r[key] is not None for r in rows) else None
    return series.complete({"all_time_samples":rows,"all_sampled_geometry_defined":ok,
        "max_gram":maximum("max_gram"),"max_curvature":maximum("max_operator_curvature"),
        "all_phi_gram_upper_at_sampled_q_time_float":maximum("all_phi_gram_upper_at_sampled_q_time_float"),
        "above_proved_degree_fft_roundoff":maximum("above_proved_degree_fft_roundoff"),
        "max_long_double_same_jet_disagreement":maximum("long_double_same_jet_disagreement"),
        "gram_components":[max(r["gram_components"][i] for r in rows) for i in range(3)],
        "validated_continuous_bound":False})
def mesh_grid():
    # Same material labels throughout every full mesh and signed-ball time.
    parts=[]
    for j,n in enumerate((33,17,17,33)):
        parts.extend((j+(1-np.cos(PI*np.arange(n)/(n-1)))/2)*PI/2)
    # Sixty additional distinct, fixed longitudes: three per quadrant from
    # each of the five frame indices. Every mesh uses their complete union.
    for i in range(len(MESH_TIMES)):
        for j in range(4):
            parts.extend((j+(3*i+np.arange(1,4))/101)*PI/2)
    parts.extend(G.MARK_Q); parts=np.sort(np.mod(parts,TAU))
    clean=[float(parts[0])]
    for p in parts[1:]:
        if p-clean[-1]>1e-12:clean.append(float(p))
    if TAU-clean[-1]+clean[0]<1e-12:clean.pop()
    q=np.array(clean);v=S.nodes(192); n=len(q);m=len(v)
    ids=np.arange(n*m).reshape(n,m); nq=np.roll(ids,-1,axis=0); nv=np.roll(ids,-1,axis=1)
    nx=np.roll(nq,-1,axis=1)
    faces=np.concatenate((np.stack((ids,nq,nx),-1).reshape(-1,3),
                          np.stack((ids,nx,nv),-1).reshape(-1,3)))
    return q,v,faces,np.stack(np.meshgrid(q,v,indexing="ij"),-1).reshape(-1,2)
def mesh_points(state,t,grid):
    q,v,faces,lab=grid; ps=[];ns=[]
    for i in range(0,len(q),16):
        j,_=world(state,q[i:i+16],v,t);P=arr(j[0]);normal=np.cross(arr(j[1]),arr(j[2]))
        norm=np.linalg.norm(normal,axis=-1,keepdims=True)
        finite_block("complete original mesh two-jets, raw normal and norm",*j,normal,norm)
        ps.append(P.reshape(-1,3));ns.append(np.divide(normal,norm,out=np.full_like(normal,np.nan),where=norm>0).reshape(-1,3))
    return np.concatenate(ps),np.concatenate(ns),faces,lab
def ordered_pairs(state,out):
    grid=mesh_grid();n=len(grid[-1]); ts=np.linspace(0.,1.,17)
    b={"times":17,"quarter_meridian_nodes":[33,17,17,33],"angular_nodes":192,
       "actual_vertices":n,"row_block":128,"extra_stations":"both torus periods, four actual anchors and sixty additional labelled longitudes common to all meshes"}
    series=CompleteTimeSeries(out,"normal_pairs",state[3],b,ts)
    d0=series.rows[0]["diameter_sample_max"] if series.rows else None
    for it in range(len(series.rows),len(ts)):
        with torch.no_grad():F,N,faces,lab=mesh_points(state,ts[it],grid)
        dist2=0.; qmin=math.inf; zeros=0; arg=None;nprobed=0
        finite_block("ordered normal-pair input vertices and normals",F,N)
        def_ok=bool(np.isfinite(F).all() and np.isfinite(N).all() and (np.linalg.norm(N,axis=1)>.999999).all())
        for k in range(0,n,128):
            stop=min(k+128,n)
            delta=F[None,:,:]-F[k:stop,None,:]
            d2=np.einsum("ijk,ijk->ij",delta,delta)
            dot=np.abs(2*np.einsum("ijk,ik->ij",delta,N[k:stop]))
            finite_block("original ordered squared chords and twice-normal projections",d2,dot)
            selfrows=np.arange(stop-k);ids=np.arange(k,stop)
            dist2=max(dist2,float(np.max(d2)))
            d2[selfrows,ids]=np.inf
            zeros+=int(np.count_nonzero(d2==0))
            rat=np.divide(d2,dot,out=np.full_like(d2,np.inf),where=dot>0)
            expected_finite=(dot>0) & np.isfinite(d2)
            finite_block("all transverse finite ordered normal quotients",rat[expected_finite])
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


def pl_contacts(F,faces):
    tri=F[faces]; lo=tri.min(axis=1); hi=tri.max(axis=1)
    order=np.argsort(lo[:,0],kind="stable"); xlo=lo[order,0]
    edge=np.roll(tri,-1,axis=1)-tri; fn=np.cross(edge[:,0],edge[:,1])
    fnlen=np.linalg.norm(fn,axis=1); degenerate=int(np.count_nonzero(fnlen<=1e-15))
    tested=0; touch=0; example=[]; eps=np.finfo(float).eps
    for ix,i in enumerate(order):
        end=np.searchsorted(xlo,hi[i,0]+1e-14,side="right")
        b=order[ix+1:end]
        b=b[np.all(lo[b]<=hi[i]+1e-14,axis=1)&np.all(hi[b]>=lo[i]-1e-14,axis=1)]
        if not len(b):continue
        b=b[~np.any(faces[b,:,None]==faces[i][None,None,:],axis=(1,2))]
        if not len(b):continue
        tested+=len(b);E=edge[i];A=tri[i]-tri[i,0];V=tri[b]-tri[i,0]
        def keep(axis):
            axis=np.broadcast_to(axis,(len(b),3))
            dots0=np.einsum("ij,kj->ik",axis,A);dots1=np.einsum("ij,ikj->ik",axis,V)
            tol=128*eps*np.linalg.norm(axis,axis=1)*(1+np.max(np.abs(V),axis=(1,2))+np.max(np.abs(A)))
            return ((dots0.max(1)+tol>=dots1.min(1))&(dots1.max(1)+tol>=dots0.min(1)))
        hit=keep(fn[i])&keep(fn[b])
        for p in range(3):
            hit &=keep(np.cross(fn[i],E[p]))
            hit &=keep(np.cross(fn[b],edge[b,p]))
            for j in range(3):hit &= keep(np.cross(E[p],edge[b,j]))
        touch+=int(np.count_nonzero(hit))
        if len(example)<16:example.extend([[int(i),int(j)] for j in b[hit][:16-len(example)]])
    return {"disjoint_vertex_face_pairs_passing_AABB":tested,
            "overlaps_or_roundoff_indeterminate_after_SAT":touch,
            "degenerate_faces":degenerate,"first_pairs":example,
            "includes_all_nonincident_faces":True,"interval_certificate":False}

def frames(state,out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    grid=mesh_grid();records=[]
    for i,t in enumerate(MESH_TIMES):
        with torch.no_grad():F,N,faces,labels=mesh_points(state,t,grid)
        if not np.isfinite(F).all() or not np.isfinite(N).all():
            records.append({"t":t,"delivered":False,"reason":"Nonfinite original material vertex/normal"});continue
        npz=out/f"whole-t{i}.npz"; obj=out/f"whole-t{i}.obj"; png=out/f"whole-t{i}.png"
        np.savez_compressed(npz,vertices=F,normals=N,faces=faces,material_labels=labels,t=t)
        with obj.open("w") as f:
            f.write("# complete Laurent labelled torus\n")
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
        fig.suptitle(f"Laurent actual closed torus at T={t:.2f}");fig.tight_layout();fig.savefig(png);plt.close(fig)
        records.append({"t":t,"delivered":True,"vertices":len(F),"faces":len(faces),
            "npz":file_identity(npz),"obj":file_identity(obj),"png":file_identity(png),
            "nonincident_PL_contacts":pl_contacts(F,faces),
            "raw_files":[npz.name,obj.name,png.name],"raw_under_five_MB":max(npz.stat().st_size,obj.stat().st_size)<5_000_000})
    atomic_json(out/"mesh_manifest.json",{"frames":records,"fixed_material_labels":["q","v"],
        "all_five_material_frames_delivered":all(r["delivered"] for r in records)})
    return records


def main():
    torch.set_num_threads(max(1,min(4,os.cpu_count() or 1)))
    p=argparse.ArgumentParser()
    for name in ("frozen","refinements","out"):p.add_argument("--"+name,required=True)
    args=p.parse_args();fd=Path(args.frozen);ref=Path(args.refinements);out=Path(args.out)
    out.mkdir(parents=True,exist_ok=True)
    fr={"frozen_metric_json":file_identity(fd/"frozen_metric.json"),"frozen_input_npz":file_identity(fd/"frozen_input.npz")}
    rec=json.loads((fd/"frozen_metric.json").read_text());d=json.loads((ref/"refinement_complete.json").read_text())
    if d["stages_complete"]!=["F1","F2","F3"] or d["frozen_metric_hash"]!=rec["sha256"]:
        raise RuntimeError("Missing full original frozen trajectory")
    m=np.array([float.fromhex(z) for z in rec["descriptor"]["coeff_hex"]])
    validate_state(fd/"frozen_input.npz",STAGES[2],rec["chosen_seed"],rec["sha256"],m,complete=True)
    with torch.no_grad():
        states=[frozen_state(ref/s.name/"complete.npz",rec,fr) for s in STAGES[3:]]
        common=[quadrature(state,out/(state[0].stage.name+"-A1.json"),96,384,33,40) for state in states]
        state=states[-1];dense=quadrature(state,out/"F3-A2.json",160,640,65,64)
        pairs=ordered_pairs(state,out/"normal_pairs.json");meshes=frames(state,out)
        bound=G.exact_D0(arr(state[2]));den=bound["denominator"]
        exact_macro=(5*bound["material_lower_units"]>=bound["upper_units"])
        dhi=bound["upper_units"]/den;dlo=bound["material_lower_units"]/den
        first=labels(state,0.).reshape(4,3);last=labels(state,1.).reshape(4,3)
        z0=first-first.mean(axis=0); z1=last-last.mean(axis=0)
        left,s,right=np.linalg.svd(z0.T@z1);pdet=np.linalg.det(left@right)
        rms={}
        for parity in (-1,1):
            Q=left@np.diag([1.,1.,parity*pdet])@right
            rms[str(parity)]=float(np.sqrt(np.mean(np.sum((z0@Q-z1)**2,axis=1))))
        mid=last.reshape(2,2,3).mean(axis=1)
        witness={"actual_four_labels_t0":first.tolist(),"actual_four_labels_t1":last.tolist(),
            "actual_terminal_pair_midpoints":mid.tolist(),
            "actual_terminal_midpoint_distance":float(np.linalg.norm(mid[0]-mid[1])),
            "actual_four_point_signed_Procrustes_RMS":rms,
            "whole_initial_diameter_bound":bound,"whole_D0_upper":dhi,
            "reflection_independent_four_mark_lower":dlo,"certified_against_whole_D0":exact_macro}
        atomic_json(out/"material_witness.json",witness)
        trend=[z["max_gram"] for z in common];rq=[z["minimum_sample_normal_quotient"] for z in pairs["times"]]
        rmin=min(rq) if all(x is not None for x in rq) else None
        checks={"all_samples_defined":all(z["all_sampled_geometry_defined"] for z in [*common,dense]),
            "all_phi_noninterval_envelope_below_1ppm_at_audit_stations":dense["all_phi_gram_upper_at_sampled_q_time_float"] is not None and dense["all_phi_gram_upper_at_sampled_q_time_float"]<=1e-6,
            "F3_below_1ppm":dense["max_gram"] is not None and dense["max_gram"]<=1e-6,
            "common_grid_strictly_decreasing":all(x is not None and y is not None and x>y for x,y in zip(trend,trend[1:])),
            "ordered_pairs_against_whole_D0":rmin is not None and rmin>=.1*dhi,
            "focal_samples_against_whole_D0":dense["max_curvature"] is not None and .1*dhi*dense["max_curvature"]<=1,
            "actual_material_witness_against_continuous_D0":exact_macro,
            "all_five_real_meshes":len(meshes)==5 and all(v["delivered"] for v in meshes),
            "all_stage_immersion_guards":all(guards_inactive(z[-1]["quality"]) for z in states),
            "all_five_PL_no_flagged_nonincident_contacts":all(v.get("delivered") and
                v["nonincident_PL_contacts"]["degenerate_faces"]==0 and
                v["nonincident_PL_contacts"]["overlaps_or_roundoff_indeterminate_after_SAT"]==0 for v in meshes)}
        v0=dense["all_time_samples"][0]["integrals"]["absolute_signed_volume"]
        v1=dense["all_time_samples"][-1]["integrals"]["absolute_signed_volume"]
        audit={"run":165,"input":"laurent-spatial-sections","status":"NUMERICAL_CANDIDATE_AUDITED_NOT_TOPIC_COMPLETE" if all(checks.values()) else "NUMERICAL_GATES_FAILED_AUDITED_NOT_TOPIC_COMPLETE",
            "metric_sha256":rec["sha256"],"manifest_hash":sha_json(manifest()),"source_identity":source_identity(),
            "environment":environment_identity(),"actual_frozen_input_identity":fr,"actual_completed_state_bindings":[s[3] for s in states],
            "all_original_time_series_identities":[v["time_series_identity_sha256"] for v in [*common,dense,pairs]],
            "full_budget":{"designs":12,"stages":[s.name for s in STAGES],"common_times":33,"dense_times":65,
                "normal_times":17,"mesh_times":MESH_TIMES},"same_frozen_metric_in_all_refinements":True,
            "common_grid_refinement_errors":trend,"dense_gram_operator":dense["max_gram"],
            "dense_gram_component_max":dense["gram_components"],"normal_chord_mesh_infimum":rmin,
            "continuous_phase0_diameter_upper":dhi,"phase0_sample_diameter_lower":pairs["times"][0]["diameter_sample_max"],
            "fitted_word_material_lower":dlo,"actual_material_ratio_meets_prescribed_bound":exact_macro,
            "absolute_endpoint_volume_difference_by_finite_quadrature":abs(v1-v0) if v0 is not None and v1 is not None else None,
            "conditional_R1286":{"terminal_midpoint_limit":1.75,"required_continuous_reach":.30,
                "required_continuous_metric_error":1e-6,"image_separation_when_hypotheses_proved":1e-4,
                "hypotheses_certified_by_this_sampled_audit":False},
            "embedding_and_delta_E_continuous_proof":False,"delta_E_proved":False,"global_reach_lower_bound":None,
            "continuous_gram_certificate":False,"continuous_all_time_certificate":False,"machine_floor_established":False,
            "same_F3_jets_extended_roundoff_comparison":dense["max_long_double_same_jet_disagreement"],
            "observed_sample_roundoff_scale":max(np.finfo(float).eps,dense["max_long_double_same_jet_disagreement"] or 0.),
            "F3_at_observed_sample_roundoff_scale":bool(dense["max_gram"] is not None and
                dense["max_gram"]<=8*max(np.finfo(float).eps,dense["max_long_double_same_jet_disagreement"] or 0.)),
            "topic_complete":False,"sampled_numerical_checks":checks,"all_reported_sampled_checks_pass":all(checks.values()),
            "failed_sampled_checks":[k for k,v in checks.items() if not v],"mesh_frames":meshes}
        atomic_json(out/"audit.json",finite_json(audit))
    atomic_json(out/"artifact_identity.json",[{"name":str(p.relative_to(out)),**{k:v for k,v in file_identity(p).items() if k!="name"}}
        for p in sorted(out.rglob("*")) if p.is_file() and p.name!="artifact_identity.json" and not p.name.endswith(".tmp")])
    print(json.dumps({"event":"full_laurent_audit_complete","status":audit["status"]}),flush=True)
if __name__=="__main__":
    try:main()
    except BaseException as exc:
        import sys
        if "--out" in sys.argv:
            d=Path(sys.argv[sys.argv.index("--out")+1]);d.mkdir(parents=True,exist_ok=True)
            atomic_json(d/"audit_failure.json",{"status":"FAILED_NO_COMPLETENESS_CLAIM","error":str(exc),
               "error_type":type(exc).__name__,"traceback":traceback.format_exc(),"source_identity":source_identity(),
               "manifest_hash":sha_json(manifest()),"environment":environment_identity()})
        raise
