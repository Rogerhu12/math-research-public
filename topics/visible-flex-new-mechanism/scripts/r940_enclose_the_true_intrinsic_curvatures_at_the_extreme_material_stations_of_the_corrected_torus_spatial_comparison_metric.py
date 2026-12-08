"""Measure the full two-dimensional intrinsic curvature of the spatially positive physical torus target and enclose the extremal stations."""
from pathlib import Path
import json
import numpy as np
from target_curvature import TargetCurvature
from forward_bounds import I,Map,Spline,differences,exp_small,isum,normlast
from canonical_joint_normal import material,report


ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
TERMS=(((0,0,1),),((1,0,1),(0,1,1)),((2,0,1),(0,2,1)),
       ((3,0,1),(1,1,2),(0,3,1)),((4,0,1),(1,2,1),(2,1,1),(0,4,1)),((5,0,1),(2,2,2),(0,5,1)))


def multiply(a,b):return [isum(a[i]*b[j]*w for i,j,w in row) for row in TERMS]
def add(*a):return [isum(x[i] for x in a) for i in range(6)]
def times(a,v):return [b*v for b in a]


def exponent(a):
    base=a[0];power=0
    while np.max(base.mag())>.20:
        base=base/2;power+=1
    # The exponential scalar series has the same remainder for every column.
    val=I(np.ones_like(base.l));term=val
    for j in range(1,23):term=term*base/j;val=val+term
    val=val.expand(2*I(term.mag())*I(base.mag())/23)
    for _ in range(power):val=val.sq()
    return [val,val*a[1],val*a[2],val*(a[3]+a[1].sq()),val*(a[4]+a[1]*a[2]),val*(a[5]+a[2].sq())]


class IntrinsicTarget:
    def __init__(self,shape,frame,C):
        c=np.concatenate([frame,C],axis=-1).reshape(*shape,6);self.parts=[]
        for a,b in ORD:
            d=I(c)
            for axis,count in enumerate((a,b)):
                for _ in range(count):d=differences(d,axis)
            self.parts.append(Spline(d,(5-a,5-b)))

    def metric(self,x,rad=0.):
        fields=[b.at(I(x)).expand(I(rad)*(I(np.max(b.first[0].mag(),axis=(0,1)))+I(np.max(b.first[1].mag(),axis=(0,1))))) for b in self.parts]
        A,V,C,g,h,j=[[v[:,i] for v in fields] for i in range(6)]
        A=exponent(A);C=exponent(C)
        a=multiply(multiply(A,A),g)
        b=add(multiply(multiply(A,V),g),multiply(multiply(A,C),h))
        c=add(multiply(multiply(V,V),g),times(multiply(multiply(V,C),h),2.),multiply(multiply(C,C),j))
        return a,b,c

    def curvature(self,x):
        a,b,c=self.metric(x);det=a[0]*c[0]-b[0].sq()
        q11=(a[1]/2,b[1]-a[2]/2);q12=(a[2]/2,c[1]/2);q22=(b[2]-c[1]/2,c[2]/2)
        def gamma(u,v):return (c[0]*u[0]*v[0]-b[0]*(u[0]*v[1]+u[1]*v[0])+a[0]*u[1]*v[1])/det
        return (b[4]-(a[5]+c[3])/2+gamma(q12,q12)-gamma(q11,q22))/det


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    b=np.load(p/'complete-sparse-cartesian-torus-stations-and-shared-positive-tensor.npz')
    r=dict(np.load(p/'forward-coordinates-and-all-composed-physical-endpoint-fields-0.npz'))
    m=Map(r);d=m.at(r['witness_raw_points']);low=float(normlast(d[0]-d[1]).l)
    # This is a lower diameter bound, since the two physical points actually belong to the surface.
    cap=float(b['cap']);shape=tuple(b['target_shape']);fields=b['target'];frame=b['frame']
    grid=material((115,131),.417);s=TargetCurvature(grid,shape,frame)
    g=s.jets(fields);K=s.evaluate(fields);rho=np.sqrt(g[:,0,0]*g[:,0,2]-g[:,0,1]**2)
    ids=np.unique(np.r_[np.argsort(K)[:8],np.argsort(K)[-8:]]);X=grid[ids]
    oracle=IntrinsicTarget(shape,frame,fields);ans=oracle.curvature(X)
    if np.any(K[ids]<ans.l-2e-8) or np.any(K[ids]>ans.h+2e-8):raise ArithmeticError('independent intrinsic curvature formula mismatch')
    rmin=I(low)/10
    signed=np.maximum(ans.l,-ans.h);necessary=(rmin.sq()*I(signed)).l
    peak=int(np.argmax(necessary))
    row=dict(target_shape=shape,minimum_initial_diameter=low,radius_lower=float(rmin.l),
             reported_working_cap=cap,physical_sampling=[len(b['times']),len(b['sites'])],
             target_peak_measured=.4276982970865306,curvature_range=[float(K.min()),float(K.max())],
             area_quadrature=float(np.mean(rho)),positive_gauss_quadrature=float(np.mean(rho*np.maximum(0.,K))),
             signed_gauss_quadrature=float(np.mean(rho*K)),directed_material=X[peak],
             directed_curvature=[float(ans.l[peak]),float(ans.h[peak])],
             curvature_times_min_radius_squared_lower=float(necessary[peak]),exact_target_excluded=bool(necessary[peak]>1))
    np.savez_compressed(out/'actual-two-dimensional-positive-tensor-curvature-extrema-and-source-sites.npz',
                        sites=X,lower=ans.l,upper=ans.h,reference_radius_lower=rmin.l)
    report(out,'intrinsic-curvature-of-the-positive-spatial-target-of-the-actual-corrected-torus.json',row)
    print('exact-target focal gate at a directed true material station',row,flush=True)


if __name__=='__main__':main()
