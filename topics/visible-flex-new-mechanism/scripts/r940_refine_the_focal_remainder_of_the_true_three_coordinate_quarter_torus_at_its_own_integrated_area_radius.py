"""Replay only the unresolved focal cells of the true three-coordinate quarter torus."""
from pathlib import Path
import json
import subprocess
import numpy as np
from flint import arb,ctx

import three_true_anisotropic_slabs as old
import full_geometry_of_the_selected_true_coordinate_step as first
import directed_coordinate_profile_focal_and_chord_kernel as kernel
import exact_profile_bounds_on_smoothstep_bins as clocks
from selected_remaining_three_coordinate_torus_cells import ID, ZIP

LAST='last_continuous_normal_cells_of_the_two_world_quarter_step_torus.json'
LAST_BINS='correlated_actual_all_knot_radii_in_the_remaining_three_intervals.npz'
OUT='the_restricted_two_clock_focal_cover_of_the_actual_three_coordinate_torus.json'
def read_addresses(src,p):
    cells=[]
    expected={(0,36):172405,(180,216):392,(324,332):653}
    found={}
    for group in src['groups']:
        if group['remote']:raise ArithmeticError('unexpected remote remainder')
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


ACCESS=r'''typedef array<array<I,17>,3> CoefBox;
map<pair<int,int>,CoefBox> profile_bins;
void read_profile_bins(){
    ifstream inp("restricted-profile-bins.txt");
    if(!inp)throw runtime_error("missing profile clocks");
    int t,k;double l,h;
    while(inp>>t>>k){
        CoefBox c;
        for(auto &row:c)for(auto &v:row){
            if(!(inp>>l>>h)||!(l<=h)||!isfinite(l)||!isfinite(h))throw runtime_error("bad restricted profile");
            v=I(l,h);
        }
        if(!profile_bins.emplace(make_pair(t,k),c).second)throw runtime_error("duplicate restricted clock");
    }
}
void set_profile_bin(int t,int k){
    static pair<int,int> last=make_pair(-1,-1);
    auto key=make_pair(t,k);if(key==last)return;
    const auto &c=profile_bins.at(key);
    for(int d=0;d<3;d++){profiles[d].co=c[d];profiles[d].prepare();}
    last=key;
}
'''

def main():
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    bind=read('bound_complete_physical_parent.json');src=read(first.OUT);prior=read(LAST)
    if bind['run']!=ID or bind['sha256']!=ZIP or not src['finished'] or src['all_332_proved']:
        raise ArithmeticError('incorrect changed-profile geometry input')
    ref=first.init;ep=read(ref.REPORT)['endpoint'];model,v=ref.portable.load(p/ref.PAR)
    K,ts,mp=model.K,model.ts,model.g['maps']
    if src['world']!=ref.CHANGED or prior['world']!=src['world'] or not prior['all_332_proved']:
        raise ArithmeticError('different unmodified world')
    if first.axes.fit.digest(K)!=src['world']:raise ArithmeticError('wrong raw center')
    with np.load(p/first.COEFFICIENTS) as z:
        C=z['coefficients'].copy();den=int(z['denominator']);times=z['knots'].copy()
    if first.axes.fit.digest(C)!=src['controls'] or src['which']!=13:raise ArithmeticError('different changed physical map')
    expansion=(1+arb(max(0,int(C[0].max())))/den).sqrt().upper()
    cap=arb(prior['raw_upper']).upper()
    with np.load(p/LAST_BINS) as z:
        if not arb(str(z['raw_cap'])).overlaps(cap) and not arb(str(z['raw_cap'])).overlaps(arb(prior['raw_upper'])):raise ArithmeticError('wrong correlated initial cap')
        oldpar=z['bins'].copy()
    original={(int(row[0]),int(row[1])):row for row in oldpar}
    anc=read_addresses(src,p);ph=np.unique(anc[:,0]);need=active_bins(anc)
    if 0 in need:
        miss=np.array([int(i) for i in need[0] if (0,int(i)) not in original],np.int64)
        if len(miss):
            extra,_=old.relative_area(K,ts,mp,ep,miss,cap,o)
            for r in extra:original[(0,int(r[0]))]=np.r_[np.int64(0),r]
    fresh=[t for t in ph if t!=0 and any((t,i) not in original for i in need[t])]
    if fresh:
        rows=old.refine_area(K,ts,mp,dict(ep,raw_diameter=str(cap)),fresh,o)
        for row in rows:original[(int(row[0]),int(row[1]))]=row
    params=[]
    for t,indices in sorted(need.items()):
        for i in indices:
            row=original[(t,i)].copy();scaled=arb(int(row[2]))*expansion
            number=int(np.ceil(float(scaled.upper())))+2
            if not arb(number)>scaled:raise ArithmeticError('upper focal radius rounding')
            row[2]=number;params.append(row)
    clocks.write_profiles('restricted-profile-bins.txt',ts,times,C,den,need)
    np.savetxt('subset-areas.txt',params,fmt='%d');np.savetxt('open-old-addresses.txt',anc,fmt='%d')
    np.savez_compressed(o/'time_bins_for_the_changed_three_coordinate_torus_focal_remainder.npz',
                        radii=np.array(params),phases=ph,originals=len(anc),diameter_cap=str(cap),expansion=str(expansion))
    cpp=kernel.source().rsplit('int main(int argc,char**argv){',1)[0]
    cpp=old.edit(cpp,'ofstream frem;','extern long long ancestor,part;extern int ancestor_level,part_depth;ofstream frem;')
    cpp=old.edit(cpp,'if(level>=16||fuel>=3500)','if(level>=18||fuel>=8000)')
    cpp=old.edit(cpp,'frem<<phase<<" "<<tile<<" "<<level<<" "<<addr','frem<<phase<<" "<<tile<<" "<<ancestor_level<<" "<<ancestor<<" "<<part_depth<<" "<<part<<" "<<level<<" "<<addr')
    # Focal tests use slope and its spatial derivative only.
    cpp=old.edit(cpp,'offsets[160]=I(0);','return;offsets[160]=I(0);')
    driver=old.edit(old.MAIN,'bins[400][16]','bins[400][256]')
    driver=old.edit(driver,'if(td<4)','int bits=t==0?8:4;if(td<bits)')
    driver=old.edit(driver,'auto &bin=bins[t][ti>>(td-4)];','int k=int(ti>>(td-bits));set_profile_bin(t,k);auto &bin=bins[t][k];')
    driver=old.edit(driver,'setup();is_chart=false;','setup();is_chart=false;read_profile_bins();')
    Path('profile-focal.cpp').write_text('#include <map>\n'+cpp+ACCESS+driver)
    subprocess.run(['g++','-std=c++17','-O3','-fno-fast-math','-ffp-contract=off','profile-focal.cpp','-o','profile-focal'],check=True)
    world=o/'world-time-spline-sites.bin';(K.astype('<f8')/old.DEN).tofile(world)
    try:subprocess.run(['./profile-focal'],check=True)
    finally:world.unlink(missing_ok=True)
    counts=np.loadtxt(o/'only-five-true-conformal-focal-slab-counts.txt',dtype=np.int64,ndmin=2)
    if not np.array_equal(counts[:,0],ph) or int(counts[:,1].sum())!=len(anc):raise ArithmeticError('incomplete changed-profile ancestor coverage')
    S=dict(world=src['world'],controls=src['controls'],fixed_tensor_sides=src['metric'],marks=src['marks'],periods=src['periods'],
           remaining_remote=0,old_focal=len(anc),phases=ph.tolist(),clock_bins=len(params),counts=counts.tolist(),
           remaining_focal=int(counts[:,-1].sum()),all_332_proved=int(counts[:,-1].sum())==0,finished=True)
    first.axes.fit.report(o,OUT,S);print('full changed coordinate world after restricted-clock focal cover',S,flush=True)

if __name__=='__main__':main()
