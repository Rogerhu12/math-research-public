"""Glue both genuine shoulders to a received cut exterior and solve one condenser between the original protected rims."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import time

import numpy as np
from flint import ctx

import torsion_helix_actual_full_analytic_exterior_leaves as exterior
import torsion_helix_resume_true_exterior_projection_full_site as recovery
import torsion_helix_near_minimum_acceleration_wide_shoulder as wide
import torsion_helix_true_graft_directed_shoulder_curvature as di
import torsion_helix_whole_exterior_harmonic_variance_adjoint as variance
from torsion_helix_certified_closed_frenet_ribbon import Integrator,TrueCurve,fold


I=Fraction(3,200)
W=Fraction(11,100)
PHASE=Fraction(2351055684150053,2251799813685248)


def sh(path):
    return sha256(Path(path).read_bytes()).hexdigest()


class TrueJets:
    def __init__(self,frame):
        self.f=frame;self.r=float(frame.r);self.L=4*float(frame.h)
        it=Integrator(frame.data,30);self.it=it;self.starts=[];self.poly={};M=it.eye
        for piece in frame.data.pieces:
            if piece not in self.poly:
                pol,err=it.increments(piece,frame.root,frame.ids,False);self.poly[piece]=(pol[0],err)
            pol,err=self.poly[piece];self.starts.append(M);M=M*it.apply(pol,di.aq(1),err)
        self.M=M;self.rows={};self.maxrad=0.;self.maxgram=0.
    def one(self,s):
        s=float(s)
        if s in self.rows:return self.rows[s]
        t=(Fraction.from_float(s)/self.f.h)%4
        _,v=fold(t);j=min(self.f.n-1,int(v*self.f.n))
        po,ee=self.poly[self.f.data.pieces[j]]
        m=self.starts[j]*self.it.apply(po,di.aq(v*self.f.n-j),ee)
        solution=TrueCurve(self.M,{v:m});frame=solution.frame(t);k,kp=self.f.kappa(t,t)
        arrays=[di.mid(x) for x in frame]
        for y in [*frame,[k,kp]]:
            for x in y:
                c=Fraction.from_float(float(x.mid()))
                self.maxrad=max(self.maxrad,float(max(abs(di.lo(x)-c),abs(di.hi(x)-c))))
        T,N,B=arrays[1:];R=np.column_stack([T,N,B]);self.maxgram=max(self.maxgram,float(np.abs(R.T@R-np.eye(3)).max()))
        row=(*arrays,float(k.mid()),float(kp.mid()));self.rows[s]=row
        return row
    def data(self,ss,uu):
        vals=[self.one(s) for s in ss]
        gamma,T,N,B,k,kp=[np.asarray(q) for q in zip(*vals,strict=True)]
        u=uu[:,None];k=k[:,None];kp=kp[:,None];Np=-k*T+B;Npp=-kp*T-(1+k*k)*N
        return gamma+u*B,T-u*N,B,k*N-u*Np,-N,np.zeros_like(N),N,Np,Npp


def boundary(P,f,tags,labels,L):
    oriented=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]])
    edges,ind,n=np.unique(np.sort(oriented,axis=1),axis=0,return_index=True,return_counts=True)
    if np.max(n)>2 or len(P)-len(edges)+len(f)!=0:raise ArithmeticError("Invalid indexed input annulus")
    dirs={tuple(map(int,r)) for r in oriented[ind[n==1]]}
    out={}
    for sign in (-1,1):
        k=np.flatnonzero(tags==sign);s=labels[k]%L;order=np.argsort(s);k=k[order];s=s[order]
        if len(k)<3 or np.min(np.diff(np.r_[s,s[0]+L]))<=0:raise ArithmeticError("Nonregular genuine rim stations")
        es=[(int(a),int(b)) for a,b in zip(k,np.roll(k,-1),strict=True)]
        if all(e in dirs for e in es):orientation=1
        elif all((b,a) in dirs for a,b in es):orientation=-1
        else:raise ArithmeticError("Physical rim is not one monotonically oriented genuine-material ring")
        out[sign]=(k,s,orientation)
    if len(dirs)!=sum(len(r[0]) for r in out.values()):raise ArithmeticError("Unexpected boundary component")
    return out


def zipper(o,inner,so,si,L,old_direction):
    # Parameter arrays share the initial lifted angular station for this cell strip.
    # so,si are increasing from 0 and strictly below L.
    if so[0]!=0 or si[0]!=0 or not(np.all(np.diff(so)>0) and np.all(np.diff(si)>0)):
        raise ArithmeticError("Unordered circular strip vertices")
    i=j=0;faces=[];n,m=len(o),len(inner)
    while i<n or j<m:
        a=o[i%n];b=inner[j%m]
        od=(so[i+1] if i<n-1 else L if i==n-1 else np.inf)
        nd=(si[j+1] if j<m-1 else L if j==m-1 else np.inf)
        if od<=nd:
            tri=(a,o[(i+1)%n],b);i+=1
        else:
            tri=(a,inner[(j+1)%m],b);j+=1
        faces.append(tri if old_direction<0 else (tri[0],tri[2],tri[1]))
    return np.array(faces,dtype=int)


def check_stars(f,tags):
    stars=[{} for _ in tags]
    for a,b,c in f:
        for i,j,k in ((a,b,c),(b,c,a),(c,a,b)):
            if i==j or j==k or k==i or j in stars[i]:raise ArithmeticError("Degenerate or unoriented vertex star")
            stars[i][j]=k
    for i,S in enumerate(stars):
        tails=set(S);heads=set(S.values());start=tails-heads;end=heads-tails
        if not tails or len(tails)!=len(heads):raise ArithmeticError("Nonmanifold physical star")
        if tags[i]:
            if len(start)!=1 or len(end)!=1:raise ArithmeticError("A genuine rim link is not a path")
            j=next(iter(start));last=next(iter(end))
        else:
            if start or end:raise ArithmeticError("An interior physical star has a boundary")
            j=last=next(iter(tails))
        seen=set()
        while j in S and j not in seen:seen.add(j);j=S[j]
        if len(seen)!=len(S) or j!=last:raise ArithmeticError("Disconnected physical vertex star")


def assemble(P,N,f,tags,labels,true,graph,angular,layers):
    loops=boundary(P,f,tags,labels,true.L)
    positions=[P];normals=[N];faces=[f];tags2=[np.zeros(len(P),int)]
    s_labels=[np.asarray(labels)];u_labels=[np.where(tags, tags*float(W),np.nan)]
    origin=[np.zeros(len(f),int)];stats=[];next_id=len(P);kpeak=0.;rzero=0.
    for side in (-1,1):
        old,s,orientation=loops[side];s_start=float(s[0]);lift=s-s_start
        # The first transversely interior grid is uniform. Its stations are genuine material labels.
        # The old rim is used exactly once as the shared vertex list without interpolation or reevaluation.
        grid=np.arange(angular,dtype=float)*true.L/angular
        srow=np.mod(s_start+grid,true.L)
        for layer in range(1,layers+1):
            v=side*(float(W)+(float(I)-float(W))*layer/layers);inn=layer==layers
            if inn:v=side*float(I)
            if inn:
                gam,T,N0,B,k,kp=[np.asarray(q) for q in zip(*(true.one(x) for x in srow),strict=True)]
                x=gam+v*B;nn=(N0+v*T)/np.sqrt(1+v*v)
            else:
                raw=graph.shape(srow,np.full(angular,v));x=raw["x"];nn=raw["normal"]
                kpeak=max(kpeak,float(np.max(raw["kmax"])));rzero=max(rzero,float(np.max(raw["fullzero"])))
            new=np.arange(next_id,next_id+angular);next_id+=angular
            inds=zipper(old,new,lift,grid,true.L,orientation)
            positions.append(x);normals.append(nn);faces.append(inds);origin.append(np.full(len(inds),side))
            tags2.append(np.full(angular,side if inn else 0,int))
            s_labels.append(srow);u_labels.append(np.full(angular,v))
            old=new;lift=grid
        stats.append(dict(sign=side,received_outer_vertices=len(s),true_protected_vertices=angular,
                     old_rim_material_orientation=orientation,starting_station=s_start))
    p=np.vstack(positions);n=np.vstack(normals);F=np.vstack(faces);t=np.concatenate(tags2)
    sl=np.concatenate(s_labels);ul=np.concatenate(u_labels);org=np.concatenate(origin)
    check_stars(F,t);boundary(p,F,t,sl,true.L)
    _,fn,_,agreement=exterior.finite_geometry(p,n,F)
    info=dict(physical_vertices=len(p),physical_faces=len(F),unchanged_exterior_vertices=len(P),unchanged_exterior_faces=len(f),
        original_boundary_rows=stats,added_layers=layers,true_stations_per_new_rim=angular,
        true_Hermite_stations=len(true.rows),true_frame_midpoint_component_halfwidth_upper_display=true.maxrad,
        frame_orthogonality_midpoint_error=true.maxgram,genuine_protected_metric_error_by_identity=0.,
        greatest_new_sampled_shoulder_principal=kpeak,new_shoulder_zero_residual=rzero,
        minimum_oriented_normal_agreement=float(agreement.min()),reversed_faces=int(np.sum(agreement<=0)),
        reversed_by_region={str(k):int(np.sum((org==k)&(agreement<=0))) for k in (-1,0,1)},
        worst_physical_face=int(np.argmin(agreement)),all_vertex_links_verified=True,
        both_inner_rims_monotone_and_linked_to_received_exterior=True)
    return (p,n,F,t,sl,ul,org),info


def flux_rims(G,H,labels,L):
    a=float(H@(G.K@H));rows=[]
    for side in (-1,1):
        k=np.flatnonzero(G.tags==side);k=k[np.argsort(labels[k])]
        ds=(np.roll(labels[k],-1)-labels[k])%L;ell=(ds+np.roll(ds,1))/2
        # Boundary mass-normalized weak flux, with the sign removed, compared with A ds/L.
        weak=(G.K@H)[k]*(-side);normalized=weak*L/(a*ell)
        edge_geo=G.P[np.roll(k,-1)]-G.P[k]
        rows.append(dict(side=side,capacity=a,total_weak_flux=float(weak.sum()),normalization_range=[
            float(normalized.min()),float(normalized.max())],geometry_edge_chord_range=[float(np.min(variance.length(edge_geo))),
            float(np.max(variance.length(edge_geo)))],negative_weak_node_flux=int(np.sum(weak<0)),
            worst_node_index=int(k[np.argmax(abs(normalized-1))])))
    return rows


def ambient_shape(G,H,force,res=9):
    P=G.P;u=np.clip((np.minimum(H,1-H)-.045)/.10,0,1);chi=u**3*(10-15*u+6*u*u)
    h=float(np.max(np.ptp(P,axis=0)))/res;origin=P.min(axis=0)-2*h
    x=(P-origin)/h;cell=np.floor(x).astype(int);shape=tuple((cell.max(axis=0)+3).tolist())
    mass=np.zeros(shape);gradient=np.zeros(shape+(3,))
    def entries():
        for i in (-1,0,1,2):
            for j in (-1,0,1,2):
                for k in (-1,0,1,2):
                    v=cell+np.array([i,j,k]);w=chi*variance.basis(x-v).prod(axis=1);yield tuple(v.T),w
    for ind,w in entries():
        np.add.at(mass,ind,w*w);np.add.at(gradient,ind,w[:,None]*force)
    usable=mass>1e-10
    if not np.any(usable):raise ArithmeticError("No full-complement free world controls")
    coeff=-gradient/(mass+.2*np.median(mass[usable]))[...,None];mx=float(variance.length(coeff).max())
    if not mx>1e-15:raise ArithmeticError("No observable whole-complement ambient gradient")
    coeff/=(1.0000000001*mx)
    max_sq=max(sum(Fraction.from_float(float(t))**2 for t in row) for row in coeff.reshape(-1,3))
    if max_sq>1:raise ArithmeticError("The actual binary64 ambient coefficients exceeded unit norm")
    V=np.zeros_like(P)
    for ind,w in entries():V+=w[:,None]*coeff[ind]
    return V,dict(coefficients=coeff,origin=origin,spacing=h,reference_chi=chi),dict(
        active_vector_bumps=int(usable.sum()),exact_maximum_coefficient_squared=str(max_sq),predicted_energy_derivative=float(np.sum(force*V)),
        maximum_speed=float(variance.length(V).max()),protected_rim_speed=float(variance.length(V[G.tags!=0]).max()),
        bound="On the smooth surface use the true baseline H, with a zero neighborhood of both protected rims. Cubic tensor splines are nonnegative and sum to one. Ambient world-vector speed is at most one. No differentiated low-regularity normal is used.")


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("parent","mesh","core","spec","cloud","finite","regular","graft","output"):
        ap.add_argument("--"+k,required=True,type=Path)
    ap.add_argument("--parent-sha",required=True);ap.add_argument("--mesh-sha",required=True)
    ap.add_argument("--stations",type=int,default=192);ap.add_argument("--layers",type=int,default=12)
    ap.add_argument("--step",type=float,default=5e-5)
    a=ap.parse_args();out=a.output;out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    if not 64<=a.stations<=384 or not 5<=a.layers<=24 or not 0<a.step<=1e-4:raise ValueError("Unsupported mesh or finite step")
    if sh(a.parent)!=a.parent_sha or sh(a.mesh)!=a.mesh_sha:raise ValueError("Unauthenticated received outer mesh")
    rec=json.loads(a.parent.read_bytes());cfg=rec["inputs"]
    if rec["source_sha256"]!=sh(exterior.__file__) or rec["physical_exterior"]["sha256"]!=a.mesh_sha or cfg!=exterior.ADDR:raise ValueError("Different physical outer annulus")
    if any(sh(getattr(a,k))!=cfg[k] for k in ("core","spec","cloud","finite","regular","graft")):
        raise ValueError("Changed genuine geometric parent")
    if rec.get("recovery_source_sha256")!=sh(recovery.__file__) or rec.get("model_source_sha256")!=rec["source_sha256"]:
        raise ValueError("The returned exterior does not identify this physical recovery")
    g=rec["cut_stages"][-1]
    if (g.get("cut_error") or g["reversed_or_tangent_faces"] or g["same_sign_centroid_discrepancies"] or
        max(g["nonmonotone_rim_edges"]) or not g["all_vertex_links_are_single_oriented_paths_or_cycles"]):
        raise ValueError("The received geometric cut did not pass its gate")
    with np.load(a.mesh,allow_pickle=False) as m:
        if not np.array_equal(m["parents"],np.array(list(exterior.ADDR.values()))):raise ValueError("Wrong received mesh provenance")
        P,N,f,tags,labels=[m[k] for k in ("p","normal","f","tags","rim_material_s")]
    with np.load(a.finite,allow_pickle=False) as z:c=z["centers"]
    with np.load(a.regular,allow_pickle=False) as z:
        if str(z["finite_parent_sha256"])!=cfg["finite"]:raise ValueError("Unaddressed powers")
        q=z["squared_radii"]
    gr=json.loads(a.graft.read_bytes())
    if gr["new_weight_regular_geometry"]["state_sha256"]!=cfg["regular"]:raise ValueError("Wrong entropy potential")
    base,=[v for v in gr["exact_true_ribbon_replacement"] if Fraction(v["shoulder_width"])==Fraction(3,50)]
    D0=Fraction(9651569049619,4398046511104)
    Dbase=Fraction(base["whole_grafted_torus_D_upper"]["exact"])
    marked=Fraction(base["true_ribbon_material_over_all_graft_diameters_lower"]["exact"])*Dbase
    if marked<=3*D0/10:raise ValueError("Missing strict genuine material reserve")
    ctx.prec=152
    geom=di.Frame({"hermite-spec":a.spec,"core-return":a.core,"cloud":a.cloud,"finite-archive":a.finite},json.loads(a.core.read_bytes()))
    recovery.REPORT.clear()
    recovery.REPORT.update(rejected_fast_batches=0,full_site_rescued_queries=0,nested_scalar_profile_calls=0,max_rescued_dual_residual=0.)
    jets=TrueJets(geom);obj=wide.NewGraph(jets,recovery.FullSiteSoft(c,q,float(Fraction(gr["whole_entropic_analytic_skin"]["tau"]))),
                                          float(I),float(W),0.)
    report=dict(source_sha256=sh(Path(__file__)),addressed_parent_sha256=a.parent_sha,received_mesh_sha256=a.mesh_sha,
               genuine_inputs=cfg,old_outer_harmonic_state_recomputed=False,shoulder_dual_recovery=recovery.REPORT)
    def save():
        report["science_ns"]=time.perf_counter_ns()-start
        p=out/"return.tmp";p.write_text(json.dumps(report,allow_nan=False,separators=(",",":"))+"\n");p.replace(out/"return.json")
    save()
    try:
        (p,n,F,t,sl,ul,org),info=assemble(P,N,f,tags,labels,jets,obj,a.stations,a.layers)
        mesh=out/"whole_protected_complement_mesh.npz";exterior.atomic_npz(mesh,p=p,normal=n,f=F,tags=t,rim_material_s=sl,
                                                        true_material_u=ul,face_region=org,outer_parent_sha256=a.mesh_sha)
        report.update(physical_mesh=info,whole_mesh=dict(name=mesh.name,sha256=sh(mesh)));save()
        if info["reversed_faces"]:
            report["status"]="held at actual whole-complement triangle orientation";save();print("WHOLE_COMPLEMENT_HELD",info,flush=True);return
        H,gH,nF,area,hd=exterior.harmonic(p,n,F,t);report["whole_Dirichlet"]=hd
        field=out/"whole_complement_harmonic.npz"
        exterior.atomic_npz(field,p=p,f=F,tags=t,H=H,gradH=gH,face_normal=nF,rim_material_s=sl,true_material_u=ul,face_region=org)
        report["whole_harmonic_state"]=dict(name=field.name,sha256=sh(field));save()
        G=variance.Geometry(p,F,t);report["genuine_rim_fluxes"]=flux_rims(G,H,sl,jets.L)
        phase=PHASE/(4*geom.h)
        ld,states=variance.flux_sweep(H,F,variance.dot(gH,gH),area,float(phase),hd["all_regular_levels_single_cycle_by_PL_link_check"])
        report["all_height_phase_Q_and_variance"]=ld
        r0=out/"whole_complement_all_heights.npz";exterior.atomic_npz(r0,**states);report["all_height_state"]=dict(name=r0.name,sha256=sh(r0));save()
        rows,(ell,z,force)=variance.profile(G,H,12,4,True)
        V,controls,vc=ambient_shape(G,H,force);report.update(finite_profile=rows,ambient_clamped_shape=vc)
        cp=out/"whole_complement_ambient_shape.npz";exterior.atomic_npz(cp,legendre_profile=ell,adjoint=z,force=force,velocity=V,**controls)
        report["ambient_shape_state"]=dict(name=cp.name,sha256=sh(cp));report["trials"]=[];save()
        for d in (a.step,-a.step):
            pos=p+d*V;trial=variance.Geometry(pos,F,t);agree=float(np.min(variance.dot(G.normal,trial.normal)))
            if agree<=0:report["trials"].append(dict(step=d,orientation_rejection=agree));save();continue
            h=trial.harmonic();val,coef=variance.profile(trial,h,12,4)
            rr=dict(step=d,profile=val,change=val["finite_energy"]-rows["finite_energy"],minimum_normal_alignment=agree,
                read_scope="New entire complementary geometry, same original protected positions, no post-step whole reach claim.")
            dnew=D0+2*abs(Fraction.from_float(float(d)))
            rr.update(continuum_template_D_upper=str(dnew),genuine_marked_over_template_D_lower=str(marked/dnew),
                      material_ratio_retained=marked/dnew>Fraction(3,10))
            if rr["change"]<0:
                fn=out/("improved_whole_complement_"+str(d)+".npz")
                exterior.atomic_npz(fn,p=pos,f=F,H=h,tags=t,profile=coef,rim_material_s=sl)
                rr["improved_state"]=dict(name=fn.name,sha256=sh(fn))
            report["trials"].append(rr);save()
        trial=report["trials"]
        if all("change" in u for u in trial):report["centered_shape_derivative"]=(trial[0]["change"]-trial[1]["change"])/(2*a.step)
        report["status"]="completed rationally addressed full complementary annulus and finite physical variations"
        report["scope"]="The true Frenet input is evaluated at the new angular stations, and the two exact protected rims are prescribed. The mesh, entropy Newton roots, fluxes, regular height phase readings and shape trials are finite numerical readouts. This does not assert the post-graft reach or the full continuum common metric."
        save();print("TRUE_WHOLE_COMPLEMENT_RETURN "+json.dumps(report),flush=True)
    except Exception as exc:
        report["status"]="partial";report["error"]=repr(exc);save();raise


if __name__=="__main__":
    main()
