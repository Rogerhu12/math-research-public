"""Use the finite-amplitude four-moment slope solution as the first shoulder of the complete fixed-g R938 shell."""
import argparse
import hashlib
import sys
from pathlib import Path
import numpy as np
from r851_native_paid_book import aid,plain,save_json
from r938_registered_whole_meridian_from_three_tangent_moments import certificate_window
from r938_joint_saturated_meridian_fields_on_the_complete_r931_world import (
    Candidate as BaseCandidate,World as BaseWorld,actual,reference,angle_row as planar_row,S,P,LABELS)
from r938_two_active_fields_and_the_exact_meridian_moment_jacobian import BOUND
from r938_eight_spatial_columns_of_the_finite_slope_four_moment_solution import SlopeMeridian
import r938_take_two_field_steps_on_the_entire_registered_shell as full

VERSION='R938-four-exact-moments-with-genuine-positive-nonplanar-slope-on-complete-shell-v1'
START=np.array([.12,-.08,.035,.015,.023,-.009,.011,.006])


def row(angle,window,q):
    if abs(angle-np.pi/2)>=.055:
        return planar_row(angle,window,np.zeros(8))
    base=actual(angle,window)
    data=SlopeMeridian(base,q)
    out=np.zeros((len(S),3,9))
    for i in np.flatnonzero((S>base.s0)&(S<base.s1)):
        pos,_,dp,_,_=data.sample(S[i])
        out[i,:,0]=pos-reference(base,S[i]);out[i,:,1:]=dp
    if not np.all(np.isfinite(out)):raise ArithmeticError('nonfinite complete meridian samples')
    return out


class World(BaseWorld):
    def __init__(self,prepared):
        # The fixed chart, true shared clock and stationary data are exactly the same as in R938.
        self.__dict__.update(vars(prepared));self.last=None
    def atlas(self,q):
        key=aid(q)
        if self.last is None or self.last[0]!=key:
            values=[]
            for p in P:
                a=float(np.pi/2+p);has_fields=abs(a-np.pi/2)<.055
                version=VERSION if has_fields else 'R938-registered-spline-35x31-tangent-moment-fields-v1'
                local=[version,self.cover_identity,a,aid(S),key if has_fields else 'fixed-transition']
                kind=('R938_four_moment_matched_slice_and_eight_exactly_differentiated_shape_controls'
                      if has_fields else 'R938_registered_true_samples_and_eight_implicit_columns_at_one_angle')
                values.append(self.book.unit(kind,local,lambda a=a:row(a,self.window,q)))
            self.last=(key,np.stack(values,axis=1))
        return self.last[1]
    def material(self,*args,**kwargs):
        value=super().material(*args,**kwargs)
        value['R938_meridian_family']=VERSION
        return value


class Candidate(BaseCandidate):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.world=World(self.world);self.port_id=[VERSION,self.port_id,START.tolist()]
    def pack(self,q,old_a,old_b):
        z=super().pack(q,old_a,old_b)
        z[self.endpoint_column-8:self.endpoint_column]=START
        return z
    def exact_known_pairs(self,q,insertion):
        data=super().exact_known_pairs(q,insertion)
        data.update(family=VERSION,original_seed_has_nonzero_transverse_slope=True,
                    same_meridian_verified_for_the_analytic_full_sector_only=True,
                    finite_spline_all_ordered_pairs_and_other_angles_are_separately_measured=True)
        return data


def directional(certificate):
    window=certificate_window(certificate)
    vec=np.array([1.,-2.,.5,1.5,-1.,2.,2.,-.5]);vec/=np.linalg.norm(vec)
    h=2.e-5
    if np.any(np.abs(START)+h>BOUND):raise ValueError('direction probe touches a coefficient bound')
    output=[]
    for p in (.009,-.034):
        angle=float(np.pi/2+p);base=actual(angle,window)
        center,plus,minus=[SlopeMeridian(base,x) for x in (START,START+h*vec,START-h*vec)]
        for s in base.s0+np.array([.21,.47,.72])*(base.s1-base.s0):
            _,_,dp,dt,k=center.sample(s)
            P,T,_,_,_=plus.sample(s);M,U,_,_,_=minus.sample(s)
            observed=np.r_[P-M,T-U]/(2*h);exact=np.r_[dp@vec,dt@vec]
            norm=np.linalg.norm(observed-exact)
            output.append(dict(angle=angle,s=float(s),absolute_debit=float(norm),
                 relative_debit=float(norm/max(1.e-10,np.linalg.norm(observed),np.linalg.norm(exact))),
                 signed_slope=center.amp,spectral_lower=center.lower,positive_density_reserve=center.reserve,
                 four_moment_debit=center.debit,observed_meridian_curvature=float(k)))
    save_json(full.RESULT/'four-moment-anchor-and-signed-derivative.json',output)
    if any((not np.isfinite([v['absolute_debit'],v['relative_debit'],v['signed_slope'],v['positive_density_reserve']]).all()
            or v['signed_slope']==0. or v['relative_debit']>4.e-4 and v['absolute_debit']>1.e-8) for v in output):
        raise ArithmeticError('true signed finite-amplitude moment columns failed the material-label check')


def main():
    sys.set_int_max_str_digits(1000000)
    p=argparse.ArgumentParser()
    for name in ('request','config','certificate'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();req=full.read(a.request)
    if hashlib.sha256(a.certificate.read_bytes()).hexdigest()!=full.COVER_SHA:raise ValueError('different official complete cover')
    if hashlib.sha256(a.config.read_bytes()).hexdigest()!=req['source_sha256'][str(a.config)]:raise ValueError('different full-shell budget')
    cert=full.read(a.certificate);full.RESULT.mkdir(exist_ok=True)
    directional(cert)
    # The same signed step and four independent qualifications act on the new registered world.
    full.VERSION=VERSION;full.Candidate=Candidate
    full.solve(req,full.read(a.config),cert)


if __name__=='__main__':main()
