"""Certify true-space/time bounds of an explicitly reconstructed periodic quintic torus."""
from fractions import Fraction
from pathlib import Path
import json
import subprocess
import numpy as np
from complete_static_harmonic_torus_reach import strings
from certify_dynamic_full_step import NET,MAIN
import continuous_gram_of_the_explicit_world_against_its_initial_sheet as metric
from bounded_new_second_torus_before_complete_slab_proof import ID,ZIP,CHOICE,EDGES,EPS
import reconstruct_and_move_the_full_second_torus_in_a_single_explicit_quintic_world as source


def read(p):
    rec=json.loads((p/source.OUT).read_text())
    if not rec['finished'] or rec['parent']!=source.ID or rec['ref'] is None:raise ArithmeticError('actual second torus world is missing')
    with np.load(p/source.PAR,allow_pickle=False) as z:
        i=int(z['choice']);den=int(z['denominator']);K=z['controls'];kn=z['times'];ref=str(z['ref'])
    if ref!=rec['ref'] or i!=(rec['selected'] or 0):raise ArithmeticError('different retained coordinates')
    if i!=CHOICE:
        if CHOICE!=rec['independently_accepted_against_the_same_physical_initial_metric']:raise ValueError('unselected physical coefficients')
        with np.load(p/'unoptimized_explicit_second_torus_reference_coefficients.npz') as z:
            base=z['controls'];bd=int(z['denominator'])
            if not np.array_equal(kn,z['times']):raise ArithmeticError('different world nodes')
        with np.load(p/'independently_accepted_world_against_the_same_exact_initial_metric.npz') as z:
            if int(z['choice'])!=CHOICE or int(z['denominator'])!=bd:raise ArithmeticError('different physical initial-metric option')
            den=bd*int(z['gain_denominator']);K=base.astype(np.int64)*(den//bd)+z['increment'].astype(np.int64)*int(z['numerator'])
    if CHOICE not in rec['complete_geometry'] or str(CHOICE) in rec['rational_overloads']:raise ValueError('the selected shape already has a working-radius failure')
    ep=rec['ends'][CHOICE]
    if not ep['valid'] or K.ndim!=4 or tuple(K.shape[1:])!=(*source.SH,3):raise ArithmeticError('endpoints or input dimensions')
    if den<=0 or den&(den-1) or max(abs(int(K.min())),abs(int(K.max())))>=2**53:raise ArithmeticError('exact binary input required')
    return K,kn,den,Fraction(*ep['D_rational']),rec


def choose(kn,rec,idx):
    if EDGES!='first physical contact cover':
        z=np.asarray(EDGES,int)
    else:
        hot=rec['peak_geometry_times'][idx]
        z=np.r_[0,len(kn)-2,np.searchsorted(kn,np.r_[hot,np.linspace(0,1,7)],side='right')-1]
    return np.unique(np.clip(z,0,len(kn)-2))


def geometry(K,D,den,edges):
    prm='constexpr int n=77,m=87;';base,paths,ext=strings()
    if base.count(prm)!=1:raise ArithmeticError('unknown physical grid in the contact evaluator')
    base=base.replace(prm,'constexpr int n=%d,m=%d;'%K.shape[1:3])
    Path('actual_dyadic_second_contacts.cpp').write_text(base+paths+ext+NET+MAIN)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','actual_dyadic_second_contacts.cpp','-o','actual_dyadic_second_contacts'],check=True)
    if max(D.numerator,D.denominator)>=2**53:raise ArithmeticError('diameter must enter interval arithmetic exactly')
    f=Path('world/world-time-spline-sites.bin')
    try:
        with f.open('wb') as stream:
            for x in K:(x.astype('<f8')/den).tofile(stream)
        Path('chosen-full-step-slabs.txt').write_text(''.join('%d 4294967296\n'%int(i) for i in edges))
        subprocess.run(['./actual_dyadic_second_contacts',str(D.numerator),str(D.denominator)],check=True)
    finally:f.unlink(missing_ok=True)
    rows=np.loadtxt('world/continuous-new-full-step-slab-counts.txt',dtype=np.int64,ndmin=2)
    if not np.array_equal(edges,rows[:,0]):raise ArithmeticError('missing physical interval')
    return dict(visits_focal=int(rows[:,2].sum()),focal_open=int(rows[:,5].sum()),
                pair_visits=int(rows[:,6].sum()),pair_open=int(rows[:,-1].sum()))


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,kn,den,D,r=read(p);edges=choose(kn,r,CHOICE)
    S=dict(finished=False,source=ID,zip=ZIP,choice=CHOICE,edges=edges.tolist(),time_intervals=len(kn)-1,
           D=[D.numerator,D.denominator],radius='one tenth of the certified initial upper diameter')
    output=o/'true_continuous_cells_of_the_new_explicit_second_torus_and_its_frozen_initial_metric.json'
    write=lambda:output.write_text(json.dumps(S))
    write();S['geometry']=geometry(K,D,den,edges);write()
    if EPS is not None:
        e=Fraction(*EPS);S['metric']=metric.run(K,den,e,edges);write()
    all_edges=len(edges)==len(kn)-1
    S['complete_reach']=all_edges and S['geometry']['pair_open']==0 and S['geometry']['focal_open']==0
    S['complete_initial_comparison']=bool(all_edges and 'metric' in S and S['metric']['remaining']==0)
    S['finished']=True;write();print('own initial diameter and whole-edge geometry/metric of the actual reconstructed second torus',S,flush=True)


if __name__=='__main__':main()
