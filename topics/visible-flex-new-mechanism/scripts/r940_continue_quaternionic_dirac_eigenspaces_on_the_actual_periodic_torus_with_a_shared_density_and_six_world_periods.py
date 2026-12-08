"""Continue a material spinor on the actual cropped torus and reconstruct all six world jets."""
import json
import pathlib
import time
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import solve
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist

import r940_solve_the_material_quaternionic_dirac_equation_and_its_density_and_world_period_sensitivities_on_a_closed_torus as spin
import r940_fit_two_genuine_closed_torus_movies_in_finite_gauss_hamiltonian_frames_and_reconstruct_their_actual_periodic_world_surfaces as movie

lift=movie.lift
KNOT=np.array([0,5,10,16,23,31,39,47])
R=.9482


def spacetime_audit(P0,W0marks,model,knots,coeffs):
    shape=(73,45);x=lift.grid(*shape)
    W0=lift.rational_six(P0,x);orb=lift.Orbit(W0,shape,x)
    X=model.waves.evaluate(x)[0]
    vx=(103,67);shift=np.array([.241/vx[0],.437/vx[1]])
    rx=(lift.grid(*vx)+shift)%1
    Vr=lift.rational_six(P0,rx)
    zr=lift.geom(Vr)[3]
    spl=CubicSpline(knots,coeffs,axis=0)
    report=[];coefs=[];positions=[];diagnostics=[]
    for h in np.linspace(0,1,49):
        spinor=X@spl(h);A=spin.coframe(orb.T,spinor)
        C=orb.potential(A)
        W=Vr+movie.dense(orb,C,vx,shift)
        eta=zr@W[:,1:3];eig=np.linalg.eigvalsh(eta@eta.swapaxes(1,2))
        n,dn,L,Z,k=lift.geom(W)
        p=W[:,0];plus=p+R*n;minus=p-R*n
        tr=cKDTree(p)
        b=[tr.query(plus)[0].min()-R,tr.query(minus)[0].min()-R,
           cKDTree(plus).query(minus)[0].min()-2*R]
        mk=W0marks[:,0]+movie.direct_coefs(orb,C,movie.MARKS)
        diam=float(np.max(pdist(p[ConvexHull(p).vertices]))) if h in (0,1) else None
        surface_scale=np.sum(spinor*spinor,axis=1)**2
        rec=movie.dense(orb,C,shape,np.zeros(2))[:,1:3]+orb.T
        periods=A.mean(0)
        diagnostics.append(dict(phase=float(h),min_spin=float(np.min(np.linalg.norm(spinor,axis=1))),
             frame_density_range=[float(surface_scale.min()),float(surface_scale.max())],
             periods=periods.tolist(),poisson_coframe_rms=float(np.sqrt(np.mean((orb.Z@(rec-A))**2))),
             actual_relative=float(np.max(abs(eig-1))),actual_log=float(np.max(abs(np.log(eig)))),
             focal=float(1/np.max(abs(k))),three_ball_slacks=[float(v) for v in b],
             diameter=diam,marked_chord=float(np.linalg.norm(mk[0]-mk[1]))))
        coefs.append(C);positions.append(mk)
    report=dict(minimum_spin=min(v['min_spin'] for v in diagnostics),
        largest_sampled_period=max(float(np.max(np.abs(v['periods']))) for v in diagnostics),
        worst_relative_metric=max(v['actual_relative'] for v in diagnostics),worst_log_metric=max(v['actual_log'] for v in diagnostics),
        focal_radius=min(v['focal'] for v in diagnostics),ball_slacks=np.min([v['three_ball_slacks'] for v in diagnostics],axis=0).tolist(),
        endpoint_diameters=[diagnostics[i]['diameter'] for i in (0,-1)],
        marked_half_difference=abs(diagnostics[0]['marked_chord']-diagnostics[-1]['marked_chord'])/2,
        worst_poisson_coframe=max(v['poisson_coframe_rms'] for v in diagnostics))
    return report,diagnostics,np.asarray(coefs),np.asarray(positions)


def main():
    begin=time.monotonic()
    f=next(pathlib.Path('.').rglob('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz'))
    J=np.load(f)['J'];P0=lift.body.control(J[0])
    shape=(51,31);x=lift.grid(*shape);W=lift.rational_six(P0,x);mk=lift.rational_six(P0,movie.MARKS)
    orb=lift.Orbit(W,shape,x)
    q0=np.zeros((len(x),4));q0[:,0]=1.
    target={};prev=q0.copy()
    for i in range(48):
        P=lift.body.control(J[i]);v=lift.rational_six(P,x)
        q=spin.align_to_frame(orb.T,v[:,1:3],prev)
        if i in KNOT:
            y=lift.rational_six(P,movie.MARKS)
            target[i]=(v[:,1:3],movie.tar(mk,y),q.copy())
        prev=q
    total=[];all_iterations=[];save={}
    for k,m,a,b in [(4,3,2,2),(6,4,3,2)]:
        model=spin.Dirac(x,W,k,m)
        phi=spin.Waves(a,b).evaluate(x)[0][:,1:]
        identity=np.zeros((model.waves.size,4));identity[0,0]=1.
        coeffs=[identity];log=[];history=[];fd=[];pot=[np.zeros(phi.shape[1])]
        for i in KNOT[1:]:
            Tg,dm,guide=target[i]
            # Initialize a spatial potential by the weakly fitted physical
            # material frame. Its full eigenspace, not that input fit, is advanced.
            guide_coef=model.fit(guide)
            center_force=model.force(guide_coef)
            base=np.linalg.lstsq(phi,center_force-np.average(center_force,weights=model.weight),rcond=None)[0]
            choices=[]
            for amp in (0.25,0.60,1.):
                v=amp*base
                c,info=model.spectrum(phi@v,guide)
                merit=spin.physical_rows(orb,Tg,dm,model.B@c)
                choices.append((np.dot(merit,merit),v,c,info))
            _,v,c,info=min(choices,key=lambda z:z[0])
            v=v.copy();first=spin.physical_rows(orb,Tg,dm,model.B@c)
            steps=[]
            for iteration in range(6):
                dc=model.response(c,info,phi)
                q=model.B@c
                dq=np.einsum('pb,bdk->pkd',model.B,dc,optimize=True)
                r,M=spin.physical_rows(orb,Tg,dm,q,dq)
                # A plateau of V is a gauge shift and is absent from phi.
                # The parallel right-quaternion gauge uses the previous eigenspace.
                H=M.T@M
                move=solve(H+np.eye(len(v))*(.035+.001*np.trace(H)/len(v)),-M.T@r,assume_a='pos')
                vmax=np.max(np.abs(phi@move))
                if vmax>.4:move*=.4/vmax
                if iteration==0 and i in (5,23,47):
                    di=np.cos(np.arange(len(v))*.7+.3);di/=np.linalg.norm(di)
                    pred=M@di;test=[]
                    for h in [.0008,.0003,.0001]:
                        vals=[]
                        for sg in [-1.,1.]:
                            cc,ii=model.spectrum(phi@(v+sg*h*di),guide,near=(c,info['center']))
                            vals.append(spin.physical_rows(orb,Tg,dm,model.B@cc))
                        err=(vals[1]-vals[0])/(2*h)-pred
                        test.append([h,float(np.max(abs(err))),float(np.linalg.norm(err)/(1+np.linalg.norm(pred)))])
                    fd.append(dict(time_index=int(i),errors=test))
                accepted=False
                for al in (1.,.5,.25,.125,.0625):
                    w=v+al*move
                    trial,ni=model.spectrum(phi@w,guide,near=(c,info['center']))
                    rr=spin.physical_rows(orb,Tg,dm,model.B@trial)
                    if rr@rr < r@r-1e-10:
                        steps.append(dict(fraction=al,before=float(r@r),after=float(rr@rr),
                             eigenvalue=float(ni['center']),gap=float(ni['gap'])))
                        c,info,v=trial,ni,w;accepted=True;break
                if not accepted:break
            # Right phase may have changed with a guide; ± is the identical
            # physical transform. Follow one sign through the material clock.
            if c.ravel()@model.mass@coeffs[-1].ravel()<0:c=-c
            coeffs.append(c);pot.append(v)
            report=model.local_audit(c,phi@v,info);last=spin.physical_rows(orb,Tg,dm,model.B@c)
            report.update(time_index=int(i),before=float(first@first),after=float(last@last),accepted=len(steps))
            log.append(report);history.append(steps)
        coeffs=np.asarray(coeffs);pot=np.asarray(pot)
        result,checks,C,mks=spacetime_audit(P0,mk,model,KNOT/47,coeffs)
        result.update(order=[k,m],accepted_total=sum(o['accepted'] for o in log),quadrature_asymmetry=model.skew,
             maximum_weak_eigen_residual=max(o['weak_eigen_residual'] for o in log),
             maximum_strong_dirac_residual=max(o['independent_strong_residual'] for o in log),
             maximum_imaginary_dirac_rms=max(o['imaginary_dirac_rms'] for o in log),
             largest_fd_error_at_smallest_step=max(o['errors'][-1][1] for o in fd))
        print('LEVEL '+json.dumps(result,separators=(',',':')),flush=True)
        total.append(result);all_iterations.append(dict(knots=log,steps=history,finite_differences=fd,world=checks))
        key='order'+str(k);save[key+'_spinor']=coeffs;save[key+'_potential']=pot
        save[key+'_world_fourier']=C;save[key+'_marks']=mks
    result=dict(parent='fixed registered 96 by 32 rational C2 torus, first phase exact',levels=total,
              seconds=time.monotonic()-begin)
    np.savez_compressed('quaternionic-eigenspinors-and-doubly-periodic-world-surfaces-on-the-real-torus.npz',
                        time_knots=KNOT/47,independent_phases=np.linspace(0,1,49),**save)
    with open('complete-dirac-period-density-and-physical-torus-audit.json','w') as fp:
        json.dump(dict(summary=result,iterations=all_iterations),fp)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':main()
