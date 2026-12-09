"""Verify only the unresolved focal addresses of the selected reconstructed world, including directed point tests and distinct path and chord thresholds."""
from pathlib import Path
import io,zipfile,subprocess
import numpy as np
from flint import arb,ctx
from forward_bounds import I
from conformal_weighted_area import DEN
from verify_selected_anisotropic_world import actual_selected
from actual_focal_samples import sample,box_value,centers,SH
from scipy.optimize import minimize
import hashlib,json
from true_diameter_cage import radius_of_cage
from correlated_start_area import relative_area,cube_times,NSEG
from restricted_conformal_area import refine_area
from restricted_conformal_remainder import MAIN
from cover_released_conformal import source,edit
from constant_area_parallel_repair import report

def pair_cover(K,proof,bank,ph,o):
    tree=proof['diameter_tree']
    lo=(arb(int(tree['sq'])).sqrt()/2**24-2*arb(float(tree['rounding']))).lower()
    n,d=map(int,bank['raw_cap']);params=[]
    for j in ph:
        rmin=(lo*2**32/(10*int(bank['upper'][j]))).lower()
        tick=int(float(rmin)*2**42)-2
        if not 0<arb(tick)/2**42<rmin:raise ArithmeticError('short-path threshold')
        params.append([int(j),int(bank['lower'][j]),*map(int,bank['b_boxes'][j]),format(float(bank['wmin'][j]),'.17g'),tick])
    Path('chosen-full-step-slabs.txt').write_text('\n'.join(' '.join(map(str,r)) for r in params)+'\n')
    cpp=edit(source(),'path_limit=(PI*r*I(wmin)).l;','long long lo;if(!(choose>>lo)||lo<=0)throw runtime_error("path input");I pathr=I(ldexp(double(lo),-42));if(pathr.h>r.l)throw runtime_error("radius order");path_limit=(PI*pathr*I(wmin)).l;')
    cpp=edit(cpp,'for(int i=0;i<n*m;i++){\n            auto q=net(early[i],late[i]);int d[3]={0,0,0},fuel=0;stablechase(q,d,t,i,0,0,fuel);\n        }','/* Focal tests follow at their separate upper time-bin radii. */')
    Path('true-three-pairs.cpp').write_text(cpp)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','true-three-pairs.cpp','-o','true-three-pairs'],check=True)
    bankfile=o/'world-time-spline-sites.bin';(K.astype('<f8')/DEN).tofile(bankfile)
    try:subprocess.run(['./true-three-pairs',str(n),str(d)],check=True)
    finally:bankfile.unlink(missing_ok=True)
    stats=np.loadtxt(o/'continuous-new-full-step-slab-counts.txt',dtype=np.int64,ndmin=2)
    if not np.array_equal(stats[:,0],ph):raise ArithmeticError('incomplete pair replay')
    return stats

def main():
    ctx.prec=188;o=Path('world');o.mkdir(exist_ok=True)
    K,ts,maps,proof=actual_selected()
    with zipfile.ZipFile(Path('..')/'saved.zip') as z:
        paths={Path(n).name:n for n in z.namelist()}
        old=np.loadtxt(io.BytesIO(z.read(paths['remaining-full-step-focal.txt'])),ndmin=2,dtype=np.int64)
        bank=np.load(io.BytesIO(z.read(paths['slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz'])))
    ph=np.unique(old[:,0])
    if not len(old) or not np.array_equal(ph,bank['counts'][bank['counts'][:,5]>0,0]) or len(old)!=int(np.sum(bank['counts'][:,5])):
        raise ValueError('unresolved parent address counts')
    check=json.loads((Path('previous')/'directed_harmonic_periods_on_the_selected_successive_ellipsoidal_and_quadratic_world.json').read_text())
    for j,sha in check['physical_hashes'].items():
        if hashlib.sha256(K[int(j)].astype('<i8').tobytes()).hexdigest()!=sha:raise ArithmeticError('world identity')
    tr=proof['diameter_tree'];Dlo=(arb(int(tr['sq'])).sqrt()/2**24-2*arb(float(tr['rounding']))).lower()
    A0hi=arb(proof['raw_area'][0][1]).upper();pts=[]
    for phase in ph:
        rows=old[old[:,0]==phase];ext=np.column_stack((rows,np.zeros((len(rows),2),np.int64)))
        y=centers(ext);y[:,0]=.5-np.sin(np.arcsin(1-2*y[:,0])/3)
        yy=np.vstack((y,np.column_stack((np.zeros(len(y)),y[:,1:])),np.column_stack((np.ones(len(y)),y[:,1:]))))
        row=bank['area'][phase]
        score=np.concatenate([sample(K,ts,maps,phase,q,row,float(A0hi.mid())) for q in np.array_split(yy,max(1,int(np.ceil(len(yy)/450))))])
        keys=set();local=[]
        for idx in np.argsort(-score):
            seed=yy[idx];key=tuple(np.rint(seed*np.array([6,2*SH[0],2*SH[1]])).astype(int))
            if key in keys:continue
            keys.add(key)
            val=lambda v:-float(sample(K,ts,maps,phase,v,row,float(A0hi.mid()))[0])
            opt=minimize(val,seed,method='L-BFGS-B',bounds=[(0,1),*[(max(0,u-.019),min(1,u+.019)) for u in seed[1:]]],options=dict(maxiter=50,ftol=2.e-14))
            v=opt.x if np.isfinite(opt.fun) and opt.fun<=val(seed) else seed
            local.append(dict(phase=int(phase),**box_value(K,ts,maps,phase,v,row,Dlo,A0hi)))
            if arb(local[-1]['radius_ratio_lower'])>1 or len(keys)==7:break
        rec=max(local,key=lambda z:float(arb(z['radius_ratio_lower']).mid()));pts.append(rec)
        print('true selected-world focal witness',phase,rec,flush=True)
        if arb(rec['radius_ratio_lower'])>1:break
    report(o,'physical_point_checks_on_the_actual_remaining_successive_world_slabs.json',dict(points=pts,initial_diameter_lower=str(Dlo)))
    if any(arb(r['radius_ratio_lower'])>1 for r in pts):return
    pairs=pair_cover(K,proof,bank,ph,o)
    print('half-step separate short-path and long-chord counts',pairs[:,[0,6,10,12]].tolist(),flush=True)
    b=I(maps['centers'][0].astype(float)/int(maps['denominator']))
    cap,cages=radius_of_cage(K[0],b,DEN,proof['raw_diameter'])
    rigorous=dict(proof);rigorous['raw_diameter']=str(cap)
    # Correlate only the first slab with the identical starting surface. The
    # other two use the directly weighted cellwise Gauss area enclosures.
    rows=old[old[:,0]==0]
    if not len(rows):raise RuntimeError('this input has no first-slab cells; skip the correlated first-slab stage')
    temp=np.column_stack((rows,np.zeros((len(rows),4),np.int64)))
    lows,highs=cube_times(temp);mask=np.zeros(NSEG+1,np.int64)
    np.add.at(mask,np.floor(NSEG*lows).astype(int),1);np.add.at(mask,np.ceil(NSEG*highs).astype(int),-1)
    active=np.flatnonzero(np.cumsum(mask)[:-1])
    early,ratios=relative_area(K,ts,maps,proof,active,cap,o)
    late=refine_area(K,ts,maps,rigorous,[int(j) for j in ph if j!=0],o)
    params=np.vstack([np.column_stack((np.zeros(len(early),np.int64),early)),late])
    np.savetxt('subset-areas.txt',params,fmt='%d');np.savetxt('open-old-addresses.txt',old,fmt='%d')
    np.savez_compressed(o/'three_slab_physical_radii_and_path_replay.npz',bins=params,relative=ratios,pairs=pairs,cap=float(cap.upper()))
    pre=source().rsplit('int main(int argc,char**argv){',1)[0]
    pre=edit(pre,'ofstream frem;','extern long long ancestor,part;extern int ancestor_level,part_depth;ofstream frem;')
    pre=edit(pre,'if(level>=16||fuel>=3500)','if(level>=16||fuel>=6000)')
    pre=edit(pre,'frem<<phase<<" "<<tile<<" "<<level<<" "<<addr','frem<<phase<<" "<<tile<<" "<<ancestor_level<<" "<<ancestor<<" "<<part_depth<<" "<<part<<" "<<level<<" "<<addr')
    driver=edit(MAIN,'bins[400][16]','bins[400][256]')
    driver=edit(driver,'if(td<4)','int bits=t==0?8:4;if(td<bits)')
    driver=edit(driver,'ti>>(td-4)','ti>>(td-bits)')
    Path('three-focal.cpp').write_text(pre+driver)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','three-focal.cpp','-o','three-focal'],check=True)
    bankfile=o/'world-time-spline-sites.bin';(K.astype('<f8')/DEN).tofile(bankfile)
    try:subprocess.run(['./three-focal'],check=True)
    finally:bankfile.unlink(missing_ok=True)
    foc=np.loadtxt(o/'only-five-true-conformal-focal-slab-counts.txt',dtype=np.int64,ndmin=2)
    if not np.array_equal(foc[:,0],ph) or foc[:,1].sum()!=len(old):raise ArithmeticError('focal replay')
    print('anisotropic three-slab final counts',foc.tolist(),pairs[:,-1].tolist(),flush=True)
    report(o,'actual_selected_world_residual_focal_and_chord_covers_at_its_own_initial_diameter.json',
           dict(before=len(old),cages=cages,raw_cap=str(cap),lower_path_and_separated=pairs.tolist(),focal=foc.tolist(),
                remaining_pairs=int(pairs[:,-1].sum()),remaining_focal=int(foc[:,-1].sum())))
if __name__=='__main__':main()
