"""One C4 tensor-product position field on the entire free C disk, including a regular lower pole."""
import numpy as np
from scipy.ndimage import spline_filter1d
from r940c_polynomial_planar_collar_and_complete_material_disk_coordinates import (
    HARD,DEPTH,TOTAL,BAND,cardinal,disk_coordinate,physical_labels,ramp)
from r940c_material_disk_maps_and_smooth_local_spatial_normal_shifts import disk_jet,physical_chart
from r940c_one_meridian_coordinate_and_two_spherical_mass_maps_on_the_disk import compose
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import times,dotjets
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import reference
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def axis_rules(z,n):
    q=n*z;j=np.floor(q).astype(int);x=q-j
    powers=np.stack([x**k for k in range(6)],axis=1);A=cardinal()[0]
    P=powers@A;D=n*(powers[:,:5]@(np.arange(1,6)[:,None]*A[1:]))
    H=n*n*(powers[:,:4]@((np.arange(2,6)*np.arange(1,5))[:,None]*A[2:]))
    return j[:,None]+(n+4)+np.arange(-2,4),[P,D,H]


def scalar_jet(z,f,fp,fpp):
    a=z*fp[:,None];a[:,0]=f
    for idx,i,j in ((3,1,1),(4,1,2),(5,2,2)):a[:,idx]+=fpp*z[:,i]*z[:,j]
    return a


def plane_baseline(z):
    s=dotjets(z,z);v=s[:,0]
    f=(TOTAL+HARD)*(15-10*v+3*v*v)/8-TOTAL
    wrap=scalar_jet(s,f,(TOTAL+HARD)*(-10+6*v)/8,np.full(len(s),6*(TOTAL+HARD)/8))
    xy=times(wrap,z);out=np.zeros((len(z),6,3));out[:,:,:2]=xy;out[:,0,2]=DEPTH
    return out


def cutoff(z):
    s=dotjets(z,z);p,d,dd=ramp(-s[:,0],-(1-BAND/4)**2,-(1-BAND)**2)
    return scalar_jet(s,p,-d,dd)


def xy_jet(z):
    Y=np.zeros((len(z),6,2));Y[:,0]=z;Y[:,1,0]=1.;Y[:,2,1]=1.
    return Y


def product_weights(u,v):
    val=u[0][:,:,None]*v[0][:,None,:]
    return (val,u[1][:,:,None]*v[0][:,None,:],u[0][:,:,None]*v[1][:,None,:],
            u[2][:,:,None]*v[0][:,None,:],u[1][:,:,None]*v[1][:,None,:],u[0][:,:,None]*v[2][:,None,:])


class Body:
    def __init__(self,n,coeff):
        self.n=int(n);self.coeff=np.asarray(coeff)
        if self.coeff.shape!=(2*self.n+9,2*self.n+9,3) or not np.isfinite(self.coeff).all():
            raise ValueError('incomplete Cartesian disk coefficients')
    def cartesian(self,z):
        if len(z)>1800:return np.concatenate([self.cartesian(z[i:i+1800]) for i in range(0,len(z),1800)])
        U=xy_jet(z);raw=plane_baseline(U);w=cutoff(U);active=np.sum(z*z,axis=1)<(1-BAND/4)**2
        if not np.any(active):return raw
        zz=z[active];i,u=axis_rules(zz[:,0],self.n);j,v=axis_rules(zz[:,1],self.n)
        controls=self.coeff[i[:,:,None],j[:,None,:]]
        S=np.stack([np.einsum('nij,nijc->nc',W,controls,optimize=True) for W in product_weights(u,v)],axis=1)
        raw[active]+=times(w[active],S)
        return raw
    def six(self,k,t,p):
        active=t>HARD if k=='upper-flat' else np.ones(len(t),dtype=bool)
        out=reference(k,t,p) if k=='upper-flat' else np.zeros((len(t),6,3))
        if k=='upper-flat':
            marked=t<=.305
            if np.any(marked):
                from r935_shallow_stationary_relief_for_reach_one_tenth import polar
                from r912_displaced_circular_meridian_and_folded_sheet import TOP
                m=polar(t[marked],p[marked],1)['six'].copy()
                m[:,0,2]+=DEPTH-TOP;m[:,[1,4]]*=-1
                out[marked]=m
        if np.any(active):
            u,ut,utt=disk_coordinate(k,t[active]);W=disk_jet(u,p[active]);Y=self.cartesian(W[:,0])
            out[active]=physical_chart(compose(Y,W[:,:,0],W[:,:,1]),ut,utt)
        return out
    @classmethod
    @measured('C_interpolate_the_returned_complete_physical_position_at_the_actual_Cartesian_disk_nodes')
    def sample(cls,world,n):
        a=np.arange(-n-4,n+5)/n;i,j=np.meshgrid(a,a,indexing='ij');z=np.column_stack((i.ravel(),j.ravel()))
        r=np.linalg.norm(z,axis=1);p=np.arctan2(z[:,1],z[:,0]);Y=np.zeros((len(z),3))
        ids=np.flatnonzero(r<1.-BAND/8)
        for k,idx,t in physical_labels(r[ids]):
            for start in range(0,len(t),2200):
                s=slice(start,start+2200);row=ids[idx[s]];v=world.six(k,t[s],p[row])[:,0]
                Y[row]=v-plane_baseline(xy_jet(z[row]))[:,0]
        C=Y.reshape(len(a),len(a),3)
        for dim in range(2):C=spline_filter1d(C,order=5,axis=dim,mode='mirror')
        return cls(n,C)

    def plus(self,n,delta):
        n=int(n);q=np.asarray(delta)
        if self.n%n or self.n//n & (self.n//n-1):raise ValueError('the proposed space is not a dyadic ancestor')
        while n<self.n:
            q=refine(q,n);n*=2
        return Body(self.n,self.coeff+q)


def refine(c,n):
    # The two centered cardinal quintic refinement masks are exact rationals.
    from math import comb
    a=np.arange(-n-4,n+5);m=2*n
    out=c
    for axis in range(2):
        data=np.swapaxes(out,0,axis);v=np.zeros((2*m+9,)+data.shape[1:])
        for j in range(-3,4):
            i=2*a+j+m+4;keep=(i>=0)&(i<len(v))
            v[i[keep]]+=(comb(6,j+3)/32)*data[keep]
        out=np.swapaxes(v,0,axis)
    return out
