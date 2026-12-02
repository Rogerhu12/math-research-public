"""Transfer the protected ruling certificate to 0.06 and measure only the newly proved physical shoulder."""
import argparse
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import time
import numpy as np
from scipy.special import expit

import torsion_helix_entropic_graft_shoulders as sh
from torsion_helix_actual_rim_killing_jet import fixed_rim_bounds,true_chord_lower


PARENTS={'local':'036b25bb2157eba739bedc2d528cc5170d68a43de247a645a550f6e0838537ff',
         'graft':'8adf343032fc4a71349952752478d94bcb91944b8d55abb6cadeb169d57a55c8',
         'cloud':'2d41d7d918d4fde56076d3cf0e2777ba607b1da60c10bd403883f9b371706732',
         'regular':'4807f06b0eaa938c264ebba95f75776b66cfd30c7a47562384fa3c04ff93abce',
         'finite':'b1da22b8cc8747063059ee777dc1387c3908cb785eaa23c1fdc400abe695556f'}


def write(path,obj):
    path.write_text(json.dumps(obj,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n')
    return sha256(path.read_bytes()).hexdigest()


def real(x):
    return dict(exact=str(x),display=float(x))


def val(row,key):
    return Q(row[key]['exact'])


def derive(local,graft,out):
    i,w=Q(3,200),Q(3,50);d=w-i
    a,=[r for r in local['rows'] if Q(r['width'])==i]
    b,=[r for r in local['rows'] if Q(r['width'])==w]
    old,=[r for r in graft['exact_true_ribbon_replacement'] if Q(r['shoulder_width'])==w]
    analytic=graft['whole_entropic_analytic_skin']
    if not b['actual_local_tube_injective'] or not analytic['entropic_analytic_closed_torus_proved']:
        raise ValueError('The wider physical tube and analytic torus are required')
    if graft['input_addresses']['local']!=PARENTS['local'] or graft['input_addresses']['cloud']!=PARENTS['cloud']:
        raise ValueError('Changed base geometry')
    Z=Q(b['zcap'])
    if Z!=Q(a['zcap']):raise ValueError('Column intervals differ')
    r=Q(local['radius']);g0=val(a,'all_label_grad_deviation')
    E0=val(a,'all_label_abs_S')+g0*d+d*d;m0=val(a,'uniform_vertical_increase')-2*d
    gnew=g0+(2+2*r)*d
    delta=Q(analytic['softening_value_error_upper']);eps=val(analytic,'gradient_change_upper')
    E=E0+delta;m=m0-eps
    if not m*Z>2*E:raise ArithmeticError('The wider homotopy did not satisfy the original gate')
    localrow={k:b[k] for k in ('width','zcap','nonlocal_curve_center_distance_lower','local_tube_margin','actual_local_tube_injective')}
    localrow.update(all_label_abs_S=real(E0),all_label_grad_deviation=real(gnew),
        uniform_vertical_increase=real(m0),all_true_columns_single_corrected_finite_skin_graph=True,
        root_abs_bound=real(E0/m0),transferred_from_protected_width=str(i))
    nl=deepcopy(local);nl['rows']=[localrow];nl['source_return_sha256']=PARENTS['local']
    lh=write(out/'derived_wider_local.json',nl)
    nr=deepcopy(old);nr.update(analytic_height_rhs=real(E),uniform_fiber_increase=real(m),
        vertical_cutoff_plateau=real((Z+2*E/m)/2),full_interval_primal_homotopy_regular=True,
        genuine_C2_closed_torus_exactly_contains_marked_ribbon=True)
    ng=deepcopy(graft);ng['exact_true_ribbon_replacement']=[nr]
    ng['input_addresses']['local']=lh;ng['source_return_sha256']=PARENTS['graft']
    gh=write(out/'derived_wider_graft.json',ng)
    return nr,nl,ng,dict(source=PARENTS,derived_local=lh,derived_graft=gh,
        E=str(E),m=str(m),margin=str(m*Z-2*E),whole_D_upper=nr['whole_grafted_torus_D_upper'],
        marked_lower_over_D=nr['true_ribbon_material_over_all_graft_diameters_lower'])


class Flat(sh.Graft):
    def cutoff(self,u):
        t=np.clip((abs(u)-self.i)/(self.w-self.i),0,1)
        c=np.where(t<.5,1.,0.);der=np.zeros_like(t);hess=np.zeros_like(t)
        z=(t>0)&(t<1)
        a=t[z];v=1-a;ell=1/v-1/a;p=expit(-ell);h=expit(ell)
        g=1/a**2+1/v**2;dg=2/v**3-2/a**3
        c[z]=p;der[z]=-p*h*g;hess[z]=p*h*((1-2*p)*g*g-dg)
        f=np.sign(u)/(self.w-self.i)
        return c,der*f,hess*f*f


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in (*PARENTS,'output'):p.add_argument('--'+k,required=True)
    o=p.parse_args();beg=time.perf_counter_ns();out=Path(o.output);out.mkdir(parents=True,exist_ok=True)
    if any(sh.sha(getattr(o,k))!=v for k,v in PARENTS.items()):raise ValueError('Unexpected physical inputs')
    local=json.loads(Path(o.local).read_text());graft=json.loads(Path(o.graft).read_text())
    row,nl,ng,identity=derive(local,graft,out)
    if ng['new_weight_regular_geometry']['state_sha256']!=PARENTS['regular'] or ng['input_addresses']['finite_archive']!=PARENTS['finite']:
        raise ValueError('Unmatched power sites')
    with np.load(o.finite,allow_pickle=False) as z:c=z['centers']
    with np.load(o.regular,allow_pickle=False) as z:
        if str(z['finite_parent_sha256'])!=PARENTS['finite']:raise ValueError('Regular weights belong to another body')
        q=z['squared_radii']
    fr=sh.Frames(o.cloud);tau=Q(ng['whole_entropic_analytic_skin']['tau'])
    i=float(Q(row['protected_true_width']));w=float(Q(row['shoulder_width']))
    trueD=true_chord_lower(o.cloud,row)
    # Use the same protected stations as the already returned narrower physical shoulder.
    ns=72;nu=11;stations=(np.arange(ns)+.271)*fr.L/ns;rel=(np.arange(nu)+.5)/nu
    us=np.unique(np.r_[-w,-(i+(w-i)*rel),np.linspace(-i,i,7),i+(w-i)*rel,w])
    s,u=[arr.ravel() for arr in np.meshgrid(stations,us,indexing='ij')]
    result=dict(wider_existence=identity,profiles=[],true_protected_Dlower=str(trueD))
    def save():
        result['science_ns']=time.perf_counter_ns()-beg;write(out/'return.json',result)
    save();print('WIDER_RULING_TRANSFER '+json.dumps(identity),flush=True)
    for name,cls in [('quintic',sh.Graft),('flat_to_all_orders',Flat)]:
        soft=sh.Soft(c,q,float(tau));G=cls(fr,soft,i,w,0.)
        Y=G.shape(s,u);j=int(np.argmax(Y['kmax']));filename='wide_'+name+'.npz'
        np.savez_compressed(out/filename,**Y)
        info=dict(profile=name,width=w,protected_width=i,ns=ns,nu_per_side=nu,state_filename=filename,
            state_sha256=sh.sha(out/filename),sampled_max_principal_abs=float(Y['kmax'][j]),
            sampled_local_radius_over_true_Dlower=float(1/(float(trueD)*Y['kmax'][j])),
            peak_label=[float(s[j]),float(u[j])],peak_index=j,minimum_area=float(Y['area'].min()),
            max_true_column_height=float(abs(Y['z']).max()),zero_rms=float(np.sqrt(np.mean(Y['fullzero']**2))),
            max_dual_residual=soft.maxres,max_dual_gap=soft.maxgap,
            fixed_seams=fixed_rim_bounds(Y,i,w,trueD))
        if name=='quintic':
            info['profile_bias']=0.
            info['normal_ray_bound']=sh.whole_rays(row,nl,o.cloud,tau,0.,float(Y['entropy_gradient_dot_graft_normal'].min()))
            qr=dict(source_graft_sha256=identity['derived_graft'],rows=[info])
            result['quintic_shoulder_return_sha256']=write(out/'derived_wide_quintic_shoulder.json',qr)
        result['profiles'].append(info);save()
        print('WIDER_TRUE_SHOULDER_PROFILE '+json.dumps(info,allow_nan=False),flush=True)
    result['scope']='Exact intrinsic ribbon and wider closed C2 existence. Both profile curvature tables use the returned-cloud spline and floating entropy evaluation. The flat profile has zero seam jets at every order; it has no directed whole curvature, reach, or Killing certificate. No old shoulder was recomputed.'
    save();print('TRANSFERRED_WIDE_SHOULDER_RETURN '+json.dumps(result,sort_keys=True),flush=True)


if __name__=='__main__':main()
