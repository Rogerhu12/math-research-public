"""Certify both focal forms and initial diameter on the actual second joint torus endpoints."""
from fractions import Fraction as F
from pathlib import Path
import os,subprocess,tarfile,json
import numpy as np
from flint import ctx
import r940_certify_the_full_terminal_distance_gradients_and_both_exact_harmonic_markers_of_the_retained_physical_torus as chain
from r940_bracket_the_exact_intrinsic_distance_on_the_entire_macroscopic_corridor_between_two_genuinely_changed_torus_endpoints import dyadic
def write_cpp():
    core=chain.binary_source('r940_enclose_material_subpatches_of_the_repaired_torus_under_all_three_world_derivatives_using_interval_bernstein_nets.cpp')
    core=core[:core.index('inline double mid(')]
    auth=Path(chain.ep.__file__).read_text();aa=core.index('inline I readI');b=core.index('inline V readV',aa)
    checked=auth.split("core=core[:a]+'''",1)[1].split("'''+core[b:]",1)[0]
    core=core[:aa]+checked+core[b:]
    orig=Path(chain.ep.__file__).with_suffix('.cpp').read_text()
    cc=orig[:orig.index('pair<I,I> increment')]+orig[orig.index('void nonzero_gaussians'):orig.index('int main(int argc')]
    geom=Path(chain.__file__).with_suffix('.cpp').read_text().split('long long leaf=0')[0]
    same=Path(__file__).parent/'r940_enclose_the_complete_negative_gaussian_curvature_mass_of_both_repaired_torus_endpoints_and_the_retained_world_controls.cpp'
    text=same.read_text();geom+=text[text.index('J parallel('):text.index('array<I,3> value(')]
    Path('prove-new-endpoint-pair.cpp').write_text(core+cc+geom+Path(__file__).with_suffix('.cpp').read_text())
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','prove-new-endpoint-pair.cpp','-o','price-new'],check=True)

def read(file):
    return np.load(next(Path('.').rglob(file)))
def main():
    ctx.prec=144;t=int(os.environ['TRUE_STATE']);k=8*t
    chain.ep.prepare(include_marks=False,all_rows=True);write_cpp()
    raw=read('released-endpoint-parabolic-shape-controls.npz')
    base=read('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz')
    first=read('joint-released-marker-torus-world-and-positive-metric-step.npz')
    second=read('joint-material-two-moving-marker-neighborhoods-and-common-metric.npz')
    if float(first['accepted_step'])!=.5 or float(second['alpha'])!=.25:raise ArithmeticError('saved world parent')
    chain.add_fields(base,t)
    with tarfile.open(next(Path('original-directed-scales').rglob('terminal-gradient-oracle.tgz'))) as archive:
        Path('all-terminal-scale-factors.txt').write_bytes(archive.extractfile('all-terminal-scale-factors.txt').read())
    f=lambda v:F.from_float(float(v))
    A=[]
    def row(deg,c,e,n,v,r):return str(deg)+' '+' '.join(map(dyadic,[*map(f,c),*map(f,e),*map(f,n),v,f(r)]))
    fields=[raw[m+str(t)] for m in ('centers','tangents','normals','coeff')]
    A.append([row(2,c,e,n,f(v)*(F(1,4) if t==0 else F(1,2)),raw['width']) for c,e,n,v in zip(*fields)])
    fields=[first['world_fields_'+str(k)+'_'+str(i)] for i in range(4)]
    K=len(fields[0]);v=first['raw_world_delta'].reshape(9,K)[k]
    A.append([row(2 if q else 1,c,e,n,F(1,2)*f(val),1.13) for c,e,n,q,val in zip(*fields,v)])
    fields=[second['stage_world_'+str(k)+'_'+str(i)] for i in range(4)]
    v=second['physical_coeff'][k];K=len(fields[0])
    sec=[row(2 if q else 1,c,e,n,f(val),1.13) for c,e,n,q,val in zip(*fields,v[:K])]
    for j,c in enumerate(second['pins'][k]):
        for d,n in enumerate(np.eye(3)):sec.append(row(0,c,np.zeros(3),n,f(v[K+3*j+d]),1.40))
    A.append(sec)
    Path('new-groups.txt').write_text('\n'.join([y for aa in A for y in [str(len(aa)),*aa]])+'\n')
    subprocess.run(['./price-new',str(t)],check=True)
    counts=list(map(int,Path('whole-changed-physical-endpoint-interval-prices.txt').read_text().split()))
    if len(counts)!=10:raise ArithmeticError(('schema',counts))
    out=dict(phase=t,focal_radius='477/500',all_focal_certified=counts[1]==0 and counts[8]==0,
       initial_diameter_upper='477/50' if not t and counts[5]==0 and counts[7]==0 else None,
       passed_focal_leaves=counts[0],undecided_focal_leaves=counts[1],world_boxes=counts[2],
       diameter_pair_visits=counts[3],certified_diameter_pairs=counts[4],undecided_pairs=counts[5],
       cached_spatial_boxes=counts[6],uncovered_initial_regions=counts[7],strictly_failed_focal_boxes=counts[8],passed_pencil_lower_e15=counts[9],group_sizes=[len(x) for x in A])
    Path('actual-released-torus-endpoint-interval-prices.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
