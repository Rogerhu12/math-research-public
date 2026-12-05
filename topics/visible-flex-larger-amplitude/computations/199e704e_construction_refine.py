"""Physical Cartesian refinement with the exact finite polar collar and fixed new metric."""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import numpy as np

collar=importlib.import_module('199e704e_construction_collar')
vector=importlib.import_module('199e704e_normal_vector')
from scipy.interpolate import BSpline
from c9e73f4a_native_cartesian import Frame

def trial_basis(modes,level):
    basis=vector.VectorSplines(modes,0)
    if level:
        # Split only the active range, retaining both physical end supports.
        for _ in range(level):
            nodes=basis.cuts; selected=(nodes[:-1]>=.09)&(nodes[:-1]<.247)
            basis.cuts=np.sort(np.r_[nodes,(nodes[1:]+nodes[:-1])[selected]/2])
        knots=np.r_[np.repeat(basis.cuts[0],3),basis.cuts,np.repeat(basis.cuts[-1],3)]
        basis.spline=BSpline(knots,np.eye(len(knots)-4)[:,3:-3],3,extrapolate=False)
        basis.radials=basis.spline.c.shape[1];basis.size=3*basis.radials*modes
        basis.scale=np.repeat(np.minimum(1.,(knots[7:-3]-knots[3:-7])/.12),modes)
    return basis

def main():
    p=argparse.ArgumentParser();p.add_argument('inputs',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--modes',type=int,default=5);p.add_argument('--refine',type=int,default=0)
    p.add_argument('--waves',type=int,default=5);p.add_argument('--start',type=Path,action='append',default=[])
    args=p.parse_args();model=collar.Collar(args.inputs)
    target=hashlib.sha256(json.dumps(collar.PARAMS,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    def world(t,u):
        _,new,_,W,P=model.evaluate(t,u)
        if np.any((t[:,None]<=.997)&(P[...,0]>=collar.EDGE)):
            raise ArithmeticError('a physical column touches the exact flat material collar')
        parent='none'
        for previous in args.start:
            with np.load(previous,allow_pickle=False) as st:
                if str(st['prior_sha256'])!=parent:raise ValueError('incomplete continuation chain')
                parent=collar.key(previous)
                if str(st['metric'])!=target:raise ValueError('wrong frozen metric')
                basis0=trial_basis(int(st['modes']),int(st['resolution']))
                new+=basis0.jets(t,u,st['coordinate'])
        return new,W
    basis=trial_basis(args.modes,args.refine)
    tmesh,umesh=vector.mesh(model.g)
    t=np.unique(np.r_[np.linspace(0,1,111),tmesh[::3],basis.cuts,(basis.cuts[1:]+basis.cuts[:-1])/2,
                      model.g.base.ends, model.g.sp.t,model.g.conformal_breaks,.11464285714285716,.182957672,
                      .21284174647512638,.21280708520717953,collar.START,collar.EDGE])
    u=np.unique(np.r_[np.linspace(0,np.pi/2,75),umesh[::5],.027240391996316563,.1326249979803088,.49881291855841436])
    X,W=vector.fetch(world,t,u)
    dz=vector.direction(t,u,X,W,basis,.0004,args.waves,True)
    # Simultaneous nonlinear testing on the old guard and an independent shifted full mesh.
    t1,u1=vector.original_grid(model.g,model.ch)
    steps=[0.,1.,.5,.25,.125,.05,.02,.006,.002]
    cand=[s*dz for s in steps]
    res=[]
    for radial,angle in [(tmesh,umesh),(t1,u1)]:
        res.append(vector.audit(world,basis,radial,angle,cand))
    ok=[i for i in range(1,len(steps)) if all(vector.guard(v[i],v[0],True) for v in res)]
    print(json.dumps({'metric':target,'modes':args.modes,'resolution':args.refine,'valid_indices':ok}),flush=True)
    if ok:
        j=min(ok,key=lambda k:max(v[k]['peak'] for v in res))
        np.savez_compressed(args.output,metric=target,modes=args.modes,resolution=args.refine,
            coordinate=cand[j],prior_sha256=collar.key(args.start[-1]) if args.start else 'none')
        print(json.dumps({'work':str(args.output),'sha256':collar.key(args.output),'step':steps[j],
                          'accepted_grids':[v[j] for v in res]}),flush=True)
if __name__=='__main__':main()
