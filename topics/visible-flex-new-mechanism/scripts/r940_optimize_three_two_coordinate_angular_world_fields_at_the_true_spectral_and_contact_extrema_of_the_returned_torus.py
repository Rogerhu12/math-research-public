"""Continue the actually retained curved-fiber field and release the physical angular profiles on three axes."""
import sys
import numpy as np
from flint import arb
import fit_curved_volume_preserving_spatial_fibers_to_the_actual_returned_torus as prior
import angular_world_optimization_host as host
import curved_shear_jets_and_true_physical_responses as curved
import complete_two_coordinate_spatial_rotations as angular
from actual_angular_torus_input import ID,ZIP,PRIOR,PRIOR_ZIP

OUT='physical_cylinder_profiles_full_metric_periods_and_affinity_on_the_returned_closed_torus.json'
PAR='attained_two_parameter_angular_world_coefficients_through_the_registered_torus.npz'

class Returned:
    def __init__(self,d,mix,gain,frame,frs,old_source):
        self.first=prior.Returned(d,mix,gain,frame,frs,old_source)
        self.mix=mix
        rec=d.read(prior.OUT)
        if not rec['finished'] or rec['parent']!=PRIOR:raise ValueError('wrong returned curved physical source')
        self.chosen=self.first.chosen;self.sides=self.first.sides;self.knots=self.first.knots
        self.extra=None;k=rec['selected']
        if k is not None:
            with np.load(d.previous/prior.PAR,allow_pickle=False) as z:
                if int(z['world'])!=PRIOR or str(z['target'].item())!=d.view['reference_sha'] or int(z['parent_gain'])!=gain:
                    raise ValueError('incorrect selected curved world coefficients')
                self.extra=z['weights'].copy();self.K=z['knots'].copy();self.den=int(z['denominator'])
                self.frs=[(x,int(j)) for x,j in zip(z['axes'],z['axis_denominators'])];self.axes=[x/j for x,j in self.frs]
            self.chosen=int(k);self.sides=np.asarray(rec['trials'][k]['sides']);self.knots=np.unique(np.r_[self.knots,self.K])
    def tangents(self,t,X,T):
        X,T=self.first.tangents(t,X,T)
        return (X,T) if self.extra is None else curved.move(X,T,self.axes,self.mix(t,self.extra,self.K)/self.den)
    def jets(self,t,F):
        F=self.first.jets(t,F)
        return F if self.extra is None else curved.jets(F,self.axes,self.mix(t,self.extra,self.K)/self.den)
    def endpoints(self,cap,marks,ends):
        cap,marks,ends=self.first.endpoints(cap,marks,ends)
        if self.extra is None:return cap,marks,ends
        for c in self.extra[0]:
            ran=max(0,int(c.max()))-min(0,int(c.min()));mag=max(abs(int(c.min())),abs(int(c.max())))
            cap+=(arb(ran)+arb(mag))/self.den
        def apply(x,k):
            for fr,c in zip(self.frs,self.extra[k]):x=curved.directed_point(x,c,self.den,fr)
            return x
        return cap.upper(),[[apply(x,k) for x in marks[k]] for k in (0,-1)],[apply(x,-1) for x in ends]

def select_frames(X,T):
    samples=np.unique(np.r_[np.linspace(0,len(X)-1,min(54,len(X)),dtype=int),len(X)-1])
    points=[];tangents=[];vectors=[]
    for j in samples:
        ev,V=np.linalg.eigh(T[j]@T[j].swapaxes(1,2))
        for col,sign in ((0,-1),(1,1)):
            ix=np.argsort(sign*(ev[:,col]-1))[-6:]
            points.extend(X[j][ix]);tangents.extend(T[j][ix]);vectors.extend(V[ix,:,col])
    x=np.asarray(points);t=np.asarray(tangents);v=np.asarray(vectors);u=np.einsum('ni,nia->na',v,t)
    bank=[];weights=[];seen=set()
    for frame in host.physical.old.FRAMES:
        for f,k in angular.frames(frame):
            e=f[0]/k
            if tuple(e) in seen or tuple(-e) in seen:continue
            seen.add(tuple(e));bank.append((f,k))
            _,col=angular.tangent_columns(x,t,e)
            grad=2*np.einsum('pa,pi,pika->pk',u,v,col)
            strength=np.linalg.norm(grad,axis=1)/np.maximum(1e-12,(u*u).sum(1))
            floor=angular.unrestricted_angular_floor(x,t,e)
            weights.append((strength/(1+floor))**2)
    used=[];combined=np.zeros(len(x))
    for _ in range(3):
        choices=[i for i,(f,k) in enumerate(bank) if all(abs(f[0]/k@(bank[j][0][0]/bank[j][1]))<.99 for j in used)]
        i=max(choices,key=lambda j:np.quantile(np.sqrt(combined+weights[j]),.08)+.1*np.sqrt(combined+weights[j]).mean())
        used.append(i);combined+=weights[i]
    return [bank[j] for j in used]

def extend_proposals(d,tt,kn,axes,jj,ico,baseline,proposals,S,DEN):
    three=angular;win=angular.win
    # Each single cylindrical layer has an exact quadratic Gram pencil over its entire scalar gain.
    # Exchange real low and high eigenvalue sites across the physical clock before nonlinear validation.
    original_programs=list(proposals)
    for j0,field0 in original_programs:
        by_axis=[[] for _ in axes]
        for j in sorted(jj):
            t=float(tt[j]);X=d.pos[j];T=d.tang[j]
            values=np.linalg.eigvalsh(T@T.swapaxes(-1,-2))
            ids=np.unique(np.r_[np.argsort(values[:,0])[:5],np.argsort(-values[:,1])[:5]])
            K=ico(t,field0/DEN,kn)
            for ia,fr in enumerate(axes):
                by_axis[ia].append(three.gain_data(X[ids],T[ids],fr[0],K[ia]))
        best_trial=None
        for ia,bank in enumerate(by_axis):
            tracks=np.concatenate(bank)
            lo=0.;hi=max(baseline)+2e-8;window=win.feasible(tracks,hi)
            if not window:continue
            for _ in range(20):
                eps=(lo+hi)/2
                res=win.feasible(tracks,eps)
                if res:hi=eps;window=res
                else:lo=eps
            gain=min((.5*(x+y) for x,y in window),key=abs)
            num=int(np.rint(4096*gain))
            if not num:continue
            coeff=np.zeros_like(field0)
            coeff[:,ia]=np.rint(field0[:,ia]*(num/4096)).astype(np.int64)
            score=max(win.spectrum(tracks,num/4096))
            if np.any(coeff) and (best_trial is None or score<best_trial[0]):
                best_trial=(score,ia,num,coeff,len(tracks),hi)
        if best_trial is not None:
            score,ia,num,coeff,count,continuous=best_trial
            S['programs'].append(dict(type='exact-gain-one-axis',physical_parent_program=j0,
                    axis=ia,dyadic_gain=[num,4096],sites=count,continuous_screen=float(continuous),dyadic_screen=float(score)))
            proposals.append((len(S['programs'])-1,coeff))

if __name__=='__main__':
    host.three=angular;host.OUT,host.PAR=OUT,PAR
    host.one.ID,host.one.ZIP=ID,ZIP
    host.one.main(joint=lambda d:host.solve(d,sys.modules[__name__]),only_inputs=True)
