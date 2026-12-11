"""Finish the surviving focal cells of the area-normalized affine field with its actual normal second moment."""
from pathlib import Path
import json, subprocess
import numpy as np
from flint import arb,ctx

import three_true_anisotropic_slabs as old
import cover_the_complete_accepted_area_normalized_affine_quarter_torus as first
import directed_affine_area_normal_second_moments as moment
import actual_postchange_marked_energy_bounds as metric
from selected_surviving_affine_cells_of_the_quarter_torus import ID,ZIP

LAST='last_continuous_normal_cells_of_the_two_world_quarter_step_torus.json'
PREVIOUS_BINS='correlated_actual_all_knot_radii_in_the_remaining_three_intervals.npz'
AXIS_BINS='time_bins_for_the_changed_three_coordinate_torus_focal_remainder.npz'
AXIS_DONE='the_restricted_two_clock_focal_cover_of_the_actual_three_coordinate_torus.json'
OUT='all_surviving_affinity_focal_cells_after_enclosing_the_actual_normal_second_moments.json'
def read_addresses(src,p):
    cells=[]
    expected={(0,36):1844030,(180,216):1239,(324,332):172316}
    found={}
    for group in src['groups']:
        if group['pair']:raise ArithmeticError('unexpected remote remainder')
        if not group['focal']:continue
        a,b=group['first'],group['stop'];found[a,b]=group['focal']
        row=np.loadtxt(p/('all-knot-%03d-%03d-remaining-full-step-focal.txt'%(a,b)),dtype=np.int64,ndmin=2)
        if row.shape!=(group['focal'],4) or np.any(row[:,0]<0) or np.any(row[:,0]>=b-a):raise ArithmeticError('missing or invalid saved addresses')
        row[:,0]+=a;cells.append(row)
    if found!=expected:raise ArithmeticError('different changed-profile ancestor cover')
    return np.vstack(cells)


def active_bins(anc):
    rows={}
    for t in np.unique(anc[:,0]):
        a=anc[anc[:,0]==t];a=np.column_stack((a,np.zeros((len(a),4),np.int64)))
        lows,highs=old.cube_times(a);count=256 if t==0 else 16
        mask=np.zeros(count+1,np.int64)
        np.add.at(mask,np.floor(count*lows).astype(int),1)
        np.add.at(mask,np.ceil(count*highs).astype(int),-1)
        rows[int(t)]=np.flatnonzero(np.cumsum(mask)[:-1])
    return rows


ACCESS=r'''using Matrix=std::array<V,3>;using PairOfMatrices=std::array<Matrix,2>;
std::map<std::pair<int,int>,PairOfMatrices> clock_matrices;
void load_affine_clock(){
    ifstream f("selected-affine-clock-boxes.txt");int t,k;double x,y;
    while(f>>t>>k){
        PairOfMatrices box;
        for(auto &mat:box)for(auto &row:mat)for(auto &v:row){
            if(!(f>>x>>y)||!isfinite(x)||!isfinite(y)||x>y)throw runtime_error("invalid affinity");
            v=I(x,y);
        }if(!clock_matrices.emplace(make_pair(t,k),box).second)throw runtime_error("duplicate affine clock");
    }
}
void affine_clock(int t,int k){
    const auto &m=clock_matrices.at(make_pair(t,k));
    pd=m[0];ij=m[1];
}
'''
ORIGINAL=r'''        Net q=orig;int td=0;long long ti=0;
        for(int j=lev-1;j>=0;j--){int dig=int((code>>(3*j))&7);if(dig>=6)throw runtime_error("bad original address");
            Net l,h;bisect(q,l,h,dig/2);q=dig%2?h:l;if(dig/2==2){td++;ti=2*ti+dig%2;}}'''
QUICK=r'''        if(lev<0||lev>20)throw runtime_error("saved depth");
        if(cache_t!=t||cache_i!=i){cache_t=t;cache_i=i;previous=0;tree[0]=orig;depth[0]=0;index[0]=0;}
        int same=0;while(same<min(previous,lev)&&digit[same]==int((code>>(3*(lev-same-1)))&7))same++;
        for(int j=same;j<lev;j++){
            int d=int((code>>(3*(lev-j-1)))&7);if(d>=6)throw runtime_error("bad original address");
            Net left,right;bisect(tree[j],left,right,d/2);tree[j+1]=d%2?right:left;digit[j]=d;
            depth[j+1]=depth[j]+(d/2==2);index[j+1]=d/2==2?2*index[j]+d%2:index[j];
        }
        previous=lev;const Net &q=tree[lev];int td=depth[lev];long long ti=index[lev];'''

def main():
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    bound=read('bound_complete_physical_parent.json');src=read(first.OUT);prior=read(LAST);ax=read(AXIS_DONE)
    if bound['run']!=ID or bound['sha256']!=ZIP or not src['finished'] or src['all_332_certified'] or src['selected']!=134:raise ArithmeticError('different accepted affine field')
    ref=first.init;ep=read(ref.REPORT)['endpoint'];M,v=ref.portable.load(p/ref.PAR);K,ts,mp=M.K,M.ts,M.g['maps']
    if src['world']!=ref.CHANGED or src['world']!=ax['world'] or src['world']!=prior['world'] or not ax['all_332_proved'] or not prior['all_332_proved']:raise ArithmeticError('wrong original objects')
    if ref.prior.step.fit.digest(K)!=src['world']:raise ArithmeticError('original physical bank')
    h=metric.report_actual(p,o,ts,prior,src)
    anc=read_addresses(src,p);ph=np.unique(anc[:,0]);need=active_bins(anc);cap=arb(prior['raw_upper']).upper()
    with np.load(p/PREVIOUS_BINS) as z:radii={(int(row[0]),int(row[1])):row.copy() for row in z['bins']}
    with np.load(p/AXIS_BINS) as z:
        exp=arb(str(z['expansion'])).lower()
        if not exp>=1:raise ArithmeticError('incorrect saved initial expansion')
        for base in z['radii']:
            key=(int(base[0]),int(base[1]));oldr=arb(int(base[2]))/exp
            rn=int(np.ceil(float(oldr.upper())))+2
            if not arb(rn)>oldr:raise ArithmeticError('undo the prior outward expansion')
            if key not in radii or rn<int(radii[key][2]):
                row=base.copy();row[2]=rn;radii[key]=row
    if 0 in need:
        miss=np.array([int(i) for i in need[0] if (0,int(i)) not in radii],np.int64)
        if len(miss):
            extra,_=old.relative_area(K,ts,mp,ep,miss,cap,o)
            for x in extra:radii[0,int(x[0])]=np.r_[np.int64(0),x]
    other=[t for t in ph if t!=0 and any((t,k) not in radii for k in need[t])]
    if other:
        fresh=old.refine_area(K,ts,mp,dict(ep,raw_diameter=str(cap)),other,o)
        for x in fresh:radii[int(x[0]),int(x[1])]=x
    normal=moment.moments(K,ts,mp,ph,o,old.DEN)
    with np.load(p/first.selected.COEFFICIENTS) as z:
        params,improved=moment.boxes(z,ts,need,normal,radii)
    np.savetxt('subset-areas.txt',params,fmt='%d');np.savetxt('open-old-addresses.txt',anc,fmt='%d')
    np.savez_compressed(o/'area_normalized_affine_remainder_clocks_and_normal_bounds.npz',radii=params,area_upper=improved,phases=ph)
    cpp=first.kernel.source().rsplit('int main(int argc,char**argv){',1)[0]
    cpp=old.edit(cpp,'ofstream frem;','extern long long ancestor,part;extern int ancestor_level,part_depth;ofstream frem;')
    cpp=old.edit(cpp,'if(level>=16||fuel>=3500)','if(level>=18||fuel>=9000)')
    cpp=old.edit(cpp,'frem<<phase<<" "<<tile<<" "<<level<<" "<<addr','frem<<phase<<" "<<tile<<" "<<ancestor_level<<" "<<ancestor<<" "<<part_depth<<" "<<part<<" "<<level<<" "<<addr')
    driver=old.edit(old.MAIN,'bins[400][16]','bins[400][256]')
    driver=old.edit(driver,'if(td<4)','int bits=t==0?8:4;if(td<bits)')
    driver=old.edit(driver,'auto &bin=bins[t][ti>>(td-4)];','int k=int(ti>>(td-bits));affine_clock(t,k);auto &bin=bins[t][k];')
    driver=old.edit(driver,'setup();is_chart=false;','setup();is_chart=false;load_affine_clock();')
    driver=old.edit(driver,'    Net orig;','    Net orig;vector<Net> tree(21);int digit[21],depth[21],previous=0,cache_t=-1,cache_i=-1;long long index[21];')
    driver=old.edit(driver,ORIGINAL,QUICK)
    Path('affine-focal.cpp').write_text('#include <map>\n'+cpp+ACCESS+driver)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','affine-focal.cpp','-o','affine-focal'],check=True)
    bank=o/'world-time-spline-sites.bin';(K.astype('<f8')/old.DEN).tofile(bank)
    try:subprocess.run(['./affine-focal'],check=True)
    finally:bank.unlink(missing_ok=True)
    counts=np.loadtxt(o/'only-five-true-conformal-focal-slab-counts.txt',ndmin=2,dtype=np.int64)
    if not np.array_equal(counts[:,0],ph) or int(counts[:,1].sum())!=len(anc):raise ArithmeticError('incomplete original affine ancestor coverage')
    S=dict(world=src['world'],selected=src['selected'],marks=src['marks'],comparison=src['comparison'],periods=src['spans'],
           original_focal=len(anc),clock_bins=len(params),phases=ph.tolist(),visits=counts.tolist(),remaining_pairs=0,
           remaining_focal=int(counts[:,-1].sum()),all_332_proved=int(counts[:,-1].sum())==0,finished=True)
    first.affine.fit.report(o,OUT,S);print('complete affine torus with actual area moments and restricted clocks',S,flush=True)

if __name__=='__main__':main()
