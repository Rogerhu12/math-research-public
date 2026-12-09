"""Use the opposite initial Codazzi slopes, not torsion amplitude alone, to select a spatial waist."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog

from r940_choose_a_closed_spatial_waist_by_the_complete_torsion_operator_before_developing_its_two_reflected_caps import initial_curve,basis,actual,transport,Ellipse

def choose(E,n,rate):
    freq=np.arange(1,2*n,2);u=np.linspace(0,np.pi/2,2001);_,_,_,k,ku=initial_curve(E,u)
    f,d,e,g=basis(u,freq);d/=E.R;e/=E.R**2;g/=E.R**3
    tau=-(g-(ku/(E.R*k))[:,None]*e+(k*k)[:,None]*d)/k[:,None]
    derivative=np.gradient(tau,u,axis=0,edge_order=2)/E.R
    c=1/.966;K=-.015
    maxm=.72*np.sqrt(np.maximum(0,np.minimum((c*k-K)*(c-k)/c,(c*k+K)*(c+k)/c)))
    M=np.vstack([tau,-tau,derivative,-derivative,d,-d,e,-e,f,-f])
    lim=np.r_[maxm,maxm,rate*k,rate*k,np.full(2*len(u),.18),.35*k,.35*k,np.full(2*len(u),.17)]
    eq=np.stack([d[0],f[-1],e[-1]]);res=linprog(-tau[0],A_ub=M,b_ub=lim,A_eq=eq,b_eq=np.zeros(3),bounds=(None,None),method='highs')
    if not res.success:raise ValueError(res.message)
    return freq,res.x

def main():
    E=Ellipse(np.load(sys.argv[1])['shape']);out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    series=[];best=-1.
    for nmode,rate in ((7,.20),(13,.20),(13,.40),(21,.12)):
        freq,coef=choose(E,nmode,rate)
        R,wd,macro=actual(E,4096,freq,coef);k=wd[:,0];m=wd[:,1]
        derivative=np.fft.irfft(np.fft.rfft(m)*(1j*np.arange(2049)/R),n=4096)
        pair=np.max(abs(derivative[:2048]+derivative[2048:]))
        true_initial=np.max(abs(derivative)/k)
        for n in (128,256):
            R,w,macro=actual(E,n,freq,coef)
            for hold in (.75,1.05,1.32):
                rr,hh,st=transport(R,w,hold,.62,n,.0035 if n==128 else .0018)
                rr.update(nmodes=nmode,linear_rate=rate,angular=n,hold=hold,
                          initial_tau_at_axis=w[0,1],actual_initial_rate=true_initial,opposite_slope_error=pair,quarter_halfchord=macro)
                series.append(rr)
                print('ACTUAL_SPATIAL_WAIST_WITH_PAIRED_SLOPES',json.dumps(rr),flush=True)
                if n==256 and rr['reached']>best:
                    best=rr['reached'];np.savez_compressed(out/'deepest-slope-selected-physical-frame.npz',history=hh,frames=st,
                                         original=w,angular_count=n,frequencies=freq,height_coefficients=coef)
    (out/'paired-slope-physical-shots.json').write_text(json.dumps(series,indent=2))
if __name__=='__main__':main()
