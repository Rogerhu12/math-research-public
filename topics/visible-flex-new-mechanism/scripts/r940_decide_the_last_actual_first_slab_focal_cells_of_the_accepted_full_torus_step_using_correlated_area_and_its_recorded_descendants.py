"""Decide the remaining first-slab material cells of the accepted full step with correlated initial area."""
import json
import subprocess
from fractions import Fraction
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.optimize import minimize
from finish_only_full_joint_focal_remainder import actual
from physical_clock_coupled_curvature_replay import DRIVER
from correlated_start_area import relative_area
from telescoped_second_curvature_slab import segment_box
from actual_focal_samples import sample,box_value,SH
from cover_released_conformal import source,edit
from conformal_weighted_area import DEN
from constant_area_parallel_repair import report

def material_boxes(parent,tail):
    output=[]
    for index,d,i,depth,address in tail:
        v=list(map(int,parent[index]))
        if d<v[5] or (int(i)>>(int(d)-v[5]))!=v[6]:
            raise ArithmeticError('child clock outside its actual material parent')
        v[5:]=[int(d),int(i)]
        for j in reversed(range(int(depth))):
            digit=(int(address)>>(3*j))&7
            if digit>5:raise ArithmeticError('invalid tensor subdivision')
            k=1+2*(digit//2)
            v[k]+=1
            v[k+1]=2*v[k+1]+(digit&1)
        output.append(tuple(v))
    if len(set(output))!=len(output):raise ArithmeticError('duplicate residual leaf')
    return np.asarray(output,dtype=np.int64)

def cells_at_depth(d,i,depth):
    if d>=depth:return [i>>(d-depth)]
    return range(i<<(depth-d),(i+1)<<(depth-d))

def main():
    ctx.prec=190
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    K,ts,maps,proof=actual(p)
    stem='selected_real_period_informed_full_step'
    z=np.load(p/('the_true_'+stem+'_material_time_boxes_with_clock_matched_area_bounds.npz'))
    old=json.loads((p/('continuous_'+stem+'_focal_and_chord_remainders_covered_with_their_immediate_physical_gauge.json')).read_text())
    if old['origin']!=48465594291 or old['remaining_pairs'] or [a['slab'] for a in old['slabs'] if a['counts'][-1]]!=[0]:
        raise ArithmeticError('wrong first full-step continuation')
    tail=z['unresolved_0'];pieces=material_boxes(z['pieces_0'],tail)
    if len(tail)!=625 or old['slabs'][0]['counts'][-1]!=len(tail):raise ArithmeticError('residual count')
    bins={(int(d),int(i)):int(b) for d,i,b,*_ in z['bins_0']}
    mask=sorted({q for d,i in pieces[:,5:7] for q in cells_at_depth(int(d),int(i),8)})
    cap=arb(old['raw_diameter_cap']).upper()
    table,bands=relative_area(K,ts,maps,proof,mask,cap,out)
    correlated={int(row[0]):int(row[1]) for row in table}
    ratio_lo={int(key):arb(float(np.nextafter(lo,-np.inf))) for key,lo,hi in bands}
    geom=np.load(p/'slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz')
    tr=proof['diameter_tree'];Dlo=(arb(int(tr['sq'])).sqrt()/2**24-2*arb(float(tr['rounding']))).lower()
    A0=arb(proof['raw_area'][0][1]).upper();area=geom['area'][0]
    tile=pieces[:,0];mid=(pieces[:,[2,4,6]]+.5)/np.exp2(pieces[:,[1,3,5]])
    mid[:,2]=.5-np.sin(np.arcsin(1-2*mid[:,2])/3)
    coords=np.column_stack((mid[:,2],(tile//SH[1]+mid[:,0])/SH[0],(tile%SH[1]+mid[:,1])/SH[1]))
    coords=np.vstack((coords,np.column_stack((np.zeros(len(coords)),coords[:,1:]))))
    scores=np.concatenate([sample(K,ts,maps,0,x,area,float(A0.mid())) for x in np.array_split(coords,8)])
    checked=[];keys=set()
    for j in np.argsort(-scores):
        u=coords[j];key=tuple(np.rint(u*np.array([12,3*SH[0],3*SH[1]])).astype(int))
        if key in keys:continue
        keys.add(key)
        fun=lambda v:-sample(K,ts,maps,0,v,area,float(A0.mid()))[0]
        opt=minimize(fun,u,method='L-BFGS-B',bounds=[(0.,1.),*[(max(0.,x-.017),min(1.,x+.017)) for x in u[1:]]],options={'maxiter':40,'ftol':2e-14})
        for point in (u,opt.x):
            rec=box_value(K,ts,maps,0,point,area,Dlo,A0)
            raw_t=Fraction(float(rec['time']))/Fraction(float(ts[1]))
            h=raw_t**2*(3-2*raw_t)
            ib=min(255,int(256*h))
            if ib in ratio_lo:
                rr=arb(1) if rec['time']==0 else ratio_lo[ib].sqrt().lower()
                rec['correlated_radius_ratio_lower']=str((Dlo*arb(rec['raw_curvature'])*rr/10).lower())
            else:rec['correlated_radius_ratio_lower']=rec['radius_ratio_lower']
            checked.append(rec)
        if max(arb(a['correlated_radius_ratio_lower']) for a in checked)>1 or len(keys)>=12:break
    best=max(checked,key=lambda v:float(arb(v['correlated_radius_ratio_lower']).mid()))
    print('directed true focal point on or near the remaining first slab',best,flush=True)
    report(out,'true_focal_direction_and_actual_area_difference_at_the_last_joint_full_step_cells.json',dict(verified=best,input=len(tail),raw_cap=str(cap),origin=48466913129))
    if arb(best['correlated_radius_ratio_lower'])>1:return
    depth=13
    leaf_times=sorted({j for d,i in pieces[:,5:7] for j in cells_at_depth(int(d),int(i),depth)})
    entries=[]
    for i in leaf_times:
        d,k=depth,i
        while (d,k) not in bins and d>0:d-=1;k>>=1
        limits=[correlated[i>>(depth-8)]]
        if (d,k) in bins:limits.append(bins[d,k])
        limits_b=segment_box(ts,0,Fraction(i,2**depth),Fraction(i+1,2**depth),maps)
        entries.append([depth,i,min(limits),*limits_b])
    np.savetxt('joint-clock-area-bounds.txt',entries,fmt='%d')
    np.savetxt('joint-clock-rectangles.txt',pieces,fmt='%d')
    cpp=source().rsplit('int main(int argc,char**argv){',1)[0]
    cpp=edit(cpp,'ofstream frem;','int current_rect=0,segment_depth=0;long long segment_index=0;ofstream frem;')
    cpp=edit(cpp,'if(level>=16||fuel>=3500)','if(level>=15||fuel>=5000)')
    cpp=edit(cpp,'frem<<phase<<" "<<tile<<" "<<level<<" "<<addr','frem<<current_rect<<" "<<segment_depth<<" "<<segment_index<<" "<<level<<" "<<addr')
    Path('matched.cpp').write_text('#include <map>\n'+cpp+DRIVER)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','matched.cpp','-o','matched'],check=True)
    bank=out/'world-time-spline-sites.bin';(K[:2].astype('<f8')/DEN).tofile(bank)
    try:subprocess.run(['./matched'],check=True)
    finally:bank.unlink(missing_ok=True)
    counts=np.loadtxt(out/'final-clock-matched-interior-curvature-counts.txt',dtype=np.int64,ndmin=1)
    if counts[0]!=len(pieces):raise ArithmeticError('missing original residual leaves')
    np.savez_compressed(out/'input_material_boxes_and_correlated_clock_bounds_for_the_last_true_full_step_cells.npz',pieces=pieces,times=np.asarray(entries),area=np.array(bands))
    print('remaining full-step cells after correlated area and matched real clocks',counts.tolist(),len(entries),len(mask),flush=True)
    report(out,'last_first_slab_of_the_full_step_under_its_own_matched_area_and_clock.json',dict(origin=48466913129,counts=counts.tolist(),leaves=len(tail),clock_bins=len(entries),area_bins=len(mask),point=best))

if __name__=='__main__':main()
