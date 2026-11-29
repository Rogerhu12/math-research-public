"""Physical central shape, its baseline, complete two-jet costs and fixed real collar measurements."""
import numpy as np
import screened_registered_lip_facts as previous
import mixed_type_lip_waypoints as controls
from harmonic_lip_coordinates import scalar_metric

identity,independent_prefix_and_collars=previous.identity,previous.independent_prefix_and_collars
summarize,summarize_screened=previous.summarize,previous.summarize_screened
positive,measure_flow=previous.positive,previous.measure_flow

def certificate(world):
    out=previous.certificate(world)
    out["physical_cartesian_shape"]=world.graph_enclosure()
    out["registered_physical_scope"]="The material diffeomorphism preserves the complete corrected physical image. The central Cartesian deformation itself may change the image, curvature and reach; all such quantities are measured on that shape."
    return out

def relative(g,base):
    A=np.linalg.inv(np.linalg.cholesky(base))
    d=A@(g-base)@np.swapaxes(A,-1,-2)
    return np.max(abs(np.linalg.eigvalsh(d)),axis=-1)

def normal_costs(j,d):
    # j is the genuine undeformed Cartesian two-jet at the same label and time.
    G=scalar_metric(j);inv=np.linalg.inv(G);A=np.linalg.inv(np.linalg.cholesky(G))
    T=j[...,1:3,:];V=d[...,1:3,:]
    n=np.cross(T[...,0,:],T[...,1,:]);n/=np.linalg.norm(n,axis=-1)[...,None]
    H=np.stack((np.stack((j[...,3,:],j[...,4,:]),axis=-2),np.stack((j[...,4,:],j[...,5,:]),axis=-2)),axis=-3)
    W=np.stack((np.stack((d[...,3,:],d[...,4,:]),axis=-2),np.stack((d[...,4,:],d[...,5,:]),axis=-2)),axis=-3)
    gamma=np.einsum("...ab,...bc,...ijc->...ija",inv,T,H,optimize=True)
    cov=W-np.einsum("...ija,...ac->...ijc",gamma,V,optimize=True)
    kw=np.einsum("...ai,...ijc,...bj->...abc",A,cov,A,optimize=True)
    minimum_normal=np.abs(np.einsum("...v,...v->...",n,d[...,0,:]))
    return np.linalg.svd(A@V,compute_uv=False)[...,0],np.sqrt(np.sum(kw**2,axis=(-1,-2,-3))),minimum_normal

def graph_facts(world,phases,nx,nq):
    x=np.unique(np.r_[np.linspace(0,1,nx), .5,
                 controls.extra_local(world.edge)])
    q=2*np.pi*np.arange(nq)/nq;xx,qq=np.meshgrid(x,q,indexing="ij")
    out={}
    for side in (0,1):
        piece=1+2*side;cost={};fail=[];count=0
        def keep(k,value,t,mask=None):
            if mask is not None:
                mask=np.broadcast_to(mask,np.shape(value))
                if not np.any(mask):return
                value=np.where(mask,value,-np.inf)
            ind=np.unravel_index(np.argmax(value),value.shape);v=float(value[ind])
            if k not in cost or v>cost[k]["value"]:
                cost[k]=dict(value=v,phase=float(t),local_x=float(x[ind[0]]),material_psi=float(q[ind[1]]))
        try:base_g=scalar_metric(world.base.chart(piece,xx,qq,0.))
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
            base_g=None;fail.append(dict(phase=0.,type=type(e).__name__,message=str(e)))
        lengths=world.base.graph_modes.edge
        l=controls.clock(x if side==0 else 1-x)[0]
        collar=(l<=lengths)|(l>=controls.L-lengths)
        for t in phases:
            try:
                j=world.base.chart(piece,xx,qq,t)
                graph=world.base.correction(side,x,q,float(t),True);foundation=j-graph
                spatial=np.linalg.norm(graph,axis=-1)
                st,hess,component=normal_costs(foundation,graph)
                for name,val in (("physical_displacement",spatial[...,0]),("foundation_intrinsic_gradient",st),
                    ("foundation_intrinsic_Hessian_Frobenius",hess),("absolute_normal_displacement",component),
                    ("physical_cartesian_second_jet",np.max(spatial[...,3:],axis=-1))):
                    keep(name,val,t)
                keep("fixed_sleeve_and_matching_complete_twojet",np.max(spatial,axis=-1),t,collar[:,None])
                if base_g is not None:
                    keep("direct_foundation_to_initial_Gram",relative(scalar_metric(foundation),base_g),t)
                    keep("direct_deformed_to_same_initial_Gram",relative(scalar_metric(j),base_g),t)
                count+=1
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                fail.append(dict(phase=float(t),type=type(e).__name__,message=str(e)))
        out[("outer","inner")[side]]=dict(phases_requested=len(phases),phases_returned=count,extrema=cost,failures=fail)
    return dict(**out,uniform_cartesian_displacement=world.graph_enclosure(),
           continuum_relative_metric_and_Hessian_bounds=None,whole_reach_from_transfer=None)

def measure(world,phases,nx,nq):
    report=previous.measure(world,phases,nx,nq)
    before=getattr(world,"stored_graph_facts",None)
    report["physical_cartesian_shape"]=graph_facts(world,phases,nx,nq) if before is None else before
    return report
