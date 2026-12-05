"""Change the actual pole separation. Optimize compact and extended hard pieces against every marked pair."""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.distance import cdist
from scipy.spatial.transform import Rotation


def rotate(v,omega):
    return v@Rotation.from_rotvec(omega).as_matrix().T


def reflection(x):
    return x*np.array([1.,1.,-1.])


def time_weight(t):
    return t**3*(10+t*(-15+6*t))


class Motion:
    """Four-parameter endpoint pose and a smooth genuine spatial tilt and translation along the path."""
    def __init__(self,source,target_z,compact_z,compact_radius,tube_radius,waist,waist_normals,
                 shoulder_count,pole_index,material_distances,field_times):
        self.fields,self.high_z,self.low_z=source,target_z,compact_z
        self.times=field_times;self.R,self.r=compact_radius,tube_radius
        self.waist,self.normals=waist,waist_normals
        self.ring,self.pole=shoulder_count,pole_index
        self.cap_arcs=material_distances
        self.high=self.arrays(np.zeros(9),-1)
        self.hard_indices=np.arange(len(waist))
        self.rim_indices=np.arange(self.ring)
        self.cap_indices=np.arange(len(material_distances))
        self.hard_high=cdist(waist,self.high[0]);self.cap_high=cdist(self.high[0],reflection(self.high[0]))
        self.k=np.sqrt(1.000001/.999999)

    def arrays(self,x,j):
        X,N,P=self.fields[j];t=self.times[j];w=time_weight(t)
        center=np.array([(1-w)*x[0]+w*P[0],(1-w)*x[1]+w*P[1],(1-w)*self.low_z+w*self.high_z])
        center+=4*w*(1-w)*x[5:8]
        # A second independent mid-path yaw allows the curved polar disk to pass the protected rim.
        d=np.array([0.,0.,4*w*(1-w)*x[8]])
        A=rotate(rotate(X-P,(1-w)*x[2:5]),d)+center
        B=rotate(rotate(N,(1-w)*x[2:5]),d)
        return A,B,center

    def reach_pairs(self,X,N,Y,Q):
        d=X[:,None]-Y
        dd=np.sum(d*d,axis=2)
        nd=np.maximum(abs(np.einsum('ijk,ik->ij',d,N)),abs(np.einsum('ijk,jk->ij',d,Q)))
        # A strict positive value witnesses at least one of the two tangent-ball failures.
        return (2*self.r*nd-dd)/(2*self.r+np.sqrt(dd))

    def shorter(self,distance):
        return 2*self.r*np.sin(np.minimum(np.pi/2,distance/(2*self.r*self.k)))

    def extremes(self,x,full=False):
        out=[];states=[];lo_global=0.;hi_global=100.
        def append(q,k,weight):
            # Fixed-dimensional residuals retain the active tail without charging all inactive zeros.
            flat=np.asarray(q).reshape(-1);n=min(k,len(flat))
            v=np.partition(flat,len(flat)-n)[-n:]
            out.extend(weight*np.maximum(0.,np.sort(v)))
        for j,t in enumerate(self.times):
            X,N,center=self.arrays(x,j);Y=self.waist
            d0=cdist(Y,X);d1=cdist(X,reflection(X))
            h0=self.reach_pairs(Y,self.normals,X,N)
            h1=self.reach_pairs(X,N,reflection(X),reflection(N))
            drift=np.maximum(self.shorter(self.hard_high)-d0,self.shorter(d0)-self.hard_high)
            pair=np.maximum(self.shorter(self.cap_high)-d1,self.shorter(d1)-self.cap_high)
            compact=np.max(np.linalg.norm(X,axis=1))-self.R if j==0 else -1.
            # A common meridian distance from the retained shoulder ring to the true spherical pole.
            # The cap-side arc is exactly S*theta for the endpoint material label.
            m0=d0[:self.ring]
            dmin=m0.min(axis=0);valid=dmin<2*self.r
            lo=d0[:self.ring,self.pole].max()/np.sqrt(1.000001)
            hi=float((2*self.r*np.arcsin(dmin[valid]/(2*self.r))+self.cap_arcs[valid]).min()/np.sqrt(.999999)) if valid.any() else 100.
            lo_global=max(lo_global,float(lo));hi_global=min(hi_global,hi)
            append(h0,5,3.5);append(h1,5,3.5)
            append(drift,5,3.3);append(pair,5,3.3);append([compact+.002],1,3.)
            # If a chord is close to the reach cut, a hard max of the BLW shortcut suddenly disappears.
            # A continuous exact penalty for a proposed common length L uses the sine inequality itself.
            if full:
                states.append(dict(time=float(t),pole=center.tolist(),maximum_cap_radius=float(np.linalg.norm(X,axis=1).max()),
                            minimum_height=float(X[:,2].min()),shoulder_ball_peak=float(h0.max()),reflected_cap_ball_peak=float(h1.max()),
                            cross_time_waist_cap_peak=float(drift.max()),cross_time_two_cap_peak=float(pair.max()),
                            pole_distance_interval=[float(lo),None if hi==100 else hi]))
        for j in range(len(self.times)):
            X,_,_=self.arrays(x,j);dist=cdist(self.waist[:self.ring],X)
            threshold=self.shorter(np.maximum(0.,lo_global-self.cap_arcs)[None,:])
            append(threshold-dist,6,2.8)
        if full:return dict(times=states,lower_common_pole_length=lo_global,
                         upper_common_pole_length=None if hi_global==100 else hi_global,
                         largest_physical_residual=float(max(out,default=0.)))
        return np.asarray(out)

    def optimize(self,seed,steps):
        lower=np.array([-1.48,-1.48,-3.40,-3.40,-3.40,-.85,-.85,-.30,-2.])
        upper=np.array([1.48,1.48,3.40,3.40,3.40,.85,.85,1.20,2.])
        # The regularizer favors smaller endpoint travel and a smooth intermediate path.
        def fun(x):return np.r_[self.extremes(x),.0004*(x-np.asarray(seed))]
        sol=least_squares(fun,seed,bounds=(lower,upper),ftol=4e-7,xtol=1e-6,gtol=1e-6,max_nfev=steps)
        return sol.x,dict(evaluations=sol.nfev,cost=float(sol.cost),optimality=float(sol.optimality),message=sol.message)
