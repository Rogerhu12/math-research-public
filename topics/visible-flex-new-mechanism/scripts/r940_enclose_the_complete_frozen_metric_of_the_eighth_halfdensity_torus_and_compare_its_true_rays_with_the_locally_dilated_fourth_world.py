"""Compare the two returned physical half-density tori and enclose the full time-and-material strain of the eighth world."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json
import numpy as np
from flint import ctx
from actual_two_new_physical_tori import PARAMETERS as DONOR
OLD='remaining_true_halfdensity_trials_and_the_complete_locally_dilated_trial_with_saved_late_focal_addresses.json'
PAR='selected_complete_halfdensity_torus_continued_from_the_saved_literal_trial_controls.npz'
SCALED='late_dilated_fourth_halfdensity_torus_with_its_original_initial_diameter.npz'
from independent_registered_window import covered_window,ray,law
from halfdensity_shape_loads import target

OUT='whole_domain_material_window_and_directed_spectra_of_the_two_returned_halfdensity_torus_movies.json'
RUN=48989726928
ZIP='e2833edfaf4ebc801011a1c9f663e6302960aa9ccbe7ceff98f11760b25fa207'
def main():
    ctx.prec=210;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    record=json.loads((p/OLD).read_text());idx=record['selected'];r8=record['remaining'][str(idx)];r4=record['fourth_local_scale']
    if not record['finished'] or idx!=8 or r8['tube']['remaining_box_counts']!=[0,0] or set(r8['tube']['certified_slabs'])!=set(range(435)) or not r4['full_rolling'] or r4['selected_gain']!=[16640,16384]:raise ValueError('require both actual completed physical movies')
    with np.load(p/PAR,allow_pickle=False) as a,np.load(p/SCALED,allow_pickle=False) as b,np.load(p/DONOR,allow_pickle=False) as c0:
        world=[c0['controls'],a['controls'],b['controls']]
        hashes=[hashlib.sha256(z.tobytes(order='C')).hexdigest() for z in world]
        if any(str(v['world_sha256'].item())!=h for v,h in zip((c0,a,b),hashes)) or len(set(hashes))!=3 or [int(v['choice']) for v in (c0,a,b)]!=[0,8,4]:raise ValueError('distinct physical control packets required')
        if tuple(map(int,b['scale_ramp']))!=(429,430,432,433) or F(int(b['gain_numerator']),int(b['gain_denominator']))!=F(65,64):raise ValueError('different scale and ramp on the fourth world')
        keys=('reference_controls','spatial_denominator','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product','clock')
        for k in keys:
            if not np.array_equal(c0[k],a[k]) or not np.array_equal(a[k],b[k]):raise ValueError(('different actual static metric or clock',k))
        d=int(a['spatial_denominator']);rd=int(a['reference_spatial_denominator']);ref=a['reference_controls'];f=a['log_metric'];fd=int(a['log_metric_denominator']);prod=list(map(int,a['initial_product']))
    w=F(prod[0],8);c=F(*prod[1:]);law.DEN=d;law.parent.certified.DEN=d
    if w!=F(float(w)) or c!=F(float(c)):raise ValueError("static two-section coefficients are not exactly binary")
    early=np.array([[(3+x)/97,(70+y)/101] for x,y in ((.74993896484375,.45989990234375),(.6800537109375,.2445068359375),(.843231201171875,.48040771484375),(.651397705078125,.24993896484375))])
    q=np.vstack([early,law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433),law.grid((49,51),.561)])
    B=law.Basis(q,*law.SH,1);W=target(q,ref,rd,float(w),float(c),f,fd);rays=[];sample=[]
    for i,z in enumerate(world):
        if i<2:
            v=law.prices(z,B,W);sample.append(v);sites=[(k,u,q[j]) for k,u,j in v['arg']]
        else:
            v=r4['spectral'];sample.append(v);sites=[(min(434,int(t)),t-min(434,int(t)),np.asarray(x)) for t,x in v['arg']]
        def scale(k,u):
            s=F(k)+F(float(u))
            return 1+F(1,64)*min(F(1),max(F(0),min(s-429,433-s))) if i==2 else F(1)
        pt=[ray(z,d,ref,rd,w,c,f,fd,k,u,x,j,scale(k,u)) for j,(k,u,x) in enumerate(sites)]
        for side in (0,1):
            for x in early:pt.append(ray(z,d,ref,rd,w,c,f,fd,0,.9998779296875,x,side,F(1)))
        rays.append(pt)
    floors=[max(F(v[0]) for v in group) for group in rays]
    eq=F(345,1024);direct=F((floors[0].numerator*2**14-1)//floors[0].denominator,2**14)
    eps=sorted({F(337,1024),eq,direct})
    if len(eps)<3:eps=sorted(set(eps)|{direct-F(1,2**14)})
    if len(eps)!=3 or not (0<eps[0]<eps[1]<eps[2]<1):raise ValueError('invalid true directed levels')
    ret=dict(finished=False,source=RUN,archive=ZIP,hashes=hashes,sampled=sample,directed_points=rays,lower=[float(v) for v in floors],endpoints=[r8['endpoint'],r4['endpoint']],late_scale=[65,64],thresholds=[str(x) for x in eps])
    def save():(out/OUT).write_text(json.dumps(ret))
    save();print('directed rays of three real worlds on the same unchanged target',ret['lower'],eps,hashes,flush=True)
    proof=covered_window(world[1],ref,d,rd,w,c,f,fd,eps,F(1),p/PAR,out)
    ret.update(finished=True,full_eighth=proof,strict_against_original=any(t['proven'] and F(*t['epsilon'])<floors[0] for t in proof['tests']))
    save();print('whole continuous registered spectrum of halfdensity world eight',proof,flush=True)
if __name__=='__main__':main()
