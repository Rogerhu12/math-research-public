"""Join the genuine Cauchy endpoint to the crossed cap with a mean curvature fit paying measured spatial transfer."""
import argparse,json
import numpy as np
from scipy.optimize import least_squares
from bbc97128_crossed_cap_body import current,CurvedRaw,REF,sha
from bbc97128_smooth_waist_metric import Smooth,END
from bbc97128_hopf_world_input import source
from bbc97128_hopf_solve import fixed,full
from bbc97128_anchor_cauchy import PAID
from bbc97128_anchor_transfer import WithTransfer,exterior

def axis_test(g):
    T=np.unique(np.r_[np.linspace(0.,1.,1537),np.linspace(0.,1.,g.raw.j+1),END,.45,
                      1-g.raw.rho*np.geomspace(.0002,1,33)/g.l])
    C=[]
    for t in T:
        r,rl,rll,_=g.radial(t);a=np.sqrt(g.at(t)[0]);C.append([r,rl/a])
    C=np.array(C);rp=C[:,1];disc=1-rp*rp;j=int(disc.argmin());p=int(rp.argmin());q=int(rp.argmax())
    g2=Smooth(g.raw,1024);t=T[j];r2,rl2,_,_=g2.radial(t);a2=np.sqrt(g2.at(t)[0]);p2=rl2/a2
    fd=None;h=min(2.e-5,.25*t,.25*(1-t))
    if h>1.e-10:fd=(g2.at(t+h)[1]-g2.at(t-h)[1])/(2*h*g2.l*a2)
    return dict(samples=len(T),recomputed_1024_ang_at_worst=float(1-p2**2),
                independent_radius_FD_at_worst=(None if fd is None else float(fd)),minimum_rsigma=[float(rp[p]),float(T[p])],maximum_rsigma=[float(rp[q]),float(T[q])],
                minimum_discriminant=[float(disc[j]),float(T[j])],strictly_below_minus_1e_8=int(np.sum(disc < -1.e-8)),
                cap_last_eight=[[float(t),float(v)] for t,v in zip(T[-8:],disc[-8:])])
def report(d,H,k,b,anchor):
    a=full(d,H,k,b);z=a['genuine_world']
    return dict(exterior=a,canonical_core_Gram=float(anchor['core_gram']),
                total_shoulder_Gram=max(float(anchor['core_gram']),z['world_gram']),
                core_curvature=float(anchor['core_peak']),cut=float(anchor['cut']),
                actual_anchor_transfer_initial=np.max(abs(d['initial_transfer']),axis=(1,2)).tolist())
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['solve','check']);p.add_argument('ref');p.add_argument('world')
    p.add_argument('anchor');p.add_argument('file');p.add_argument('--nr',type=int,default=120);p.add_argument('--nu',type=int,default=256)
    p.add_argument('--steps',type=int,default=18);z=p.parse_args()
    if sha(z.ref)!=REF or sha(z.world)!=PAID:raise ValueError('wrong fixed physical reference or paid surface')
    ref=CurvedRaw(z.ref);raw=current(z.world,ref)
    with np.load(z.anchor,allow_pickle=False) as az:anchor={k:np.array(az[k]) for k in az.files}
    if str(anchor['source'])!=PAID:raise ValueError('wrong core surface')
    if z.mode=='solve':print(json.dumps(dict(axisymmetric_reference_test=axis_test(Smooth(ref,512)))),flush=True)
    d=exterior(source(raw,ref,z.nr,z.nu),anchor,z.nu)
    if z.mode=='check':
        with np.load(z.file,allow_pickle=False) as saved:
            if str(saved['anchor'])!=sha(z.anchor):raise ValueError('the Cauchy ring changed')
            for project in (False,True):
                H,k,b,m=fixed(d,saved,project)
                print(json.dumps(dict(frozen_candidate=('full_tail' if project else 'saved_finite'),moment=m,
                                      world=report(d,H,k,b,anchor),radial=z.nr,angles=z.nu)),flush=True)
        return
    m=WithTransfer(d,18,14);x=np.zeros(m.n);rr=m.residual(x);rrows=m.transfer_rows(x)
    v=.00012*np.sin(.51+np.arange(m.n));step=.00004;w=(m.transfer_rows(x+step*v)-m.transfer_rows(x-step*v))/(2*step)
    err=float(max(abs(w-m.transfer_rows(x,True)@v)))
    if err>2.e-5:raise ArithmeticError('angular-frame transfer derivative discrepancy '+str(err))
    print(json.dumps(dict(source_shape_change=d['removed_internal_H_rms'],linear_moments=m.diagnostics(x),
                         transfer_derivative_error=err,initial_transfer_cost=float(rrows@rrows/2),
                         initial_world=report(d,*m.fields(x),anchor))),flush=True)
    fit=least_squares(m.residual,x,jac=lambda a:m.residual(a,True),max_nfev=z.steps,x_scale='jac',ftol=1.e-10,xtol=1.e-10,gtol=1.e-10)
    H,k,b=m.fields(fit.x);C=np.fft.rfft(H,axis=1).real/z.nu;C[:,1::2]=0.;C[:,-1]=0.
    np.savez_compressed(z.file,t=d['t'],Hcos=C,coefficients=fit.x,anchor=sha(z.anchor),source=PAID,nu=z.nu)
    tr=m.transfer_rows(fit.x)
    print(json.dumps(dict(final=report(d,H,k,b,anchor),moment=m.moment,evaluations=fit.nfev,cost=float(fit.cost),
                         actual_transfer_cost=float(tr@tr/2),max_gradient=float(np.max(abs(fit.grad))),field_sha=sha(z.file))),flush=True)
if __name__=='__main__':main()
