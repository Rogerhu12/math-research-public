"""Closed implicit Whitney/skin carriers from the full BM ribbon's inward centers.

GUDHI 3.11.0 computes both filtrations on the same exact-predicate Delaunay
complex. An active-variance interval on every mixed cell measures the entire
continuous finite-site skin. The source curve, smooth infinite-ribbon limit,
a closed-surface material flow and independent metric remain separate checks.
"""
import argparse
from itertools import combinations
import json
import os
import time

for name in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[name]=os.environ.get('TORUS_BLAS_THREADS','1')

import gudhi
import numpy as np
from scipy.spatial.distance import cdist
from torsion_helix_true_band_minimax import ROWS, Core, ScientificCheckpoint, json_safe, RETURN_SHA

MINIMAX_SHA='f7359cfe48ef675ec0529446d333f4b487e967b15c51eb6db38bb2f73d56986f'
MATERIAL={6:(.7609841461008627,.9030357969549401),
          4:(.6583850527105658,1.0294772969279262)}


def all_faces(simplex, max_size=None):
    end=len(simplex) if max_size is None else max_size
    for k in range(1,end+1):
        yield from combinations(simplex,k)


class Mixed:
    def __init__(self,centers):
        self.centers=centers
        complex3=gudhi.DelaunayComplex(points=centers.tolist(),precision='exact')
        self.tree=complex3.create_simplex_tree(filtration='alpha',output_squared_values=True)
        cech=complex3.create_simplex_tree(filtration='cech',output_squared_values=True)
        alpha={tuple(sorted(s)):v for s,v in self.tree.get_filtration()}
        small={tuple(sorted(s)):v for s,v in cech.get_filtration()}
        if alpha.keys()!=small.keys() or self.tree.dimension()!=3:
            raise ArithmeticError('Alpha and Cech must use the same complete 3D triangulation')
        if {s[0] for s in alpha if len(s)==1}!=set(range(len(centers))):
            raise ArithmeticError('Input centers unexpectedly coincide')
        far={s:-np.inf for s in alpha}
        faces={}
        for tet,rv in alpha.items():
            if len(tet)==4:
                for face in all_faces(tet):
                    far[face]=max(far[face],rv)
                for tri in combinations(tet,3):
                    faces[tri]=faces.get(tri,0)+1
        for tri,count in faces.items():
            if count==1:
                for s in all_faces(tri):
                    far[s]=np.inf
            elif count!=2:
                raise ArithmeticError('Invalid Delaunay face incidence')
        self.keys=list(alpha)
        self.A=np.array([alpha[s] for s in self.keys])
        self.M=np.array([small[s] for s in self.keys])
        self.B=np.array([far[s] for s in self.keys])
        self.dimension=np.array([len(s)-1 for s in self.keys])
        if np.any(self.B<0) or np.max(self.M-self.A)>2.e-8*max(1.,np.max(self.M)):
            raise ArithmeticError('Inconsistent squared enclosing and empty-ball filtrations')
        self.tree.compute_persistence(homology_coeff_field=2,persistence_dim_max=True)
        self.counts=np.bincount(self.dimension,minlength=4)

    def level(self,r,shrink):
        t=shrink
        scale=t*(1.-t)
        low=np.maximum(0.,(r*r-t*t*self.B)/scale)
        high=np.minimum(self.M,(r*r-t*t*self.A)/scale)
        live=(high>=low-2.e-13*(1.+r*r)) & (high>=-2.e-13)
        if not live.any():
            raise ArithmeticError('No zero-level mixed cell')
        va=np.where(live,np.maximum(0.,high),-np.inf)
        idx=int(np.argmax(va))
        maxvar=va[idx]
        g2=r*r-t*maxvar
        # For t=1/2 the global bound is attained in the limit of the smooth
        # patches. The general-t formula is a lower bound.
        radius=min(1.,(1.-t)/t)*np.sqrt(max(0.,g2))
        alpha_level=r*r/t
        betti=self.tree.persistent_betti_numbers(alpha_level,alpha_level)
        counts=np.bincount(self.dimension[self.A<=alpha_level],minlength=4)
        euler=int(counts[0]-counts[1]+counts[2]-counts[3])
        if sum((-1)**j*v for j,v in enumerate(betti))!=euler:
            raise ArithmeticError('Independent Euler and persistence checks differ')
        s=self.keys[idx]
        return dict(shrink=t,skin_radius_bound=radius,exact_reach_formula=(t==.5),
            min_gradient=float(np.sqrt(max(0.,g2))/r),critical_cell=list(s),
            critical_centers=self.centers[list(s)],critical_squared_values=dict(
            alpha=self.A[idx],meb=self.M[idx],max_voronoi=self.B[idx] if np.isfinite(self.B[idx]) else 'unbounded'),
            max_active_variance=maxvar,active_cell_counts=np.bincount(self.dimension[live],minlength=4),
            min_filtration_threshold_gap=np.min(abs(self.A-alpha_level)),
            alpha_subcomplex_counts=counts,betti=betti,euler=euler,
            one_torus_homology=(list(betti[:3])==[1,1,0]),delaunay_counts=self.counts)


def analytic_controls():
    points=np.array([[0.,0.,0.],[2.,0.,0.],[0.,7.,0.],[0.,0.,8.]])
    model=Mixed(points)
    first=model.level(.47,.5)
    neck=model.level(1.,.5)
    error=max(abs(first['skin_radius_bound']-.47),abs(neck['skin_radius_bound']-np.sqrt(.5)))
    if error>2.e-10 or first['betti'][0]!=4 or neck['betti'][0]!=3:
        raise ArithmeticError('Separated spheres or two-sphere neck control failed')
    return dict(error=error,separated=first,neck=neck)


def sample(core,ns,nu,width):
    us=np.linspace(-width,width,nu)
    points=[]; normals=[]; labels=[]
    for j,u in enumerate(us):
        # Different rows avoid artificial coplanar vertical columns. Offset
        # vanishes on the midline. Every point lies on the actual signed band.
        offset=((j-(nu-1)/2)*.2718281828459045)%1.
        t=2*np.pi*(np.arange(ns)+offset)/ns
        y,tan,n,b,k=core.frame(t)
        nvec=(n+u*tan)/np.hypot(1.,u)
        nvec=nvec/np.linalg.norm(nvec,axis=1)[:,None]
        points.append(y+u*b);normals.append(nvec)
        labels.extend([[float(v),float(u)] for v in t])
    return np.concatenate(points),np.concatenate(normals),np.asarray(labels)


def evaluate(core,row,r,ns,nu,width,shrinks):
    p,n,labels=sample(core,ns,nu,width)
    c=p-r*n
    d2=cdist(c,c,'sqeuclidean')
    di=np.unravel_index(np.argmax(d2),d2.shape)
    diam=np.sqrt(d2[di])+2*r
    # At p_i the one-sided derivative toward a mixture with site c_j is
    # t*|c_j-c_i|²-2r*n_i.(c_j-c_i). Convexity makes this an iff test.
    numer=2*r*(n@c.T-np.einsum('ij,ij->i',n,c)[:,None])
    mask=~np.eye(len(c),dtype=bool)
    div=np.full_like(d2,-np.inf)
    np.divide(numer,d2,out=div,where=mask&(d2>0))
    ij=np.unravel_index(np.argmax(div),div.shape)
    tneed=div[ij]
    outside=cdist(c,p+r*n)
    oi=np.unravel_index(np.argmin(outside),outside.shape)
    model=Mixed(c)
    height,phase=MATERIAL[row['index']]
    records=[]
    for t in shrinks:
        q=model.level(r,t)
        jj=list(q['critical_cell'])
        q.update(critical_material_labels=labels[jj],rank=row['index'],s_samples=ns,u_rows=nu,
                 halfwidth=width,inward_r=r,skin_D=diam,center_D=diam-2*r,
                 supporting_D_labels=labels[list(di)],minimum_jet_shrink=tneed,
                 offending_jet_labels=labels[list(ij)],min_nonself_jet_slack=np.min((t*d2-numer)[mask]),
                 all_finite_jets_interpolate=bool(t>=tneed-3.e-11),
                 opposite_ball_margin=np.min(outside)-2*r,opposite_ball_labels=labels[list(oi)],
                 radius_over_D=q['skin_radius_bound']/diam,archived_band_material=height,
                 archived_band_phase=phase,archived_band_material_over_skin_D=height/diam)
        q['simultaneous_finite_seed_geometry']=bool(q['one_torus_homology'] and
            q['all_finite_jets_interpolate'] and q['radius_over_D']>=.1 and height/diam>=.3)
        records.append(q)
    return records


def score(row):
    # Geometry-first selection still exposes all failed doors in the archive.
    return (row['one_torus_homology'] and row['all_finite_jets_interpolate'],
            min(row['radius_over_D']/.1,row['archived_band_material_over_skin_D']/.3),
            row['radius_over_D'])


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--ranks',type=int,nargs='+',default=[6,4])
    ap.add_argument('--radius-fractions',type=float,nargs='+',default=[.68,.715,.75,.785,.82,.855,.895,.94])
    ap.add_argument('--shrinks',type=float,nargs='+',default=[.39,.43,.47,.5,.54,.59])
    ap.add_argument('--s-levels',type=int,nargs='+',default=[36,72,120])
    ap.add_argument('--u-levels',type=int,nargs='+',default=[3,5,7])
    ap.add_argument('--finalists',type=int,default=2)
    ap.add_argument('--width',type=float,default=.015)
    ap.add_argument('--checkpoint-file',default=os.environ.get('SKIN_CHECKPOINT_FILE','skin_checkpoints.jsonl'))
    opts=ap.parse_args()
    if (gudhi.__version__!='3.11.0' or len(opts.s_levels)!=len(opts.u_levels)
        or min(opts.s_levels)<12 or min(opts.u_levels)<3 or any(k%2!=1 for k in opts.u_levels)
        or any(i not in MATERIAL for i in opts.ranks) or max(opts.shrinks)>=1.
        or min(opts.shrinks)<=0. or min(opts.radius_fractions)<=0. or opts.finalists<1):
        ap.error('Use gudhi==3.11.0, valid ranks and matched full-band mesh levels')
    start=time.perf_counter_ns()
    cp=ScientificCheckpoint(opts.checkpoint_file)
    try:
        ctrl=analytic_controls()
        cp.save('analytic_global_skin_controls',ctrl)
        summaries=[]
        for rank in opts.ranks:
            row=next(q for q in ROWS if q['index']==rank)
            core=Core(row,stored_period=row['source_period'])
            cp.save('true_whole_ribbon_skin_input',dict(rank=rank,source_row=row,
                 minimax_job=143449981913,minimax_sha256=MINIMAX_SHA,orbit_sha=RETURN_SHA,
                 material_and_phase=MATERIAL[rank],gudhi=gudhi.__version__))
            sweep=[row['radius_ceiling']*f for f in opts.radius_fractions]
            for level,(ns,nu) in enumerate(zip(opts.s_levels,opts.u_levels)):
                ranked=[]; metrics=[]
                for r in sweep:
                    out=evaluate(core,row,r,ns,nu,opts.width,opts.shrinks)
                    cp.save('full_analytic_finite_skin_mixed_cells',dict(level=level,rows=out))
                    best=max(out,key=score)
                    ranked.append((score(best),r))
                    for v in out:
                        metrics.append({k:v[k] for k in ('rank','s_samples','u_rows','inward_r','shrink',
                            'skin_D','skin_radius_bound','radius_over_D','archived_band_material_over_skin_D',
                            'minimum_jet_shrink','all_finite_jets_interpolate','betti','simultaneous_finite_seed_geometry')})
                summaries.append(dict(rank=rank,level=level,all=metrics,top=sorted(metrics,key=lambda x:(
                    x['all_finite_jets_interpolate'] and list(x['betti'][:3])==[1,1,0],
                    min(x['radius_over_D']/.1,x['archived_band_material_over_skin_D']/.3)),reverse=True)[:3]))
                ranked.sort(reverse=True)
                sweep=[value for _,value in ranked[:opts.finalists]]
        result=dict(options=vars(opts),science_ns=time.perf_counter_ns()-start,
             analytic_control_error=ctrl['error'],official_minimax=MINIMAX_SHA,summaries=summaries,
             limits='The finite input sites define actual global skin surfaces. Continuous ribbon sampling, smooth relative completion, inherited metric and a genuine slide are separate conditions.')
        print(json.dumps(json_safe(result),sort_keys=True,allow_nan=False),flush=True)
    finally:
        cp.close()
        print('WHITNEY_GLOBAL_SKIN_EXECUTION_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()
