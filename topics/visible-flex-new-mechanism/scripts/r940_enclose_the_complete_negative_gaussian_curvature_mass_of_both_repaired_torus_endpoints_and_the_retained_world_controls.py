"""Directed sign-mass integration of the actual parallel endpoints and world layers."""
import json,os,subprocess
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from flint import ctx
import r940_enclose_the_true_parallel_area_increment_and_both_actual_material_chords_on_a_complete_compactly_repaired_torus as ep
A=ep.A
def main():
    ctx.prec=144;t,part=ep.prepare(include_marks=False);j=t//2
    old=np.load(next(Path('four-world').rglob('true-harmonic-material-world-torus-with-its-actual-nine-time-shape-coefficients.npz')))
    new=np.load(next(Path('new-repair').rglob('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz')))
    if new['selected_multiplier']!=1:raise ArithmeticError('wrong physical proposal')
    compact_zero=bool(np.all(new['repair_proposal'][0 if t==0 else -1]==0))
    # A subsequent area dilation does not enter the sign masses.
    gaussians=[]
    def u(v):return [A(ep.ff(x)) for x in v]
    for co in (old['coef'][j],new['coef'][j]):
        row=[]
        for x,n,k in zip(new['world_centers'][j],new['world_directions'][j],co):
            if k:row.append(' '.join(ep.previous.flat([u(x),ep.first.scale(A(ep.ff(k)),u(n)),[[A(0)]*3 for z in range(3)],1/A(ep.ff(1.45))**2])))
        gaussians.append(str(len(row))+'\n'+'\n'.join(row))
    Path('extra-negative-mass-world-fields.txt').write_text('\n'.join(gaussians)+'\n')
    core=next(Path('scripts').glob('r940_enclose_material_subpatches_of_the_repaired_torus_under_all_three_world_derivatives_using_interval_bernstein_nets.cpp')).read_text()
    core=core[:core.index('inline double mid(')]
    original=Path(ep.__file__).with_suffix('.cpp').read_text()
    auth=Path(ep.__file__).read_text()
    aa=core.index('inline I readI');b=core.index('inline V readV',aa)
    checked=auth.split("core=core[:a]+'''",1)[1].split("'''+core[b:]",1)[0]
    core=core[:aa]+checked+core[b:]
    common=original[:original.index('pair<I,I> increment')]
    rest=original[original.index('void nonzero_gaussians'):]
    rest=rest.replace('ifstream file("world-and-trial-patches.bin"', 'ifstream more("extra-negative-mass-world-fields.txt"); for(int j=0;j<2;j++){more>>m;nonzero_gaussians(extra[j],m,more);}if(!more)return 8;\n ifstream file("world-and-trial-patches.bin"')
    rest=rest[:rest.index('  accumulate_cell(c,0,1.);')]+'''  integrate(c,0,1.);if((i+1)%128==0)cout<<"MASS ROW "<<t<<" "<<part<<" "<<i+1<<" "<<nleaf<<endl;
 }
 ofstream o("Gauss-sign-mass-patch-unions.txt");
 for(auto a:totals)o<<(long long)floor(lo(a)*1e9-2)<<" "<<(long long)ceil(hi(a)*1e9+2)<<"\\n";
 o<<nleaf<<" "<<nwide<<" "<<deepest<<"\\n";
}'''
    Path('directed-curvature-mass.cpp').write_text(core+common+Path(__file__).with_suffix('.cpp').read_text()+rest)
    subprocess.run(['g++','-std=c++17','-O3','-fno-fast-math','-ffp-contract=off','directed-curvature-mass.cpp','-o','curv'],check=True)
    subprocess.run(['./curv',str(t),str(part),str(24*32)],check=True)
    results=[[int(a) for a in l.split()] for l in Path('Gauss-sign-mass-patch-unions.txt').read_text().splitlines()]
    out=dict(t=t,part=part,intervals_e9=results[:3],leaf_wide_depth=results[3],latest_compact_field_zero=compact_zero)
    Path(f'directed-intrinsic-negative-Gaussian-mass-{t}-{part}.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
