"""Read the true spatial volume, the two independent shape rows and the complete physical sphere on named grids."""
import numpy as np
from r885_complete_named_scientific_operands import aid
from r930_registered_cartesian_surface_and_full_orbit import grids,metric,covariance
from r930_complete_marked_whole_sphere_and_contacts import snapshot as original_snapshot
from r935_signed_physical_area_and_complete_closed_spatial_six import Area
from r933_two_positive_area_inverses_and_physical_pullback import metric_rows


def normed(a):
    a=np.asarray(a,dtype=float)
    return a.ravel()/np.sqrt(a.size)


class GeometryInput:
    def __init__(self,W):
        self.W=W;self.book=W.book
        # The original radius/D/held bounds use .07*sum|q|. Add precisely
        # the sup norm of the separately supported displacement.
        self.q=np.r_[W.q,abs(W.amplitude())/.07]
    def tag(self):return self.W.tag()+['R935-complete-geometric-radius',float(self.W.amplitude())]
    def original(self,*args):return self.W.original(*args)
    def orbit(self,*args):return self.W.orbit(*args)


def snapshot(W,y,p,beta,order):return original_snapshot(GeometryInput(W),y,p,beta,order)


class Observations:
    def __init__(self,book,level,independent):
        self.book=book;self.independent=independent
        self.order,count=level['ind' if independent else 'work']
        self.y,self.p,self.wy,self.wp=grids(self.order,count,independent)
        self.id=[self.order,count,independent,aid(self.y),aid(self.p)]

    def measure_volume(self,W):
        key=[W.spatial.tag()[:3],W.rule,self.id]
        def read():
            Y=W.raw(self.y[:,None],self.p[None,:])
            mu=np.linalg.norm(np.cross(Y[...,1,:],Y[...,2,:]),axis=-1)
            from r933_positive_fourier_density_and_both_marginals import Field
            data=W.density_data();fit=Field(data['cuts'],data['parts'])
            nu=fit.value(self.y[:,None],self.p[None,:])
            weights=self.wy[:,None]*self.wp[None,:]/(2*np.pi)
            a=float(np.sum(weights*mu));b=float(np.sum(weights*nu))
            # Both grids observe exactly the same canonical shooting root and M.
            # This integral uses independently changed radial/azimuth nodes.
            canon=W.root()
            rule=[self.order+1,len(self.p)+8,.375 if self.independent else .125]
            check=Area(W.input,W.zero,*rule)
            physical=check.at(W.amplitude())
            unprojected=check.at(0.)
            return dict(mu=mu,nu=nu,unprojected=unprojected,canonical=canon,
                        independent_physical=physical,independent_area_rule=rule,
                        actual_quadrature_area=a,surrogate_quadrature_area=b,
                        actual_minus_surrogate_quadrature=a-b,exact_surrogate_integral=float(
                            fit.column[fit.m].real))
        return self.book.unit('R935_entire_raw_spatial_volume_and_two_areas_on_this_grid',key,read)

    def read(self,W,P):
        key=[W.tag(),self.id,list(P)]
        def read():
            target=W.reference(self.y)
            gf=target['G'][:,None];ff=target['F'][:,None];mf=target['m'][:,None]
            cur=self.measure_volume(W);ref=self.measure_volume(W.frozen) if W.frozen is not None else cur
            area_rows=np.array([cur['actual_quadrature_area']-ref['actual_quadrature_area'],
                cur['exact_surrogate_integral']-ref['exact_surrogate_integral']])/ref['exact_surrogate_integral']
            external=np.array([cur['independent_physical']['difference'],cur['unprojected']['difference'],
                cur['independent_physical']['slope'],W.amplitude(),cur['canonical']['quadrature_result']['difference']])
            signed=[];gram=[];scaled=[];eig=[];fields=[];actual=[];surr=[];maps=[];ext=[];hard=[];bodies=[];debits=[]
            for beta in P:
                moving=W.orbit(self.y[:,None],self.p[None,:],beta);Z=moving['six']
                d=metric_rows(Z,gf,ff,mf)
                s=d['rows'][...,2];ratio=moving['physical_to_registered_density']
                m=W.mass().row(self.y)[:,None]
                prescribed=np.log(m/mf)+np.log(ratio)
                signed.append(d['rows']);gram.append(d['true_gram']);eig.append(d['eigenvalue_minus_one'])
                fields.append(Z);actual.append(ratio);surr.append(prescribed);maps.append(moving['jacobian'])
                normalized,direct_eig=covariance(metric(Z),target['M'][:,None,:,:])
                scaled.append(normalized)
                debits.append([float(np.max(abs(s-prescribed))),
                    float(np.max(abs(direct_eig-d['eigenvalue_minus_one']))),moving['hard_roundoff'],
                    moving['radial_inverse_gap'],moving['angular_inverse_gap'],moving['finite_area_identity_debit']])
                body=snapshot(W,self.y,self.p,beta,self.order)
                gap=[z['squared_clearance']/body['tested_radius']**2 for z in body['finite_ball_witnesses']]
                ext.append(np.r_[np.minimum(gap,0.),max(body['curvature_times_budget']-1.,0.),
                    max(.30*body['diameter_continuous_upper']-body['held_motion_continuous_lower'],0.),
                    max(.20*body['diameter_continuous_upper']-body['grip_diameter'],0.),
                    [np.max(abs(z)) for z in body['hard_gram']]])
                hard.append(body['all_four_actual_seam_differences'])
                bodies.append(dict(chi=body['chi'],curvature=body['curvature_times_budget'],
                    signed=body['finite_ball_witnesses'],physical_antipodal_pl_lower=body['finite_antipodal_image_enclosure'],
                    D=body['diameter_continuous_upper'],held=body['held_motion_continuous_lower'],
                    grip=body['grip_diameter'],tau=body['tested_radius']))
            signed,gram,scaled,eig,fields,actual,surr,maps,ext,hard,debits=map(np.asarray,
                (signed,gram,scaled,eig,fields,actual,surr,maps,ext,hard,debits))
            solve=np.r_[normed(signed),normed(scaled),normed(area_rows),normed(external[:1]),normed(ext),normed(hard)]
            blocks=[external,solve,gram,scaled,eig,fields,actual,surr,maps,ext,hard,debits]
            if not all(np.isfinite(v).all() for v in blocks):
                raise ArithmeticError('nonfinite physical two-cap observation')
            return dict(rows=solve,shape_area_rows=signed,whole_three=scaled,physical=ext,hard_six=hard,
                phase_six=fields,raw_three=gram,eigen=eig,actual_density_ratio=actual,area_rows=area_rows,projection=external,
                predicted_log_area=surr,jacobian=maps,identity_debits=debits,source=cur,target_volume=ref,
                target=target['M'],shell=bodies,eta=float(np.max(abs(eig))),
                peak_physical=float(np.max(abs(ext))),peak_seam=float(np.max(abs(hard))),
                mean_square_merit=float(np.linalg.norm(solve)),density=W.prepared().receipt)
        return self.book.unit('R935_complete_same_candidate_fixed_metric_and_doubly_ordered_full_shell',key,read)
