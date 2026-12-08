"""Use two real physical tori to select closed Lipschitz trial forms. The later
integer/interval integral only consumes the explicitly rounded periodic tables."""
from pathlib import Path
import numpy as np
import scipy.linalg as la
from scipy.interpolate import CubicSpline
from scipy.signal import resample
import r940_take_complete_world_steps_on_the_five_step_torus_using_its_periods_and_full_pushforward_area_pressure as pr
import r940_differentiate_all_marked_harmonic_torus_area_moments_with_two_periodic_poisson_solutions_on_the_actual_closed_shape as adj
reg=pr.reg;TAU=2*np.pi;UNIT=2**36
def main():
    book=np.load(next(Path('.').rglob('repaired-whole-torus-after-strict-localized-world-fields.npz')))
    P=reg.pa.bsh.prep(384,12288);scene=reg.Scene(book,P);hs=(0.,.525);pot=[];H=[];n,m=189,65
    x,y=np.meshgrid(np.arange(n)/n,np.arange(m)/m,indexing='ij');a=TAU*x.ravel();u=TAU*y.ravel()
    s=CubicSpline(P[1],P[8])(a);v=reg.pa.bsh.S*reg.pa.sph(a,0.,0.,6)[-1]
    for h in hs:
        scene.model(h)[0].raw=True
        W=np.concatenate([scene.six(h,s[k:k+2048],u[k:k+2048]) for k in range(0,len(s),2048)])
        T=W[:,1:3].copy()
        T[:,0]*=(v*TAU)[:,None];T[:,1]*=TAU
        U=adj.Periods(T.reshape(n,m,2,3));H.append(U.H)
        # The fixed eighth-turn additive lift origin in this implementation
        # drops out of every gradient. Keep only each periodic potential.
        pot.append(U.U-np.stack((x+1/8,y),axis=-1))
    rot=np.array([[0.,-1.],[1.,0.]])
    vals,vec=la.eigh(rot.T@np.linalg.solve(H[1],rot),H[0])
    a=vec[:,-1];b=np.linalg.solve(H[1],rot@a)
    coefficients=np.rint(100000*np.array([a/max(abs(a)),b/max(abs(b))])).astype(np.int64)
    controls=[]
    for f,c in zip(pot,coefficients):
        value=f@(c/100000);regular=resample(resample(value,256,axis=0),64,axis=1)
        controls.append(np.rint(regular*UNIT).astype(np.int64))
    nd=np.linalg.det(coefficients/100000);E=[(c/100000)@z@(c/100000) for c,z in zip(coefficients,H)]
    np.savez_compressed('two-signed-rational-period-forms-in-the-raw-bishop-chart.npz',
        coeff=coefficients,coeff_den=100000,potential=np.array(controls),unit=UNIT,phase_ticks=np.array([0,21]),den_time=28,trial_H=H)
    print('TRIAL',coefficients.tolist(),E,nd*nd/np.prod(E),flush=True)
if __name__=='__main__':main()
