"""Apply an integer bottleneck search to the saved whole certified initial intrinsic net."""
from fractions import Fraction
from pathlib import Path
import json
import subprocess
import numpy as np

def main():
    fn=next(Path('.').rglob('directed-initial-position-normal-and-material-grid.npz'))
    cover=next(Path('.').rglob('entire-initial-diameter-and-intrinsic-cover-of-the-current-torus.json'))
    with np.load(fn) as data:
        sites=data['integer_stations'];Q=int(data['coordinate_denominator']);B=int(data['curvature_upper'])
        num,den=map(int,data['net_radius']);remaining=int(data['unresolved'])
        direct=Fraction(1,B)
        if 'focal_bounds' in data:
            fb=data['focal_bounds'];unit=int(data['focal_radius_unit'])
            if unit!=2**20 or fb.shape!=(len(sites),2) or np.any(fb[:,0]>=fb[:,1]):raise ValueError('bad complete cellwise pencils')
            direct=max(direct,Fraction(int(fb[:,0].min()),unit))
    old=json.loads(cover.read_text());full=remaining==0 and old['complete']
    if Q!=10**8 or B!=2 or Fraction(num,den)!=Fraction(3,125) or sites.shape[1]!=17:
        raise ValueError('unexpected directed station record')
    lower=Fraction(477,500)
    if full:lower=max(lower,Fraction(old['diameter_upper'])/10)
    cutoff=-(-(2*Q*lower).numerator//(2*Q*lower).denominator)
    sites.astype('<i8',copy=False).tofile('actual-position-normal-net.bin')
    Path('true-net-format.txt').write_text(f'{len(sites)} {Q} {cutoff} {Q*num//den}\n')
    subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-ffp-contract=off',
                    str(Path(__file__).with_suffix('.cpp')),'-o','opposite-feet'],check=True)
    subprocess.run(['./opposite-feet'],check=True)
    visited,sep,norm,tang,survivors,dmin=map(int,Path('directed-double-normal-intersection-counts.txt').read_text().split())
    kept=np.fromfile('retained-opposite-critical-foot-pairs.bin',dtype='<i4').reshape(-1,2)
    if len(kept)!=survivors:raise ValueError('incomplete leaf pair table')
    np.savez_compressed('retained-oppositely-oriented-normal-foot-pairs.npz',ids=kept)
    embedded=bool(old['embedded_initial_certified'])
    if full and 'direct_focal_bounds' in old and Fraction(old['direct_focal_bounds']['entire_initial_lower'])!=direct:
        raise ValueError('focal summary disagrees with the complete integer station archive')
    reach=min(Fraction(dmin,2*Q),direct) if full and embedded else None
    out=dict(stage=old['stage'],whole_material_cover=bool(full),embedded_initial_certified=embedded,station_count=len(sites),
             remaining_material_cells=remaining,cutoff_radius=str(Fraction(cutoff,2*Q)),
             remote_critical_radius_lower=str(Fraction(dmin,2*Q)) if full else None,
             whole_direct_focal_lower=str(direct) if full else None,
             reach_lower_from_all_actual_focal_cells_and_remote_feet=str(reach) if reach is not None else None,
             reach_lower_using_the_actual_coarse_focal_bound=str(min(Fraction(dmin,2*Q),Fraction(1,B))) if full and embedded else None,
             compared_tree_nodes=visited,eliminated_squared_chord=sep,
             eliminated_oriented_pair=norm,eliminated_tangencies=tang,remaining_station_pairs=survivors,
             spatial_time='initial only')
    Path('whole-initial-opposite-critical-foot-distance-certificate.json').write_text(json.dumps(out,indent=2))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)

if __name__=='__main__':
    main()
