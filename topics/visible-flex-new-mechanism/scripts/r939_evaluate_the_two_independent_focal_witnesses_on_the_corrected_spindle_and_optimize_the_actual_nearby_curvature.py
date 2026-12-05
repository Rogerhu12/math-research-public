"""Read the new corrected world at the two independent predecessor witnesses and optimize its local physical focal maximum."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

import r939_evaluate_a_rigid_copy_of_the_true_reference_patch_and_both_spatial_derivatives_in_its_transition as patch

core=patch.field.engine


class Read:
    def __init__(self,movie):
        self.movie=movie;self.saved=[]
    def read(self,t,s,u):
        s,u=np.broadcast_arrays(s,u);s=s.ravel();u=u.ravel()
        j,p,n,phi=self.movie.read(float(t),s,u,False)
        val=core.prev.shape.principal(j)[0]
        before=j.copy()
        if len(self.movie.motion):raise ValueError('the retained world has unexpected moving cap poses')
        for row in self.movie.focal_rows:before-=patch.focal.patch(row,t,s,u)
        prior=core.prev.shape.principal(before)[0]
        self.saved.append((np.full(len(s),float(t)),s.copy(),u.copy(),j.copy(),phi[0].copy(),val.copy(),prior.copy()))
        return val,prior

    def save(self,path):
        cols=list(zip(*self.saved))
        np.savez_compressed(path,t=np.concatenate(cols[0]),s=np.concatenate(cols[1]),u=np.concatenate(cols[2]),
                 actual_two_jets=np.concatenate(cols[3],axis=1),reference_coordinates=np.concatenate(cols[4]),
                 corrected_principal=np.concatenate(cols[5]),previous_principal=np.concatenate(cols[6]))


def run(cfg,out):
    movie=patch.Movie(cfg['plans']);movie.restore_motion('motion');work=Read(movie)
    report=dict(source=47514090612,independent_source=47514564477,original_marks=[],grids=[],optimized=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    for t,s,u in cfg['marks']:
        v,base=work.read(t,[s],[u]);report['original_marks'].append([t,s,u,v[0].tolist(),base[0].tolist()])
    save();print('INDEPENDENT_ACTUAL_MARKS',json.dumps(report['original_marks']),flush=True)
    seeds=[]
    for t in cfg['times']:
        s=np.linspace(*cfg['s_grid']);u=np.linspace(*cfg['u_grid']);ss,uu=np.meshgrid(s,u,indexing='ij')
        vv=[];bb=[]
        for ids in np.array_split(np.arange(ss.size),4):
            val,base=work.read(t,ss.ravel()[ids],uu.ravel()[ids]);vv.append(val);bb.append(base)
        v=np.concatenate(vv);before=np.concatenate(bb)
        score=np.abs(v).max(axis=1);prior=np.abs(before).max(axis=1)
        top=np.argsort(score)[-1];row=[float(t),float(ss.ravel()[top]),float(uu.ravel()[top]),float(score[top]),float(prior.max())]
        report['grids'].append(row);save();print('NEW_FOCAL_GRID',json.dumps(row),flush=True)
        for i in np.argsort(score)[-25:][::-1]:
            c=np.array([t,ss.ravel()[i],uu.ravel()[i]])
            if all(np.linalg.norm((c-np.array(b[1:]))/np.array([.12,.016,.11]))>1 for b in seeds):
                seeds.append([float(score[i]),*map(float,c)])
    work.save(out/'all-new-focal-two-jets.npz')
    ss=[cfg['s_grid'][0],cfg['s_grid'][1]];uu=[cfg['u_grid'][0],cfg['u_grid'][1]]
    for initial in sorted(seeds,reverse=True)[:cfg['optimizations']]:
        _,t,s,u=initial
        def objective(a):
            v,_=work.read(float(a[0]),[a[1]],[a[2]]);return -float(np.max(abs(v[0])))
        tri=np.array([[t,s,u],[t-.015 if t>.90 else t+.015,s,u],[t,s+.002 if s<ss[1]-.003 else s-.002,u],
                      [t,s,u+.011 if u<uu[1]-.012 else u-.011]])
        res=minimize(objective,tri[0],method='Nelder-Mead',bounds=[cfg['time_range'],ss,uu],
            options=dict(initial_simplex=tri,maxiter=cfg['iterations'],xatol=4e-6,fatol=3e-8))
        t,s,u=map(float,res.x)
        Z,prior=work.read(t,[s],[u])
        j,target,p,n,phi=movie.read(t,[s],[u],True)
        H=core.cap.metric(target);error=core.fast_metric(j,H)[0]
        row=dict(initial=initial,material=[t,s,u],reference=phi[0,0].tolist(),curvatures=Z[0].tolist(),
                 before_correction=prior[0].tolist(),metric_error=float(error),evaluations=res.nfev,status=res.status)
        report['optimized'].append(row);save();print('OPTIMIZED_NEW_TRUE_WORLD',json.dumps(row),flush=True)
    report['point_evaluations']=sum(len(q[0]) for q in work.saved);save();work.save(out/'all-new-focal-two-jets.npz')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
