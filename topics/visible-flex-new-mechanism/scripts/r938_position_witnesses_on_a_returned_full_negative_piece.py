"""Read an archived complete negative piece, without integrating any PDE.

Two independent polar-grid position differences and the producer's two
small radial step sizes are recorded separately. Also retain exact material
labels for a three-position conditional obstruction: if true X differs from
these read positions by at most eta, the triangle Peano kernel gives an
explicit necessary curvature lower bound even without derivative error data.
"""
import numpy as np
from math import factorial, sqrt
import r938_complete_negative_cauchy_piece_of_the_returned_shared_axis_material as lower


def _circ(x,du):
    return np.roll(x,-du,axis=0)


def read_negative_geometry(archive,level):
    """archive is np.load(full-negative-i.npz), level the matching summary level."""
    u,t,p,X,Z,e0,ee0=(np.asarray(archive[k],float) for k in
        ("u","t","p","X","displacement_from_true_waist","true_waist_u","true_waist_uu"))
    sh=np.asarray(archive["shape"],float)
    n=len(u);nr=len(t);du=2*np.pi/n
    all_rings=level.get("whole_negative",{}).get("all_rings")
    if all_rings is None:
        all_rings=[{"t":float(a)} for a in t]
        all_rings[-1]=level["latest_completed_diagnostic"]
    if (nr<16 or n%4 or X.shape!=(nr,n,3) or sh.shape!=X.shape or Z.shape!=X.shape or
            p.shape!=(nr,3) or e0.shape!=(n,3) or ee0.shape!=e0.shape or len(all_rings)!=nr or
            np.any(np.diff(t)<=0) or not np.array_equal(t,np.array([v["t"] for v in all_rings])) or
            np.max(abs(t[0]))>1e-15 or np.max(abs(u-du*np.arange(n)))>1e-13 or
            not np.isfinite(X).all() or not np.isfinite(sh).all()):
        raise ValueError("The numerical addresses of the supplied full negative field and summary differ")
    rs=np.linalg.norm(X,axis=2);i,k=np.unravel_index(np.argmax(rs),rs.shape)
    rad=float(rs[i,k]);D=2*rad
    def address(i,k):
        return dict(it=int(i),iu=int(k%n),t=float(t[i]),u=float(u[k%n]),X=X[i,k%n].tolist())
    # The opposite point in the closed two-mirror completion is -X (half
    # angular turn followed by reflection in the horizontal waist plane).
    # Check the actually stored half turn before relying on this diagnostic.
    xx=np.roll(X,n//2,axis=1).copy();xx[:,:,:2]*=-1
    diam=dict(twice_maximum_radius=D,maximum_radius=rad,label=address(i,k),
              maximum_horizontal_halfturn_defect=float(np.max(np.linalg.norm(xx-X,axis=-1))))
    ell,m,nv=np.moveaxis(sh,-1,0)
    kform=abs(ell+nv)/2+np.hypot((ell-nv)/2,m)
    i,k=np.unravel_index(np.argmax(kform),kform.shape)
    prescribed=dict(max=float(kform[i,k]),label=address(i,k),matrix=sh[i,k].tolist())
    derivative=lower.old.derivative
    Xu=np.array([e0+derivative(z) for z in Z]);Xuu=np.array([ee0+lower.second_angular(z) for z in Z])
    independent=[];ring_geometry=[dict(it=i,t=float(ti),independent=[]) for i,ti in enumerate(t)]
    for width in (5,7):
        best=None;worst=-np.inf;least=np.inf;largest_cond=0.;grammax=np.zeros(3)
        for i,ti in enumerate(t):
            left=np.clip(i-width//2,0,nr-width);ids=left+np.arange(width)
            dt=t[ids]-ti;span=np.max(abs(dt));z=dt/span
            A=np.stack([z**j/factorial(j) for j in range(width)])
            b=np.eye(width)[:,[1,2]]
            w=np.linalg.solve(A,b)/np.array([[span,span**2]])
            largest_cond=max(largest_cond,float(np.linalg.cond(A)))
            Xt,Xtt=np.einsum("id,inj->dnj",w,Z[ids]-Z[i])
            Xtu=derivative(Xt)
            dot=lambda a,b:np.einsum("ni,ni->n",a,b)
            v=Xu[i]/p[i,0]
            cross=np.cross(Xt,v);area=np.linalg.norm(cross,axis=1);least=min(least,float(area.min()))
            E,F,G=dot(Xt,Xt),dot(Xt,v),dot(v,v)
            grammax=np.maximum(grammax,[max(abs(E-1)),max(abs(F)),max(abs(G-1))])
            ok=np.flatnonzero(area>1e-11)
            if not len(ok):continue
            no=cross[ok]/area[ok,None]
            a=dot(no,Xtt[ok]);b=dot(no,Xtu[ok])/p[i,0];c=dot(no,Xuu[i,ok])/p[i,0]**2
            H=(E[ok]*c-2*F[ok]*b+G[ok]*a)/(2*area[ok]**2)
            K=(a*c-b*b)/area[ok]**2
            pk=abs(H)+np.sqrt(np.maximum(0.,H*H-K))
            j=np.argmax(pk);ix=int(ok[j])
            ring_geometry[i]["independent"].append(dict(nodes=width,curvature=float(pk[j]),iu=ix,
                Gram_max=[float(np.max(abs(E-1))),float(np.max(abs(F))),float(np.max(abs(G-1)))],rank=float(area.min())))
            if pk[j]>worst:
                worst=float(pk[j]);l=int(ok[j])
                best=dict(max=worst,label=address(i,l),Gram=[float(E[l]),float(F[l]),float(G[l])],
                          true_position_normal=no[j].tolist(),stencil_indices=ids.tolist())
        independent.append(dict(radial_ring_nodes=width,peak=best,maximum_stencil_condition=largest_cond,
             least_sampled_relative_area=least,maximum_relative_Gram=grammax.tolist(),
             times_diameter_lower=None if best is None else D*worst))
    fine_dt=[]
    for stride in (1,2):
        loc=[]
        for i,row in enumerate(all_rings[1:],1):
            for q in row.get("independent_position",[]):
                if q["stride"]==stride and q["principal_peak"] is not None:loc.append((q["principal_peak"],i))
        if loc:
            peak,i=max(loc)
            fine_dt.append(dict(stride=stride,peak=peak,t=float(t[i]),it=i,times_diameter_lower=peak*D))
    # y(t)=Y(t,u(t)), where u is the quadratic through three archived angular
    # labels. Metric dt^2+p^2 du^2 gives covariant acceleration components
    # -p p' u'^2 and p u''+2p'u' in the unit frame. The remaining acceleration
    # is normal, at most k*(1+p^2 u'^2). Here p' <= b=.21 and p<=1+b*t from
    # the actual common law p'=b[theta+gate(sin theta-theta)], 0<=theta<1.
    # The radial and angular specializations use the same positive triangle
    # kernel of total mass one. A uniform position tolerance costs ec*eta.
    winners={};robust={};positive=0
    def retain(name,ic,idx,measured,intrinsic,speed2,ec,tag):
        nonlocal positive
        j=int(np.argmax(measured));v=float(measured[j])
        k=sqrt(max(0.,v*v-intrinsic*intrinsic))/speed2
        prod=k*D
        if prod>10:positive+=1
        # For each stencil the other quantities are angle independent, hence
        # the point maximizing the divided difference is also most robust.
        left,right=idx
        ends=lambda:[address(left[0],j+left[1]),address(ic,j),address(right[0],j+right[1])]
        if name not in winners or prod>winners[name]["curvature_times_diameter"]:
            winners[name]=dict(curvature_times_diameter=prod,curvature_lower_at_zero_position_error=k,
                 divided_difference=v,intrinsic_acceleration_upper=intrinsic,speed_squared_upper=speed2,
                 error_amplification=ec,labels=ends(),stencil=tag)
        def violates(eta):
            return (D-2*eta)>0 and max(0.,v-ec*eta)>np.hypot(intrinsic,10*speed2/(D-2*eta))
        if not violates(0.):return
        lo=0.;hi=min(v/ec,D/2)
        for _ in range(52):
            mid=(lo+hi)/2
            if violates(mid):lo=mid
            else:hi=mid
        if name not in robust or lo>robust[name]["uniform_position_tolerance_threshold"]:
            robust[name]=dict(uniform_position_tolerance_threshold=lo,labels=ends(),diameter_label=diam["label"],
                 divided_difference=v,intrinsic_acceleration_upper=intrinsic,speed_squared_upper=speed2,
                 error_amplification=ec,stencil=tag,curvature_times_diameter_at_zero_error=prod)
    for i in range(nr):
        P=1.+lower.B*t[i]
        for jump in (1,2,4,8,16,32):
            ds=jump*du
            delta=_circ(X[i],jump)-X[i]+(_circ(X[i],-jump)-X[i])
            retain("angular",i,((i,-jump),(i,jump)),np.linalg.norm(delta,axis=1)/ds**2,
                   P*lower.B,P**2,4/ds**2,dict(angular_steps=jump))
        for jump_t in (1,2,3,4):
            if i<jump_t or i+jump_t>=nr:continue
            i0,i2=i-jump_t,i+jump_t;h0,h1=t[i]-t[i0],t[i2]-t[i]
            P=1.+lower.B*t[i2]
            for J in (0,-1,1,-2,2,-4,4,-8,8,-16,16):
                s0=J*du/h0;s1=J*du/h1;acc=2*(s1-s0)/(h0+h1)
                uu=max(abs(s0-acc*h0/2),abs(s1+acc*h1/2))
                orig=(X[i]-_circ(X[i0],-J))/h0
                final=(_circ(X[i2],J)-X[i])/h1
                dd=2*np.linalg.norm(final-orig,axis=1)/(h0+h1)
                intrinsic=np.hypot(P*lower.B*uu**2,P*abs(acc)+2*lower.B*uu)
                retain("radial" if J==0 else "oblique",i,((i0,-J),(i2,J)),dd,intrinsic,
                       1.+P**2*uu**2,4*(1/h0+1/h1)/(h0+h1),dict(angular_steps=J,radial_steps=jump_t))
    e,T,N=[np.asarray(archive[key],float) for key in ("e","T","N")]
    for i,row in enumerate(ring_geometry):
        l,m,n=sh[i].T;L=p[i,0]*l
        rad=m*m-p[i,2]/p[i,0];num=p[i,0]*rad
        j=int(np.argmin(L));k0=int(np.argmax(kform[i]))
        q=np.sqrt(max(0.,p[i,2]/p[i,0]))
        v=(abs(m)+q)/np.maximum(1e-300,L)
        def tail(x):
            fft=np.fft.rfft(x,axis=0)/len(x)
            return float(np.linalg.norm(fft[3*len(fft)//4:])/max(1e-300,np.linalg.norm(fft)))
        z=Z[i];Xuframe=Xu[i]-p[i,0]*e[i]
        row.update(p_jet=p[i].tolist(),position_diameter_lower=float(2*rs[i].max()),
              minimum_L=float(L[j]),minimum_L_iu=j,m_and_n_at_min_L=[float(m[j]),float(n[j])],
              gauss_numerator_at_min_L=float(num[j]),gauss_numerator_max=float(max(abs(num))),
              largest_prescribed_curvature=float(kform[i,k0]),prescribed_iu=k0,prescribed_shape=sh[i,k0].tolist(),
              largest_characteristic_speed_at_saved_nodes=float(max(v)),
              most_singular_speed_iu=int(np.argmax(v)),maximum_Xu_minus_pe=float(np.max(np.linalg.norm(Xuframe,axis=1))),
              relative_upper_fourier_quarter=[tail(a) for a in (L,m,n,z)],
              largest_orthogonality_defect=float(np.max(abs(np.stack((e[i],T[i],N[i]),axis=1)@
                                                np.stack((e[i],T[i],N[i]),axis=2)-np.eye(3)))))
    return dict(each_recovered_ring=ring_geometry,diameter=diam,prescribed_shape_operator=prescribed,independent_position_curvature=independent,
                independent_substep_curvature=fine_dt,finite_position_curvature_witness=winners,
                positive_stencil_families=positive,most_robust_conditional_exclusion=robust,
                waist_high_arc_exact_curvature="100/31",
                numerical_sample_or_operator_is_continuous_proof=False,actual_position_error_certified=False,
                scope="Positive thresholds specify how accurately the four physical positions must be enclosed, with directed arithmetic still required. A numerical crossing of ten alone does not prove a curvature obstruction.")


def read_saved_prefix(path,level):
    import io,zipfile
    seq=[]
    with zipfile.ZipFile(path) as z:
        names=[f"ring-{i:04d}.npz" for i in range(level["completed_rings"])]
        if z.namelist()!=names:raise ValueError("Lost, repeated, or extraneous negative circle")
        datum={}
        for j,name in enumerate(names):
            with np.load(io.BytesIO(z.read(name)),allow_pickle=False) as r:
                if j==0:
                    datum={k:r[k].copy() for k in ("u","true_waist","true_waist_u","true_waist_uu","controls")}
                seq.append(tuple(r[k].copy() for k in ("t","p","displacement","e","T","N","shape")))
    t,p,Z,e,T,N,sh=map(np.asarray,zip(*seq,strict=True))
    return dict(**datum,t=t,p=p,displacement_from_true_waist=Z,X=datum["true_waist"][None]+Z,
                e=e,T=T,N=N,shape=sh)


def main():
    from pathlib import Path
    import argparse,hashlib,json,time,traceback

    ap=argparse.ArgumentParser(description=__doc__)
    for key in ("parent","config","out"):ap.add_argument("--"+key,type=Path,required=True)
    opt=ap.parse_args();start=time.perf_counter_ns();out=opt.out;out.mkdir(exist_ok=True,parents=True)
    cfg=json.loads(opt.config.read_bytes());p=cfg["parent"]
    digest=lambda file:hashlib.sha256(file.read_bytes()).hexdigest()
    doc=dict(status="entered",pde_stage_evaluations=0,source_sha256=digest(Path(__file__)),parent=p)
    def save():
        doc["science_ns"]=time.perf_counter_ns()-start
        q=out/"summary.tmp";q.write_text(json.dumps(doc,allow_nan=False)+"\n");q.replace(out/"summary.json")
    save()
    try:
        source=opt.parent/"summary.json";meta=p["files"][0];path=opt.parent/meta["name"]
        if digest(source)!=p["summary_sha256"] or digest(path)!=meta["sha256"] or path.stat().st_size!=meta["bytes"]:
            raise ValueError("The retained physical archive does not match the failed development")
        prior=json.loads(source.read_bytes());level=prior["levels"][0]
        if level["recoverable_prefix_state"]!=meta or len(prior["levels"])!=1:
            raise ValueError("Unexpected producer prefix semantics")
        doc.update(original_status=prior["status"],original_error=prior["error"],rejections=level["rejections"],
             original_contained_elapsed_ns=prior["science_ns"],original_live_diagnostic=level["latest_completed_diagnostic"],
             complete_ring_count=level["completed_rings"],original_steps=level["accepted_steps"],
             original_discarded_stages=level["discarded_stage_evaluations"]);save()
        archive=read_saved_prefix(path,level)
        geom=read_negative_geometry(archive,level)
        doc["geometry"]=geom
        doc["last_retained_t"]=float(archive["t"][-1]);doc["attempted_full_t"]=float(archive["controls"][0])
        doc["status"]="read all retained physical circles; the final outlet did not return";save()
        for row in geom["each_recovered_ring"]:print("RETAINED_PHYSICAL_RING",json.dumps(row),flush=True)
        print("FAILED_PANEL_ATTEMPTS",json.dumps(doc["rejections"]),flush=True)
        print("TRUE_NEGATIVE_SECTION",json.dumps({k:v for k,v in geom.items() if k!="each_recovered_ring"}),flush=True)
    except Exception as exc:
        doc.update(status="partial read",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":
    main()
