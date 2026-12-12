"""Compare two directly bound thick physical movies with the same initial normal support and material tensor."""
from fractions import Fraction as F
from pathlib import Path
import json
import os
import subprocess
import numpy as np
from scipy.optimize import minimize
import attained_joint_world_stresses as stress
import sharper_supported_initial_cover as proof
from attained_stress_window import main as baseline
from returned_protected_stress_identity import RUN,HASH,PRICE,NET

OUT='complete_fixed_initial_tensor_of_the_new_anchored_stresses_below_a_real_directed_period_field_witness.json'
OLD_REPORT='two_independent_harmonic_period_responses_on_slack_parts_of_the_complete_attained_world.json'
OLD_PAR='new_mark_preserving_quintic_world_after_correcting_its_real_harmonic_periods_in_slack_regions.npz'
OLDER=48956695372
OLDER_HASH='2562994477d88b2a2d0c70012b9b83d2db6b21262d9b9f87d516ef3915a75794'

def peak_sites(p,K0,K1,extra):
    datum,rec,a0,end,axes,cut,a,K,joined,j0=stress.recover(p)
    _,tk,den,ep,R,cap,guards,cells,nodes,scales,_=datum
    if not np.array_equal(K0[0],K1[0]) or not np.array_equal(K0[0],K[0]):raise ValueError('different initial Cartesian net')
    nx,ny=K.shape[1:3];scale=scales[-1]/stress.old.UNIT;r=float(cap/10)
    def evals(q):
        basis=stress.old.parent.core.parent.geom.Basis(q,nx,ny,2)
        T,N,DN=stress.early.raw(K0,tk,den,scales,nodes,basis,0.)
        T+=np.tensordot(a0/stress.early.UNIT,stress.early.modes(N,DN,r),axes=1)+np.tensordot(a/stress.local.UNIT,stress.local.columns(N,DN,r,axes,cut),axes=1)
        W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
        return [stress.old.contraction.generalized(W@(scale*basis.jets(net[-1]/den)[:,1:3]))[1] for net in (K0,K1)]
    q=np.unique(np.vstack([stress.old.parent.core.parent.points((83,89),.377),stress.old.parent.core.parent.points((73,79),.649),extra]),axis=0)
    e=evals(q);points=list(extra)
    for which,score in enumerate(e):
        seeds=[]
        for k in np.argsort(score)[::-1]:
            if all(np.linalg.norm((q[k]-v+.5)%1-.5)>.017 for v in seeds):seeds.append(q[k])
            if len(seeds)==7:break
        for v in seeds:
            def cost(x):return -evals((x%1).reshape(1,2))[which].item()
            sol=minimize(cost,v,method='Nelder-Mead',options=dict(maxiter=90,xatol=2.e-9,fatol=2.e-10,initial_simplex=np.array([v,v+[.002,0.],v+[0.,.002]])))
            for w in (v,sol.x):points.append((np.rint((w%1)*(1<<26))/(1<<26))%1)
    return np.unique(np.vstack(points),axis=0),float(scale)

def run(meta,o):
    p=Path('previous');source=json.loads((p/PRICE).read_text());history=json.loads((p/OLD_REPORT).read_text())
    j=source['selected'];oldj=history['selected']
    if j is None or not source['finished'] or source['parent']!=OLDER or source['parent_zip']!=OLDER_HASH or not source['trial'][j]['tube']['complete'] or not source['trial'][j]['endpoint']['valid']:raise ValueError('no accepted changed body')
    if oldj!=3 or not history['finished'] or not history['trial'][3]['tube']['complete'] or history['source']!=meta['source'] or history['source_zip']!=meta['zip']:raise ValueError('different protected period field')
    with np.load(p/OLD_PAR,allow_pickle=False) as before,np.load(p/NET,allow_pickle=False) as after:
        K=before['net'];Y=after['net'];den=int(before['denominator'])
        if int(after['choice'])!=j or int(after['parent'])!=OLDER or str(after['zip'])!=OLDER_HASH or int(before['source'])!=meta['source'] or int(before['choice'])!=3 or int(after['denominator'])!=den or not np.array_equal(before['clock'],after['knots']) or not np.array_equal(before['fixed_cap_coefficients'],after['initial_cap_coefficients']) or np.max(abs(Y))>=2**53 or not np.array_equal(Y[:2],K[:2]):raise ValueError('the complete new field failed its physical identity checks')
    if den<=0 or den&(den-1):raise ArithmeticError('non-dyadic input nets')
    points,scale=peak_sites(p,K,Y,np.asarray(source['actual'][str(j)]['worst'])[:,1:])
    sites=[]
    for x,y in points:
        i,a,b=proof.relative_coord(x,Y.shape[1]);k,c,d=proof.relative_coord(y,Y.shape[2]);sites.append(f'{i} {k} {a} {b} {c} {d}')
    Path('terminal-comparison.txt').write_text(f'{len(sites)} {scale}\n'+'\n'.join(sites)+'\n')
    (K[-1].astype('<f8')/den).tofile('earlier-terminal.f64')
    with Path('joined-cover.f64').open('wb') as fp:
        for net in Y:(net.astype('<f8')/den).tofile(fp)
    proof.compile_source();cpath=Path('exact_joined_metric.cpp')
    cpp=proof.replace(cpath.read_text(),'load_normal_terms();terminal_points();','load_normal_terms();terminal_points();if(deadline==0)return 0;')
    cpath.write_text(cpp);subprocess.run(['g++','-O3','-std=c++17','-fopenmp','-ffp-contract=off','-fno-fast-math',str(cpath),'-o','exact_joined_metric'],check=True)
    subprocess.run(['./exact_joined_metric','0'],check=True)
    d=np.loadtxt(o/'actual-terminal-rayleigh-intervals.txt',ndmin=2)
    if len(d)!=2*len(points):raise ValueError('some material witnesses were never evaluated')
    old=F(float(d[d[:,1]==0,2].max()))-1;new=F(float(d[d[:,1]==1,2].max()))-1
    estimate=max(float(new),source['actual'][str(j)]['peak']);m=1024
    if estimate+.0005<float(old):
        eps=min(F((old.numerator*m-1)//old.denominator,m),F(int(np.ceil((estimate+.75*(float(old)-estimate))*m)),m))
    else:eps=F(int(np.ceil((estimate+.006)*m)),m)
    if not 0<eps<1:raise ValueError('no admissible full-tensor test')
    lines=Path('joined-cover.meta').read_text().splitlines();v=lines[0].split();v[3]=str(float(eps));lines[0]=' '.join(v);Path('joined-cover.meta').write_text('\n'.join(lines)+'\n')
    D=dict(finished=False,source=RUN,zip=HASH,selected=j,parent_period_correction=oldj,tolerance=[eps.numerator,eps.denominator],directed_old_error_lower=[str(old.numerator),str(old.denominator)],directed_new_error_lower=[str(new.numerator),str(new.denominator)],new_estimate=estimate,point_count=len(points),locations=points.tolist(),source_geometry=source['trial'][j]['tube'],source_endpoints=source['trial'][j]['endpoint'])
    def save():(o/OUT).write_text(json.dumps(D))
    save();print('directed protected world comparison',j,float(old),float(new),estimate,eps,flush=True)
    subprocess.run(['./exact_joined_metric',str(int(os.environ['BOUR_SCIENCE_START'])+296*60)],check=True)
    ledger=np.loadtxt(o/'continuous-joined-material-tile-counts.txt',dtype=np.int64,ndmin=2)
    if ledger.shape!=(Y.shape[1]*Y.shape[2],5) or set(map(tuple,ledger[:,:2]))!={(i,k) for i in range(Y.shape[1]) for k in range(Y.shape[2])} or np.any(ledger[:,2:]<0):raise ValueError('incomplete updated true tensor cover')
    count,good,left=map(int,ledger[:,2:].sum(axis=0));D.update(finished=True,visits=count,positive_leaves=good,remaining=left,complete=left==0,strict_sup_decrease_from_period_field=left==0 and eps<old);save()
    print('complete new protected tensor supremum',j,count,good,left,D['strict_sup_decrease_from_period_field'],flush=True)

if __name__=='__main__':baseline(residual_job=run)
