"""Continue the 5923 residual addresses without revisiting certified cells."""
from pathlib import Path
import json,subprocess
import numpy as np
from flint import arb,ctx
import spline,finite_cov
from whole_critical_sections import PRE
from true_changed_terminal_and_parallel_motion import qa
from point_scale_terminal_curvature import C as ORIGINAL
C=ORIGINAL.replace('previous/remaining-stable-jet-signed-terminal-curvature-cells.txt','verified-combined-terminal-leaves.txt').replace('path.size()>19','path.size()>35').replace('root!=1213','root!=5923').replace('world/terminal-cells-after-center-and-scale-separation.txt','world/remaining-precise-scale-signed-terminal-cells.txt').replace('world/definite-terminal-focal-point-failures.txt','world/precise-scale-terminal-point-failures.txt')
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=192
    q=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz');K=q['controls'];D=int(q['denominator'])
    k=np.load(p/'actual_world_endpoint_strains_curvature_pressure_and_the_registered_endpoint_mean.npz');v=np.load(p/'true_area_preserving_parallel_torus_schedule_and_one_positive_common_density.npz')
    if D&(D-1) or abs(K[-1]).max()>=2**52:raise ArithmeticError('dyadic control net')
    prior=(p/'endpoint-point-and-normalization-counts.txt').read_text().split();roots=int(prior[4])+int(prior[6])
    if roots!=5923 or int(prior[5])!=0:raise ArithmeticError(prior)
    merged=[]
    for line in (p/'terminal-cells-after-center-and-scale-separation.txt').read_text().splitlines():
        i,dep,code,u,w,*extra=line.split();route=(u if u!='-' else '')+(w if w!='-' else '')
        if set(route)-{'0','1'} or len(extra)!=6:raise ArithmeticError(line)
        merged.append(' '.join((i,dep,code,route or '-')))
    if len(set(merged))!=roots:raise ArithmeticError('prior paired addresses')
    Path('verified-combined-terminal-leaves.txt').write_text('\n'.join(merged)+'\n');c=v['reference_controls'][-1];fmt=lambda x:format(float(x),'.17g')
    rows=[str(np.count_nonzero(c))]
    for i in np.flatnonzero(c):rows.append(' '.join([str(int(k['kind'][i])),*map(fmt,k['center'][i]),*map(fmt,k['axis'][i]),*map(fmt,k['direction'][i]),fmt(k['width'][i]),fmt(c[i])]))
    g=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
    a0=arb(g['initial_area'][0]).union(arb(g['initial_area'][1]))
    a=(p/'terminal-full-physical-gauss-energy-integrals.txt').read_text().split()
    if int(a[-1]):raise ArithmeticError('raw integration accuracy')
    A=qa(float(a[0])).union(qa(float(a[1])));M=qa(float(a[2])).union(qa(float(a[3])));s=(a0/A).sqrt();d=qa(v['offset'][-1]);h=M/(s*A)
    b=arb(263241983)/10**9*(1-2*d*h).sqrt();rad=[(b+d)/s,(b-d)/s,abs(d)/s];upper=[np.nextafter(float(z.upper()),np.inf) for z in rad];lower=[np.nextafter(float(z.lower()),-np.inf) for z in rad[:2]]
    if any(not qa(y)>z for y,z in zip(upper,rad)) or any(not qa(y)<z for y,z in zip(lower,rad)):raise ArithmeticError('exact threshold')
    rows.append(' '.join(map(fmt,upper+lower)));Path('terminal-world-bumps.txt').write_text('\n'.join(rows)+'\n')
    (K[-1].astype(float)/D).tofile(o/'world-time-spline-sites.bin')
    base=spline.CPP.split('int main(int argc,char**argv){')[0].replace('constexpr int n=81,m=73;',f'constexpr int n={K.shape[1]},m={K.shape[2]};')
    Path('precise-sign.cpp').write_text(base+finite_cov.SOURCE.split('double nupper')[0]+PRE+C)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','precise-sign.cpp','-o','precise-sign'],check=True)
    run=subprocess.run(['./precise-sign'],check=True,capture_output=True,text=True);print('precise-current-terminal',run.stdout,flush=True)
    (o/'precise-signed-terminal-focal-audit.txt').write_text(run.stdout);(o/'world-time-spline-sites.bin').unlink()
if __name__=='__main__':main()
