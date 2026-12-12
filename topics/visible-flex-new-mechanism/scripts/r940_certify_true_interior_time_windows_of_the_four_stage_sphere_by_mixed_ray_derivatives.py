"""Enclose the physical tube of actual non-endpoint intervals by centering all signs in time."""
from fractions import Fraction
from pathlib import Path
import json
import os
import subprocess
import sys
import numpy as np
from flint import arb,ctx
import r940_enclose_the_entire_four_layer_sphere_on_true_continuous_time_intervals_in_geometric_ray_coordinates as prior


def run_checked(program,args,threads):
    output=subprocess.check_output([str(program.resolve()),*map(str,args)],text=True,
                                   env={**os.environ,'OMP_NUM_THREADS':str(threads)})
    print(output,flush=True)
    return output


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    ctx.prec=192;w=prior.Window(root,cfg)
    cpp=Path(__file__).with_name('r940_enclose_the_true_spherical_offsets_with_centered_first_and_second_angular_derivatives.cpp')
    slope=Path(__file__).with_name('r940_center_the_signed_offset_jacobians_on_the_true_temporal_derivative_of_all_four_spherical_layers.cpp')
    bins=[]
    for i,source in enumerate((cpp,slope)):
        binary=out.parent/f'angular-time-certifier-{i}'
        subprocess.run(['g++','-std=c++17','-O3','-ffp-contract=off','-fno-fast-math','-fopenmp',str(source),'-o',str(binary)],check=True)
        bins.append(binary)
    start=cfg['start'];m=2**start;initial=out.parent/'all-geometric-square-faces.txt'
    np.savetxt(initial,[(f,start,i,j) for f in range(6) for i in range(m) for j in range(m)],fmt='%d')
    for a,b,den in cfg['windows']:
        l,h=Fraction(a,den),Fraction(b,den);c=(l+h)/2;half=(h-l)/2
        if Fraction(float(half))!=half:raise ValueError('require exact binary half-width')
        stem=out/f'interior-{a}-{b}-{den}'
        paths=[Path(str(stem)+k) for k in ('-whole.txt','-midpoint.txt','-time-slopes.txt','-raw-left.txt','-seed.txt','-final-left.txt')]
        whole,mid,rate,raw,seed,final=paths
        x,meta=w.export(l,h,arb(cfg['radius']),cfg['moment_grid']);whole.write_text(x)
        y,meta0=w.export(c,c,arb(cfg['radius']),cfg['moment_grid']);mid.write_text(y)
        z,diag=w.export(l,h,arb(cfg['radius']),cfg['moment_grid'],with_rates=True);rate.write_text(z)
        log0=run_checked(bins[0],[whole,initial,raw,cfg['raw_depth']],cfg['threads'])
        if raw.stat().st_size:
            cells=np.loadtxt(raw,dtype=int,ndmin=2)[:,:4]
            np.savetxt(seed,cells,fmt='%d')
            log1=run_checked(bins[1],[mid,rate,seed,final,cfg['depth'],str(float(half))],cfg['threads'])
            remaining=np.loadtxt(final,dtype=int,ndmin=2) if final.stat().st_size else np.empty((0,5),int)
            final.unlink();seed.unlink()
        else:
            cells=np.empty((0,4),int);remaining=np.empty((0,5),int);log1=''
        raw.unlink()
        np.savez_compressed(str(stem)+'-geometry.npz',window=[a,b,den],entered=cells,remaining=remaining,
                            raw_log=log0,mixed_log=log1,mid_meta=meta0,whole_meta=meta,derivatives=diag)
        print('TRUE INTERIOR SIGNED TIME COVER',a,b,den,'additional initial cells',len(cells),'remaining',len(remaining),flush=True)
if __name__=='__main__':main()
