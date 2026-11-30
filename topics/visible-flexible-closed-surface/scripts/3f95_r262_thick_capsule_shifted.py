"""A noncircular actual start, full angular initial metric and true phase data for the thick capsule."""
import hashlib
import json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np

SRC=Path(__file__).with_name('3f95_r262_thick_capsule_jets.py')
if hashlib.sha256(SRC.read_bytes()).hexdigest()!='fbf03a268611c13f48a498ec3e219f9d47e3859320b25bb4cee08290c535b026':
    raise ValueError('Unexpected physical shoulder implementation')
text=SRC.read_text();test='if not 0<=t<=1:raise ValueError('
if text.count(test)!=1:raise ValueError('Ambiguous old phase range')
# The original y,u evaluator is unchanged apart from the newly proved phase interval.
space=dict(__name__='shifted_verified_capsule',__file__=str(SRC))
exec(compile(text.replace(test,'if not 0<=t<=1.0800000000000001:raise ValueError('),str(SRC),'exec'),space)
S=space['S'];TAU0=Q(2,25);TAU1=Q(27,25)

class NonroundShoulder(space['UpperShoulder']):
    def normalized(self,t,s,u):
        if not 0<=t<=1:raise ValueError('Physical material time outside [0,1]')
        zero=super().jets(float(TAU0),s,u);X=super().jets(float(TAU0)+t,s,u)
        f=1+self.profile(np.atleast_1d(s))[0][:,None];w0=zero['analytic_shear'];w=X['analytic_shear']
        return X,dict(ss=1+w0*w0,su=f*w0,uu=np.broadcast_to(f*f,w0.shape),delta_w=w-w0)

    def inlet(self,t,inner,u):
        X,g=self.normalized(t,[1. if inner else 0.],u)
        return {k:X[k][0] for k in ('P','V','U','A','B','D','phase')}

def certificate():
    c=S.exact_geometry();m=Q(S.spine.certificate()['maximum_absolute_radius_change_per_unit']['exact'])
    radius=1-TAU1*S.D*m
    assert radius>S.R+Q(c['half_width_upper'])
    # A true apex point of the final body has theta=pi, q=0, q_s=-1. Choose its material u, then compare there to the actual nonround initial tensor.
    # Integral on [5pi/6,pi] alone has |B(pi)| >= (pi/6) f(4/5), since f_theta(pi)=0.
    lowerB=Q(333,106)/6*S.spine.evaluate(S.spine.basis(S.spine.H),Q(4,5));maxB=Q(34,25)
    delta=S.D*(TAU1*lowerB-TAU0*maxB)
    assert delta>Q(1,50)
    # The 8192-cell same-spine bound M_B<34/25 was proved in f99b6212; amplitude is excluded from B.
    return dict(tau0=str(TAU0),tau1=str(TAU1),spine_radius_lower=str(radius),
                whole_reach_ratio_lower=c['reach_ratio_lower'],held_ratio_lower=c['held_ratio_lower'],
                euclidean_quotient_ratio_lower=c['euclidean_quotient_ratio_lower'],
                absolute_shear_witness_lower=str(delta),old_shape_estimate_not_reused_as_a_new_metric='g0 is I_tau0 with both su and ss varying')

def fixture():
    b=NonroundShoulder();s=np.array([0,.09,.26,.5,.72,.94,1]);u=np.linspace(0,2*np.pi,31,endpoint=False);wmax=0.;deviation=0.
    for t in (0,.5,1):
        X,g=b.normalized(t,s,u);J0=np.array([[g['uu'],g['su']],[g['su'],g['ss']]]).transpose(2,3,0,1)
        actual=np.stack((X['U'],X['V']),axis=-2);J=actual@np.swapaxes(actual,-2,-1)
        C=np.linalg.cholesky(J0);inv=np.linalg.inv(C);rel=inv@J@np.swapaxes(inv,-2,-1)
        w=g['delta_w'];trace=2+w*w;deviation=max(deviation,float(np.max(abs(np.trace(rel,axis1=-2,axis2=-1)-trace))),float(np.max(abs(np.linalg.det(rel)-1))))
        if t==0:assert np.all(w==0) and np.max(abs(rel-np.eye(2)))<8e-15
        wmax=max(wmax,float(np.max(abs(w))))
    assert deviation<8e-15 and wmax>.1
    print(json.dumps(dict(sample_max_abs_delta_w=wmax,relative_invariant_max_error=deviation)))

if __name__=='__main__':
    print(json.dumps(certificate()));fixture()
