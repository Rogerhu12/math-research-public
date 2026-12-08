"""Directed two-sided endpoint normal curvature of the same constant parallel."""
from pathlib import Path
import subprocess
import r940_enclose_the_true_parallel_area_increment_and_both_actual_material_chords_on_a_complete_compactly_repaired_torus as area

def main():
    t,p=area.prepare(False,all_rows=True)
    old=next(Path('scripts').glob('r940_enclose_material_subpatches_of_the_repaired_torus_under_all_three_world_derivatives_using_interval_bernstein_nets.cpp')).read_text()
    old=old[:old.index('inline bool test(')]
    defs=Path(area.__file__).with_suffix('.cpp').read_text()
    new=Path(__file__).with_suffix('.cpp').read_text()
    loader=defs[defs.index('void nonzero_gaussians'):defs.index('int main(')]
    load_inputs=defs[defs.index('tab[0]=1;',defs.index('int main(')):defs.index(' ifstream file(')]
    load_inputs=load_inputs.replace('return 2;','throw 2;').replace('return 3;','throw 3;').replace('return 4;','throw 4;')
    Path('two-sided-parallel-remote.cpp').write_text(old+defs[:defs.index('pair<I,I> increment')]+loader+'void load_inputs(){'+load_inputs+'}\n'+new)
    subprocess.run(['g++','-std=c++17','-O3','-fno-fast-math','-ffp-contract=off','two-sided-parallel-remote.cpp','-o','focal'],check=True)
    subprocess.run(['./focal',str(t),str(p),'3072'],check=True)
if __name__=='__main__':main()
