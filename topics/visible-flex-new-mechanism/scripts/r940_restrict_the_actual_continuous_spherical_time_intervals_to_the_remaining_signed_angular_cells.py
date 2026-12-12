"""Prove signed-offset inequalities throughout a time interval, reusing already certified space-time boxes."""
from pathlib import Path
from fractions import Fraction
import json
import os
import subprocess
import sys

import numpy as np
from flint import arb, ctx
import r940_enclose_the_entire_four_layer_sphere_on_true_continuous_time_intervals_in_geometric_ray_coordinates as parent


def validated_cells(data, window, radius, expected):
    if data['exit_code'] != 0 or not np.array_equal(data['window'], window):
        raise ValueError('incomplete or mismatched parent cover')
    if str(data['radius']) != radius:
        raise ValueError('parent offset radius differs')
    cells = np.asarray(data['remaining'], dtype=int)
    if cells.shape != (expected, 5) or np.any(cells[:, 4] != 2):
        raise ValueError('parent remainder is not solely the negative determinant')
    cells = cells[:, :4]
    if len(np.unique(cells, axis=0)) != len(cells) or np.any(cells[:, 1] != 8):
        raise ValueError('parent addresses overlap or have a different level')
    return cells


def price_cells(solver, world, cfg, output, address, cells, target):
    a,b,den = address
    l,h = Fraction(a,den), Fraction(b,den)
    data, roots = world.export(l,h,arb(cfg['radius']),cfg['moment_grid'])
    stem = output / f'window-{a}-{b}-{den}'
    args, seeds, remainder = [Path(str(stem)+suffix) for suffix in ('-coefficients.txt','-enter.txt','-remaining.txt')]
    args.write_text(data)
    np.savetxt(seeds,cells,fmt='%d')
    run = subprocess.run([str(solver.resolve()),str(args),str(seeds),str(remainder),str(target)],
                         env={**os.environ,'OMP_NUM_THREADS':str(cfg['threads'])},text=True,capture_output=True)
    seeds.unlink()
    if run.returncode != 0:
        print(run.stdout,run.stderr,flush=True)
        raise ArithmeticError(('actual directed angular test',address,run.returncode))
    residual = np.loadtxt(remainder,dtype=int,ndmin=2) if remainder.stat().st_size else np.empty((0,5),dtype=int)
    remainder.unlink()
    if len(residual) and np.any(residual[:,1]!=target):
        raise ValueError('unexpected level in directed cover')
    np.savez_compressed(str(stem)+'-directed-cover.npz',remaining=residual,entering=cells,
                        window=address,roots=roots,radius=cfg['radius'],statistics=run.stdout)
    print('COMPLETE SUBWINDOW AGAINST EVERY INHERITED CELL',address,'entered',len(cells),'left',len(residual),run.stdout.splitlines()[-1],flush=True)
    return residual[:,:4]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    ctx.prec=192
    solver=out.parent/'centered_time_subset'
    cpp=Path(__file__).with_name('r940_enclose_the_true_spherical_offsets_with_centered_first_and_second_angular_derivatives.cpp')
    subprocess.run(['g++','-std=c++17','-O3','-ffp-contract=off','-fno-fast-math','-fopenmp',str(cpp),'-o',str(solver)],check=True)
    world=parent.Window(root,cfg)
    for a,b,den,expected in cfg['windows']:
        old=np.load(next(root.rglob(f'time-{a}-{b}-{den}-remaining-actual-directions.npz')))
        cells=validated_cells(old,[a,b,den],cfg['radius'],expected)
        pending=[((2*a,a+b,2*den),cells),((a+b,2*b,2*den),cells)]
        complete=[];unresolved=[]
        for step,level in enumerate(cfg['depths']):
            next_windows=[]
            for address,parents in pending:
                rem=price_cells(solver,world,cfg,out,address,parents,level)
                if not len(rem):
                    complete.append(address);continue
                i,j,k=address
                if step+1==len(cfg['depths']):
                    unresolved.append((address,len(rem)));continue
                next_windows.extend([((2*i,i+j,2*k),rem),((i+j,2*j,2*k),rem)])
            pending=next_windows
            if not pending:break
        weight=lambda w: Fraction(w[1]-w[0],w[2])
        if sum(map(weight,complete),Fraction())+sum((weight(w) for w,n in unresolved),Fraction())!=Fraction(b-a,den):
            raise ArithmeticError('lost time interval')
        result=dict(parent=[a,b,den],complete=complete,unresolved=unresolved,
                    covered_length=str(sum(map(weight,complete),Fraction())))
        (out/f'summary-{a}-{b}-{den}.json').write_text(json.dumps(result,indent=2)+'\n')
        print('WHOLE TIME INTERVAL ACCOUNTING',json.dumps(result),flush=True)
if __name__=='__main__':main()
