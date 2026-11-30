"""Differentiate all three genuine Gram rows, signed normal chords and shape through positive-length shooting."""
import jax
jax.config.update("jax_enable_x64",True)
import jax.numpy as j
import numpy as np
from scipy.optimize import minimize
from r1070_positive_physical_inverse import forms,relative,worst,peaksq,landmarks
from r1070_positive_mast_world import native_jets
from r1070_poisson_clock_and_bishop_frame import TAU
from r1074_rigid_sleeve_chord_geometry import INNER,WIDTH
from r1074_positive_chord_length_model import RayEngine,field

def loss(z,data,y,quad,ref,external,extn,peak,cost):
    jet,facts=field(z,data,y,quad)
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
                 facts[0],facts[1],facts[4],facts[8],facts[5],facts[6],facts[10]))
    return loss,aux

VALUE_GRAD=jax.jit(jax.value_and_grad(loss,has_aux=True))

def train(d,zin,cfg,seed,settings,donor,jitter=False):
    nr=cfg["training_radial"];nq=cfg["training_angular"]
    y=np.linspace(0.,1.,nr);q=TAU*np.arange(nq)/nq
    engine=RayEngine(donor,d,cfg["train_precision"]["density"],nq,y,settings["end_graph_fraction"])
    native=native_jets(donor,INNER+WIDTH*y[None,:],q[:,None],0.)
    native[:,:,[1,4],:]*=WIDTH;native[:,:,3,:]*=WIDTH**2
    ref=forms(j.asarray(native))[0]
    phases=np.linspace(0.,np.pi,cfg["training_phases"])
    inputs=[]
    for t in phases:
        data,yy,quad,physical=engine.inputs(t)
        if min(physical["minimum_original_projection"],physical["least_real_endpoint_projection"])<=0:
            raise ArithmeticError("actual endpoint graph loses projection: "+str(physical))
        inputs.append((data,yy,quad,*landmarks(donor,t)))
    z=zin.copy()
    if jitter:z+=settings["starting_amplitude"]*np.random.default_rng(seed).normal(size=z.shape)
    best=[z.copy(),np.inf];history=[];rejections=[];evaluations=0
    def entire(vector):
        nonlocal evaluations
        evaluations+=1;x=vector.reshape(d.shape)
        scores=[];grads=[];observed=[]
        for data,yy,w,ep,en in inputs:
            (val,obs),gg=VALUE_GRAD(x,data,yy,w,ref,ep,en,d.peak,d.curve)
            scores.append(float(val));grads.append(np.asarray(gg));observed.append(np.asarray(obs))
        arr=np.asarray(observed);scores=np.asarray(scores)
        objective=float(scores.mean()+.32*scores.max())
        grad=np.mean(grads,axis=0)+.32*grads[int(np.argmax(scores))]
        reg=settings["regularization"];objective+=.5*reg*np.mean(x*x);grad+=reg*x/x.size
        finite=np.isfinite(objective) and np.all(np.isfinite(arr)) and np.all(np.isfinite(grad))
        if not finite or arr[:,7].max()>5e-9 or arr[:,8:10].min()<=0:
            rejections.append(dict(evaluation=evaluations,finite=bool(finite),largest_actual_length_residual=float(arr[:,7].max()),
                minimum_positive_root_slope=float(arr[:,8].min()),minimum_template_margin=float(arr[:,9].min())))
            return 1e9+np.sum((x-best[0])**2),2*(x-best[0]).ravel()
        if objective<best[1]:best[:]=[x.copy(),objective]
        history.append(dict(evaluation=evaluations,objective=objective,phases=len(phases),
            worst_phase=float(phases[np.argmax(arr[:,0])]),gram=float(arr[:,0].max()),
            radial=float(arr[:,1].max()),mixed=float(arr[:,2].max()),angular=float(arr[:,3].max()),
            curvature=float(arr[:,4].max()),ordered_chord=float(arr[:,5].max()),
            min_area=float(arr[:,6].min()),length_residual=float(arr[:,7].max()),slope=float(arr[:,8].min()),
            template_margin=float(arr[:,9].min()),radial_speed=float(arr[:,10].max()),
            usable_chord_margin=float(arr[:,11].min()),reference_bow_energy=float(arr[:,12].min()),
            endpoint_cartesian_jet_lift=float(arr[:,13].max())))
        return objective,np.ascontiguousarray(grad.ravel(),dtype=float)
    if jitter:
        entire(z.ravel())
        if not np.isfinite(best[1]):z=zin.copy()
    result=minimize(entire,z.ravel(),method="L-BFGS-B",jac=True,options=dict(
        maxiter=cfg["iterations"],maxcor=cfg["krylov"],maxls=12,ftol=2e-13,gtol=1e-10))
    if not np.isfinite(best[1]):raise ArithmeticError("no admissible complete physical trial: "+str(rejections[-1:]))
    return best[0],dict(history=history,rejected_physical_trials=rejections,actual_evaluations=evaluations,
        nit=int(result.nit),status=int(result.status),message=str(result.message),all_requested_phases=len(inputs))
