"""Compare the true negative-shoulder endpoint and geodesic tangent at two original labels."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import arb,ctx
import r938_test_tilted_material_geodesics_between_the_two_registered_spindle_rims_at_exact_angular_offsets as ray

mer=ray.mer
ar=mer.ar
def rat(s):return ar(F(s))


def true_window(theta):
    d=arb.pi()/2-theta
    if d<=rat('.09'):core=ar(1)
    elif d>=rat('.12'):core=ar(0)
    elif d>rat('.09') and d<rat('.12'):
        z=(d-rat('.09'))/rat('.03')
        # One minus the increasing smooth cutoff expit(-1/z+1/(1-z)).
        core=1/(1+(-1/z+1/(1-z)).exp())
    else:core=ar(0).union(ar(1))
    y=theta.sin()
    relief=rat('.12')*y**128+rat('.004')*y**4
    return core+(1-core)*relief


def waist_sums(n):
    width=arb.pi()/(2*n)
    sq=ar(0);ss=ar(0);q0=true_window(ar(0));w0=ar(0)
    for j in range(1,n+1):
        t=j*width;q=true_window(t);w=q*t.sin()
        sq+=q0.union(q);ss+=w0.union(w)
        q0=q;w0=w
    mu=sq/n
    if not mu>0:raise ValueError('The true window lost its positive mean')
    A=rat('.36')+rat('.64')/mu*ss*width
    return mu,A


def true_left(j,count,G,c,p,A,mu):
    zero=ar(0);one=ar(1);R=rat('2.56')/arb.pi();rho=rat('.36');s=rat('.24')
    eps=F(2*j,count)-1;u=abs(ar(eps))*arb.pi()
    if not u<rat('.05'):raise ValueError('Label outside the proven characteristic region')
    sign=1 if eps>=0 else -1
    xmax=u/rho
    # Every theta on the short arc is at most xmax. The background plateau is zero there.
    ymax=xmax.sin();rh=rho+rat('.64')/mu*(rat('.12')*ymax**128+rat('.004')*ymax**4)
    if not rh<rat('.3602'):raise ValueError('Short inlet radius leaves the proven interval')
    theta=(u/rh).union(xmax);sn=theta.sin();cs=theta.cos()
    dens=rho.union(rh)
    gamma=np.array([R*(-A+dens*(1-cs)),-sign*R*dens*sn,zero],dtype=object)
    n0=np.array([-cs,-sign*sn,zero],dtype=object);e0=np.array([sign*sn,-cs,zero],dtype=object)
    ez=np.array([zero,zero,one],dtype=object)
    p_end=R*(rat('.46')*rat('.21')).cosh().union((rat('.46')*s).cosh())
    v=rat('.46')*R*(rat('.46')*rat('.21')).sinh().union((rat('.46')*s).sinh())
    Z=s*((1-(rho*rat('.042'))**2).sqrt().union(one))
    X=gamma+rho*(p_end-R)*n0+Z*ez
    T=rho*v*n0+(1-(rho*v)**2).sqrt()*ez
    oldX,oldF=G;rho_c=c/ar(p)
    difference=(1-rho_c**2).sqrt()*(T-oldF[:,1])+rho_c*(e0-oldF[:,0])
    generator=rat('.000663')
    errX=(mer.norm(X-oldX)+generator*s*s/2).upper()
    errU=(mer.norm(difference)+generator*s).upper()
    if not errU<2:raise ValueError('Insufficient angular control at the true shoulder')
    errT=(2*(errU/2).asin()).upper()
    return errX,errT,dict(true_turning_offset=str(theta),true_radial_clock=str(p_end),true_radial_clock_slope=str(v),
            waist_point=[str(v) for v in gamma],circular_model_position=[str(v) for v in X],
            difference_in_tangents_before_generator_allowance=[str(v) for v in difference])


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());start=time.perf_counter_ns()
    out=args.out;out.mkdir(exist_ok=True,parents=True)
    doc=dict(status='enter',old_periodic_developments=0,old_Clairaut_integrals=0,new_geodesics=0,tests=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        temp=out/'summary.tmp';temp.write_text(json.dumps(doc,allow_nan=False)+'\n');temp.replace(out/'summary.json')
    save()
    try:
        op=cfg['operator'];ctx.prec=op['precision'];files=[]
        for row in cfg['files']:
            f=args.parent/row.get('as_name',row['name']);files.append(f)
            with f.open('rb') as h:
                if f.stat().st_size!=row['bytes'] or hashlib.file_digest(h,'sha256').hexdigest()!=row['sha256']:
                    raise ValueError('Different immutable input: '+row['name'])
        with np.load(files[0],allow_pickle=False) as z:
            u=z['material_u'].copy();raw=mer.asarrays(z['full_shoulder_nine'])
        with np.load(files[1],allow_pickle=False) as z:
            ref=json.loads(str(z['rational_radius_definition']))
        rays=json.loads(files[2].read_bytes());bends=json.loads(files[3].read_bytes());whole=json.loads(files[4].read_bytes())
        hard=whole['true_spindle_six']
        if (hard['labels']!=len(u) or rays['status']!='tilted_rims_compared' or
            not bends['strict_exclusion'] or whole['status']!='complete_two_independent_world_reads'
            or not arb(hard['radius']).contains(ar(F(ref['p1']))) or len(u)!=512):
            raise ValueError('The retained true donor certificate and the measured diagonal differ')
        eps_right_X=arb(hard['exact_donor_minus_saved_euclidean_uppers'][0]).upper()
        eps_right_T=(2*(arb(hard['normalized_frame_operator_upper']).upper()/2).asin()).upper()
        mu,A=waist_sums(op['quarter_cells'])
        doc.update(waist_mean=str(mu),normalized_long_axis_coefficient=str(A),quarter_cells=op['quarter_cells'],
            true_right_position_upper=str(eps_right_X),true_right_tangent_angle_upper=str(eps_right_T));save()
        for b in bends['tests']:
            if not b.get('both_ends_exclude'):continue
            k=b['offset'];w=b['witnesses']['both_ends'];j=w['start']
            if abs(j-256)>4:raise ValueError('No proof for this witness label')
            t=next(h for h in rays['stages'][-1]['offsets'] if h['steps']==k)
            lo,hi=map(F,t['bracket']['positive_bracket']);c=ar(lo).union(ar(hi));c=c if k>0 else -c
            p0=F(ref['p0']);G=mer.boundary(raw[0][j],raw[1][j],raw[2][j])
            dx,da,geo=true_left(j,len(u),G,c,p0,A,mu)
            L=arb(b['length']);split=ar(F.from_float(float(w['split'])))
            win=arb(w['lower']).lower()
            err=dx+eps_right_X+L*(split*da+(1-split)*eps_right_T)
            lower=(win-err).lower()
            doc['tests'].append(dict(offset=k,left=j,right=w['arrival'],measured_lower=str(win),left_position_error=str(dx),
                left_tangent_angle_error=str(da),transfer_cost=str(err.upper()),true_excess_lower=str(lower),
                excludes_exact_hard_geometries=bool(lower>0),geometry=geo));save()
        doc['status']='analytic_endpoints_compared'
        doc['at_least_one_true_exclusion']=any(z['excludes_exact_hard_geometries'] for z in doc['tests']);save()
    except Exception as e:
        doc.update(status='failed',error=repr(e),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
