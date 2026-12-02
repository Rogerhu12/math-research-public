"""Certify a uniform logarithmic-shape Wiener solution and genuine convergent angular Galerkin sequence up to the first macro window."""
import argparse,json
from pathlib import Path
from fractions import Fraction as Q
from keep_codazzi_collar import sha,read,en,root
from radial_exact_periodic_collar import ex
def upper(a,k):return Q(int(a[k]['upper']),10**30)
def main(a):
    rim=read(a.rim);g=read(a.geometry);r=read(a.raw);arc=read(a.collar)
    assert sha(a.collar)==rim['collar'] and sha(a.geometry)==arc['geometry'] and sha(a.raw)==rim['rim'] and arc['metric']==rim['metric']
    assert rim['source']==sha(Path(__file__).with_name('keep_wiener_rim.py'))
    R,W=(Q(float.fromhex(r[k])) for k in ('R_hex','W_hex'));end=max(Q(i[2]) for i in g['macro_affine']['windows'])
    assert len(g['macro_affine']['windows'])==13 and end==Q(57,200)
    L=(R-end)/end;assert L<Q('.0351')
    q=W**2*(1-(end/R)**2)**2/Q(8,15);s0=Q(rim['s0']);alpha=Q(1,5);B=Q(1,25);speed=Q(3,5)
    f0,v0,df0,dv0,c=(upper(rim,k) for k in ('f_Wiener','v_Wiener','df_Wiener','dv_Wiener','c_Wiener'))
    f=f0+B/alpha;v=v0+B;K=256*q*ex(2*f);ell=v*v+K
    principal=c*(v+max(alpha,K/alpha))
    lower=alpha*ell+(1+q)*v+v*ell
    forcing=c*((alpha*v+K)*df0+(alpha+v)*dv0)+lower
    endstrip=s0-speed*L
    assert principal<speed and forcing*L<B and endstrip>Q('.0139')
    # Bound the difference at s(t)-2*gamma. Retain s(t)-gamma for the entire unprojected RHS of a larger Galerkin field.
    gamma=Q(1,500);gradf=f/gamma;gradv=v/gamma
    lip=c*((alpha+2*K/alpha)*gradf+gradv)+(alpha+v)*(2*v+2*K/alpha)+1+q+ell
    rhs=principal*(alpha*gradf+gradv)+lower
    # Comparing pairs of cutoffs, include both discarded right sides and both projected-data tails.
    initial=alpha*f0+v0
    factor=ex(lip*L)*(2*initial+2*L*rhs)
    nlo=1/(16*ex(f));nhi=ex(f)/16;mu=nhi*v
    # Use R208's at-least-as-strong entire short-collar bounds at its rim.
    pos=upper(arc,'horizontal_position_from_ideal_circle')+(R-end)*root(1+W**2,True)
    tan=upper(arc,'horizontal_unit_tangent_from_ideal')+L*mu
    nz=Q(int(arc['upward_normal_vertical_lower']['lower']),10**30)-L*(mu+(mu*mu+q)/nlo)
    assert pos<Q('.011') and tan<Q('.0025') and nz>Q('.80')
    rec=dict(source=sha(Path(__file__)),initial_fourier=sha(a.rim),spatial_port=sha(a.collar),metric_sha=sha(a.geometry),original_metric=arc['metric'],raw=sha(a.raw),
             radial_R_hex=r['R_hex'],endpoint=str(end),real_radius_width=en(R-end),log_width_upper=en(L),metric_q_abs=en(q),weighted_ratio=str(alpha),increment_budget=str(B),
             initial_band=str(s0),analytic_speed=str(speed),state_guard_f=en(f),state_guard_v=en(v),state_k=en(K),max_derivative_loss=en(principal),lower_rhs=en(lower),
             increment_forcing=en(forcing),max_weighted_increment=en(L*forcing),outer_norm_band_lower=en(endstrip),difference_gap=str(gamma),
             uniform_convergence_band_lower=en(endstrip-2*gamma),gradient_Lipschitz=en(lip),galerkin_discarded_rhs=en(rhs),angular_Cauchy_factor=en(factor),
             normal_shape_abs_lower=en(nlo),normal_shape_abs_upper=en(nhi),mixed_shape_upper=en(mu),horizontal_position_error=en(pos),horizontal_unit_tangent_error=en(tan),vertical_normal_lower=en(nz))
    a.out.write_text(json.dumps(rec,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('rim','raw','geometry','collar','out'):p.add_argument('--'+key,type=Path,required=True)
    main(p.parse_args())
