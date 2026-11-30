"""All-angle physical gradients through the fixed three-dimensional moments and inverse length."""
import jax
jax.config.update("jax_enable_x64",True)
import jax.numpy as j
import numpy as np
from scipy.optimize import minimize
from r1070_clamped_spatial_ray_model import RayEngine,all_rays
from r1070_poisson_clock_and_bishop_frame import TAU,A,B,WIDTH
import r1067_rigid_mast_and_fixed_housing as caps

def forms(jet):
    first=jet[...,[1,2],:]
    g=first@j.swapaxes(first,-1,-2)
    cross=j.cross(first[...,0,:],first[...,1,:])
    norm=j.linalg.norm(cross,axis=-1)
    normal=cross/j.maximum(norm[...,None],1e-14)
    ii=j.einsum("...ji,...i->...j",jet[...,[3,4,5],:],normal)
    det=j.maximum(j.linalg.det(g),1e-16)
    half=(g[...,1,1]*ii[...,0]-2*g[...,0,1]*ii[...,1]+g[...,0,0]*ii[...,2])/(2*det)
    gauss=(ii[...,0]*ii[...,2]-ii[...,1]**2)/det
    k=j.sqrt(half**2+1e-20)+j.sqrt(j.maximum(half**2-gauss,0.)+1e-20)
    return g,normal,k,norm

def relative(g,ref):
    inv=j.linalg.inv(j.linalg.cholesky(ref))
    return inv@g@j.swapaxes(inv,-1,-2)-j.eye(2)

def worst(d):
    a=d[...,0,0];b=d[...,0,1];c=d[...,1,1]
    return j.sqrt((.5*(a+c))**2+1e-20)+j.sqrt((.5*(a-c))**2+b*b+1e-20)

def peaksq(x):
    x=x.ravel()
    nkeep=max(4,int(.022*x.shape[0]))
    high=jax.lax.top_k(x,nkeep)[0]
    return j.mean(x*x)+j.mean(high*high)

def physical_loss(z,coeff,rfeat,angular,alpha,y,quad,wlen,anchors,ref,external,extn,peak,cost):
    jet,facts=all_rays(coeff,z,rfeat,angular,alpha,y,quad,wlen,anchors)
    g,normal,k,area=forms(jet);rel=relative(g,ref);amp=worst(rel)
    metric=j.mean(rel**2)+peak*peaksq(amp)
    kcost=peaksq(j.maximum(k-2.085,0.))
    # Include both signs of the true normal projection on genuine spatial chords;
    # the dense fully ordered 69-phase evaluation is separate.
    pos=jet[...,0,:]
    c2=0.;cm=0.
    for da,dr in ((1,0),(2,1),(3,-2),(0,1),(0,3),(5,0),(7,3),(9,-4),(11,5)):
        p=j.roll(j.roll(pos,da,axis=0),dr,axis=1)
        vec=p-pos
        inv=2*j.abs(j.sum(vec*normal,axis=-1))/j.maximum(j.sum(vec*vec,axis=-1),1e-18)
        c2+=peaksq(j.maximum(inv-2.085,0.));cm=j.maximum(cm,j.max(inv))
    # Actual moving mast and the unchanged outer housing, using both ordered signs.
    pp=pos.reshape(-1,3);nn=normal.reshape(-1,3)
    v=external[None,:,:]-pp[:,None,:];den=j.maximum(j.sum(v*v,-1),1e-18)
    c1=2*j.abs(j.einsum("ik,ijk->ij",nn,v))/den
    c3=2*j.abs(j.einsum("jk,ijk->ij",extn,v))/den
    ext=j.maximum(c1,c3)
    crosscost=peaksq(j.maximum(ext-2.085,0.))
    loss=metric+cost*(kcost+c2/9+crosscost)
    aux=j.stack((j.max(amp),j.max(j.abs(rel[...,0,0])),j.max(j.abs(rel[...,0,1])),
                 j.max(j.abs(rel[...,1,1])),j.max(k),j.maximum(cm,j.max(ext)),j.min(area),
                 facts[0],facts[1],facts[2],facts[8]))
    return loss,aux

VALUE_GRAD=jax.jit(jax.value_and_grad(physical_loss,has_aux=True))
VALUE=jax.jit(physical_loss)
REFERENCE=jax.jit(lambda c,z,r,a,y,w,l,h:forms(all_rays(c,j.zeros_like(z),r,a,0.,y,w,l,h)[0])[0])

def landmarks(donor,phase):
    q=TAU*np.arange(8)/8
    qu,uu=np.meshgrid(q,np.array([.12,.36,.62,.82,.95])*caps.TOP_JOIN)
    mast=caps.mast(uu.ravel(),qu.ravel(),donor.inner_frame(phase))
    su,sq=np.meshgrid(np.array([.02,.24,.47,.74,.98]),q)
    side=caps.side(su.ravel(),sq.ravel())
    bot=caps.bottom(np.full(8,.60),q)
    jt=np.concatenate((mast,side,bot))
    n=np.cross(jt[:,1],jt[:,2]);n/=np.linalg.norm(n,axis=-1)[:,None]
    return jt[:,0],n

def train(d,zin,cfg,seed,settings,donor,jitter=False):
    nr=cfg["training_radial"];nq=cfg["training_angular"]
    n=cfg["train_precision"]["density"]
    rays=RayEngine(donor,d,n,nq,np.linspace(0,1,nr),settings["anchor_count"])
    c,rr,ang,y,w,l,h=rays.inputs
    z=zin.copy()
    if jitter:
        z+=settings["starting_amplitude"]*np.random.default_rng(seed).normal(size=z.shape)
    ref=REFERENCE(c,z,rr,ang,y,w,l,h)
    phases=np.linspace(0.,np.pi,cfg["training_phases"])
    supports=[landmarks(donor,t) for t in phases]
    history=[];rejections=[];best=[z.copy(),np.inf];evaluations=0
    def entire(vector):
        nonlocal evaluations
        evaluations+=1;x=vector.reshape(d.shape)
        losses=[];grads=[];observed=[]
        for t,(ep,en) in zip(phases,supports):
            (val,aux),grad=VALUE_GRAD(x,c,rr,ang,t,y,w,l,h,ref,ep,en,d.peak,d.curve)
            losses.append(float(val));grads.append(np.asarray(grad));observed.append(np.asarray(aux))
        arr=np.asarray(observed);scores=np.asarray(losses)
        score=float(scores.mean()+.32*scores.max())
        gradient=np.mean(grads,axis=0)+.32*grads[int(np.argmax(scores))]
        reg=cfg.get("regularization",settings["regularization"])
        score+=.5*reg*np.mean(x*x);gradient+=reg*x/x.size
        valid=np.isfinite(score) and np.all(np.isfinite(gradient)) and np.all(np.isfinite(arr))
        valid=valid and np.max(arr[:,7])<5e-8 and np.min(arr[:,8:10])>0
        if not valid:
            rejections.append(dict(evaluation=evaluations,finite=bool(np.all(np.isfinite(arr))),
                largest_physical_endpoint=float(np.max(arr[:,7])),least_covariance=float(np.min(arr[:,8])),
                least_density=float(np.min(arr[:,9])),gradient_finite=bool(np.all(np.isfinite(gradient)))))
            # Reject only the trial with a failed physical closure, permit ordinary line search.
            return 1e9+np.sum((x-best[0])**2),2*(x-best[0]).ravel()
        if score<best[1]:best[:]=[x.copy(),score]
        history.append(dict(evaluation=evaluations,objective=score,phases=len(phases),
            worst_phase=float(phases[np.argmax(arr[:,0])]),gram=float(arr[:,0].max()),
            radial=float(arr[:,1].max()),mixed=float(arr[:,2].max()),angular=float(arr[:,3].max()),
            curvature=float(arr[:,4].max()),ordered_chord=float(arr[:,5].max()),
            min_area=float(arr[:,6].min()),endpoint=float(arr[:,7].max()),
            covariance=float(arr[:,8].min()),density=float(arr[:,9].min()),radial_speed=float(arr[:,10].max())))
        return score,np.ascontiguousarray(gradient.ravel(),dtype=float)
    if jitter:
        # Keep the exact ancestral field as a physical starting point when its jitter fails.
        entire(z.ravel())
        if not np.isfinite(best[1]):
            z=zin.copy()
    result=minimize(entire,z.ravel(),method="L-BFGS-B",jac=True,
        options=dict(maxiter=cfg["iterations"],maxcor=cfg["krylov"],maxls=12,ftol=2e-13,gtol=1e-10))
    if not np.isfinite(best[1]):
        raise ArithmeticError("no admissible physical objective; actual last rejected trial: "+str(rejections[-1:]))
    return best[0],dict(history=history,rejected_physical_trials=rejections,actual_evaluations=evaluations,nit=int(result.nit),
        status=int(result.status),message=str(result.message),all_requested_phases=len(phases))
