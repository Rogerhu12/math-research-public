"""Use sharp spatial area covariance on the sole remaining physical slab, checking actual world points before any repeated cell test."""
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import json,subprocess
from scipy.optimize import minimize
from flint import arb,ctx
from conformal_weight_covariance import integrate
from actual_focal_samples import sample,box_value,SH
from verify_selected_anisotropic_world import actual_selected
from correlated_first_slab import CPP
from cover_released_conformal import source,edit
from conformal_weighted_area import DEN
from constant_area_parallel_repair import report

def centers(R):
    low=np.zeros((len(R),3));hi=np.ones_like(low);ids=np.arange(len(R))
    for roles in ((2,3,False),(4,5,True),(6,7,False)):
        dl,al,only=roles;d=R[:,dl];a=R[:,al]
        for n in range(int(d.max())):
            valid=d>n;k=(a>>np.maximum((d-n-1)*(1 if only else 3),0))&(1 if only else 7)
            ax=np.full(len(R),2) if only else k//2
            if np.any(ax[valid]>=3):raise ArithmeticError('subtree address')
            ii=ids[valid];jj=ax[valid];md=.5*(low[ii,jj]+hi[ii,jj]);right=(k[valid]&1)!=0
            low[ii[right],jj[right]]=md[right];hi[ii[~right],jj[~right]]=md[~right]
    z=(low+hi)/2
    return np.column_stack((z[:,2],(R[:,1]//SH[1]+z[:,0])/SH[0],(R[:,1]%SH[1]+z[:,1])/SH[1]))

def main():
    ctx.prec=190;o=Path('world');o.mkdir(exist_ok=True);p=Path('previous')
    K,ts,maps,proof=actual_selected()
    z=np.load(p/'quadratic_world_second_slab_telescoping_subtree_addresses.npz');cg=z['merged']
    if len(cg)!=6955 or np.any(cg[:,0]!=1):raise ArithmeticError('wrong remaining physical subtrees')
    earlier=json.loads((p/'final_second_slab_telescope_for_the_true_spatially_quadratic_world.json').read_text())
    active=earlier['active'];cap=arb(earlier['raw_cap'])
    boxes={int(r[0]):r[2:].tolist() for r in z['bins']}
    areas=integrate(K,ts,maps,active,boxes,divisions=8)
    def ar(x):return arb(float(x.l)).union(arb(float(x.h)))
    A0=ar(areas[-1]);rates={};band=[]
    old=np.load(p/'three_slab_physical_radii_and_path_replay.npz')['bins']
    orig={int(r[1]):int(r[2]) for r in old if int(r[0])==1}
    for i in active:
        i=int(i);lo=(ar(areas[i])/A0);prior=arb(earlier['area_ratios'][str(i)])
        left=max(lo.lower(),prior.lower());right=min(lo.upper(),prior.upper())
        if left>right:raise ArithmeticError('two independent area enclosures disagree')
        rates[i]=left.union(right)
        rad=(cap*rates[i].upper().sqrt()/10).upper();n=int(np.ceil(float(rad)*2**42))+2
        if arb(n)/2**42<rad:raise ArithmeticError('rational upper')
        n=min(n,orig[i//16],next(int(r[1]) for r in z['bins'] if int(r[0])==i))
        band.append([i,n,*boxes[i]])
    tree=proof['diameter_tree'];Dlo=(arb(int(tree['sq'])).sqrt()/2**24-2*arb(float(tree['rounding']))).lower()
    Y=centers(cg);seedbin=np.minimum(255,(256*Y[:,0]).astype(int))
    def clock(h):return .5-np.sin(np.arcsin(1-2*np.clip(h,0.,1.))/3)
    Y[:,0]=clock(Y[:,0]);unit=np.ones(6);res=[]
    for i in active:
        q=Y[seedbin==i]
        if len(q)==0:q=Y[::max(1,len(Y)//180)].copy()
        q[:,0]=np.clip(q[:,0],clock(i/256),clock((i+1)/256))
        ranks=np.concatenate([sample(K,ts,maps,1,d,unit,1.) for d in np.array_split(q,max(1,int(np.ceil(len(q)/400))))])
        keys=set()
        for j in np.argsort(-ranks):
            y=q[j];key=tuple(np.round(y[1:]*np.array(SH)*2).astype(int))
            if key in keys:continue
            keys.add(key)
            fn=lambda d:-float(sample(K,ts,maps,1,d,unit,1.)[0])
            op=minimize(fn,y,method='L-BFGS-B',bounds=[(clock(i/256),clock((i+1)/256)),*[(max(0.,v-.015),min(1.,v+.015)) for v in y[1:]]],
                        options=dict(maxiter=50,ftol=1.e-14))
            yy=op.x if np.isfinite(op.fun) and op.fun<=fn(y) else y
            r=box_value(K,ts,maps,1,yy,unit,Dlo,arb(1));b=min(255,int(F(r['blend'])*256))
            if b in rates:
                low=(Dlo*arb(r['raw_curvature'])*rates[b].lower().sqrt()/10).lower()
                r['radius_ratio_lower']=str(low);r['bin']=b;res.append(r)
                if low>1:break
            if len(keys)>=3:break
        if res and arb(res[-1]['radius_ratio_lower'])>1:break
    worst=max(res,key=lambda r:float(arb(r['radius_ratio_lower']).mid()))
    print('quadratic covariance physical area',str(A0),max(float(x.upper()-x.lower()) for x in rates.values()),'actual focal witness',worst,flush=True)
    counts=[]
    if not arb(worst['radius_ratio_lower'])>1:
        np.savetxt('correl-bins.txt',band,fmt='%d');np.savetxt('compressed-open.txt',cg,fmt='%d')
        pre=source().rsplit('int main(int argc,char**argv){',1)[0]
        pre=edit(pre,'ofstream frem;','extern int current_row,extra_level;extern long long extra_code;ofstream frem;')
        pre=edit(pre,'if(level>=16||fuel>=3500)','if(level>=12||fuel>=950)')
        pre=edit(pre,'frem<<phase<<" "<<tile<<" "<<level<<" "<<addr','frem<<current_row<<" "<<extra_level<<" "<<extra_code<<" "<<level<<" "<<addr')
        code=edit(CPP,'if(phase!=0)','if(phase!=1)')
        Path('final-covariance.cpp').write_text(pre+code);subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','final-covariance.cpp','-o','final-covariance'],check=True)
        bank=o/'world-time-spline-sites.bin';(K[1:3].astype('<f8')/DEN).tofile(bank)
        try:subprocess.run(['./final-covariance'],check=True)
        finally:bank.unlink(missing_ok=True)
        counts=np.loadtxt(o/'correlated-first-slab-final-numbers.txt',dtype=np.int64).tolist()
        if counts[0]!=len(cg):raise ArithmeticError('incomplete cover')
    np.savez_compressed(o/'fresh_weighted_area_covariance_bins_and_unchanged_subtrees.npz',merged=cg,bins=band)
    report(o,'actual_second_slab_weighted_area_covariance_and_separate_true_focal_verdict.json',
        dict(initial_area=str(A0),ratios={str(i):str(v) for i,v in rates.items()},worst=worst,points=res,counts=counts,raw_cap=str(cap)))
    print('selected physical curvature verdict with covariance',counts,worst['radius_ratio_lower'],flush=True)
if __name__=='__main__':main()
