"""Integrate the signed physical Darboux defect and its actual radial/angle boundary fluxes on the low-A rectangle."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline,RectBivariateSpline

def nodes(grid,n):
    x,w=np.polynomial.legendre.leggauss(n)
    return ((grid[:-1,None]+grid[1:,None])/2+np.diff(grid)[:,None]*x/2).ravel(),(np.diff(grid)[:,None]*w/2).ravel()

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--work',type=Path,required=True);d=p.parse_args().work
    with np.load(d/'cartesian-patch.npz') as f:t,r=f['theta'],f['r'];zold=f['original_X'][2];znew=f['switched_X'][2]
    rows=json.loads((d/'angular-pull.json').read_text())['seq']
    metric=CubicHermiteSpline(r,[a['E'] for a in rows],[a['Ep'] for a in rows])
    def evaluate(data,n):
        spline=RectBivariateSpline(t,r,data,kx=5,ky=5,s=0)
        tt,wt=nodes(t,n);rr,wr=nodes(r,n);E=metric(rr);J=rr*np.sqrt(E)
        def field(q,s):
            E=metric(s);Ep=metric(s,1);K=Ep/(2*s*E**2)
            p=spline(q,s,dy=1);v=spline(q,s,dx=1)
            A=spline(q,s,dy=2)-Ep*p/(2*E);B=spline(q,s,dx=2)+s*p/E;C=spline(q,s,dx=1,dy=1)-v/s
            grad=p*p/E+v*v/s**2
            R=(A*B-C*C)/(E*s*s)-K*(1-grad)
            return R,K,grad,(p*B-v*C)/(s*np.sqrt(E)),(v*A-p*C)/(s*np.sqrt(E))
        R,K,grad,_,_=field(tt,rr)
        integrate=lambda a:float(wt@(a@(wr*J)))
        area=integrate(np.ones(R.shape));vol=integrate(K*(1.5*grad-1))
        G=integrate(R);fluxr=field(tt,np.array([r[0],r[-1]]))[3]
        fluxt=field(np.array([t[0],t[-1]]),rr)[4]
        flux=dict(radial_low=float(-wt@fluxr[:,0]),radial_high=float(wt@fluxr[:,1]),angular_low=float(-wr@fluxt[0]),angular_high=float(wr@fluxt[1]))
        return dict(area=area,integral_R=G,mean_R=G/area,Bochner_volume=vol,flux=flux,signed_identity_discrepancy=G-vol-.5*sum(flux.values()),
                    slopes_squared_max=float(grad.max()))
    checks={}
    for n in (3,5):
        old=evaluate(zold,n);new=evaluate(znew,n)
        checks[str(n)]=dict(original=old,angular_unblended=new,flux_change={k:new['flux'][k]-old['flux'][k]for k in old['flux']})
    out=dict(defect='det_g(Hess_g u)-K*(1-|grad_g u|^2), integrated against r sqrt(E) dr dtheta. The identity uses all four oriented edge contributions; a correction fixing all C2 boundary jets fixes their sum.',quadrature_checks=checks)
    (d/'boundary-flux.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
if __name__=='__main__':main()
