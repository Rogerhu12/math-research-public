"""Complete marked harmonic energies on the certified five-clock physical torus.

Exact energy bounds are computed on the raw spline images. Area scaling
and the five identity-isotopic material layers preserve these energies.
The same class is used on both surfaces in every directed comparison.
"""
from pathlib import Path
from fractions import Fraction
import subprocess
import numpy as np
from scipy.linalg import eigvalsh
from scipy.ndimage import spline_filter
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points
from direct_positive_harmonic_torus import SH,DEN
from complete_geometric_coverage_of_the_frozen_metric_world import actual
from exact_periods import Periods
from certify_complete_areas_and_material_motion import fr
from constant_area_parallel_repair import report
import directed_hodge,spline

def fit(X,grid,B,return_controls=False):
    T=B.jets(X/DEN)[:,1:3].reshape(*grid,2,3);p=Periods(T)
    if not return_controls:return p.H
    raw=np.stack(np.meshgrid(np.arange(SH[0])/SH[0]+.125,np.arange(SH[1])/SH[1],indexing='ij'),axis=-1)
    y=p.U-raw
    comp=[spline_filter(y[...,k],order=5,mode='grid-wrap') for k in range(2)]
    field=np.stack([*comp,np.zeros(SH)],axis=-1)
    fixed=np.rint(field*2**35)/2**35
    if np.max(abs(B.jets(fixed)[:,0,:2].reshape(*SH,2)-y))>1.e-6:raise ArithmeticError('trial 1-form lift and actual spline knots differ')
    return fixed
def measure(P):
    H=P[0]*P[2]-P[1]*P[1]
    if H<=0:raise ArithmeticError('singular measured trial')
    return H
def main():
    ctx.prec=160;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f,K0,K,_=actual(lambda n:np.load(p/n))
    src=np.load(p/'one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    target=int(np.where(f['time']==float(src['section']))[0][0]);ids=np.unique(np.r_[np.arange(0,len(K),7),len(K)-1,target])
    grid=(35,41);B=Basis(points(grid),*SH,1);hs=[fit(K[i],grid,B) for i in ids];ref=fit(K0[target],grid,B)
    a,b=max(((i,j) for i in range(len(ids)) for j in range(len(ids))),key=lambda z:eigvalsh(hs[z[0]],hs[z[1]])[-1])
    c=max(range(len(ids)),key=lambda i:max(eigvalsh(hs[i],ref)[-1],eigvalsh(ref,hs[i])[-1]))
    use=list(dict.fromkeys(map(int,(ids[a],ids[b],ids[c]))));bodies=[K0[target],*[K[i] for i in use]]
    keys=['reference_'+str(target),*['physical_'+str(i) for i in use]]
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
    pairs=[]
    for a,A in enumerate(bounds):
        for b,B0 in enumerate(bounds):
            if a==b:continue
            det=measure(A);best=arb(1);direction=(0,0)
            for i in range(25):
                for j in range(-24,25):
                    if np.gcd(i,abs(j))!=1:continue
                    def energy(m):return i*i*m[0]+2*i*j*m[1]+j*j*m[2]
                    ratio=(energy(A)/(det*energy(B0))).lower()
                    if ratio>best:best=ratio;direction=(i,j)
            power=2 if 0 in (a,b) else 1
            eps=((best**power-1)/(best**power+1)).lower()
            pairs.append(dict(larger=keys[a],smaller=keys[b],class_vector=direction,ratio_lower=str(best),
                              fixed_reference=bool(power==2),relative_error_lower=str(eps)))
    pair=max((x for x in pairs if not x['fixed_reference']),key=lambda x:float(arb(x['relative_error_lower']).mid()))
    one=max((x for x in pairs if x['fixed_reference']),key=lambda x:float(arb(x['relative_error_lower']).mid()))
    print('two actual physical phases under every continuous material registration',pair,flush=True)
    print('one physical phase against the frozen embedded marked metric',one,flush=True)
    report(o,'complete_marked_dirichlet_energy_for_the_certified_period_corrected_physical_movie_and_its_frozen_metric.json',
           dict(keys=keys,counts=counts,measures=[[str(v) for v in m] for m in bounds],any_common=pair,fixed_reference=one,all_pairs=pairs))
if __name__=='__main__':main()
