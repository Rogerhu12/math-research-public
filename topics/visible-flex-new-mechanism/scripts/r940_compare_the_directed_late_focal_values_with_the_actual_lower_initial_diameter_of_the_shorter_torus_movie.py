"""Compare already directed point curvatures with the lower initial diameter of the true shortened movie."""
from pathlib import Path
import json
from flint import arb,ctx

def main():
    ctx.prec=190;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    cut=json.loads((p/'interior_physical_endpoints_and_verified_material_motion_on_a_contiguous_submovie_of_the_released_conformal_torus.json').read_text())['directed_new_endpoints']
    old=json.loads((p/'actual_physical_point_curvatures_in_only_the_five_unresolved_conformal_torus_time_slabs.json').read_text())
    a,b=cut['times'];D=arb(cut['raw_diameter_lower'][0]);A=arb(cut['areas'][0][1]);hits=[]
    for z in old['all_checked']:
        if a<=z['time']<=b:
            lhs=(D*arb(z['raw_curvature'])*(arb(z['area_lower'])/A).sqrt()/10).lower()
            hits.append(dict(phase=z['phase'],time=z['time'],xy=z['coordinates'],ray=z['ray'],
                 true_ratio_lower=str(lhs),curvature_lower=z['raw_curvature'],local_area_lower=z['area_lower']))
    best=max(hits,key=lambda z:float(arb(z['true_ratio_lower']).mid()))
    record=dict(start=a,end=b,initial_raw_diameter_lower=str(D),initial_raw_area_upper=str(A),count=len(hits),
            best=best,strict_failure=bool(arb(best['true_ratio_lower'])>1))
    (o/'true_focal_obstruction_or_remnant_margin_of_the_same_material_submovie_at_its_own_initial_diameter.json').write_text(json.dumps(record,indent=2))
    print('true restricted initial diameter lower and direct late curvature ratio',record,flush=True)
if __name__=='__main__':main()
