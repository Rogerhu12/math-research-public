"""A differentiable intrinsic radial-distance screen for a free radial common metric.

This is a necessary target for a common metric with reach at least r. Before the
actual angular Gram is constant, the angular mean is only a proposed metric.
This finite sampled screen is never a certificate of the actual surface's reach.
"""
import numpy as np
from scipy.spatial import cKDTree

class RadialReachScreen:
    def __init__(self,u,theta,L,hard_positions,hard_offsets,hard_uses_outer_length,
                 radius,radial_stride=4,angle_stride=3,metric_tolerance=1.e-6):
        self.u=np.asarray(u,float);self.theta=np.asarray(theta,float);self.L=float(L)
        self.radius=float(radius);self.factor=np.sqrt(1-float(metric_tolerance))
        if self.L<=0 or self.radius<=0 or not(0<=metric_tolerance<1):
            raise ValueError("Invalid radial-distance screen")
        n=len(self.u)
        if self.u[0]!=0 or self.u[-1]!=1 or np.any(np.diff(self.u)<=0):
            raise ValueError("Use the complete increasing shoulder coordinate")
        self.prefix=np.zeros((n,n))
        for i in range(1,n):
            self.prefix[i]=self.prefix[i-1]
            h=(self.u[i]-self.u[i-1])*self.L
            self.prefix[i,i-1]+=h/2;self.prefix[i,i]+=h/2
        radial=np.unique(np.r_[np.arange(0,n,int(radial_stride)),n-1])
        angles=np.arange(0,len(self.theta),int(angle_stride))
        ir,it=np.meshgrid(radial,angles,indexing="ij")
        self.ir=ir.ravel();self.it=it.ravel();self.shoulder_count=len(self.ir)
        self.hard=np.asarray(hard_positions,float).reshape(-1,3)
        self.offset=np.asarray(hard_offsets,float).reshape(-1)
        self.outer=np.asarray(hard_uses_outer_length,float).reshape(-1)
        if len(self.hard)!=len(self.offset) or len(self.offset)!=len(self.outer):
            raise ValueError("Each hard point needs its true radial offset and dependency")
        if np.any((self.outer!=0)&(self.outer!=1)):
            raise ValueError("Only fixed donor coordinates or lower-pole offsets are supported")

    def coordinates(self,W):
        fs,ft=W[:,:,1],W[:,:,2]
        E=np.mean(np.sum(fs*fs,axis=2),axis=1)
        F=np.mean(np.sum(fs*ft,axis=2),axis=1)
        G=np.mean(np.sum(ft*ft,axis=2),axis=1)
        A=E-F*F/G
        if min(G.min(),A.min())<=0:
            raise ArithmeticError("The proposed radial metric is not positive")
        v=np.sqrt(A);s=self.prefix@v
        return s,v,F/G

    def evaluate(self,W,weight=1.):
        W=np.asarray(W,float)
        if W.shape!=(len(self.u),len(self.theta),6,3):
            raise ValueError(("Unexpected complete six-jet shape",W.shape))
        s,v,beta=self.coordinates(W)
        pos=np.vstack((W[self.ir,self.it,0],self.hard))
        coord=np.r_[s[self.ir],self.offset+self.outer*s[-1]]
        n=len(pos);r=self.radius
        pairs=cKDTree(pos).query_pairs(2*r,output_type="ndarray")
        loads=np.zeros_like(W)
        report=dict(proposed_radial_length=float(s[-1]),sampled_points=n,near_pairs=len(pairs),
                    reach_radius=r,maximum_radial_chord_violation=0.,
                    minimum_near_chord_with_radial_gap_at_least_pi_r=None,
                    scope="Finite necessary screen for the proposed common radial metric; not actual reach before angular Gram convergence.")
        if not len(pairs):return 0.,loads,report
        i,j=pairs.T;diff=pos[i]-pos[j];dist=np.linalg.norm(diff,axis=1)
        gap=coord[i]-coord[j];length=self.factor*np.abs(gap)
        target=2*r*np.sin(np.minimum(length,np.pi*r)/(2*r))
        violation=np.maximum(0.,target-dist)
        far=length>=np.pi*r
        if np.any(far):
            report["minimum_near_chord_with_radial_gap_at_least_pi_r"]=float(dist[far].min())
        # A fixed number of source rows. Each uses its largest necessary violation.
        # The objective does not change its normalization as the near-pair list changes.
        source=np.r_[i,j];target_index=np.r_[j,i];values=np.r_[violation,violation]
        maximum=np.zeros(n)
        np.maximum.at(maximum,source,values)
        active=(values==maximum[source])&(values>0)
        best=np.full(n,len(values),dtype=int)
        np.minimum.at(best,source[active],np.flatnonzero(active))
        used=np.where(best<len(values))[0];edge=best[used];b=target_index[edge]
        residual=values[edge]
        value=.5*float(weight)*np.sum(residual**2)/n
        report["maximum_radial_chord_violation"]=float(residual.max(initial=0.))
        if len(used):
            peak=int(np.argmax(residual));ia=int(used[peak]);ib=int(b[peak])
            report["worst_pair"]=dict(source=ia,target=ib,
                source_part="shoulder" if ia<self.shoulder_count else "hard",
                target_part="shoulder" if ib<self.shoulder_count else "hard",
                chord=float(np.linalg.norm(pos[ia]-pos[ib])),radial_difference=float(abs(coord[ia]-coord[ib])),
                source_position=pos[ia].tolist(),target_position=pos[ib].tolist())
        delta=pos[used]-pos[b];d=np.linalg.norm(delta,axis=1)
        g=coord[used]-coord[b];ell=self.factor*np.abs(g)
        lam=float(weight)*residual/n
        lp=np.zeros_like(pos)
        dp=-lam[:,None]*delta/np.maximum(d[:,None],1.e-30)
        np.add.at(lp,used,dp);np.add.at(lp,b,-dp)
        derivative=self.factor*np.cos(np.minimum(ell,np.pi*r)/(2*r))
        derivative[ell>=np.pi*r]=0.
        ds=lam*derivative*np.sign(g)
        ls=np.zeros(n)
        np.add.at(ls,used,ds);np.add.at(ls,b,-ds)
        np.add.at(loads[:,:,0],(self.ir,self.it),lp[:self.shoulder_count])
        radial_load=np.zeros(len(self.u))
        np.add.at(radial_load,self.ir,ls[:self.shoulder_count])
        radial_load[-1]+=float(ls[self.shoulder_count:]@self.outer)
        speed_load=self.prefix.T@radial_load
        V=W[:,:,1]-beta[:,None,None]*W[:,:,2]
        dv=(speed_load/(len(self.theta)*v))[:,None,None]*V
        loads[:,:,1]+=dv;loads[:,:,2]-=beta[:,None,None]*dv
        report["objective"]=float(value)
        return float(value),loads,report

def check_screen_adjoint(screen,basis,W,seed=739177):
    rng=np.random.default_rng(seed)
    perturb=rng.normal(size=basis.shape);perturb/=np.linalg.norm(perturb)
    Y=W+2.e-4*basis.eval(perturb)
    value,loads,_=screen.evaluate(Y)
    grad=basis.transpose(loads)
    checks=[]
    for j in range(2):
        c=rng.normal(size=basis.shape);c/=np.linalg.norm(c);dW=basis.eval(c)
        exact=float(np.sum(grad*c))
        for h in (2.e-5,2.e-6,2.e-7):
            plus=screen.evaluate(Y+h*dW)[0];minus=screen.evaluate(Y-h*dW)[0]
            fd=(plus-minus)/(2*h)
            checks.append(dict(direction=j,step=h,finite_difference=float(fd),adjoint=exact,
                normalized_error=float(abs(fd-exact)/max(1.,abs(fd),abs(exact)))))
    return dict(objective_at_perturbed_actual_field=value,checks=checks)
