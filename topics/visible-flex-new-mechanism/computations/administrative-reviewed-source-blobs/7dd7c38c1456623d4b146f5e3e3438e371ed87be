"""Full-sphere quadrature, mixtures of proper tangent rotations and a common time-dependent Cartesian solution of the multiplier targets."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import FullWeights
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key
from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import fixed_connection,symmetric_pull
from r940_rotated_differentials_positive_scalar_integrating_factors_and_curvature_windows import (
    polar_data,rotated_data,factors,targets)
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


@measured('B0_positive_Gauss_radial_and_periodic_quadrature_for_all_six_original_material_charts')
def quadrature(nradius,nangle,phase):
    x,w=np.polynomial.legendre.leggauss(nradius);p=2.*np.pi*(np.arange(nangle)+phase)/nangle
    patches={'lower-flat':(0.,.10,.22,.32),'lower':(0.,.3,.72,1.),'tube':(0.,1.5,3.6,4.6,4.8,6.5),
             'upper':(0.,.28,.73,1.),'upper-flat':(1.13,1.16),'upper-disk':(0.,.16,.35,.8,1.13)}
    labels=[];weights=[]
    for name,cuts in patches.items():
        for a,b in zip(cuts,cuts[1:]):
            for u,v in zip(.5*(a+b+(b-a)*x),.5*(b-a)*w,strict=True):
                labels.extend(key((name,float(u),float(z))) for z in p);weights.extend([v*2.*np.pi/nangle]*nangle)
    return labels,np.asarray(weights,float)


def combine_rotation(first,second,fraction):
    if fraction==0.:return first['R'],first['dR'],float(first['smallest_singular'])
    if fraction==1.:return second['R'],second['dR'],float(second['smallest_singular'])
    if not (0.<fraction<1.) or abs(2.*fraction-1.)<.02:raise ValueError('a nonsingular uniform rotation mixture is required')
    A=(1.-fraction)*first['R']+fraction*second['R']
    Ak=(1.-fraction)*first['dR']+fraction*second['dR']
    U,s,vt=np.linalg.svd(A);R=U@vt
    if np.any(np.linalg.det(R)<=0.) or np.any(s[:,-1]<.95*abs(2.*fraction-1.)):raise ArithmeticError('rotation mixture lost its lower singular bound')
    raw=U.swapaxes(1,2)[:,None]@Ak@vt.swapaxes(1,2)[:,None]
    omega=(raw-raw.swapaxes(2,3))/(s[:,:,None]+s[:,None,:])[:,None]
    return R,U[:,None]@omega@vt[:,None],float(np.min(s[:,-1]))


class Projection:
    def __init__(self,x,S,weights,D,degree=3):
        self.x=x;self.S=S;self.D=D;self.h=x[:,1:3]@x[:,1:3].swapaxes(1,2)
        self.G=fixed_connection(x,self.h);self.L=np.linalg.inv(np.linalg.cholesky(self.h));self.W=symmetric_pull(self.L)
        axes=np.array(((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)),float)/np.sqrt(3.)
        self.scalar=FullWeights(axes,1.5,2,1,D).field(S)
        self.model=FullWeights(axes,1.85,degree,3,D);self.K=self.model.field(S)
        self.area=weights*np.linalg.norm(np.cross(x[:,1],x[:,2]),axis=1)
        if min(self.area)<=0.:raise ValueError('positive native quadrature Jacobians required')
        self.w=self.area/self.area.sum()

    @measured('B0_true_parent_and_wide_differentials_at_one_physical_clock_and_the_three_scalar_multiplier_proposals')
    def level(self,stable,wide,t,fractions,eta):
        if t<=0.:raise ValueError('the exactly fixed initial condition has no fit row')
        first=polar_data(self.x,stable);second=polar_data(self.x,wide);rows={}
        for fraction in fractions:
            R,dR,low=combine_rotation(first,second,fraction)
            world=rotated_data(self.x,R,dR)
            vals,report=factors(world,self.scalar,self.area,.1*self.D,eta)
            rows[fraction]=({key:targets(world,self.scalar,v) for key,v in vals},
                         dict(polar_singular_measure=low,scalar_fit=report))
        return rows

    @measured('B0_shared_space_time_spatial_coefficients_fitting_both_tangents_all_three_Hessians_and_real_distributed_data')
    def fit(self,records,second_weight=.035):
        n=self.model.count;M=np.zeros((n,n));b=np.zeros((n,3))
        for t,y,goal in records:
            T,H=goal;dt=T-y[:,1:3];dd=H-y[:,3:]-self.G@dt
            K=self.model.at_time(self.K,t);J=self.L@K[:,1:3];JJ=self.W@(K[:,3:]-self.G@K[:,1:3])
            for mat,res,fac in ((J,self.L@dt,1.),(JJ,self.W@dd,second_weight*self.D)):
                wt=fac*np.sqrt(self.w/len(records));A=(mat*wt[:,None,None]).reshape(-1,n)
                target=(res*wt[:,None,None]).reshape(-1,3);M+=A.T@A;b+=A.T@target
        scale=np.maximum(np.sqrt(np.diag(M)),.006);C=M/scale[:,None]/scale[None,:]
        factor=cho_factor(C+.018**2*np.eye(n),lower=True)
        q=cho_solve(factor,b/scale[:,None])/scale[:,None]
        return q,scale
