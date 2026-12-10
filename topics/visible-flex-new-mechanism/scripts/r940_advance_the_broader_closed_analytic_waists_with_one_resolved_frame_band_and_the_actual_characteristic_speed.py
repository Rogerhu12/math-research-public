"""Use actual characteristic speed and project the complete Gauss-Codazzi and frame product onto one resolved band. Compare the saved single-position jets across angular resolutions."""
import json,sys,hashlib
from pathlib import Path
import numpy as np
from r940_design_broader_analytic_curvature_waists_and_fit_two_meridians_to_both_families_of_physical_tangent_planes import init,build_planes
from r940_close_the_two_actual_elliptic_exit_meridians_at_one_pole_height_and_one_intrinsic_length import axis_data
from r940_develop_noninfinitesimal_analytic_elliptic_waists_to_a_herglotz_admissible_positive_exit import dth
from r940_build_a_stronger_finite_saddle_and_two_whole_common_length_convex_elliptic_meridians import develop

def jets(y,K):
    F=y[:,2:5];V=y[:,8:11];U=dth(F);W=-((K+y[:,1]**2)/y[:,0])[:,None]*y[:,11:14]
    return np.stack([F,U,V,dth(U),dth(V),W])
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True);rows=[];saved=[]
    for a,b,c,eps,mu,p in cfg['profiles']:
        old=None
        for n in cfg['angles']:
            L=(1+cfg['Kend']/mu)**(1/p);ctl=dict(cfl=cfg['cfl'],fraction=cfg['fraction'])
            rep,Y,J=develop(n,eps,mu,L,p,initial=lambda n:init(a,b,c,cfg['macro'],n),controlled=ctl)
            rr=dict(profile=[a,b,c,eps,mu,p],n=n,complete=rep['complete'],status=rep['reason'],steps=rep['steps'],peak_speed=rep['peak_speed'],minimum_step=rep['minstep'],last=rep['last'])
            if rep['complete']:
                F=jets(Y,cfg['Kend'])
                if old is not None:rr['consecutive_jet_diff']=np.linalg.norm(F[:,::n//old.shape[1]]-old,axis=2).max(axis=1).tolist()
                old=F;rr['budgets']=[]
                if n==cfg['angles'][-1] and rep['last']['gram']<1e-6:
                    ds=[axis_data(Y,0,0,[eps,mu,np.sqrt(1+cfg['Kend']/mu)]),axis_data(Y,n//4,1,[eps,mu,np.sqrt(1+cfg['Kend']/mu)])]
                    for B in cfg['balls']:
                        ans,mem=build_planes(Y,ds,B/5,B,192);rr['budgets'].append(dict(B=B,**ans))
                        if mem:
                            f=out/f'actual-control-filtered-beta-waist-and-equal-length-meridians-{a}-{b}-{eps}-{n}-{B}.npz'
                            np.savez_compressed(f,**mem,world=Y,J=J,parameters=[a,b,c,eps,mu,L,p,B],rolling_radius=B/5);saved.append([f.name,hashlib.sha256(f.read_bytes()).hexdigest()])
            print(json.dumps(rr),flush=True);rows.append(rr)
    (out/'controlled-complete-waist-jet-and-mutual-support-comparisons.json').write_text(json.dumps(dict(rows=rows,members=saved)))
if __name__=='__main__':main()
