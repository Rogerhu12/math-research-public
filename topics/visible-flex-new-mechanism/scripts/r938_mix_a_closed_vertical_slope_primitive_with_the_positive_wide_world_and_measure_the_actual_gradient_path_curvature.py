"""Measure the actual endpoint-closed support and restrict its continuation to positive horizontal sections."""
import numpy as np
import r938_build_an_entire_wide_support_from_positive_horizontal_curvature_controls_and_the_original_donor_jets as green
import r938_develop_one_wide_surface_from_a_horizontal_support_under_both_principal_curvature_cones_and_intermediate_rim_distances as spatial

class Mixed:
    def __init__(self,base,c,other,factor):
        self.base=base;self.coe=base.coefficients(c);self.other=other;self.factor=float(factor)
        self.lo=base.lo;self.hi=base.hi;self.span=base.span;self.mfull=np.arange(max(len(base.mfull),len(other.m)))
    def radial_coefficients(self,z,d):
        z=np.asarray(z)
        A=self.base.b((z-self.lo.z)/self.span,d)@self.coe/self.span**d
        B=self.other.coefficients_at(z)[d]
        a=np.pad(A,((0,0),(0,len(self.mfull)-A.shape[1])))
        b=np.pad(B,((0,0),(0,len(self.mfull)-B.shape[1])))
        return (1-self.factor)*a+self.factor*b
    def field(self,z,phi,c=None,paired=False):
        x=[self.radial_coefficients(z,j) for j in range(3)]
        W=[green.waves(self.mfull,phi,j) for j in range(3)]
        if paired:return np.array([np.einsum('im,mi->i',x[d],W[j]).real for d,j in spatial.jets])
        return np.array([(x[d]@W[j]).real for d,j in spatial.jets])

def ray_motion(H,z,phi,r):
    h,p,k,dd,b,t=H;rho=h+t;aa=np.hypot(1.,p)
    q=p/aa;rate=dd/aa**3;angular=b/aa**3
    k22=rate-aa**3*angular**2/np.maximum(rho,1e-9)
    curvature,world,_=spatial.measures(H,phi,z,r)
    p95=np.quantile(abs(k22),.99);I=np.argmax(abs(k22));iz,iu=np.unravel_index(I,q.shape)
    return dict(**curvature,normalized_rate=float(abs(rate).max()),angular_normal_slope=float(abs(angular).max()),
                maximum_signed_gradient_rate=float(abs(k22).max()),gradient_rate_99=float(p95),gradient_peak=[float(z[iz]),float(phi[iu])]),world

def select(base,c,other,hard,L,r):
    z=np.unique(np.r_[base.zgrid(4,.12),other.z,(other.z[:-1]+other.z[1:])/2])
    u=2*np.pi*(np.arange(173)+.183)/173
    H0=base.field(z,u,c);P=other.table(z,u);a=H0[0]+H0[5];b=P[0]+P[5];pos=(b<a-1e-9)
    if a.min()<=0:raise ValueError('The archived base fails its positive radius on the new grid')
    ro0=min(.21,.60*a.min());ub=min(1.,float(((a-ro0)/np.maximum(a-b,1e-12))[pos].min())) if np.any(pos) else 1.
    if ub<1:ub*=.94
    indices=[np.argmin(abs(z-(base.lo.z+f*base.span))) for f in [.14,.28,.43,.58,.72,.87]]
    best=None;log=[]
    for ratio in (.33,.68,1.):
        y=ub*ratio;H=(1-y)*H0+y*P;g,X=ray_motion(H,z,u,r)
        g['chain'],_=spatial.stack([hard[0],*[X[ix] for ix in indices],hard[1]],indices)
        score=np.log1p(r*g['k'])+4*max(0.,g['radius']-5*r)+2.7*max(0.,L-g['chain'])
        g.update(factor=y,score=score);log.append(g)
        if best is None or score<best[0]:best=(score,y)
    return best,log,dict(unmixed_slope_support=ray_motion(P,z,u,r)[0],base_curvature=ray_motion(H0,z,u,r)[0],
                         minimum_requested_section_radius=ro0,factor_bound=ub)
