"""Directed sign-mass integration of the actual parallel endpoints and world layers."""
import json,os,subprocess
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from flint import ctx
import r940_enclose_the_true_parallel_area_increment_and_both_actual_material_chords_on_a_complete_compactly_repaired_torus as ep
A=ep.A
def main():
    ctx.prec=144;t=int(os.environ["TRUE_STATE"])*16; ep.prepare(include_marks=False,all_rows=True);j=t//2
    part=0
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
    src=Path(__file__).with_suffix('.cpp').read_text()
    base=next(Path('scripts').glob('r940_enclose_the_complete_negative_gaussian_curvature_mass_of_both_repaired_torus_endpoints_and_the_retained_world_controls.cpp')).read_text()
    decl=base[:base.index('array<I,3> value')]
    idx=rest.index(' ifstream file("world-and-trial-patches.bin"')
    before=rest[:idx];after=rest[idx:rest.index('  accumulate_cell(c,0,1.);')]
    end='''  cells.push_back(c);
 }
 if(!file)return 11;
 mode=t==0?0:2;for(const auto&c:cells)visit(c,0,1.);
 if(t==0){widen();mode=1;for(const auto&c:cells)visit(c,0,1.);}
 ofstream out("zero-collar-directed-summary.txt");out<<nz<<" "<<nclear<<" "<<nweight<<" "<<nterminal<<" "<<zeros.size()<<" "<<collar.size()<<" "<<(long long)ceil(hi(lost)*1e9+4)<<"\\n";
}'''
    full=core+common+decl+src+before+'vector<Cell> cells;'+after+end
    Path('actual-sign-interface.cpp').write_text(full)
    subprocess.run(['g++','-std=c++17','-O3','-fno-fast-math','-ffp-contract=off','actual-sign-interface.cpp','-o','sign-collar'],check=True)
    subprocess.run(['./sign-collar',str(t),'0',str(96*32)],check=True)
    q=list(map(int,Path('zero-collar-directed-summary.txt').read_text().split()))
    if t and not compact_zero:raise ArithmeticError('last field does not vanish')
    mass=F(6520333265+6077080984+6526736642+6089502315,10**9)
    eps=F(1,10**6);L2=(1+eps)/(1-eps);radius=F(1,8);Bsq=F(11,10)
    factor=(1-Bsq*radius**2/6)*mass-(1+Bsq*radius**2/5)*F(q[-1],10**9)
    penalty=12*(L2**2-1)*413/radius**2
    maximum=(factor-penalty)/(L2**4*(1+9*L2*radius**2/5))
    result=dict(t=t,radius=str(radius),counts=q[:-1],absolute_curvature_in_interface_collar_e9=q[-1],source_negative_lower=str(mass),
                strict_terminal_mass_threshold=str(maximum) if t==0 else None,
                threshold_display=float(maximum) if t==0 else None,terminal_raw_gaussian_lower='-17/2' if t else None,latest_compact_zero=compact_zero)
    Path('actual-parabolic-interface-and-metric-'+str(t)+'.json').write_text(json.dumps(result))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
