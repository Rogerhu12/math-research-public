"""Prices genuine whole positive disks on specified singly turning physical meridians."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from r940_focus_the_actual_second_angular_mode_of_isometric_positive_disks_and_develop_their_full_nonlinear_rims import Profile
from r940_change_the_whole_positive_darboux_disk_with_higher_boundary_modes_and_shoot_its_actual_material_reflection_trace import Corrected

def solve_one(cfg,outdir,model,number):
    from math import comb
    from numpy.polynomial import Polynomial
    from scipy.integrate import quad
    a,V,Y,Z,H,Q=map(float,model)
    R=cfg['R']
    class NewProfile(Profile):
        def __init__(self,z):
            super().__init__(a,R,V,Y,z)
            v=Polynomial([0,1/V]);w=1-v
            control=[self.ang0,self.ang0+V*self.curv0/6,Y,z,H,Q,0]
            self.poly=sum(comb(6,i)*v**i*w**(6-i)*c for i,c in enumerate(control))
            self.dp=self.poly.deriv()
    def fn(z):
        p=NewProfile(z)
        return p.integrate()
    Z=brentq(fn,Z-.02,Z+.02,xtol=2e-13)
    p=NewProfile(Z);p.integrate()
    roots=[float(z.real) for z in p.dp.roots() if abs(z.imag)<1e-10 and 0<z.real<V]
    if len(roots)!=1:raise ValueError('new profile does not have precisely one simple turning point')
    cut=roots[0]
    def action_integrand(t):
        v=cut+(V-cut)*t*t
        return 2*(V-cut)*t*np.sqrt(max(0.,-p.dp(v)/(p.sol.sol(v)[0]*np.cos(p.poly(v)))))
    action=quad(action_integrand,0.,1.,epsabs=2e-13)[0]
    print('ACTUAL_SIMPLE_TURNING_PROFILE',number,model,Z,roots,action,action-2*np.pi/15,p.report(),flush=True)
    outdir.mkdir(exist_ok=True,parents=True)
    out=[]
    for lev,(N,steps,ns,nt,rord,mmax) in enumerate(cfg['grids']):
        run=Corrected(p,N,steps,(ns,nt),rord,mmax)
        previous=None
        powers=np.arange(2,7)
        for ip,t in enumerate(cfg['phases']):
            eps=np.zeros(5) if previous is None else previous[1]*(t/previous[0])**powers
            try:
                try:original=run.response(t,np.zeros(5))
                except ArithmeticError:original=np.full(8,np.nan)
                resp=run.response(t,eps)
                for iteration in range(8):
                    delta=2e-6*.4**np.arange(5)
                    D=np.column_stack([(run.response(t,eps+np.eye(5)[i]*delta[i])[1:6]-resp[1:6])/delta[i] for i in range(5)])
                    scale=np.maximum(np.linalg.norm(D,axis=0),1e-12)
                    v=np.linalg.lstsq(D/scale,-resp[1:6],rcond=1e-8)[0]/scale
                    norm=abs(v).max();v*=min(1,.025/max(norm,1e-13))
                    for w in [1,.5,.25,.125,.0625]:
                        try:rr=run.response(t,eps+w*v)
                        except ArithmeticError:continue
                        if np.linalg.norm(rr[1:6])<np.linalg.norm(resp[1:6])*(1-1e-5):
                            eps+=w*v;resp=rr;break
                    else:break
                    if abs(resp[1:6]).max()<5e-10:break
                if abs(resp[1:6]).max()<5e-5:
                    previous=(t,eps.copy())
                run.solve(t,eps)
                capworld=run.develop_polar_rays(t,cfg['ray_steps'])
                diag,fields=run.run(t,[],True)
                rec=dict(model_index=number,level=lev,t=t,action=action,shape_coefficients=eps.tolist(),fixed_profile=Z,base=p.report(),original=original.tolist(),
                         corrected=resp.tolist(),**run.stats,**diag)
                np.savez_compressed(outdir/f'corrected-positive-{lev}-{ip}.npz',cap=capworld,annulus=fields,
                                   interior=run.c,height_modes=eps,Z=Z,model=model,t=t)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:rec=dict(model_index=number,level=lev,t=t,failed=str(e))
            out.append(rec);print('POSITIVE_DARBOUX_AND_ACTUAL_REMAINING_REFLECTION',json.dumps(rec),flush=True)
            (outdir/'summary.json').write_text(json.dumps(out,indent=2))
def main():
    parser=argparse.ArgumentParser();parser.add_argument('cfg');parser.add_argument('out',type=Path);args=parser.parse_args()
    cfg=json.loads(Path(args.cfg).read_text())
    for i,model in enumerate(cfg['models']):
        solve_one(cfg,args.out/f'model-{i}',model,i)

if __name__=='__main__':main()
