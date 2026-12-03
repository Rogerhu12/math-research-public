"""Evaluate all regular exterior flux variances and their physical shape response on the received harmonic mesh."""
import argparse
from hashlib import sha256
from fractions import Fraction
import heapq
import json
from pathlib import Path
import time
import numpy as np
from numpy.polynomial import legendre
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

INPUT_SOURCE_BLOB = "edef28abacf8a9b6bc4bfd6d8f91deff039e150b"
TRUE_NATIVE = "63fb66a6ddd80c87c0278410c06f50479080c3b4a83658ce23691d270733a805"
TRUE_SPEC = "2e45ef2cb0f618e8687ef64b8564db770aafea385fed7637030f722f5182aab8"
WIDE_RIM = "58896e6df965bd8ecc3a89ab9a06adc0237fd0a0e1c7c628cbeb6822bebc0b11"


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def dot(x,y):
    return np.einsum("...i,...i->...",x,y)


def length(x):
    return np.linalg.norm(x,axis=-1)


def flux_sweep(H,faces,Q,area,phase,single):
    height=np.sort(H[faces],axis=1);a,b,c=height.T
    keep=(a<c)&(Q>0)
    if np.any((a<c)&~keep):raise ValueError("Positive-height triangle with zero or nonfinite gradient")
    levels=np.unique(H);index=np.searchsorted(levels,height);i,j,k=index.T
    valid=levels[1:]>levels[:-1]
    undershoot=max(0.,-float(levels[0]));overshoot=max(0.,float(levels[-1])-1.)
    single=bool(single and undershoot==0 and overshoot==0)
    if not np.any(valid):raise ValueError("No positive interior height slabs")
    logQ=np.zeros(len(faces));logQ[keep]=np.log(Q[keep])
    shift=np.sum((area*Q)[keep]*logQ[keep])/np.sum((area*Q)[keep]);v=logQ-shift
    dtype=np.longdouble;delta=np.zeros((len(levels),3),dtype);jump=delta.copy()
    roof=np.zeros(len(faces),dtype);roof[keep]=2*area[keep].astype(dtype)*Q[keep]/(c[keep]-a[keep])
    multipliers=np.stack([np.ones(len(Q)),v,v*v],axis=1).astype(dtype)
    yr=roof[:,None]*multipliers
    for left,right,il,ir,change in ((a,b,i,j,1),(b,c,j,k,-1)):
        g=keep&(right>left);slope=change*yr[g]/(right[g]-left[g])[:,None]
        np.add.at(delta,il[g],slope);np.add.at(delta,ir[g],-slope)
    g=keep&(a==b);np.add.at(jump,j[g],yr[g])
    g=keep&(b==c);np.add.at(jump,j[g],-yr[g])
    d=np.diff(levels).astype(dtype);sl=np.cumsum(delta,axis=0)[:-1]
    left=np.cumsum(jump,axis=0)[:-1]+np.vstack([np.zeros((1,3),dtype),np.cumsum(d[:,None]*sl,axis=0)[:-1]])
    right=left+d[:,None]*sl
    def integrate(order):
        ans=dtype(0);most_negative=dtype(0)
        for x,w in zip(*legendre.leggauss(order),strict=True):
            y=(1-x)*left[valid]/2+(1+x)*right[valid]/2
            if np.min(y[:,0])<=0:raise ArithmeticError("Nonpositive recovered flux inside a regular slab")
            var=y[:,2]-y[:,1]**2/y[:,0]
            most_negative=min(most_negative,np.min(var))
            ans+=np.sum(d[valid]*dtype(w)*var/4)
        return float(ans),float(most_negative)
    je8,neg8=integrate(8);je16,neg16=integrate(16)
    # For each nonempty open height interval, a face is present iff a<=left<c.
    ids=np.flatnonzero(keep);order=ids[np.argsort(a[ids],kind="stable")];z=0;low=[];high=[];worst=(-1.,None)
    for h in np.flatnonzero(valid):
        t=levels[h]
        while z<len(order) and a[order[z]]<=t:
            f=int(order[z]);heapq.heappush(low,(logQ[f],f));heapq.heappush(high,(-logQ[f],f));z+=1
        while low and c[low[0][1]]<=t:heapq.heappop(low)
        while high and c[high[0][1]]<=t:heapq.heappop(high)
        if not low or not high:raise ArithmeticError("Regular slab without any active analytic-exterior triangle")
        spread=float(-high[0][0]-low[0][0])
        if spread>worst[0]:worst=(spread,[int(h),int(low[0][1]),int(high[0][1])])
    h,f0,f1=worst[1];nn=int(np.ceil(.5/phase))
    flux_integral=np.sum(d*(left[:,0]+right[:,0])/2)
    diag=dict(regular_intervals=int(valid.sum()),all_regular_height_logQ_osc=worst[0],worst_open_height_interval=[
              float(levels[h]),float(levels[h+1])],two_physical_faces=[f0,f1],logQ=[float(logQ[f0]),float(logQ[f1])],
              shape_independent_angular_steps=nn,finite_height_range=[float(levels[0]),float(levels[-1])],negative_overshoot=undershoot,positive_overshoot=overshoot,requested_Q_log_sup_upper=worst[0],
              requested_Q_log_sup_lower=worst[0]/nn if single else None,
              single_PL_leaf_at_all_regular_heights=bool(single),optimal_variance_Gauss8=je8,
              optimal_variance_Gauss16=je16,quadrature_difference=abs(je16-je8),minimum_computed_variance_density=min(neg8,neg16),
              all_height_flux_integral=float(flux_integral),coarea_minus_Dirichlet=float(flux_integral-np.sum(area*Q)))
    return diag,dict(heights=levels,M012_left=np.asarray(left,float),M012_right=np.asarray(right,float),logQ_shift=float(shift))


class Geometry:
    def __init__(self,P,faces,tags):
        self.P=P;self.faces=faces;self.tags=tags
        x=P[faces];d=np.cross(x[:,1]-x[:,0],x[:,2]-x[:,0]);twice=length(d)
        if np.min(twice)<=1e-18:raise ArithmeticError("Collapsed physical triangle")
        self.area=twice/2;self.normal=d/twice[:,None]
        self.grad=np.stack([np.cross(self.normal,x[:,(i+2)%3]-x[:,(i+1)%3])/twice[:,None] for i in range(3)],axis=1)
        val=self.area[:,None,None]*np.einsum("tki,tji->tkj",self.grad,self.grad)
        row=np.broadcast_to(faces[:,:,None],val.shape);col=np.broadcast_to(faces[:,None,:],val.shape)
        self.K=coo_matrix((val.ravel(),(row.ravel(),col.ravel())),shape=(len(P),len(P))).tocsr()
        self.free=np.flatnonzero(tags==0);self.solve=splu(self.K[self.free][:,self.free].tocsc()).solve
    def harmonic(self):
        H=(self.tags<0).astype(float);H[self.free]=self.solve(-(self.K@H)[self.free]);return H
    def gradient(self,v):
        return np.einsum("tj,tji->ti",v[self.faces],self.grad)
    def scatter(self,x):
        shape=(len(self.P),)+x.shape[2:];out=np.zeros(shape)
        for j in range(3):np.add.at(out,self.faces[:,j],x[:,j])
        return out


def quadrature(order):
    x,w=legendre.leggauss(order);x=(x+1)/2;w=w/2
    return [(np.array([a,(1-a)*b,(1-a)*(1-b)]),2*wa*wb*(1-a)) for a,wa in zip(x,w,strict=True)
            for b,wb in zip(x,w,strict=True)]


def profile(G,H,degree,order,adjoint=False):
    ids=G.faces;Z=G.gradient(H);Q=dot(Z,Z)
    if min(Q)<=0:raise ArithmeticError("Zero gradients prevent the logarithmic clamped-shape reading")
    y=np.log(Q);a=G.area;mass=a*Q
    Gram=np.zeros((degree+1,degree+1));rhs=np.zeros(degree+1);qs=quadrature(order)
    for bc,w in qs:
        t=H[ids]@bc;V=legendre.legvander(2*t-1,degree)
        Gram+=w*(V.T@(mass[:,None]*V));rhs+=w*(V.T@(mass*y))
    c=np.linalg.solve(Gram,rhs);der=2*legendre.legder(c)
    B=np.zeros(len(a));U=np.zeros(len(a));load=np.zeros((len(a),3))
    for bc,w in qs:
        t=2*(H[ids]@bc)-1;r=y-legendre.legval(t,c)
        U+=w*Q*r*r/2
        if adjoint:
            B+=w*(r*r/2+r)
            load-=w*(Q*r*legendre.legval(t,der))[:,None]*bc
    J=float(a@U)
    info=dict(profile_degree=degree,positive_Duffy_order=order,finite_energy=J,
              profile_condition=float(np.linalg.cond(Gram)),normal_equation_residual=float(np.max(abs(Gram@c-rhs))))
    if not adjoint:return info,c
    gz=dot(G.grad,Z[:,None,:]);load+=2*B[:,None]*gz;rhs=G.scatter(a[:,None]*load)
    z=np.zeros(len(H));z[G.free]=G.solve(rhs[G.free]);zg=G.gradient(z)
    gzg=dot(G.grad,zg[:,None,:]);F=(U-dot(Z,zg))[:,None,None]*G.grad
    F+=(-2*B[:,None]*gz+gzg)[:,:,None]*Z[:,None,:]+gz[:,:,None]*zg[:,None,:]
    grad=G.scatter(a[:,None,None]*F)
    info.update(adjoint_free_residual=float(np.max(abs((G.K@z-rhs)[G.free]))),
                translation_gradient_residual=float(length(grad.sum(axis=0))))
    return info,(c,z,grad)


def basis(q):
    t=np.abs(q);return (np.maximum(2-t,0)**3-4*np.maximum(1-t,0)**3)/6


def clamped_field(G,H,force,res=9):
    P=G.P;normal=np.zeros_like(P)
    for k in range(3):np.add.at(normal,G.faces[:,k],(G.area[:,None]*G.normal))
    sizes=length(normal)
    if min(sizes)<=0:raise ArithmeticError("Undefined nodal normal for the requested finite control")
    normal/=sizes[:,None]
    t=np.clip((np.minimum(H,1-H)-.065)/.1,0,1);chi=t**3*(10-15*t+6*t*t)
    spacing=float(np.max(np.ptp(P,axis=0)))/res
    origin=P.min(axis=0)-2*spacing;grid=(P-origin)/spacing;cell=np.floor(grid).astype(int)
    shape=tuple((cell.max(axis=0)+3).tolist())
    gradient=np.zeros(shape);mass=np.zeros(shape);project=chi*dot(force,normal)
    def rows():
        for i in (-1,0,1,2):
            for j in (-1,0,1,2):
                for k in (-1,0,1,2):
                    ind=cell+np.array([i,j,k]);w=basis(grid-ind).prod(axis=1)
                    yield tuple(ind.T),w
    for ind,w in rows():
        np.add.at(gradient,ind,w*project);np.add.at(mass,ind,(w*chi)**2)
    pos=mass[mass>1e-10]
    if not len(pos):raise ArithmeticError("No free smooth exterior controls")
    fd=mass+.2*np.median(pos);coef=-gradient/fd;mx=float(np.max(abs(coef)))
    if mx<=1e-15:raise ArithmeticError("The full clamped physical basis has no observable descent")
    coef/=mx;scalar=np.zeros(len(P));partition=np.zeros(len(P))
    for ind,w in rows():scalar+=w*coef[ind];partition+=w
    V=(scalar*chi)[:,None]*normal
    info=dict(world_spacing=spacing,grid_shape=list(shape),active_control_count=int(np.sum(mass>1e-10)),
              maximum_vertex_speed=float(max(length(V))),maximum_partition_error=float(np.max(abs(partition-1))),
              maximum_rim_speed=float(length(V[G.tags!=0]).max()),predicted_derivative=float(np.sum(force*V)),
              analytic_support="For the continuum template use the true condenser H and unit normal in the free analytic region. The cutoff is zero on open collars of both rims. The stored finite vertex velocities approximate that physical template.")
    return V,dict(control_coefficients=coef,origin=origin,spacing=spacing,reference_chi=chi,nodal_normals=normal),info


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("parent","state","parent-source","core","output"):ap.add_argument("--"+k,required=True,type=Path)
    ap.add_argument("--parent-sha",required=True);ap.add_argument("--state-sha",required=True)

    ap.add_argument("--step",type=float,default=5e-5);ap.add_argument("--degree",type=int,default=12)
    ap.add_argument("--order",type=int,default=4)
    arg=ap.parse_args();out=arg.output;out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    if digest(arg.core)!="58e42bef4b9727835b7eabe0c9f78967de39a24ecfcdd227b35b7e9a4a7b40ad":
        raise ValueError("Different certified arclength period")
    quarter=Fraction(json.loads(arg.core.read_bytes())["quarter_length"])
    fraction=Fraction(2351055684150053,2251799813685248)/(4*quarter);phase=float(fraction)
    if not 0<fraction<1 or not 0<arg.step<=1e-4 or not 3<=arg.degree<=20 or not 3<=arg.order<=7:
        raise ValueError("Unsupported material or finite shape-trial parameters")
    raw=arg.parent_source.read_bytes()
    from hashlib import sha1
    if (sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()!=INPUT_SOURCE_BLOB or
        digest(arg.parent)!=arg.parent_sha or digest(arg.state)!=arg.state_sha):
        raise ValueError("Unverified physical harmonic inputs")
    par=json.loads(arg.parent.read_bytes())
    if (par["harmonic_state"]["sha256"]!=arg.state_sha or par["source_sha256"]!=sha256(raw).hexdigest() or
        par["inputs"]["native"]!=TRUE_NATIVE or par["inputs"]["spec"]!=TRUE_SPEC or par["inputs"]["rim"]!=WIDE_RIM):
        raise ValueError("The supplied harmonic archive belongs to another physical exterior")
    with np.load(arg.state,allow_pickle=False) as a:
        P=a["p"];f=a["f"];tags=a["tags"];H=a["H"];g0=a["gradH"];n0=a["face_normal"]
    G=Geometry(P,f,tags);g=G.gradient(H);err=float(length(g-g0).max());normalerr=float(length(n0-G.normal).max())
    if err>1e-8 or normalerr>1e-8:raise ValueError("Stored physical gradients do not match restored XYZ geometry")
    res=dict(inputs=dict(parent=arg.parent_sha,state=arg.state_sha,parent_source_sha256=sha256(raw).hexdigest()),
       source_sha256=digest(Path(__file__)),restored_weak_residual=float(np.max(abs((G.K@H)[G.free]))),
       stored_gradient_difference=err,stored_face_normal_difference=normalerr,
       requested_material_phase_fraction=str(fraction),base_Dirichlet_solved_again=False)
    def save():
        res["science_ns"]=time.perf_counter_ns()-start
        tmp=out/"return.tmp";tmp.write_text(json.dumps(res,allow_nan=False,separators=(",",":"))+"\n");tmp.replace(out/"return.json")
    save()
    try:
        dg,state=flux_sweep(H,f,dot(g,g),G.area,phase,par["harmonic"]["all_regular_levels_single_cycle_by_PL_link_check"])
        res["complete_PL_sweep"]=dg
        fname=out/"all_height_flux_variance.npz";np.savez_compressed(fname,**state)
        res["all_level_state"]={"name":fname.name,"sha256":digest(fname)};save()
        diag,(c,z,force)=profile(G,H,arg.degree,arg.order,True)
        V,ctr,vc=clamped_field(G,H,force);res.update(base_profile=diag,clamped_template=vc)
        file=out/"clamped_exterior_shape_gradient.npz"
        np.savez_compressed(file,profile=c,adjoint=z,physical_nodal_gradient=force,physical_velocity=V,**ctr)
        res["shape_state"]={"name":file.name,"sha256":digest(file)};res["trials"]=[];save()
        for delta in (arg.step,-arg.step,arg.step/2,-arg.step/2):
            newP=P+delta*V;T=Geometry(newP,f,tags)
            if np.min(dot(T.normal,G.normal))<=0:
                res["trials"].append({"delta":delta,"status":"orientation rejection"});save();continue
            newH=T.harmonic();dd,cc=profile(T,newH,arg.degree,arg.order)
            row=dict(delta=delta,trial_profile=dd,finite_energy_difference=dd["finite_energy"]-diag["finite_energy"],
                minimum_normal_alignment=float(dot(T.normal,G.normal).min()),maximum_vertex_motion=float(length(newP-P).max()),
                new_weak_residual=float(np.max(abs((T.K@newH)[T.free]))))
            if row["finite_energy_difference"]<0:
                fpath=out/("improved_exterior_"+str(delta)+".npz")
                np.savez_compressed(fpath,p=newP,f=f,H=newH,tags=tags,profile=cc,source_parent=arg.state_sha,delta=delta)
                row.update(trial_state=fpath.name,trial_sha256=digest(fpath))
            res["trials"].append(row);save()
        vals={u["delta"]:u["trial_profile"]["finite_energy"] for u in res["trials"] if "trial_profile" in u}
        res["symmetric_differentials"]=[]
        for d in (arg.step,arg.step/2):
            if d in vals and -d in vals:
                slope=(vals[d]-vals[-d])/(2*d)
                res["symmetric_differentials"].append(dict(step=d,slope=slope,minus_adjoint=slope-vc["predicted_derivative"]))
        res["status"]="finished all regular exterior height and actual clamped shape response reads"
        res["scope"]="Postprocess only the physical projected two-rim harmonic mesh; the base solve is not repeated. The all-level optimum and a positive triangle quadrature/Legendre profile used for the differentiated shape objective are separate. The finite physical trial and shape adjoint are not a smooth reach or uniform common-metric certificate."
        save();print("ACTUAL_EXTERIOR_SHAPE_VARIANCE_RETURN "+json.dumps(res),flush=True)
    except Exception as exc:
        res["status"]="partial";res["error"]=repr(exc);save();raise


if __name__=="__main__":
    main()
