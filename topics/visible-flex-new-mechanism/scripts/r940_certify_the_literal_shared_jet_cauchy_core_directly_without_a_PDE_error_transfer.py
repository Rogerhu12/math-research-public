"""Directed full-cell Gram and local geometry for one shared-jet C2 Cauchy core."""
import functools,hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from flint import arb,ctx
from actual_local_world import ExactPrimitiveGamma
from genuine_negative_shoulder_world import PositionShoulder,radial_length,angular_spline
from directed_waist_primitives import binary,enclosure,jet

def sha(path):
    with Path(path).open("rb") as handle:return hashlib.file_digest(handle,"sha256").hexdigest()
def emit(tag,**v):print(tag,json.dumps(v,allow_nan=False),flush=True)
def interval(lo,hi):return arb((lo+hi)/2,(hi-lo)/2)
def hull(values):
    values=list(values)
    return interval(min(x.lower() for x in values),max(x.upper() for x in values))
def upper(x):return math.nextafter(float(x.upper()),math.inf)
def lower(x):return math.nextafter(float(x.lower()),-math.inf)
def dot(a,b):return sum((x*y for x,y in zip(a,b)),arb(0))
def cross(a,b):
    return np.array([a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],dtype=object)
def span_values(coeff):
    return np.array([hull(coeff[:,:,k].ravel()) for k in range(3)],dtype=object)
def interpolate_end_jets(values,h):
    a,da,dda,b,db,ddb=values
    return np.stack([a,a+da*h/5,a+da*(2*h/5)+dda*(h*h/20),
                     b-db*(2*h/5)+ddb*(h*h/20),b-db*h/5,b])
def six_control_nets(C,hz,hu):
    dz=5*(C[1:]-C[:-1])/hz;du=5*(C[:,1:]-C[:,:-1])/hu
    dzz=20*(C[2:]-2*C[1:-1]+C[:-2])/hz**2
    duu=20*(C[:,2:]-2*C[:,1:-1]+C[:,:-2])/hu**2
    duz=25*(C[1:,1:]-C[1:,:-1]-C[:-1,1:]+C[:-1,:-1])/(hz*hu)
    return [C,du,dz,duu,duz,dzz]
def split_net(net,axis):
    x=np.moveaxis(net,axis,0).copy();left=[x[0].copy()];right=[x[-1].copy()]
    for size in range(len(x)-1,0,-1):
        x=(x[:-1]+x[1:])/2;left.append(x[0].copy());right.append(x[-1].copy())
    return np.moveaxis(np.stack(left),0,axis),np.moveaxis(np.stack(right[::-1]),0,axis)
def split_six(nets,axis):
    pair=[split_net(x,axis) for x in nets]
    return [p[0] for p in pair],[p[1] for p in pair]

class TrueWaist:
    def __init__(self,path,N):
        with np.load(path,allow_pickle=False) as f:
            self.ends=[tuple(enclosure(p) for p in row) for row in f["endpoints"]]
            self.cf=[[[enclosure(p) for p in component] for component in row] for row in f["coefficients"]]
            self.error=[[[binary(v) for v in component] for component in row] for row in f["remainder"]]
            self.period=4*enclosure(f["quarter"])
        self.R=self.period/(2*arb.pi());self.N=N
        self.low=np.array([lower(a) for a,b in self.ends])
        self.high=np.array([upper(b) for a,b in self.ends])
    @functools.lru_cache(maxsize=65536)
    def on_angular_box(self,cell,level,index):
        denominator=self.N*2**level;q=cell//(self.N//4)
        a=arb(cell*2**level+index)/denominator;b=arb(cell*2**level+index+1)/denominator
        if q==0:la,lb=a,b
        elif q==1:la,lb=arb(1)/2-b,arb(1)/2-a
        elif q==2:la,lb=a-arb(1)/2,b-arb(1)/2
        else:la,lb=1-b,1-a
        local=self.period*interval(la,lb)
        start=max(0,int(np.searchsorted(self.high,lower(local),side="left"))-1)
        stop=min(len(self.ends),int(np.searchsorted(self.low,upper(local),side="right"))+1)
        values=[];curvatures=[]
        for i in range(start,stop):
            aa,bb=self.ends[i];left=max(local.lower(),aa.lower());right=min(local.upper(),bb.upper())
            if left>right:continue
            hlo=max(arb(0),(left-aa).lower());hhi=min((bb-aa).upper(),(right-aa).upper())
            if hlo>hhi:continue
            t=interval(hlo,hhi)
            part=[[jet(self.cf[i][k],self.error[i][k],t,order) for k in range(2)] for order in range(3)]
            values.append(part);curvatures.append(part[1][0]*part[2][1]-part[1][1]*part[2][0])
        if not values:raise ArithmeticError("The true waist does not cover an angular interval")
        horizontal=[[hull(row[j][k] for row in values) for k in range(2)] for j in range(3)]
        sx=-1 if q in (1,2) else 1;sz=-1 if q>=2 else 1;ds=1 if q in (0,2) else -1
        out=[]
        for order,(x,z) in enumerate(horizontal):
            sign=ds if order==1 else 1
            out.append(np.array([sign*sx*x,arb(0),sign*sz*z],dtype=object))
        return (*out,hull(curvatures))

def freeze_shared_jets(shoulder_path,gamma,height):
    with np.load(shoulder_path,allow_pickle=False) as f:
        z=np.asarray(f["z"]);u=np.asarray(f["material_angle"]);R=float(f["R"]);lam=float(f["lambda_area"])
        saved=np.asarray(f["six_u_z"])
    if z[0]!=0 or len(u)%4 or not np.all(np.diff(z)>0):raise ArithmeticError("The actual Cauchy grid changed")
    if not np.allclose(u,2*np.pi*np.arange(len(u))/len(u),rtol=0,atol=2e-13):
        raise ArithmeticError("The original angular nodes are not the retained uniform grid")
    G,T,TT=gamma(R*u);ell,ellz,ellzz=radial_length(z,lam)
    delta=saved.copy()
    delta[:,0]-=G[None];delta[:,0,:,1]-=height+ell[:,None]
    delta[:,1]-=R*T[None];delta[:,3]-=R**2*TT[None]
    delta[:,2,:,1]-=ellz[:,None];delta[:,5,:,1]-=ellzz[:,None]
    initial=np.max(abs(delta[0]),axis=(1,2));delta[0]=0.
    second_z_u=angular_spline(u,delta[:,4])(u,1)
    zzs=angular_spline(u,delta[:,5])
    J=np.empty((len(z),len(u),3,3,3))
    J[:,:,0,0]=delta[:,0];J[:,:,0,1]=delta[:,1];J[:,:,0,2]=delta[:,3]
    J[:,:,1,0]=delta[:,2];J[:,:,1,1]=delta[:,4];J[:,:,1,2]=second_z_u
    J[:,:,2,0]=delta[:,5];J[:,:,2,1]=zzs(u,1);J[:,:,2,2]=zzs(u,2)
    if not np.all(np.isfinite(J)):raise ArithmeticError("The actual shared correction jets are not finite")
    return z,u,J,R,lam,initial

def exact_cell(shared,iz,iu,hz,hu):
    N=shared.shape[1];rows=[]
    for side_z in (0,1):
        for order_z in range(3):
            values=[]
            for side_u in (0,1):
                for order_u in range(3):
                    values.append(np.array([binary(v) for v in shared[iz+side_z,(iu+side_u)%N,order_z,order_u]],dtype=object))
            rows.append(interpolate_end_jets(values,hu))
    return interpolate_end_jets(rows,hz)

def price_box(nets,frame,z,R,lam,height,radius,diameter,orientation,ray):
    G,T,TT,k=frame
    delta,du,dz,duu,duz,dzz=[span_values(x) for x in nets]
    c=lam**2/6;j2=1+c*z**4;ellz=1/j2.sqrt();ellzz=-2*c*z**3/(j2*j2.sqrt())
    e11=(2*R*dot(T,du)+dot(du,du)-R**2*c*z**4)/(R**2*j2)
    e22=j2*(2*ellz*dz[1]+dot(dz,dz))
    g12=R*dot(T,dz)+ellz*du[1]+dot(du,dz);e12=g12/R
    row=max((e11.abs_upper()+e12.abs_upper()).upper(),(e22.abs_upper()+e12.abs_upper()).upper())
    g11=R**2+2*R*dot(T,du)+dot(du,du)
    g22=1/j2+2*ellz*dz[1]+dot(dz,dz)
    determinant=g11*g22-g12**2
    if not determinant>0:
        return dict(row=row,rank=False,focal=[arb(-1),arb(-1)],support=arb(-1),ball=arb(-1))
    ey=np.array([arb(0),arb(1),arb(0)],dtype=object)
    correction=cross(T,dz)*R+cross(du,ey)*ellz+cross(du,dz)
    normal_numerator=cross(T,ey)*(R*ellz)+correction
    b11=R**3*ellz*k+R**2*dot(TT,correction)+dot(duu,normal_numerator)
    b12=dot(duz,normal_numerator)
    b22=ellzz*normal_numerator[1]+dot(dzz,normal_numerator)
    normal_scale=orientation/determinant.sqrt()
    b11*=normal_scale;b12*=normal_scale;b22*=normal_scale
    focal=[]
    for sign in (-1,1):
        A=(g11+sign*radius*b11)/R**2;B=(g12+sign*radius*b12)/R;C=g22+sign*radius*b22
        det=A*C-B**2
        focal.append(det/(A+C) if A>0 and C>0 and det>0 else arb(-1))
    normal=normal_numerator*normal_scale
    ell=interval((z/j2.sqrt()).lower(),z.upper())
    X=G+delta;X[1]+=height+ell
    support=sum((normal[i]*(X[i]-radius*normal[i])*ray[i] for i in range(3)),arb(0))
    ball=diameter**2/4-dot(X,X)
    return dict(row=row,rank=True,focal=focal,support=support,ball=ball,
        position_correction=max(v.abs_upper() for v in delta))

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    started=time.perf_counter();ctx.prec=cfg["precision_bits"]
    for key in ("primitive","shoulder","world"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:
            raise ArithmeticError("A frozen core input changed: "+key)
    with np.load(root/cfg["world_member"],allow_pickle=False) as f:
        height_value=float(f["exact_Cauchy_height"]);core=float(f["blend_core"])
        orientation_value=int(float(f["outward_sign"]))
        if orientation_value not in (-1,1):raise ArithmeticError("The physical normal orientation changed")
        orientation=arb(orientation_value)
        ray=np.array([arb(int(v))/2**20 for v in f["positive_ray_numerators"]],dtype=object)
        if str(f["shoulder_sha256"])!=cfg["shoulder_sha256"]:
            raise ArithmeticError("The world and Cauchy input differ")
    gamma=ExactPrimitiveGamma(root/cfg["primitive_member"])
    z,u,shared,Rvalue,lamvalue,initial=freeze_shared_jets(root/cfg["shoulder_member"],gamma,height_value)
    N=len(u);waist=TrueWaist(root/cfg["primitive_member"],N)
    R=waist.R;hu=2*arb.pi()/N;lam=arb(cfg["lambda_numerator"])/cfg["lambda_denominator"]
    if upper(abs(binary(Rvalue)-R))>1e-12 or upper(abs(binary(lamvalue)-lam))>1e-14:
        raise ArithmeticError("The original analytic waist radius or area law changed")
    height=binary(height_value);radius=arb(cfg["radius_numerator"])/cfg["radius_denominator"]
    diameter=arb(cfg["diameter_numerator"])/cfg["diameter_denominator"]
    epsilon=arb(cfg["epsilon_numerator"])/cfg["epsilon_denominator"]
    selected=np.where(z[:-1]<core)[0]
    if not len(selected) or not np.array_equal(selected,np.arange(len(selected))):
        raise ArithmeticError("The requested immutable core has a gap")
    last=int(selected[-1])+1
    shared_path=out/"actual-shared-jets-defining-the-exact-C2-Hermite-core.npz"
    np.savez_compressed(shared_path,shared_correction_jets=shared[:last+1],exact_binary_z_nodes=z[:last+1],
        angular_node_count=np.asarray(N),angular_nodes_are_exact_two_pi_k_over_N=np.asarray(True),
        exact_initial_correction_twojet_is_zero=np.asarray(True),
        original_shoulder_sha256=np.asarray(cfg["shoulder_sha256"]),
        exact_waist_primitive_sha256=np.asarray(cfg["primitive_sha256"]),
        height=np.asarray(height_value))
    legacy=PositionShoulder(root/cfg["shoulder_member"],gamma,height_value)
    allcells=[(iu,int(iz)) for iu in range(N) for iz in selected]
    leaves=[];unresolved=[];maxrow=arb(0);minfocal=[arb(100),arb(100)]
    minsupport=arb(100);minball=arb(100);maxdelta=arb(0);visits=0;complete_original_cells=0
    old_control_difference=[arb(0) for _ in range(6)];unvisited=0;stopped=False
    emit("DIRECT_SHARED_HERMITE_CORE_BEGIN",angular_cells=N,depth_cells=len(selected),
        requested_core_depth=core,interpolant_depth_enclosure=float(z[last]),
        original_initial_projection_slots=initial.tolist(),
        shared_jet_member_sha256=sha(shared_path),exact_angular_grid=True,
        old_PDE_or_physical_optimization_repeated=False)
    for cell_number,(iu,iz) in enumerate(allcells):
        if time.perf_counter()-started>cfg["seconds_budget"] or visits>=cfg["maximum_visited_boxes"]:
            unvisited=len(allcells)-cell_number;stopped=True;break
        left=binary(z[iz]);hz=binary(z[iz+1])-left
        C=exact_cell(shared,iz,iu,hz,hu);nets=six_control_nets(C,hz,hu)
        # This audit compares the two coefficient definitions at matched
        # normalized cell parameters; it is not a global floating-execution bound.
        old=np.array([binary(v) for v in legacy.coeff[iz,iu].ravel()],dtype=object).reshape(6,6,3)
        oldnets=six_control_nets(old,binary(float(z[iz+1]-z[iz])),binary(float(legacy.du)))
        for slot in range(6):
            value=max(x.abs_upper() for x in (nets[slot]-oldnets[slot]).ravel())
            old_control_difference[slot]=max(old_control_difference[slot],value)
        pending=[(nets,0,0,0,0)]
        while pending:
            current,lz,jz,lu,ju=pending.pop();visits+=1
            a=left+hz*arb(jz)/2**lz;b=left+hz*arb(jz+1)/2**lz
            zz=interval(a.lower(),b.upper())
            priced=price_box(current,waist.on_angular_box(iu,lu,ju),zz,R,lam,height,radius,diameter,orientation,ray)
            good=(priced["rank"] and priced["row"]<epsilon and all(v>0 for v in priced["focal"])
                  and priced["support"]>0 and priced["ball"]>0)
            if good:
                leaves.append((iz,iu,lz,jz,lu,ju))
                maxrow=max(maxrow,priced["row"].upper())
                minfocal=[min(x,v.lower()) for x,v in zip(minfocal,priced["focal"])]
                minsupport=min(minsupport,priced["support"].lower());minball=min(minball,priced["ball"].lower())
                maxdelta=max(maxdelta,priced["position_correction"].upper())
                continue
            if lz+lu>=cfg["maximum_total_subdivision_depth"]:
                unresolved.append((iz,iu,lz,jz,lu,ju));continue
            if time.perf_counter()-started>cfg["seconds_budget"] or visits>=cfg["maximum_visited_boxes"]:
                unresolved.append((iz,iu,lz,jz,lu,ju))
                unresolved.extend((iz,iu,a,b,c,d) for _,a,b,c,d in pending);pending=[]
                unvisited=len(allcells)-cell_number-1;stopped=True;break
            axis=0 if lz<=lu else 1;A,B=split_six(current,axis)
            if axis==0:
                pending.extend([(B,lz+1,2*jz+1,lu,ju),(A,lz+1,2*jz,lu,ju)])
            else:
                pending.extend([(B,lz,jz,lu+1,2*ju+1),(A,lz,jz,lu+1,2*ju)])
        if stopped:break
        complete_original_cells+=1
        if (iu+1)%32==0 and iz==selected[-1]:
            emit("DIRECT_SHARED_HERMITE_CORE_PROGRESS",angular_columns_completed=iu+1,
                 whole_cells_processed=complete_original_cells,accepted_full_boxes=len(leaves),
                 unresolved_boxes=len(unresolved),maximum_certified_relative_row_bound=upper(maxrow),
                 seconds=time.perf_counter()-started)
    complete=not unresolved and unvisited==0 and complete_original_cells==len(allcells)
    np.savez_compressed(out/"direct-shared-Hermite-core-partition.npz",
        proved_boxes=np.asarray(leaves,dtype=np.int64).reshape(-1,6),
        unresolved_boxes=np.asarray(unresolved,dtype=np.int64).reshape(-1,6))
    result=dict(status="certified" if complete else "unfinished",whole_requested_core_certificate=complete,
        exact_shared_jet_C2_definition=True,angular_period_and_twojets_match_exactly=True,
        original_analytic_waist_and_radial_law_unchanged=True,
        whole_Gram_spectral_relative_error_strict_upper=upper(maxrow) if leaves else None,
        epsilon=str(epsilon),requested_core_depth=core,covered_interpolant_depth=float(z[last]),
        both_normalized_focal_pencil_eigenvalue_lower=[lower(v) for v in minfocal] if leaves else None,
        radius=str(radius),centered_diameter_limit=str(diameter),
        inward_offset_positive_flow_support_lower=lower(minsupport) if leaves else None,
        centered_squared_ball_reserve_lower=lower(minball) if leaves else None,
        maximum_Cartesian_position_correction_component=upper(maxdelta) if leaves else None,
        total_original_rectangles=len(allcells),processed_original_rectangles=complete_original_cells,
        visited_boxes=visits,proved_full_boxes=len(leaves),unresolved_boxes=len(unresolved),
        unvisited_original_rectangles=unvisited,
        original_rounded_BPoly_vs_exact_shared_jet_controls_twojet_difference_at_matched_normalized_cells=[upper(v) for v in old_control_difference],
        coefficient_audit_is_not_a_bound_for_all_floating_execution_errors=True,
        exact_shared_jet_member_sha256=sha(shared_path),partition_sha256=sha(out/"direct-shared-Hermite-core-partition.npz"),
        no_ideal_Cauchy_PDE_error_certificate_claimed=True,no_closed_surface_reach_claimed_from_an_open_core=True,
        no_soft_blend_or_outer_cap_certificate_claimed=True,
        no_frozen_machine_precision_completion_claimed=True,wall_seconds=time.perf_counter()-started)
    (out/"direct-shared-Hermite-core-summary.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    emit("DIRECT_SHARED_HERMITE_CORE_RESULT",**result)

if __name__=="__main__":main()
