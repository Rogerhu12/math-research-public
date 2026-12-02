"""Continue the actual keep spatial Cauchy data well into the positive-curvature side by convergent moving-center Taylor sections."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
from keep_codazzi_collar import sha,read,en,root
from radial_exact_periodic_collar import ex
from keep_characteristic_windows import metric,absi,qround,boundstep
from keep_wiener_cauchy import upper

def main(a):
    c0=read(a.curves);rim=read(a.rim);raw=read(a.raw);g=read(a.geometry)
    assert sha(a.rim)==c0['signed_initial_norms'] and sha(a.raw)==c0['raw'] and sha(a.geometry)==c0['fixed_metric_sha']
    R,W=(Q(float.fromhex(raw[k])) for k in ('R_hex','W_hex'))
    t=c0['turning_point'];rl=Q(t['negative_to_positive_radius_lower']);rh=Q(t['negative_to_positive_radius_upper'])
    S=Q(int(t['terminal_strip']['lower']),10**30);F=upper(t,'terminal_complex_f');V=upper(t,'terminal_complex_v');Z=upper(t,'terminal_complex_dv')
    C=upper(rim,'c_Wiener');C1=(C-1)/(Q(3,40)-Q(7,200))
    beta=Q(1,100);rho0=Q(1,250);rho=rho0;zmax=16*ex(F);vb=V
    assert rho<S and rho<Q(7,200)
    initial=beta*zmax*rho/(S-rho)+Z*rho/(1-rho/S);U=initial
    end=Q(663,2500);N=160
    wins=[(k,Q(l),Q(h),Q(x)) for k,l,h,x in g['macro_affine']['windows']]
    via_t=Q(0);integrand=Q(0);move=Q(0);trig=Q(0);tilt=Q(0);startn=ex(F)/16
    peaks=(Q(0),Q(0),Q(0));samples=[]
    for i in range(N):
        lo=(rl*(N-i-1)+end*(i+1))/N;hi=(rh*(N-i)+end*i)/N;dt=(hi-lo)/lo
        w,q,_,_=metric(R,W,wins,lo,hi);Qm=absi(q);via_t=qround(via_t+dt)
        def rhs(x):
            u=x[0];z=zmax+u/beta;v=vb+u;ell=v*v+Qm*z*z
            return [(beta*z+v)*ell+(1+Qm)*v]
        (U,),box=boundstep([U],dt,rhs);um=box[0];z=zmax+um/beta;v=vb+um;ell=v*v+Qm*z*z
        diff=C*um+C1*vb*(C*vb*via_t+rho0)
        loss=diff+C*z*max(beta,Qm/beta)
        rho=-qround(-(rho-dt*(loss+Q(1,1000))))
        assert rho>0
        integrand=qround(integrand+dt*(C*um/rho+ell));n=startn*ex(integrand)
        move=qround(move+(hi-lo)*root(1+absi(w)**2,True));trig=qround(trig+dt*n*v);tilt=qround(tilt+dt*n*(v+ell))
        peaks=tuple(max(a,b) for a,b in zip(peaks,(Qm,loss,um),strict=True))
        if i in (0,39,79,119,159):samples.append(dict(lo=str(lo),rho=en(rho),increment=en(U),Cauchy_loss=en(loss),n=en(n)))
    # R215 supplies slightly weaker bounds including its old tiny positive appendage, valid also at the turning circle.
    pos=upper(c0,'horizontal_position_from_ideal')+move
    tang=upper(c0,'horizontal_tangent_from_ideal')+trig
    nz=Q(int(c0['upward_normal_lower']['lower']),10**30)-tilt
    assert via_t*(C1*vb+C*Z)<1 and rho>Q(1,2000) and pos<R/2 and tang<Q(1,4) and nz>Q('.75')
    output=dict(source=sha(Path(__file__)),initial_turn=sha(a.curves),rim=sha(a.rim),raw=sha(a.raw),geometry=sha(a.geometry),metric=c0['fixed_metric'],
                radius=str(end),width=en(R-end),width_in_positive_band=en(rl-end),real_log_width=en(via_t),initial_angle_radius=str(rho0),
                output_local_disk_radius_lower=en(rho),uniform_convergence_radius='1/4000',true_start_z_max=en(zmax),true_start_v_max=en(vb),
                reciprocal_shape_weight=str(beta),initial_oscillation=en(initial),terminal_oscillation=en(U),maximum_abs_q=en(peaks[0]),
                maximum_angular_derivative_loss=en(peaks[1]),real_log_shape_growth=en(integrand),endpoint_normal_shape_abs_upper=en(n),
                moving_center_derivative_minus_one_max=en(via_t*(C1*vb+C*Z)),horizontal_position_error=en(pos),
                horizontal_tangent_error=en(tang),upward_normal_lower=en(nz),signed_cells=N,samples=samples)
    a.out.write_text(json.dumps(output,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('curves','rim','raw','geometry','out'):p.add_argument('--'+k,type=Path,required=True)
    main(p.parse_args())
