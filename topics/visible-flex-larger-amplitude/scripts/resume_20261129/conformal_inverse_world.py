"""One frozen inverse metric and complete two-rim world development."""
from hashlib import sha256
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import CubicHermiteSpline,CubicSpline
import conformal_inverse_material as cm
import codazzi_world_development as geom


def identity(*arr):
    h=sha256()
    for z in arr:
        a=np.ascontiguousarray(z,dtype="<f8")
        h.update(str(a.shape).encode()+b"\0"+a.tobytes())
    return h.hexdigest()


class Material:
    def __init__(self,x,eta,etap,grain):
        le=-np.log(eta);lp=-etap/eta**2
        self.log=CubicHermiteSpline(x,le,lp,extrapolate=False)
        self.patch=SimpleNamespace(grain=lambda:grain.copy())
        self.identity=identity(x,le,lp)

    def metric(self,r):
        x=np.clip(np.log(np.asarray(r)/cm.A),0,cm.L)
        e=np.exp(self.log(x))
        return e**2,2*e**2*self.log(x,1)/np.asarray(r)

    def values(self,x):
        q=np.clip(x,0,cm.L);e=np.exp(self.log(q))
        return e,e*self.log(q,1)


class Frozen:
    def __init__(self,source):
        x=source["x"].copy();xx=x[-1];L=cm.L
        ii=np.r_[True,np.diff(x)>4e-11];x=x[ii]
        eta=source["eta"][ii].copy();etap=source["etap"][ii].copy()
        a=np.column_stack((source["a0"],source["a"]))[ii]
        b=np.column_stack((source["m"],source["b"]))[ii]
        y=np.column_stack((source["m"]*0,source["y"]))[ii]
        # A failed radial-end budget is still exported as an explicit alternate
        # capped Cartesian shell. The radius rescaling and introduced residuals
        # are reported, and cannot be counted as successful R828 calibration.
        pad=max(L-xx,.003*L);renorm=(L-pad)/xx;x=x*renorm;etap/=renorm
        self.boundary=dict(raw_log_radius=xx,required=cm.L,rescaling=renorm,
               positive_flat_log_budget=bool(xx<L),pad=pad,
               raw_density_end=eta[-1],raw_final_angular_row=float(np.max(abs(b[-1,1:]))))
        self.n=np.arange(a.shape[1]);N=len(self.n)
        e=1/eta
        bx=(a+e[:,None]*y*self.n)/renorm
        yx=(-e[:,None]*a*self.n-y)/renorm
        # Put the exact analytic outer plane in the final part uniformly.
        # Failed terminal density/rim rows are transitioned over this real pad
        # by the metric and field splines, hence charged in K and in actual F0.
        extra=x[-1]+pad*np.array([.72,1.]);x=np.r_[x,extra];x[-1]=L
        eta=np.r_[eta,1.,1.];etap=np.r_[etap,0.,0.]
        zeros=np.zeros((2,N))
        a=np.vstack((a,zeros));b=np.vstack((b,zeros));y=np.vstack((y,zeros))
        bx=np.vstack((bx,zeros));yx=np.vstack((yx,zeros))
        # C1 piecewise cubic a whose derivative stays zero on a plane interval.
        ax=CubicSpline(x,a,axis=0)(x,1);ax[-2:]=0;ax[0]=0
        self.aspl=CubicHermiteSpline(x,a,ax,axis=0)
        self.bspl=CubicHermiteSpline(x,b,bx,axis=0)
        self.yspl=CubicHermiteSpline(x,y,yx,axis=0)
        grain=cm.A*np.exp(x[np.unique(np.linspace(0,len(x)-1,24,dtype=int))])
        mat=Material(x,eta,etap,grain);self.s=SimpleNamespace(x=x,mat=mat)
        self.metric_identity=mat.identity;self.shape_identity=identity(x,a,ax,b,bx,y,yx)
        self.max_tail=N-1

    def eval(self,x,phi,N,full=False):
        x=np.clip(np.atleast_1d(x),0,cm.L);phi=np.atleast_1d(phi);n=self.n[:N+1]
        co=np.cos(n[:,None]*phi);si=np.sin(n[:,None]*phi)
        a=self.aspl(x)[:,:N+1];b=self.bspl(x)[:,:N+1];y=self.yspl(x)[:,:N+1]
        e,ex=self.s.mat.values(x)
        A=a@co;B=b@co;Y=y@si
        if not full:return e,ex,A,Y
        bx=self.bspl(x,1)[:,:N+1];yx=self.yspl(x,1)[:,:N+1]
        ap=-(a*n)@si;bp=-(b*n)@si;yp=(y*n)@co
        G=A*B-Y*Y-(ex/e**3)[:,None]
        Gp=ap*B+A*bp-2*Y*yp
        D1=bx@co-A-e[:,None]*yp
        D2=yx@si-e[:,None]*ap+Y
        D1p=-(bx*n)@si-ap+e[:,None]*((y*n*n)@si)
        D2p=(yx*n)@co+e[:,None]*((a*n*n)@co)+yp
        d=e[:,None]
        return dict(G=G,Gp=Gp,codazzi_b=D1,codazzi_y=D2,
               connection=np.sqrt((d*G)**2+D1**2+D2**2),
               connection_phi=np.sqrt((d*Gp)**2+D1p**2+D2p**2),
               curvature=.5*(abs(A+B)+np.sqrt((A-B)**2+4*Y*Y))/(cm.A*np.exp(x[:,None])))


def build(field,radial,angles,tail):
    return geom.World(field,radial,angles,min(tail,field.max_tail))


# Common driver formulas retain their caller-supplied dependencies.
def shared_run_stage(cw, digest, eq, event, exc, jj, np, sol, time, words, write, job, prm, space, sp, design, parent, z, t, number):
    out=job["out"];family=space.fam;level=sp["level"];start=time.monotonic()
    opt=sol.Optimize(space,sp,family);hist=[];errors=[];readout=None;feedback=None;field=None;source=None
    for k,u in enumerate(t):
        if k:
            v=.3 if parent is None else .16
            z[k]=v*z[k-1]+(1-v)*z[k]
        try:
            z[k],r=opt.fit(z[k],float(np.arcsin(prm["sin_tilt"]*u)),int(design["seed"])+31*k+101*level)
            hist.append(dict(knot=k,continuation=float(u),**r))
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            errors.append(dict(knot=k,where="full nonlinear Gauss and signed angle",**exc(e)))
        event(dict(stage=number,level=level,family=family,knot=k,nknots=len(t),
            latest_G=hist[-1]["maximum_G"] if hist else None,latest_true_angle=hist[-1]["real_tilt"] if hist else None))
    goal=float(np.arcsin(prm["sin_tilt"]))
    try:
        z[-1],feedback=opt.physical(z[-1],goal,int(design["seed"])+1009*level)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        errors.append(dict(where="physical feedback",**exc(e)))
    try:
        source=space.evolve(z[-1],goal);field=cw.Frozen(source)
        world=cw.build(field,sp["world_radial"],sp["world_angles"],space.N)
        readout=eq.probe(world,sp)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        errors.append(dict(where="complete periodic SE(3) world and same-material F0",**exc(e)))
    h=hist[-1] if hist else None;goal=float(np.arcsin(prm["sin_tilt"]))
    if readout is None:score=1e6+(h["maximum_G"] if h else 1e5)
    else:
        gc=readout["holonomy"]
        score=(readout["maximum_gram"]+4*abs(readout["tilt"]-goal)+.22*gc["connection"]+
               .09*gc["connection_phi"]+.15*max(0.,.03*readout["maximum_curvature"]-1)+
               .08*max(0.,.03*readout["maximum_normal_chord"]-1))
    ex={}
    if readout is not None:
        for k,a in (("gram","maximum_gram"),("design_gram","maximum_design_gram"),("curvature","maximum_curvature"),
                    ("area","minimum_area"),("normal_ball","maximum_normal_chord"),("actual_tilt","tilt")):
            ex[k]=[readout[a],None]
        ex["tilt_error"]=[abs(readout["tilt"]-goal),None]
        for k,a in (("G","G"),("Gphi","Gp"),("codazzi_b","codazzi_b"),("codazzi_y","codazzi_y"),
                    ("connection","connection"),("connection_phi","connection_phi")):
            ex[k]=[readout["holonomy"][a],None]
    wh=digest(words(z));ident=dict(reference_seed=job["target"],frozen_E=None if field is None else field.metric_identity,
        frozen_shape=None if field is None else field.shape_identity,source_set=job["source_set"],family=family,
        level=level,spec=sp,design=design,continuation=digest(words(t)),words=wh,
        frozen_static_end=digest(words(z[-1])),physical_sin_tilt_goal=prm["sin_tilt"])
    point=digest(jj(ident));path=out/("stage-%02d-field.npz"%number)
    np.savez(path,potential_words=z,static_continuation=t)
    raw=path.read_bytes()
    rec=dict(stage=number,level=level,family=family,design="seed-%d"%design["seed"],
            status="numerical_failure" if errors else "complete",error=errors or None,
            score=score,extrema=ex,history=hist,actual=readout,identity=ident,physical_feedback=feedback,
            final_inverse=None if source is None else source["facts"],
            actual_radial_completion=None if field is None else field.boundary,
            phase_knots=t.tolist(),phase_columns=[] if readout is None else readout["columns"],
            phase_rows=[] if readout is None else readout["rows"],point_sha256=wh,
            closed_point_sha256=point,point_shape=list(z.shape),
            parent=None if parent is None else parent["point"],
            field_npz_bytes=len(raw),field_npz_sha256=digest(raw),elapsed_seconds=time.monotonic()-start)
    meta=write(out/("stage-%02d-return.json"%number),rec)
    short={k:rec[k] for k in ("stage","level","family","design","status","error","score",
                        "extrema","point_shape","point_sha256","closed_point_sha256","parent")}
    short["report"]=meta
    return short,dict(point=point,z=z,t=t,spec=sp,design=design,score=score)


def shared_refinement(ci, cw, digest, eq, exc, np, p, words, write, space, cur, prm, dest):
    sp=cur["spec"];cfg=prm["terminal"];z=cur["z"][-1]
    ns=[round(space.N*t) for t in cfg["tail_multipliers"]]
    # Freeze one single high-tail inverse IVP, both A windows, actual metric
    # and shape before developing any physical phase or numerical resolution.
    high=ci.Core(space.mat,sp,space.fam,scale=1.,tail=cfg["tail_multipliers"][-1],fixed_grid=space.x)
    goal=float(np.arcsin(prm["sin_tilt"]))
    source=high.evolve(z,goal);field=cw.Frozen(source);samples=[];info=[];finest=None
    pth=dest/"frozen-inverse-field.npz"
    np.savez(pth,continuation_words=z,conformal_nodes=source["t"],log_radius=source["x"],
             eta=source["eta"],etap=source["etap"],mean=source["m"],mean_a=source["a0"],
             a=source["a"],b=source["b"],y=source["y"],
             projected_constants=source["settings"]["reference_moments"],
             all_mode_window_A=source["settings"]["windows"])
    fixed=dict(metric_sha256=field.metric_identity,shape_sha256=field.shape_identity,
               input=digest(words(z)),raw_bytes=pth.stat().st_size,raw_sha256=digest(pth.read_bytes()),
               inverse=source["facts"],actual_radius_completion=field.boundary)
    write(dest/"frozen-inverse-identity.json",fixed)
    r,phi=np.meshgrid(np.geomspace(p.A,p.B,35),2*np.pi*np.arange(47)/47,indexing="ij")
    rr=r.ravel();vv=phi.ravel();ts=(0.,np.pi/3,np.pi/2,np.pi)
    for i,(m,n,N) in enumerate(zip(cfg["radial_multipliers"],cfg["angle_multipliers"],ns)):
        try:
            w=cw.build(field,round(sp["world_radial"]*m),round(sp["world_angles"]*n),N)
            rows=np.stack([w.read(rr,vv-t) for t in ts])
            d=dict(level=i,success=True,physical_G_and_Codazzi=w.geometry_controls,
                theta=w.theta,center=w.center.tolist(),frozen_words=digest(words(z)),
                world_coefficients_sha256=digest(np.ascontiguousarray(w.coefficients,dtype="<c16").tobytes()),
                world_knots_sha256=digest(words(w.knots)))
            samples.append(rows);info.append(d)
            if i==len(ns)-1:finest=w
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            info.append(dict(level=i,success=False,exception=exc(e)));samples.append(None)
    if finest is not None:
        g0=eq.gram(samples[-1][0])
        for got,q in zip(samples,info):
            if got is None:continue
            d=got-samples[-1]
            q["maximum_world_position_difference"]=float(np.max(np.linalg.norm(d[:,:,0],axis=-1)))
            q["maximum_world_sixjet_difference"]=float(np.max(np.linalg.norm(d,axis=-1)))
            q["maximum_gram_vs_finest_fixed_F0"]=max(float(np.max(eq.rel(eq.gram(j),g0))) for j in got)
            q["maximum_gram_vs_own_F0"]=max(float(np.max(eq.rel(eq.gram(j),eq.gram(got[0])))) for j in got)
    rec=write(dest/"fixed-field-refinement.json",dict(family=space.fam,point=cur["point"],
        common_shape_radial_nodes=digest(words(field.s.x)),fixed_inverse_metric=field.metric_identity,
        fixed_inverse_shape=field.shape_identity,fixed_design=fixed,fixed_infinite_potential=digest(words(z)),
        interpretation="All physical phases and three world evaluations use one preselected finite Hermite radial metric and truncated periodic shape representative of the same inverse source. No successive re-fit or change of radial metric. The recorded inverse residuals and actual Cartesian F0 are evaluated separately.",
        phase_angles=list(ts),evaluations=info))
    return finest,rec
