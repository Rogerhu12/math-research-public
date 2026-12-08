"""Subdivide only material side cells contributing to the Green area-chain discrepancy on the fixed ninth sphere."""
import json
import sys
from pathlib import Path
import numpy as np
from closed_rational_ritz import Grid, Q, RadialPrimitive, CurvatureMetric, audit
from signed_fitted_height import BLOCKS
from joined_material import member
from fitted_both_edges import Fitted, build_model
from global_height_inclusion import FreeHeight
from tilted_height_world import ROT, Speed
from frozen_shape_step import ScalarFields, save_report
from ray_graph_world import A, Functions
from world_height_and_ray import Shape
import strong_polar_source as polar


class SideWorld:
    def __init__(self, cfg, root):
        def read(archive, name, keys):
            with np.load(member(root / str(cfg[archive]), name)) as z:
                return [z[k] for k in keys]
        polar.DEL = .00060
        core_cfg = dict(cfg, parent_member='complete-fourteenth-carrier-frozen-fine-base-and-all-world-coefficients.npz')
        base, _ = build_model(core_cfg, root)
        self.atlas = Fitted(base, cfg['speed_coefficients'], save_stress=True)
        self.atlas.window = self
        base, hi, self.yc = read('actual_speed_archive',
            'first-genuine-free-height-on-the-two-fixed-clipping-interfaces.npz', ['base', 'hi', 'c'])
        self.vertical = FreeHeight(base, float(hi), len(self.yc) + 3)
        lo, hi, self.tc = read('actual_tilt_archive','accepted-complete-mirror-height-pair-and-two-real-Green-prices.npz',
                               ['lo','hi','c'])
        self.tilt = Speed(float(lo), float(hi), len(self.tc)+3)
        span, deg, coef = read('actual_spectral_archive',
            'accepted-physical-spectral-height-on-the-entire-mirrored-sphere.npz', ['span','degree','coefficients'])
        self.rays = [(Functions(span,int(deg)), coef)]
        span, coef = read('first_frozen_step_archive','accepted-closed-spectral-sphere-after-the-frozen-radial-density-step.npz',
                          ['span','coeff'])
        self.rays.append((ScalarFields(span),coef))
        span, coeffs = read('four_steps_archive','closed-world-after-the-two-measure-frozen-metric-corrections.npz',
                            ['span','all_new_coefficients'])
        self.rays.extend((ScalarFields(span),c) for c in coeffs)
        span, self.last = read('physical_archive',cfg['parent_member'],['span','controls'])
        self.shape = Shape(span)
        if len(coeffs)!=4 or len(self.last)!=5:
            raise ArithmeticError('unexpected fixed-world composition')
        self.cache = {}
    def add(self, *args):
        pass
    def evaluate(self,x,t):
        key = (x.tobytes(),float(t))
        if key in self.cache:
            return self.cache[key]
        self.atlas.tensors('side',x,float(t))
        code, xx, tt, W, D = self.atlas.records.pop()
        if code!=2 or not np.array_equal(xx,x) or tt!=t:
            raise ArithmeticError('incorrect original side registration')
        X = W[:,0].copy()
        height, speed, _ = self.vertical.values(X[:,1],self.yc)
        X[:,1] = height
        D = D.copy()
        D[:,:,1] *= speed[:,None]
        X = X@ROT.T
        D = D@ROT.T
        for axis in (1,2):
            height, speed, _ = self.tilt.values(X[:,axis],self.tc)
            X[:,axis] = height
            D[:,:,axis] *= speed[:,None]
        X = X@ROT
        D = D@ROT
        for fun,c in self.rays:
            f, df = fun.jets(X,c,1)
            scale = np.exp(f[:,None]*A)
            D = scale[:,None,:]*(D+(D@df[:,:,None])*(X*A)[:,None,:])
            X = X*scale
        for c in self.last:
            X,D = self.shape.map(X,D,c)
        area = np.linalg.norm(np.cross(D[:,0],D[:,1]),axis=1)
        if not np.all(np.isfinite(area)) or min(area)<=0:
            raise ArithmeticError('real side rank failed')
        density = area[:,None,None]*np.linalg.inv(D@D.transpose(0,2,1))
        self.cache[key] = X,D,area,density
        return self.cache[key]


def refine(lv, selected, parts, world, check=False):
    grid = Grid(lv,2,2)
    arrays = [[],[]]
    new_edges = [lv['side'][0]]
    active = set(selected)
    for j,(lo,hi) in enumerate(zip(lv['side'],lv['side'][1:])):
        new_edges.extend(np.linspace(lo,hi,parts+1)[1:] if j in active else [hi])
    start=0
    max_errors=np.zeros(4)
    calls=0
    for b,j,k,x,t,_,density,area in grid.quadrature():
        end=start+len(x)
        if b!=2 or j not in active:
            arrays[0].append(area)
            arrays[1].append(density)
        else:
            if check:
                xr,dr,ar,ai=world.evaluate(x,t)
                for h,(new,old) in enumerate(zip((xr,dr,ar,ai),(lv['X'][start:end],lv['D'][start:end],area,density))):
                    max_errors[h]=max(max_errors[h],float(np.max(abs(new-old)/(1+abs(old)))))
                calls+=len(x)
            if k==0:
                sub=np.linspace(lv['side'][j],lv['side'][j+1],parts+1)
                for lo,hi in zip(sub,sub[1:]):
                    for node in Q:
                        _,_,ar,ai=world.evaluate(x,lo+(hi-lo)*node)
                        arrays[0].append(ar);arrays[1].append(ai)
        start=end
    if check:
        print('FROZEN_PHYSICAL_WORLD_RECOMPOSITION_OVERLAP',calls,max_errors.tolist(),flush=True)
        if max(max_errors)>3e-8:
            raise ArithmeticError(('physical or material replay diverges',max_errors.tolist()))
    out={k:lv[k] for k in ['angles',*BLOCKS[:8]]}
    out.update(side=np.array(new_edges),area=np.concatenate(arrays[0]),A=np.concatenate(arrays[1]))
    return out,max_errors


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    base=root/str(cfg['physical_archive'])
    g=CurvatureMetric()
    with np.load(member(base,'one-positive-curvature-screened-material-weight-for-all-real-sphere-steps.npz')) as z:
        if not np.array_equal(z['knots'],g.knots):raise ArithmeticError('target knots')
        g.coeff[:]=z['coeff']
    target=RadialPrimitive(g)
    lv=[]
    for j in range(2):
        with np.load(member(base,f'closed-sphere-two-measure-Green-fields-and-current-loads-{j}.npz')) as z:
            lv.append({k:z[k] for k in ['angles','X','D','A','area',*BLOCKS[:8]]})
    old={}
    for j in range(2):
        with np.load(member(root/str(cfg['old_fields_archive']),
               f'new-conforming-Green-solution-{j}-angular-2-radial-3.npz')) as z:
            if not np.array_equal(z['side'],lv[j]['side']) or not np.array_equal(z['angles'],lv[j]['angles']):
                raise ArithmeticError('registered saved Green mismatch')
            old[j]=z['green']
    world=SideWorld(cfg,root)
    a=lv[1]['side'][58];b=lv[1]['side'][60]
    selections=[]
    for data in lv:
        edges=data['side']
        ids=np.flatnonzero((edges[:-1]<b-3e-15)&(edges[1:]>a+3e-15))
        selections.append(ids)
    if list(selections[1])!=[58,59]:
        raise ArithmeticError('fine side cell identity')
    print('TRUE_INTERVALS_FOR_THE_TWO_TARGETED_CELLS',float(a),float(b),
          [[(int(j),float(d['side'][j]),float(d['side'][j+1])) for j in jj] for d,jj in zip(lv,selections)],flush=True)
    reports=[];old_test=[Grid(d,2,2) for d in lv];new_test={};sols={}
    for j in range(2):
        for order in cfg['subdivisions']:
            d,errors=refine(lv[j],selections[j],order,world,check=order==cfg['subdivisions'][0])
            new_test[j,order]=Grid(d,2,2)
            np.savez_compressed(out/f'true-missing-side-metric-{j}-split-{order}.npz',side=d['side'],
                                original_cells=selections[j],overlap_error=errors,
                                new_side_area=d['area'].reshape(-1),new_density=d['A'])
            trial=Grid(d,2,3)
            c,err=trial.ritz()
            sols[j,order]=(trial,c)
            np.savez_compressed(out/f'fixed-ninth-world-radial-cubic-{j}-split-{order}.npz',
                                green=c,angles=trial.ang,angular_order=2,radial_order=3,**{k:d[k] for k in BLOCKS[:8]})
            print('NEW_LOCAL_RITZ_ONLY',j,order,int(trial.n),err,flush=True)
    def assess(j,m,trial,c,k,n,test):
        r=audit(trial,c,test,target)
        r.update(source_level=j,split=m,verification_level=k,verification_split=n,dofs=int(trial.n))
        reports.append(r)
        save_report(out,'same-world-local-side-refinement-and-independent-prices.json',reports)
        print('TARGETED_WORLD_AREA_AND_GREEN_VARIATION',json.dumps(r,default=lambda q:q.item()),flush=True)
    for j in range(2):
        for k in range(2):
            n=cfg['subdivisions'][-1]
            assess(j,1,Grid(lv[j],2,3),old[j],k,n,new_test[k,n])
    for (j,m),(trial,c) in sols.items():
        for (k,n),test in new_test.items():
            if (j,m)==(k,n) or n==cfg['subdivisions'][-1] or m==cfg['subdivisions'][-1]:
                assess(j,m,trial,c,k,n,test)

if __name__=='__main__':main()
