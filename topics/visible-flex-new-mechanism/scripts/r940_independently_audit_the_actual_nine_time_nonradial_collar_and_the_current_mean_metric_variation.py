"""Audit retained physical coordinates against the supplied fixed nonradial metric.

No original donor or collar integration is repeated. Coordinate angle derivatives
are independently spectral. Radial derivatives are separately reconstructed from
the 13 saved positions; their finite-data limitations are printed explicitly.
The operator test adds genuine smooth XYZ variations with all radial end two-jets zero.
"""
import importlib.util
import json
import math
import sys
import time
from pathlib import Path

import numpy as np


def spectral(a,order,axis):
    n=a.shape[axis]
    k=np.fft.fftfreq(n,1/n)
    if order%2:
        k[n//2]=0
    shape=[1]*a.ndim;shape[axis]=n
    return np.fft.ifft(np.fft.fft(a,axis=axis)*(1j*k.reshape(shape))**order,axis=axis).real


def rel_stats(G,P):
    q=np.stack([np.ones_like(P),1/P],axis=-1)
    A=q[..., :,None]*G*q[...,None,:]-np.eye(2)
    e=np.linalg.eigvalsh(A)
    return dict(maximum=float(np.max(abs(e))),rms=float(np.sqrt(np.mean(e*e))))


def gram(W):
    T=W[...,1:3,:]
    return T@T.swapaxes(-1,-2)


def radial_matrix(s,degree,order):
    n=len(s);A=np.zeros((n,n))
    for i in range(n):
        ids=np.sort(np.argsort(abs(s-s[i]))[:degree+1])
        h=max(abs(s[ids]-s[i]))
        z=(s[ids]-s[i])/h
        V=np.stack([z**j for j in range(degree+1)])
        rhs=np.zeros(degree+1);rhs[order]=math.factorial(order)/h**order
        A[i,ids]=np.linalg.solve(V,rhs)
    return A


def physical_variation(s,u,tau,which):
    L=s[-1]-s[0];v=(s-s[0])/L
    h=64*(v**3-3*v**4+3*v**5-v**6)
    hp=64*(3*v**2-12*v**3+15*v**4-6*v**5)/L
    hpp=64*(6*v-36*v**2+60*v**3-30*v**4)/(L*L)
    if which==0:
        a=.004
        q=np.stack([np.cos(3*u),.7*np.sin(2*u),.4*np.cos(5*u+.2)],axis=-1)
        qu=np.stack([-3*np.sin(3*u),1.4*np.cos(2*u),-2*np.sin(5*u+.2)],axis=-1)
        quu=np.stack([-9*np.cos(3*u),-2.8*np.sin(2*u),-10*np.cos(5*u+.2)],axis=-1)
        f=np.sin(4*tau+.3)
    elif which==1:
        a=.003
        q=np.stack([.5*np.sin(4*u+.1),np.cos(3*u),.8*np.sin(u)],axis=-1)
        qu=np.stack([2*np.cos(4*u+.1),-3*np.sin(3*u),.8*np.cos(u)],axis=-1)
        quu=np.stack([-8*np.sin(4*u+.1),-9*np.cos(3*u),-.8*np.sin(u)],axis=-1)
        f=np.cos(6*tau+.2)
    else:
        a=.002
        q=np.stack([np.cos(u-.4),.6*np.sin(5*u),np.sin(2*u+.3)],axis=-1)
        qu=np.stack([-np.sin(u-.4),3*np.cos(5*u),2*np.cos(2*u+.3)],axis=-1)
        quu=np.stack([-np.cos(u-.4),-15*np.sin(5*u),-4*np.sin(2*u+.3)],axis=-1)
        f=np.sin(2*tau+.6)+.2*np.cos(8*tau)
    rows=[]
    for base,qq in ((h,q),(hp,q),(h,qu),(hpp,q),(hp,qu),(h,quu)):
        rows.append(a*f[:,None,None,None]*base[None,:,None,None]*qq[None,None,:,:])
    return np.stack(rows,axis=-2)


def load_module(path):
    spec=importlib.util.spec_from_file_location("actual_current_mean",path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod


def one_named(root,name):
    names=list(root.rglob(name))
    if len(names)!=1:raise ValueError((name,len(names)))
    return names[0]


def main(cfg,root,out):
    began=time.perf_counter()
    m=np.load(one_named(root,"common-nonradial-Fermi-metric.npz"))
    gf=np.asarray(m["g_fields"]);s=np.asarray(m["distance"]);u=np.asarray(m["u"]);tau=np.asarray(m["tau"])
    P,Ps,Pu,Pus=gf.transpose(1,0,2)
    fields=[]
    for it,t in enumerate(tau):
        z=np.load(one_named(root,f"all-real-nonradial-shoulder-{it:02d}.npz"))
        assert np.array_equal(z["u"],u) and np.array_equal(z["distance"],s)
        assert float(z["tau"])==float(t)
        assert np.array_equal(z["P"],P)
        fields.append(z["W"])
    W=np.stack(fields)
    assert W.shape==(len(tau),len(s),len(u),6,3)
    coord=W.copy()
    coord[...,2,:]=spectral(W[...,0,:],1,2)
    coord[...,5,:]=spectral(W[...,0,:],2,2)
    coord[...,4,:]=spectral(W[...,1,:],1,2)
    fixed=[rel_stats(gram(coord[it]),P) for it in range(len(tau))]
    per_ring=[]
    for j in range(len(s)):
        per_ring.append(dict(distance=float(s[j]),fixed_metric=rel_stats(gram(coord[:,j]),P[j]),
                             Xu_frame_difference=float(np.max(abs(coord[:,j,:,2]-W[:,j,:,2]))),
                             Xuu_frame_difference=float(np.max(abs(coord[:,j,:,5]-W[:,j,:,5]))),
                             Xsu_frame_difference=float(np.max(abs(coord[:,j,:,4]-W[:,j,:,4])))))
    radial=[]
    X=W[...,0,:]
    for degree in (4,6,8,10,12):
        D1=radial_matrix(s,degree,1);D2=radial_matrix(s,degree,2)
        rt=np.einsum("ij,tjuk->tiuk",D1,X,optimize=True)
        rss=np.einsum("ij,tjuk->tiuk",D2,X,optimize=True)
        rsu=spectral(rt,1,2)
        rw=coord.copy();rw[...,1,:]=rt;rw[...,3,:]=rss;rw[...,4,:]=rsu
        radial.append(dict(degree=degree,position_only_gram=rel_stats(gram(rw),P),
                           interior_position_only_gram=rel_stats(gram(rw[:,2:-2]),P[2:-2]),
                           Xs_max_error=float(np.max(abs(rt-W[...,1,:]))),
                           Xss_max_error=float(np.max(abs(rss-W[...,3,:]))),
                           Xsu_max_error=float(np.max(abs(rsu-coord[...,4,:]))),
                           interior_Xs_max_error=float(np.max(abs(rt[:,2:-2]-W[:,2:-2,:,1,:]))),
                           interior_Xss_max_error=float(np.max(abs(rss[:,2:-2]-W[:,2:-2,:,3,:]))),
                           interpolation_matrix_infinity_norm=float(np.max(np.sum(abs(D1),axis=1)))))
    module=load_module(Path(__file__).parent/cfg["common_module_name"])
    trapezoid=np.empty_like(s);trapezoid[1:-1]=(s[2:]-s[:-2])/2
    trapezoid[0]=(s[1]-s[0])/2;trapezoid[-1]=(s[-1]-s[-2])/2
    weights=P*trapezoid[:,None]
    obj=module.CurrentMeanCommonGram(average_axis=0,weights=weights,fourth_weight=.4)
    mean_value,mean_load,mean_stats=obj.value_and_loads(coord,diagnostics=True)
    mean=gram(coord).mean(axis=0)
    mean_vs_fixed=rel_stats(mean,P)
    d0=physical_variation(s,u,tau,0);d1=physical_variation(s,u,tau,1);d2=physical_variation(s,u,tau,2)
    V=coord+d0+.35*d1
    value,loads,pstats=obj.value_and_loads(V,diagnostics=True)
    derivative=[]
    for j,d in enumerate((d1,d2)):
        exact=float(np.sum(loads*d))
        for h in (1e-2,3e-3,1e-3,3e-4,1e-4,3e-5,1e-5,3e-6,1e-6):
            vp=obj.value_and_loads(V+h*d)[0];vm=obj.value_and_loads(V-h*d)[0]
            fd=(vp-vm)/(2*h);delta=abs(fd-exact)
            derivative.append(dict(direction=j,h=h,adjoint=exact,central_difference=fd,
                                   absolute_error=float(delta),relative_error=float(delta/max(abs(exact),abs(fd),1e-14))))
    # These final two checks concern covariance of the algebraic tangent objective.
    # The material-dependent basis changes here are not claimed to be a global coordinate map.
    scale=.7+.2*np.cos(u)[None,:]+.1*(s/s[-1])[:,None]
    scaled=V.copy();scaled[...,1:3,:]*=scale[None,:,:,None,None]
    sv=obj.value_and_loads(scaled)[0]
    A=np.zeros(P.shape+(2,2))
    A[...,0,0]=1.1+.1*(s/s[-1])[:,None];A[...,0,1]=.17*np.cos(u)[None,:]
    A[...,1,0]=-.13*np.sin(2*u)[None,:];A[...,1,1]=.9
    transformed=V.copy();transformed[...,1:3,:]=A[None]@V[...,1:3,:]
    tv=obj.value_and_loads(transformed)[0]
    scaling_identity=float(np.sum(loads[...,1:3,:]*V[...,1:3,:]))
    endpoints=max(float(np.max(abs(x[:,[0,-1]]))) for x in (d0,d1,d2))
    report=dict(input_artifacts=cfg["restore"],phases=tau.tolist(),saved_distances=s.tolist(),
        grid_shape=list(W.shape),scope="A retained local collar only; no closing surface or continuous-time/global reach certificate is claimed.",
        fixed_metric_formula="ds^2+P(s,u)^2 du^2 from the original supplied common metric; no time refit",
        physical_derivatives="Fs=T is the integrated dX/ds right-hand side; Xu, Xuu, and Tu are recomputed from actual saved X/T by full-circle FFT.",
        per_phase_fixed_metric=fixed,per_ring=per_ring,
        position_only_radial_differences=radial,
        radial_limit="One 13-station dataset: high-degree finite-data differentiation is an independent consistency check, not an independent radial convergence proof.",
        current_mean_stats=mean_stats,current_mean_vs_supplied_fixed=mean_vs_fixed,
        nonzero_real_XYZ_variation_stats=pstats,variations_have_zero_end_six_jet=endpoints,
        directional_derivatives=derivative,
        tangent_algebra_covariance=dict(original=value,common_scaling=sv,common_basis_change=tv,
            scaling_cost_difference=float(abs(sv-value)),basis_cost_difference=float(abs(tv-value)),
            infinitesimal_common_scaling_identity=scaling_identity,
            scope="Only algebraic covariance of the tangent objective."),
        seconds=time.perf_counter()-began)
    out.mkdir(parents=True,exist_ok=True)
    (out/"actual-nine-time-collar-common-metric-audit.json").write_text(json.dumps(report,indent=2)+"\n")
    np.savez_compressed(out/"actual-coordinate-and-supplied-metric-comparison.npz",
        s=s,u=u,tau=tau,supplied_P=P,actual_time_mean_gram=mean,
        actual_fixed_relative_gram=gram(coord)/(np.stack([np.ones_like(P),P],axis=-1)[None,...,:,None]*
                                                     np.stack([np.ones_like(P),P],axis=-1)[None,...,None,:])-np.eye(2))
    print("ACTUAL_NINE_TIME_FIXED_METRIC",json.dumps(dict(per_phase=fixed,last=per_ring[-1],
          mean=mean_stats,mean_vs_fixed=mean_vs_fixed,radial=radial)),flush=True)
    print("ACTUAL_NINE_TIME_CURRENT_MEAN_VARIATION",json.dumps(dict(stats=pstats,
          derivatives=derivative,covariance=report["tangent_algebra_covariance"],
          zero_end_six_jet=endpoints,seconds=report["seconds"])),flush=True)


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text())
    main(cfg,Path(sys.argv[2]),Path(sys.argv[3]))
