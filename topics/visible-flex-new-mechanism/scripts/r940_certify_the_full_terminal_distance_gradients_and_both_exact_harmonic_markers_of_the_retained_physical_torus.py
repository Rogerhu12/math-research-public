"""Certify the two literal marked distances from the stored whole-torus potentials."""
from fractions import Fraction as F
from pathlib import Path
import json,os,subprocess
import numpy as np
from flint import ctx
import r940_enclose_the_same_two_true_material_endpoints_in_the_positive_harmonic_charts_of_the_complete_parallel_torus as old
ep=old.paid
A=ep.A
def binary_source(name):
    return next(Path('scripts').glob(name)).read_text()
def add_fields(saved,t):
    j=t*8
    def vals(v):return [A(ep.ff(x)) for x in v]
    gs=[]
    for x,n,k in zip(saved['world_centers'][j],saved['world_directions'][j],saved['coef'][j]):
        if k:gs.append(' '.join(ep.previous.flat([vals(x),ep.first.scale(A(ep.ff(k)),vals(n)),[[A(0)]*3 for j in range(3)],1/A(ep.ff(1.45))**2])))
    row=[];k=t*32
    for x,n,v,a in zip(saved['focal_centers'][k],saved['focal_normals'][k],saved['focal_tangents'][k],saved['repair_proposal'][k]):
        if a:row.append(' '.join(ep.previous.flat([vals(x),vals(n),vals(v),A(ep.ff(a))])))
    if t==0 and (gs or row):raise ArithmeticError('initial gauge changed')
    Path('two-final-fields-for-the-distance.txt').write_text('\n'.join([str(len(gs)),*gs,str(len(row)),*row])+'\n')
    return len(gs),len(row)
def grid(t):
    lines=[]
    for mode,n,m,d in ([(1,193,95,(.313,.707))] if t==0 else [])+[(0,99,57,(.339,.163))]:
        for p in old.atlas.grid(n,m,d):
            u,v=F.from_float(float(p[0]))*96,F.from_float(float(p[1]))*32
            i,j=int(u),int(v);lines.append(f'{mode} {i} {j} '+' '.join(ep.previous.flat([A(u-i),A(v-j)])))
    Path('all-actual-endpoint-quadrature-arguments.txt').write_text(str(len(lines))+'\n'+'\n'.join(lines)+'\n')
def evalmark(phi,label,context):
    cu,cv=map(F,label['center']);n,m=phi.shape
    i,j=int(cu*n),int(cv*m);u=cu*n-i;v=cv*m-j;i1=(i+1)%n;j1=(j+1)%m
    val=lambda a,b:F.from_float(float(phi[a,b]))
    if u>=v:center=(1-u)*val(i,j)+(u-v)*val(i1,j)+v*val(i1,j1)
    else:center=(1-v)*val(i,j)+u*val(i1,j1)+(v-u)*val(i,j1)
    # Exact nodal fractions with a conservative power-of-two slope bound.
    differences=max(float(abs(np.roll(phi,1,axis=a)-phi).max()) for a in (0,1))
    M=(n+m)*(2+int(2*differences))
    err=M*sum(abs(F(x)) for x in label['inverse_residual'])*F(context['inverse_lipschitz'])
    return center,err
def main():
    ctx.prec=144
    core=binary_source('r940_enclose_material_subpatches_of_the_repaired_torus_under_all_three_world_derivatives_using_interval_bernstein_nets.cpp')
    core=core[:core.index('inline double mid(')]
    auth=Path(ep.__file__).read_text();aa=core.index('inline I readI');b=core.index('inline V readV',aa)
    checked=auth.split("core=core[:a]+'''",1)[1].split("'''+core[b:]",1)[0]
    core=core[:aa]+checked+core[b:]
    original=Path(ep.__file__).with_suffix('.cpp').read_text();common=original[:original.index('pair<I,I> increment')]
    common+=original[original.index('void nonzero_gaussians'):original.index('int main(int argc')]
    Path('terminal-true-slope.cpp').write_text(core+common+Path(__file__).with_suffix('.cpp').read_text())
    subprocess.run(['g++','-std=c++17','-O3','-fno-fast-math','-ffp-contract=off','terminal-true-slope.cpp','-o','certify-mark-distance'],check=True)
    saved=np.load(next(Path('new-repair').rglob('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz')))
    if float(saved['selected_multiplier'])!=1.:raise ArithmeticError('wrong accepted field')
    fields=[]
    os.environ['TRUE_PART']='0'
    for t in range(2):
        os.environ['TRUE_STATE']=str(t);ep.prepare(include_marks=False,all_rows=True)
        fields.append(add_fields(saved,t));grid(t)
        subprocess.run(['./certify-mark-distance','scale',str(t)],check=True)
    val=np.load(next(Path('distance-fields').rglob('whole-terminal-torus-Lipschitz-potentials-and-value-slope-tables.npz')))
    pot=np.ascontiguousarray(np.stack([val['potential_'+s+'_192_96'] for s in ('initial_parallel_terminal','retained_repair_terminal')]),dtype='<f8')
    if pot.shape!=(2,192,96) or not np.isfinite(pot).all():raise ArithmeticError('literal potentials')
    pot.tofile('true-periodic-distance-potentials.bin')
    info=json.loads(next(Path('enclosed-pins').rglob('directed-registered-harmonic-world-witness.json')).read_text())
    marks=sorted(info['sources'][0][1],key=lambda s:s['material'])
    if [s['material'] for s in marks]!=[969,2249]:raise ArithmeticError('marker identity')
    context=info['attempts'][0]['geometric_errors'][1]
    delta=[]
    for phi in pot:
        y=[evalmark(phi,a,context) for a in marks];delta.append(str(abs(y[1][0]-y[0][0])-sum(v[1] for v in y)))
    upper=json.loads(next(Path('initial-distance').rglob('directed-two-true-harmonic-mark-initial-distance-upper.json')).read_text())['summary']['certified_upper']
    scal=Path('all-terminal-scale-factors.txt').read_text()
    result=dict(terminal_directed_potential_gaps=delta,initial_directed_upper=upper,world_field_and_compact_counts=fields,endpoint_scale_intervals_e12=scal)
    Path('directed-registered-potential-values.json').write_text(json.dumps(result))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
