"""Keep each previously resolved 2048-angle Cauchy exit. Solve a new two-sided meridian exposure problem, adaptively adding actual terminal support directions before accepting an equal-length pair."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from r940_design_broader_analytic_curvature_waists_and_fit_two_meridians_to_both_families_of_physical_tangent_planes import build_planes
from r940_close_the_two_actual_elliptic_exit_meridians_at_one_pole_height_and_one_intrinsic_length import axis_data
from r940_develop_noninfinitesimal_analytic_elliptic_waists_to_a_herglotz_admissible_positive_exit import dth

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    sm=json.loads(next(inp.rglob('stronger-elliptic-belt-and-global-meridian-budget.json')).read_text())
    done=set();rows=[];saved=[]
    for nm,sha in sm['members']:
        f=next(inp.rglob(nm));assert hashlib.sha256(f.read_bytes()).hexdigest()==sha
        dat=np.load(f);eps,mu,L,power,_=dat['parameters']
        if eps in done or eps not in cfg['eps']:continue
        done.add(eps);Y=dat['world'];n=len(Y);F=Y[:,2:5];V=Y[:,8:11];N=np.cross(dth(F),V);N/=np.linalg.norm(N,axis=1)[:,None]
        ds=[axis_data(Y,0,0,[eps,mu,np.sqrt(1+cfg['Kend']/mu)]),axis_data(Y,n//4,1,[eps,mu,np.sqrt(1+cfg['Kend']/mu)])]
        for B in cfg['balls']:
            axes=np.unique(np.arange(128)*n//128);rho=B/5;hist=[];best=None
            for it in range(9):
                ans,mem=build_planes(Y,ds,rho,B,axes)
                row=dict(iteration=it,directions=len(axes),**ans);hist.append(row)
                if not mem:break
                more=[]
                for i,d in enumerate(ds):
                    nu=mem['az'+str(i)]-mem['centers'+str(i)];nu/=rho
                    XX=mem['centers'+str(i)];q=N[:,[i,2]];U=F-rho*N;hh=(U*N).sum(axis=1)
                    ev=XX@q.T-hh;rev=U[:,[i,2]]@nu.T-(XX*nu).sum(axis=1)
                    for v in [ev,rev.T]:
                        ids=np.argmax(v,axis=1);vals=v[np.arange(len(ids)),ids];more.extend(ids[vals>cfg['reprice']].tolist())
                extra=np.setdiff1d(np.unique(more),axes)
                best=(mem,ans)
                if len(extra)==0:break
                axes=np.union1d(axes,extra)
            if best is not None:
                mem,ans=best;file=out/f'actual-mutually-supported-elliptic-meridians-{eps}-{mu}-{power}-{B}.npz'
                np.savez_compressed(file,**mem,world=Y,J=dat['J'],parameters=[eps,mu,L,power,B],rolling_radius=rho)
                saved.append([file.name,hashlib.sha256(file.read_bytes()).hexdigest()])
            rr=dict(eps=eps,B=B,source=sha,history=hist,actual_member=saved[-1][1] if best else None)
            rows.append(rr);print(json.dumps(rr),flush=True)
    (out/'mutual-exposure-exchange-on-the-resolved-elliptic-fronts.json').write_text(json.dumps(dict(rows=rows,members=saved)))
if __name__=='__main__':main()
