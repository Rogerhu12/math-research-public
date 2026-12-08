"""Measure a genuine C2 material atlas and release both marked first frames.

The two positions are fixed throughout this re-registration. Spatially
constant area scales refer to the same four-step physical shape. Every
sample, including independent times, uses one frozen two-label ray atlas.
"""
from pathlib import Path
from fractions import Fraction as F
import json,time

import numpy as np
from flint import ctx
import r940_evaluate_the_localized_straight_material_atlas_of_the_actual_torus_with_a_complete_Bernstein_knot_cover as local
import r940_price_the_saved_three_step_torus_proposal_with_independent_physical_and_material_ray_parameters as ray

atlas=local.atlas
joint=ray.joint
ph=ray.ph
chart=ray.chart
marks=joint.marks
weights=(0.,.5,1.)


def powers(a,p):
    v,Q=np.linalg.eigh(a)
    if v.min()<=0:raise ArithmeticError('metric eigenvalue')
    return (Q*(v**p)[...,None,:])@Q.swapaxes(-1,-2)


def center(gs):
    l=np.linalg.cholesky(gs[0]);inv=np.linalg.inv(l)
    g=inv[None]@gs@inv.swapaxes(-1,-2)[None]
    ell=joint.matfunc(g,np.log)
    a=joint.matfunc(joint.matfunc(joint.BETA*ell,np.exp).mean(0),np.log)
    b=joint.matfunc(joint.matfunc(-joint.BETA*ell,np.exp).mean(0),np.log)
    return l@joint.matfunc((a-b)/(2*joint.BETA),np.exp)@l.swapaxes(-1,-2)


def mark_log(g,H):
    root=powers(g,.5);iv=powers(g,-.5)
    J=iv@powers(root@H@root,.5)@iv
    J=(J+J.swapaxes(-1,-2))/2
    return joint.matfunc(J,np.log)


def move(z,logs,amplitude):
    out=z.copy();J=np.tile(np.eye(2),(len(z),1,1))
    eig,vec=np.linalg.eigh(logs)
    L=2+2*float(abs(eig).max())
    for m,v,Q in zip(marks,eig,vec):
        y=(z-m+.5)%1-.5
        r=np.linalg.norm(y,axis=1)
        ids=np.flatnonzero(r<.2)
        if not len(ids):continue
        h=y[ids];radius=r[ids]
        f=np.ones(len(ids));df=np.zeros((len(ids),2))
        change=radius>.2*np.exp(-L)
        a=np.log(.2/radius[change])/L
        f[change]=a**3*(10-15*a+6*a**2)
        df[change]=-(30*a**2*(1-a)**2/(L*radius[change]**2))[:,None]*h[change]
        exp=(Q[None]*np.exp(amplitude*f[:,None]*v[None])[:,None,:])@Q.T
        M=(Q*v[None,:])@Q.T
        moved=np.einsum('pab,pb->pa',exp,h)
        out[ids]=m+moved
        # Row convention for the material chain.
        J[ids]=exp.swapaxes(1,2)+np.einsum('pa,pb->pab',df,amplitude*(moved@M))
    if np.min(np.linalg.det(J))<=0:raise ArithmeticError('material orientation')
    return out%1,J


def marked(m,t,par,target):
    Y=ph.state(m,t,m.registered(t,marks),par)['mat']
    G=Y@Y.swapaxes(1,2)
    return mark_log(G,target)


def fields(m,loc,t,z,world,material):
    c=ph.linear(m.co,t);bb=ph.linear(m.origins,t)
    B,G,_=joint.regbasis(z);co=ph.linear(material,t).reshape(len(joint.keys),2)
    zj=z+B@co;keep=np.eye(2)+np.einsum('pak,ki->pai',G,co)
    p,inv,_=chart.invert(c,(zj%1)+bb)
    W,stats=loc.evaluate(p)
    # Geometry and all raw-material jets are genuine. The first derivative
    # of the current harmonic chart and old mark-fixing shear is sufficient
    # for the complete relative tensor calculation.
    state=ph.state(m,t,(W,keep@inv,p),world)
    return state['mat'],stats,float(1/abs(state['cur']).max())


def main():
    tic=time.monotonic();ctx.prec=120
    m=ray.FastMovie();m.s.m.outward=m.s.gauge
    old=np.load(next(Path('four-world').rglob('true-harmonic-material-world-torus-with-its-actual-nine-time-shape-coefficients.npz')))
    act=np.load(next(Path('held-ray').rglob('new-resolved-material-and-physical-ray-on-the-actual-torus.npz')))
    world=act['coef'];material=act['material']
    m.anchor=act['world_centers'];m.direction=act['world_directions']
    wh=joint.common_metric(m,marks,old['coef'])
    ih=np.linalg.inv(wh);Hm=ih@ih.swapaxes(-1,-2)
    z=np.vstack((marks,chart.grid(23,13,(.383,.627))))
    ref=[];all_g=[];rows=[];all_log=[];coeff=[]
    for j in range(33):
        t=F(j,32)
        raw=m.phase(t)
        pin,_,_=chart.invert(ph.linear(m.co,t),marks+ph.linear(m.origins,t))
        loc=local.LocalChart(m.s.m,raw,t,pin)
        log=marked(m,t,world,Hm);all_log.append(log)
        now=[];radius=[];jac=[]
        for a in weights:
            shift,J=move(z,log,a)
            T,stat,rf=fields(m,loc,t,shift,world,material)
            T=J@T
            now.append(T@T.swapaxes(-1,-2));radius.append(rf)
            jac.append(float(np.linalg.det(J).min()))
        if j%2==0:
            if not np.any(material) and np.array_equal(world,old['coef']):
                ref.append(now[0])
            else:
                T,_,_=fields(m,loc,t,z,old['coef'],np.zeros_like(material))
                ref.append(T@T.swapaxes(-1,-2))
        all_g.append(now);coeff.append(len(loc.field.samples))
        rows.append(dict(phase=str(t),radii=radius,minimum_jac=jac,mesh_nodes=len(loc.field.samples)))
        print('FULL MATERIAL TENSORS',str(t),radius,jac,len(loc.field.samples),flush=True)
    H=center(np.asarray(ref));white=np.linalg.inv(np.linalg.cholesky(H))
    data=np.asarray(all_g)
    ratios=white[None,None]@data@white.swapaxes(1,2)[None,None]
    v=np.linalg.eigvalsh(ratios);ell=abs(np.log(v))
    results=[]
    for i,a in enumerate(weights):
        logs=ell[:,i];arg=np.unravel_index(np.argmax(logs),logs.shape)
        results.append(dict(amplitude=a,peak_log=float(logs.max()),peak_G=float(abs(v[:,i]-1).max()),
            RMS=float(np.mean(logs**2)**.5),marked_log=float(logs[:,:2].max()),initial_log=float(logs[0].max()),
            initial_mark_log=float(logs[0,:2].max()),peak_phase=str(F(arg[0].item(),32)),
            peak_label=z[arg[1]].tolist(),minimum_J=min(r['minimum_jac'][i] for r in rows)))
    gap=float(np.max(abs(H[:2]-Hm)))
    out=dict(rows=results,analytic_mark_target_crosscheck=gap,registered_sites=len(z),
             phases=33,fixed_target_phases=17,normal_grid_coefficients_total=sum(coeff),elapsed=time.monotonic()-tic)
    np.savez_compressed('actual-three-gram-entries-on-the-fixed-ruled-C2-material-torus-with-released-witness-frames.npz',
                        grams=data,target=H,labels=z,time=np.arange(33)/32,frame_logs=np.asarray(all_log),amplitudes=weights)
    Path('complete-C2-atlas-tensor-and-mark-frame-comparison.json').write_text(json.dumps(dict(summary=out,geometry=rows)))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()
