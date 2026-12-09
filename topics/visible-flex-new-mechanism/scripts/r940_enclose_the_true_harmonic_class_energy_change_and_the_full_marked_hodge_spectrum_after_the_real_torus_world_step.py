"""Enclose both sides of the actual change in the registered harmonic energy spectrum.
Use the common physical spline integration, preserving the same registered cycles.
"""
from pathlib import Path
from fractions import Fraction
import hashlib
import json
import subprocess
import numpy as np
from scipy.linalg import eigvalsh
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points
from direct_positive_harmonic_torus import SH,DEN
from period_world_trial import actual
from full_earlier_world_hodge import fit,measure
from certify_complete_areas_and_material_motion import fr
from constant_area_parallel_repair import report
import directed_hodge,spline

def integrate(bodies,o):
    true=Basis(points(SH),*SH,1);trial=np.stack([fit(v,SH,true,True) for v in bodies])
    (o/'world-time-spline-sites.bin').write_bytes((np.stack(bodies).astype('<f8')/DEN).tobytes())
    (o/'registered-chart-spline-sites.bin').write_bytes(trial.astype('<f8').tobytes())
    base=spline.CPP.replace('int main(int argc,char**argv){','int original_spline_main(int argc,char**argv){')
    if base.count('constexpr int n=81,m=73;')!=1:raise ArithmeticError('unknown spline cell dimensions')
    base=base.replace('constexpr int n=81,m=73;',f'constexpr int n={SH[0]},m={SH[1]};')
    extra=directed_hodge.SOURCE.split('int run(){')[0]+r'''
int run(int last){
    setup();gauss_setup();ofstream out("world/actual-hodge-enclosures.txt");out<<hexfloat;
    for(int i=0;i<last;i++){
        visits=leaves=height=0;Measure m=whole(i);out<<i;
        for(auto z:m)out<<" "<<z.l<<" "<<z.h;
        out<<defaultfloat<<" "<<visits<<" "<<leaves<<" "<<height<<"\n"<<hexfloat;out.flush();
        cout<<"complete marked trial energy on actual certified shape "<<i<<" "<<visits<<" "<<leaves<<endl;
    }return 0;
}
}
int main(int argc,char**argv){return marked_energy::run(stoi(argv[1]));}
'''
    Path('marked.cpp').write_text(base+extra)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','marked.cpp','-o','marked'],check=True)
    try:subprocess.run(['./marked',str(len(bodies))],check=True)
    finally:
        (o/'world-time-spline-sites.bin').unlink(missing_ok=True);(o/'registered-chart-spline-sites.bin').unlink(missing_ok=True)
    bounds=[];counts=[]
    for i,row in enumerate((o/'actual-hodge-enclosures.txt').read_text().splitlines()):
        w=row.split()
        if int(w[0])!=i:raise ArithmeticError('wrong energy order')
        z=[fr(Fraction(float.fromhex(x))) for x in w[1:7]]
        M=[arb((z[j]+z[j+1])/2,(z[j+1]-z[j])/2) for j in (0,2,4)]
        bounds.append(M);counts.append(list(map(int,w[7:])))
    if len(bounds)!=len(bodies):raise ArithmeticError('partial energy output')
    return bounds,counts

def Q(M,u):
    x,y=u
    return x*x*M[0]+2*x*y*M[1]+y*y*M[2]
def evbounds(m,u):
    v=Q(m,u)
    return v.lower()/measure(m).upper(),v.upper()
def ratio(m,n,u):
    a,A=evbounds(m,u);b,B=evbounds(n,u)
    return (a/B).lower(),(A/b).upper()
def toplambda(x):
    if x<=2:return arb(1)
    return (x+(x*x-4).sqrt())/2
def distance(a,b):
    # adj of a 2 by 2 symmetric matrix is a fixed orthogonal conjugation.
    # Every true Hodge matrix has determinant one; the second eigenvalue is the reciprocal.
    t=a[0]*b[2]+a[2]*b[0]-2*a[1]*b[1]
    lo=(t/(measure(a)*measure(b))).lower()
    return toplambda(lo).lower(),toplambda(t.upper()).upper()

def main():
    ctx.prec=174;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:np.load(p/n)
    f,root,parent,child,step,index,cap=actual(read)
    old=json.loads((p/'complete_marked_dirichlet_energy_for_the_certified_period_corrected_physical_movie_and_its_frozen_metric.json').read_text())
    refkey=next(k for k in old['keys'] if k.startswith('reference_'))
    rid=int(refkey.split('_')[1])
    known={refkey:list(map(arb,old['measures'][old['keys'].index(refkey)]))}
    # Screening chooses additional genuinely new indices. It does not enter any enclosure.
    grid=(35,41);g=Basis(points(grid),*SH,1);ids=np.unique(np.r_[0,140,np.arange(0,len(child),7),len(child)-1])
    s=np.stack([fit(child[i],grid,g) for i in ids]);target=fit(root[rid],grid,g)
    pair=max(((i,j) for i in range(len(ids)) for j in range(i)),key=lambda v:eigvalsh(s[v[0]],s[v[1]])[-1])
    ref=max(range(len(ids)),key=lambda i:max(eigvalsh(s[i],target)[-1],eigvalsh(target,s[i])[-1]))
    use=np.unique(np.r_[0,140,ids[list(pair)],ids[ref]]).astype(int).tolist()
    bodies=[];unique={};named={}
    for prefix,world,keys in [('parent',parent,[0,140]),('changed',child,use)]:
        for i in keys:
            key=(prefix+'_'+str(i));z=world[i];digest=hashlib.sha256(z.astype('<i8').tobytes()).hexdigest()
            if digest not in unique:
                unique[digest]=len(bodies);bodies.append(z)
            elif not np.array_equal(bodies[unique[digest]],z):
                raise ArithmeticError('physical array equality failed')
            named[key]=[unique[digest],digest]
    bounds,counts=integrate(bodies,o);M={k:bounds[j] for k,(j,d) in named.items()};M.update(known)
    reports={}
    for prefix in ('parent','changed'):
        h=M[prefix+'_140'];l=M[prefix+'_0'];vec=ratio(h,l,(11,12))
        rad=distance(h,l);init=distance(l,M[refkey])
        reports[prefix]=dict(class_140_over_0=list(map(str,vec)),full_direction_140_0=list(map(str,rad)),
                             full_direction_initial_reference=list(map(str,init)))
    a=arb(reports['parent']['class_140_over_0'][0]);b=arb(reports['changed']['class_140_over_0'][1])
    reports['certified_fixed_class_ratio_reduction_on_140_0']=str((a-b).lower())
    allpairs=[]
    for j,i in enumerate(use):
        for k in use[:j]:
            lo,hi=distance(M['changed_'+str(i)],M['changed_'+str(k)])
            allpairs.append(dict(i=i,j=k,lambda_lower=str(lo),lambda_upper=str(hi),
                                 common_epsilon_lower=str(((lo-1)/(lo+1)).lower())))
    best=max(allpairs,key=lambda x:float(arb(x['lambda_lower']).mid()))
    targetpair=[]
    for i in use:
        lo,hi=distance(M['changed_'+str(i)],M[refkey]);ll=lo*lo
        targetpair.append(dict(i=i,lambda_lower=str(lo),lambda_upper=str(hi),
                               error_lower=str(((ll-1)/(ll+1)).lower())))
    print('directed comparison at actual parent and changed control knots',reports,flush=True)
    print('actual changed world under every continuous material registration',best,flush=True)
    report(o,'strict_parent_and_changed_harmonic_class_energy_and_full_hodge_comparison_on_the_actual_physical_update.json',
           dict(evaluated_gain=24,original_solver_choice=int(step['selected']),trial_index=index,same_entire_physical_world=bool(np.array_equal(child,parent)),active=use,
                physical_control_hashes=named,counts=counts,matrices={k:list(map(str,v)) for k,v in M.items()},
                directed_comparison=reports,all_new_pairs=allpairs,all_fixed_reference=targetpair))
if __name__=='__main__':main()
