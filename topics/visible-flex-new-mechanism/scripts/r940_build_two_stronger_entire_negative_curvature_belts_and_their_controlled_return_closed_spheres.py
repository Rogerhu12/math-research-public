"""Two genuinely stronger constant-negative-curvature inputs and their entire
controlled-return closed physical spheres. The complete caps are geometric
references; their metrics are not asserted to be common."""
import argparse,hashlib,importlib.util,json,sys,time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from flint import arb,ctx

def module(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec);sys.modules[name]=mod
    spec.loader.exec_module(mod);return mod

def write(path,obj):
    path.write_text(json.dumps(obj,indent=2,allow_nan=False)+"\n")

def controlled_clock(y,W,delta,tail):
    if y<=W:return y,1.,0.
    x=y-W;q=W*W;qp=2*W
    for length,c0,c1 in ((delta,1.,-1.),(2*W,-1.,-1.),(delta,-1.,1.)):
        z=min(1.,max(0.,x/length));diff=c1-c0
        integral=c0*z+diff*(z**3-z**4/2)
        moment=c0*z*z/2+diff*(z**4/4-z**5/10)
        qq=q+qp*length*z+2*length*length*moment
        pp=qp+2*length*integral
        cc=c0+diff*(3*z*z-2*z**3)
        if x<=length:
            j=np.sqrt(max(qq,0.));dj=pp/(2*j)
            return j,dj,(cc-dj*dj)/j
        q,qp=qq,pp;x-=length
    if abs(q-W*W)>2e-12 or abs(qp+2*W)>2e-12:raise ArithmeticError(("clock closure",q,qp))
    if x<=W-tail:return W-x,-1.,0.
    x-=W-tail
    if x>=2*tail:return 0.,0.,0.
    z=x/(2*tail)
    return tail*(1-z)**3*(1+z),-(1-z)**2*(1+2*z),6*z*(1-z)/(2*tail)

def advance_all(belt,phase,n,nominal_steps,targets,J):
    s,theta,state,ds=belt.prepare(phase,n)
    at={};v=0.;dt_limit=J/nominal_steps
    for stop in sorted(set(float(x) for x in targets)):
        count=max(1,int(np.ceil((stop-v)/dt_limit))) if stop>v else 0
        dt=(stop-v)/count if count else 0.
        for k in range(count):
            t=v+dt*k
            d1=belt.rhs(t,state,ds)
            d2=belt.rhs(t+dt/2,state+dt*d1/2,ds)
            d3=belt.rhs(t+dt/2,state+dt*d2/2,ds)
            d4=belt.rhs(t+dt,state+dt*d3,ds)
            state=state+dt*(d1+2*d2+2*d3+d4)/6
            if not np.isfinite(state).all():raise ArithmeticError(("nonfinite whole solution",phase,n,t))
        v=stop
        jets,N,kappa,errors=belt.output(stop,state,ds)
        at[stop]=(jets.copy(),N.copy(),kappa.copy(),errors,state.copy())
    return s,theta,at

def true_return(belt,states,y,clocks):
    out=[];normals=[];curvs=[];grams=[];areas=[]
    up=np.array([0.,1.,0.])
    for v,(j,dj,ddj) in zip(y,clocks):
        raw=states[float(j)][0];X,V,S,VV,VS,SS=np.moveaxis(raw,1,0)
        J=np.stack((X+(v-j)*up,up+dj*(V-up),S,
                    dj*dj*VV+ddj*(V-up),dj*VS,SS),axis=1)
        inward=np.cross(J[:,2],J[:,1])
        area=np.linalg.norm(inward,axis=1);inward/=area[:,None]
        A=J[:,1:3];g=A@A.transpose(0,2,1)
        ii=np.stack((np.stack((np.einsum("ni,ni->n",J[:,3],inward),
                                np.einsum("ni,ni->n",J[:,4],inward)),axis=1),
                       np.stack((np.einsum("ni,ni->n",J[:,4],inward),
                                np.einsum("ni,ni->n",J[:,5],inward)),axis=1)),axis=1)
        li=np.linalg.inv(np.linalg.cholesky(g))
        eig=np.linalg.eigvalsh(li@ii@li.transpose(0,2,1))
        out.append(J);normals.append(-inward);curvs.append(eig);grams.append(g);areas.append(area)
    return np.asarray(out),np.asarray(normals),np.asarray(curvs),np.asarray(grams),np.asarray(areas)

def sampled_whole_geometry(jets,outward,cap,capnormal,r):
    X=np.concatenate((jets[:,:,0].reshape(-1,3),cap.reshape(-1,3)))
    N=np.concatenate((outward.reshape(-1,3),capnormal.reshape(-1,3)))
    reflect=np.array([1.,-1.,1.])
    X=np.concatenate((X,X*reflect));N=np.concatenate((N,N*reflect))
    C={k:X+k*r*N for k in (-1,0,1)}
    gaps=[]
    for a,b,m in ((-1,0,1),(1,0,1),(-1,1,2)):
        dist,ids=cKDTree(C[b]).query(C[a],workers=1)
        index=int(np.argmin(dist))
        gaps.append(dict(kind=[a,b],minimum=float(dist[index]-m*r),
                         index=index,other=int(ids[index]),
                         point=C[a][index].tolist(),other_point=C[b][ids[index]].tolist()))
    return dict(points=len(X),radius=r,ball_gaps=gaps,
                twice_maximum_distance_from_origin=float(2*np.linalg.norm(X,axis=1).max()))

def directed(d,W,delta,tail,J,Bcap,R):
    ctx.prec=160;a=arb
    dd=a(str(d));w=a(str(W));de=a(str(delta));ta=a(str(tail));j=a(str(J))
    aa=23*dd
    def upper(v):
        return aa*(dd*v).cosh()/(1-aa*aa*(dd*v).sinh()**2).sqrt()
    pW=upper(w);pJ=upper(j)
    pole=R if isinstance(R,arb) else a(str(R))
    bc=a(str(Bcap))
    I=a(1)
    for k in range(3,66,2):I*=a(k-1)/k
    A=1+22*I;B=1+a(22)/65
    mean=1+22*a(int(__import__("math").comb(64,32)))/a(2)**64
    period=2*a.pi()*mean
    qmax=2*w*w+2*w*de+a(2)*de*de/5
    end=4*w+2*de+ta
    assert qmax<j*j
    displacement=dd*pJ*qmax/2
    planar_support=1+((A-1)**2+(B-1)**2).sqrt()
    return_radius=((planar_support+displacement)**2+end*end).sqrt()
    reference_radius=pole+(bc*bc+(B-pole)**2).sqrt()
    assert ((A-pole)**2+(end+a('.01'))**2)/(bc*bc)<1-a('.00002')
    assert displacement<w and return_radius<reference_radius
    assert 2*reference_radius<a('9.50')
    return {k:str(v) for k,v in dict(
        d=dd,retained_width=w,actual_clock_squared_max=qmax,clock_end=end,
        p_upper_at_retained_rim=pW,p_upper_on_clock_range=pJ,
        negative_principal_upper_at_retained_rim=dd*pW,
        negative_principal_upper_on_clock_range=dd*pJ,
        total_negative_curvature_of_retained_belt=2*period*dd*(dd*w).sinh(),
        closed_initial_diameter_upper=2*reference_radius,
        retained_material_gain=a('.95')*(A-B),
        controlled_return_radial_upper=return_radius,
        convex_cap_radial_upper=reference_radius).items()}

def main(cfg,out):
    start=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    belt=module(Path(cfg["belt_source"]),"belt")
    capmod=module(Path(cfg["cap_source"]),"strong_cap_reference")
    capmod.B=float(cfg["cap_radius"]);capmod.R=float(cfg["offset_radius"])
    W,delta,tail=cfg["width"],cfg["transition_length"],cfg["tail_height"]
    J=cfg["extension_bound"];end=4*W+2*delta+tail
    physical_y=np.unique(np.r_[np.linspace(0,W,13),np.linspace(W,end,97),
        W,W+delta,2*W+delta,3*W+delta,3*W+2*delta,
        4*W+2*delta-tail,end])
    clocks=np.asarray([controlled_clock(v,W,delta,tail) for v in physical_y])
    radial=np.unique(np.r_[np.linspace(0,J,37),W,clocks[:,0]])
    if clocks[:,0].max()>J:raise ArithmeticError("clock exceeds actual developed range")
    rows=[]
    for d in cfg["negative_curvature_roots"]:
        belt.D=float(d);belt.WIDTH=J
        proof=directed(d,W,delta,tail,J,capmod.B,capmod.R)
        print("STRONG_BELT_DIRECTED_INPUT",json.dumps(proof),flush=True)
        local=[]
        for phase_index,phase in enumerate(cfg["phases"]):
            slo,tlo,low=advance_all(belt,phase,cfg["coarse_angular"],cfg["coarse_steps"],radial,J)
            s,theta,high=advance_all(belt,phase,cfg["fine_angular"],cfg["fine_steps"],radial,J)
            ratio=cfg["fine_angular"]//cfg["coarse_angular"]
            difference=max(float(np.max(np.abs(low[v][4]-high[v][4][::ratio]))) for v in radial)
            jets,N,kap,g,area=true_return(belt,high,physical_y,clocks)
            data=dict(s=s,theta=theta,jets=np.asarray([high[0.][0]]),N=np.asarray([high[0.][1]]))
            angles,cap,cn,mix=capmod.shell(data)
            # The exact convex source starts at 1.10. Replace just the first
            # regular cap ray by the actual new cylindrical overlap height.
            # All other rows are independent cap inspection points.
            base_angle=np.arctan(end/capmod.B)
            mask=(angles<base_angle)
            angles=np.maximum(angles,base_angle)
            # Evaluate the same literal scalar support formula at these angles.
            X0=high[0.][0][:,0];N0=-high[0.][1];foot=X0-capmod.R*N0
            cc=np.cos(angles);hh=np.sin(angles)
            ray=cc[:,:,None]*foot[None];ray[:,:,1]=capmod.B*hh
            fa=cc*cc;fb=(ray[:,:,0]**2+ray[:,:,1]**2)/capmod.B**2
            norm=np.maximum(fa,fb);lo=(1-capmod.EPS)/norm;hi=1/norm
            for it in range(43):
                mid=(lo+hi)/2
                val=((fa+fb)*mid+capmod.abs_smooth((fa-fb)*mid)[0])/2
                lo=np.where(val<1,mid,lo);hi=np.where(val>=1,mid,hi)
            scale=np.sqrt((lo+hi)/2);core=scale[:,:,None]*ray
            weight=(1+capmod.abs_smooth((fa-fb)*scale**2)[1])/2
            support=np.einsum("ni,ni->n",N0,foot)
            ga=(2*scale*cc/support)[:,:,None]*N0[None]
            gb=2*core/capmod.B**2;gb[:,:,2]=0
            grad=weight[:,:,None]*ga+(1-weight[:,:,None])*gb
            cn=grad/np.linalg.norm(grad,axis=2)[:,:,None];cap=core+capmod.R*cn
            seam=float(np.linalg.norm(jets[-1,:,0]-cap[0],axis=1).max())
            normal_seam=float(np.linalg.norm(N[-1]-cn[0],axis=1).max())
            if seam>1e-8 or normal_seam>1e-8:raise ArithmeticError(("actual full cap seam",seam,normal_seam))
            geometry=sampled_whole_geometry(jets,N,cap,cn,cfg["normal_radius"])
            tag=f"d{int(round(1000*d)):03d}-phase{phase_index}"
            kept=np.array([v for v in radial if v<=W+1e-13])
            np.savez_compressed(out/(tag+"-negative-belt.npz"),s=s,theta=theta,v=kept,phase=phase,
                jets=np.asarray([high[float(v)][0] for v in kept]),N=np.asarray([high[float(v)][1] for v in kept]),
                curvatures=np.asarray([high[float(v)][2] for v in kept]),angular_period=belt.PERIOD,
                negative_curvature_root=d,angle_and_frame=np.asarray([high[float(v)][4] for v in kept]))
            np.savez_compressed(out/(tag+"-whole-upper.npz"),s=s,y=physical_y,clock=clocks,jets=jets,
                outward_normal=N,curvatures=kap,gram=g,area=area,cap_angles=angles,cap=cap,
                cap_outward_normal=cn,cap_mix=weight,phase=phase,negative_curvature_root=d,
                cap_radius=capmod.B,offset_radius=capmod.R)
            errors=np.max(np.array([high[float(v)][3] for v in radial]),axis=0)
            report=dict(d=d,phase=phase,independent_two_grid_field_difference=difference,
                actual_jet_and_frame_residuals=errors.tolist(),
                retained_belt_max_curvature=max(float(np.abs(high[float(v)][2]).max()) for v in kept),
                return_max_curvature=float(np.abs(kap).max()),return_minimum_area=float(area.min()),
                full_seam=seam,full_normal_seam=normal_seam,whole_sampled_geometry=geometry)
            local.append(report);rows.append(report);write(out/"summary-so-far.json",rows)
            print("ACTUAL_STRONG_WHOLE_CLOSED_REFERENCE",json.dumps(report),flush=True)
        write(out/f"d{int(round(1000*d)):03d}-summary.json",dict(directed=proof,actual=local))
    final=dict(actual=rows,seconds=time.perf_counter()-start,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="Two new fixed-curvature inputs, each on the entire periodic material belt and an explicitly closed controlled-return sphere. Only the retained belt has a common metric. Closed-body reach is not inferred from finite tangent-ball samples.")
    write(out/"summary.json",final)
    print("STRONG_CLOSED_REFERENCE_RESULT",json.dumps(final),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    a=p.parse_args();main(json.loads(a.config.read_text()),a.out)
