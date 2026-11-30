"""A hard-collar clamped material flow using both normalized harmonic potentials and the fixed target clock."""
import numpy as np
from scipy.interpolate import BSpline
from r937_saved_harmonic_potential_and_clamped_material_flow import (
    HarmonicDirection,angular,constant,product,reciprocal,add,scale)
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,RIGHT,SPAN,mesh,target


class TargetCoordinates:
    def __init__(self,nodes,order=12):
        self.cuts=np.unique(np.r_[LEFT,nodes,RIGHT])
        self.x,self.w=np.polynomial.legendre.leggauss(order)
        widths=self.integrate(self.cuts[:-1],self.cuts[1:])
        self.sums=np.vstack((np.zeros(2),np.cumsum(widths,axis=0)))
        self.width=float(self.sums[-1,0])
        if self.width<=0 or not np.isfinite(self.sums).all():raise ArithmeticError('invalid target harmonic clock')
    def integrate(self,lo,hi):
        mid=(lo+hi)/2;scale=(hi-lo)/2
        t=(mid[:,None]+scale[:,None]*self.x).ravel()
        z=np.concatenate([np.asarray(target(t[j:j+96],np.zeros(3))) for j in range(0,len(t),96)],axis=1)
        c,m,D=z.reshape(3,len(lo),len(self.x))
        if np.min(m)<=0 or np.min(D)<=0:raise ArithmeticError('invalid original target metric')
        return scale[:,None]*np.column_stack(((m/D)@self.w,c@self.w))
    def read(self,t,theta):
        vals,inverse=np.unique(np.clip(t,LEFT,RIGHT),return_inverse=True)
        i=np.clip(np.searchsorted(self.cuts,vals,side='right')-1,0,len(self.cuts)-2)
        sums=self.sums[i]+self.integrate(self.cuts[i],vals)
        return np.column_stack((sums[inverse,0]/self.width,theta+sums[inverse,1]))


class SmoothPair:
    def __init__(self,radial,theta,functions,degree=5,modes=5):
        # The two unwrapped angular fields are fitted only after the common identity angle is removed.
        x=(radial-LEFT)/SPAN
        knots=np.r_[np.zeros(degree),0.,.02,.055,.13,.25,.40,.56,.72,.86,.95,.982,1.,np.ones(degree)]
        self.spline=BSpline(knots,np.eye(len(knots)-degree-1),degree,extrapolate=False)
        self.m=modes
        R=self.spline(x);P=angular(modes,theta)
        self.ranks=[int(np.linalg.matrix_rank(R)),int(np.linalg.matrix_rank(P))]
        if self.ranks[1]<P.shape[1]:raise ArithmeticError('too few angles for the declared Fourier basis')
        # Integrate the fitting rows over their represented material radial cells. The endpoint widths
        # and close radial breakpoints are not counted as equally sized intervals.
        w=np.sqrt(np.gradient(x))
        augmented=np.vstack((w[:,None]*R,1.e-7*np.eye(R.shape[1])))
        left=np.linalg.pinv(augmented,rcond=1.e-12)[:,:len(x)];right=np.linalg.pinv(P,rcond=1.e-12)
        content=np.asarray(functions,float).reshape(len(x),len(theta),4).copy()
        content[:,:,0]-=x[:,None];content[:,:,2]-=x[:,None]
        content[:,:,1]-=theta[None,:];content[:,:,3]-=theta[None,:]
        self.co=np.einsum('ij,j,jkl,ak->ial',left,w,content,right,optimize=True)
        self.fit_error=np.max(abs(np.einsum('ij,jkl,ak->ial',R,self.co,P)-content),axis=(0,1))
    def jets(self,x,p):
        R=[self.spline(x,nu=i) for i in range(4)]
        P=[angular(self.m,p,i) for i in range(4)]
        derivatives={}
        for i in range(4):
            for j in range(4-i):
                z=np.einsum('nr,rak,na->nk',R[i],self.co,P[j],optimize=True)
                if (i,j)==(0,0):
                    z[:,[0,2]]+=x[:,None];z[:,[1,3]]+=p[:,None]
                elif (i,j)==(1,0):z[:,[0,2]]+=1.
                elif (i,j)==(0,1):z[:,[1,3]]+=1.
                derivatives[i,j]=z
        def jet(k,i=0,j=0):
            val=lambda a,b:derivatives[i+a,j+b][:,k]
            return (val(0,0),np.stack((val(1,0),val(0,1)),axis=-1),
                    np.stack((val(2,0),val(1,1),val(1,1),val(0,2)),axis=-1).reshape(-1,2,2))
        return jet


def sine(field):
    val,grad,hess=field;s=np.sin(val);c=np.cos(val)
    return s,c[:,None]*grad,c[:,None,None]*hess-s[:,None,None]*grad[:,:,None]*grad[:,None,:]


class Alignment:
    """Only the driving vector field is fit. All accepted spectra are measured on the original frozen metric."""
    def __init__(self,physical,chart,M,work,angular_weight=.35):
        self.left,self.right=LEFT,RIGHT;self.span=SPAN
        self.window_source=HarmonicDirection(np.zeros((1,1)),(LEFT,RIGHT),protected=(.0002,.9998),window_ramps=(.015,.015))
        self.angular_weight=float(angular_weight)
        if self.angular_weight<0:raise ValueError('negative angular weight')
        r,z=work['r'],work['theta'];t,p=np.broadcast_arrays(r[:,None],z[None,:]);t=t.ravel();p=p.ravel()
        labels=chart.field(t,p)[0]
        metric=TargetCoordinates(M.nodes)
        desired=metric.read(*labels.T)
        y=(t-LEFT)/SPAN+work['corrections'][:,0]
        alpha=p+work['corrections'][:,1]
        # A single global rotation accounts for the arbitrary common additive constant.
        # Separate rim offsets are retained and reported.
        qlabels=chart.field(*work['points'].T)[0]
        qtarget=metric.read(*qlabels.T);zr=work['measure']@np.exp(1j*(work['angle']-qtarget[:,1]))
        self.phase=float(np.angle(zr)) if abs(zr)>1.e-13*work['measure'].sum() else 0.
        desired[:,1]+=self.phase
        self.pair=SmoothPair(r,z,np.column_stack((y,alpha,desired)))
        rims=[alpha.reshape(len(r),len(z))[j]-desired[:,1].reshape(len(r),len(z))[j] for j in (0,-1)]
        self.info=dict(common_angle_offset=self.phase,raw_normalized_winding=1,
                       distinct_rim_errors=[[float(v.min()),float(v.max())] for v in rims],
                       fit_max_value_errors_at_nodes=self.pair.fit_error.tolist(),observed_radial_angular_ranks=self.pair.ranks,fixed_target_width=metric.width,
                       independent_hard_angle_compatibility_proved=False)
    def evaluate(self,labels):
        x=(labels[:,0]-LEFT)/SPAN;active=(x>self.window_source.lo)&(x<self.window_source.hi)
        n=len(x);v=np.zeros((n,2));d=np.zeros((n,2,2));h=np.zeros((n,2,2,2))
        if not np.any(active):return v,d,h
        x=x[active];p=labels[active,1];j=self.pair.jets(x,p)
        uerr=add(j(0),scale(-1.,j(2)));aerr=sine(add(j(1),scale(-1.,j(3))))
        du=[j(0,1,0),j(0,0,1)];da=[j(1,1,0),j(1,0,1)]
        weight=self.angular_weight
        den=constant(.02**2,x)
        for a,b in zip(du,da,strict=True):
            den=add(den,add(product(a,a),scale(weight,product(b,b))))
        gain=product(scale(-1.,self.window_source.window(x)),reciprocal(den))
        inscale=np.array([1./SPAN,1.])
        for k,(a,b) in enumerate(zip(du,da,strict=True)):
            z,g,H=product(gain,add(product(uerr,a),scale(weight,product(aerr,b))))
            outscale=SPAN if k==0 else 1.
            v[active,k]=outscale*z;d[active,k]=outscale*g*inscale
            h[active,k]=outscale*H*inscale[None,:,None]*inscale[None,None,:]
        return v,d,h
