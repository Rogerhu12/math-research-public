"""Continue the five unresolved slabs of the 429-control torus with actual matched clocks and covariance area integrals."""
from pathlib import Path
from fractions import Fraction
import json, subprocess, zipfile, shutil
import numpy as np
from flint import arb, ctx
from physical_clock_coupled_curvature_replay import DRIVER, rectangular
from conformal_weight_covariance import integrate
from telescoped_second_curvature_slab import segment_box
from registered_torus_changed_physical_proof import accepted
from large_periodic_world_loads import Projector
from true_diameter_cage import radius_of_cage
from forward_bounds import I
from actual_remaining_successive_cells import pair_cover
import hashlib
from cover_released_conformal import source, edit
from conformal_weighted_area import DEN
from constant_area_parallel_repair import report

def original_half(p):
    base,ts,maps,_,kind=accepted()
    step=json.loads((p/'independent_physical_torus_step_with_one_frozen_affine_surface_metric_and_both_of_its_marked_harmonic_coordinates.json').read_text())
    if kind!='integrable_periodic_spatial_controls' or step['selected']!=1:raise ArithmeticError('incorrect joint input')
    C=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')['selected_ticks']
    K=Projector().world(base,C);proof=step['physical_endpoint_proof']
    return K,ts,maps,proof

def main(read=original_half,expected=57277,tag='accepted_frozen_affine_target_joint_half',origin=48431701480,stem='joint_half_step'):
    ctx.prec=192
    out=Path('world');out.mkdir(exist_ok=True);p=Path('previous')
    K,ts,maps,proof=read(p)
    cert=json.loads((p/'directed_harmonic_periods_on_the_selected_successive_ellipsoidal_and_quadratic_world.json').read_text())
    if cert['physical_branch']!=tag or any(hashlib.sha256(K[int(k)].astype('<i8').tobytes()).hexdigest()!=v for k,v in cert['physical_hashes'].items()):
        raise ArithmeticError('input physical hashes')
    tab=np.load(p/'slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz')
    with zipfile.ZipFile(Path('..')/'saved.zip') as archive:
        names=[n for n in archive.namelist() if Path(n).name=='remaining-full-step-focal.txt']
        if len(names)!=1:raise ArithmeticError('primary physical remainder file')
        with archive.open(names[0]) as stream:roots=np.loadtxt(stream,ndmin=2,dtype=np.int64)
    ph,n=np.unique(roots[:,0],return_counts=True)
    if len(roots)!=expected or not np.array_equal(tab['counts'][ph,5],n) or tab['counts'][:,5].sum()!=len(roots):raise ArithmeticError('input cover')
    sep=pair_cover(K,proof,tab,ph,out)
    b=I(maps['centers'][0].astype(float)/int(maps['denominator']))
    rawcap,_=radius_of_cage(K[0],b,DEN,proof['raw_diameter']);rawcap=rawcap.upper()
    pre=source().rsplit('int main(int argc,char**argv){',1)[0]
    pre=edit(pre,'ofstream frem;','int current_rect=0,segment_depth=0;long long segment_index=0;ofstream frem;')
    pre=edit(pre,'if(level>=16||fuel>=3500)','if(level>=11||fuel>=350)')
    pre=edit(pre,'frem<<phase<<" "<<tile<<" "<<level<<" "<<addr','frem<<current_rect<<" "<<segment_depth<<" "<<segment_index<<" "<<level<<" "<<addr')
    Path('matched.cpp').write_text('#include <map>\n'+pre+DRIVER)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','matched.cpp','-o','matched'],check=True)
    fields=np.column_stack((roots,np.zeros((len(roots),4),np.int64)));count=dict(zip(ph,n));results=[];data={}
    for slab in sorted(count):
        rows=fields[fields[:,0]==slab]
        pieces=rectangular(rows,np.zeros((len(rows),5),np.int64)+np.column_stack((np.arange(len(rows)),np.zeros((len(rows),4),np.int64))))
        cache={}
        def box(d,i):
            if (d,i) not in cache:
                cache[d,i]=segment_box(ts,int(slab),Fraction(i,2**d),Fraction(i+1,2**d),maps)
            return cache[d,i]
        used=set()
        for d,i in pieces[:,5:7]:
            d=int(d);i=int(i)
            if d>=4:used.add(i>>(d-4))
            else:used.update(range(i<<(4-d),(i+1)<<(4-d)))
        def partition(tol):
            work=[(4,i) for i in sorted(used)];result=[]
            while work:
                d,i=work.pop();v=box(d,i)
                if d<6 or (d<19 and max(v[j+3]-v[j] for j in range(3))>tol*2**45):
                    work.extend(((d+1,2*i),(d+1,2*i+1)))
                else:result.append((d,i))
            return sorted(result)
        tol=.00016
        for k in range(14):
            intervals=partition(tol)
            if len(intervals)<=116:break
            tol*=1.6
        boxes={j:box(d,i) for j,(d,i) in enumerate(intervals)}
        limits={j:(i/2**d,(i+1)/2**d) for j,(d,i) in enumerate(intervals)}
        # integrate uses raw initial knot pair (K0,K0) and rows (K1,K2) for its requested physical slab.
        values=integrate(K[[0,slab,slab+1]],ts,maps,list(boxes),boxes,divisions=4,blend_intervals=limits)
        def asarb(v):return arb(float(v.l)).union(arb(float(v.h)))
        A0=asarb(values[-1]);entries=[]
        for j,(d,i) in enumerate(intervals):
            radius=(rawcap*(asarb(values[j])/A0).sqrt()/10).upper()
            n=int(np.ceil(float(radius)*2**42))+2
            if arb(n)/2**42<radius:raise ArithmeticError('unsigned upper enclosure')
            entries.append([d,i,n,*boxes[j]])
        np.savetxt('joint-clock-rectangles.txt',pieces,fmt='%d')
        np.savetxt('joint-clock-area-bounds.txt',entries,fmt='%d')
        bank=out/'world-time-spline-sites.bin'
        (K[slab:slab+2].astype('<f8')/DEN).tofile(bank)
        try:subprocess.run(['./matched'],check=True)
        finally:bank.unlink(missing_ok=True)
        result=np.loadtxt(out/'final-clock-matched-interior-curvature-counts.txt',ndmin=1,dtype=np.int64)
        if result[0]!=len(pieces):raise ArithmeticError('incomplete ancestor coverage')
        tail=out/'remaining-clock-matched-rectangles.txt'
        if result[-1]:data['unresolved_'+str(slab)]=np.loadtxt(tail,ndmin=2,dtype=np.int64)
        tail.unlink(missing_ok=True)
        data['pieces_'+str(slab)]=pieces;data['bins_'+str(slab)]=np.asarray(entries)
        results.append(dict(slab=int(slab),original=int(count[slab]),parents=len(rows),rectangles=len(pieces),time_bins=len(entries),counts=result.tolist()))
        print('physical successor clock-matched focal cluster',results[-1],flush=True)
    np.savez_compressed(out/('the_true_'+stem+'_material_time_boxes_with_clock_matched_area_bounds.npz'),**data)
    report(out,'continuous_'+stem+'_focal_and_chord_remainders_covered_with_their_immediate_physical_gauge.json',dict(
        origin=origin,physical_branch=tag,remaining_pairs=int(sep[:,-1].sum()),pair_counts=sep.tolist(),raw_diameter_cap=str(rawcap),slabs=results))
if __name__=='__main__':main()
