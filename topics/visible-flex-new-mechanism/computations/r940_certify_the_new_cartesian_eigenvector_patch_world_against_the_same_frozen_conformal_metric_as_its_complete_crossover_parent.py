"""Compare the retained Cartesian compact-patch torus with its certified crossover on their unchanged conformal metric."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,math
import numpy as np
from flint import ctx
import physical_product_coframe_update as law
from exact_product_metric_window import complete_window
from actual_conformal_crossover import RUN,HASH,REPORT,PARAMETERS
from attained_conformal_window import PARTIAL
from prior_conformal_metric_rays import choose
from accepted_cartesian_patch_world import NEWRUN,NEWZIP,NEWREPORT,NEWPAR
OUT='frozen_conformal_torus_complete_metric_spectrum_after_the_accepted_physical_eigenvector_patch.json'
def main():
    ctx.prec=210;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    original=json.loads((p/REPORT).read_text());j=original['selected'];r0=original['trials'][j]
    hist=json.loads((p/NEWREPORT).read_text());k=hist['selected'];tr=hist['trials'][k];tube=tr['tube']
    if not hist['finished'] or k!=2 or hist['source']!=RUN or hist['archive']!=HASH or not tr['endpoint']['valid'] or set(tube['certified_slabs'])!=set(range(435)) or tube['remaining_box_counts']!=[0,0]:raise ValueError('actual complete contact proof for the selected patch world required')
    prior=json.loads((p/PARTIAL).read_text());hc=F(*tr['endpoint']['D_rational']);cap=F(*r0['ep']['D_rational'])
    if not original['finished'] or not prior['finished'] or prior['source']!=RUN or prior['zip']!=HASH or prior['selected']!=j or prior['curvature_remaining'] or hc>cap:raise ValueError('different crossover or normalized target curvature')
    with np.load(p/PARAMETERS,allow_pickle=False) as old,np.load(p/NEWPAR,allow_pickle=False) as new,np.load(p/law.parent.PAR,allow_pickle=False) as start:
        Y=new['controls'];K=old['controls'];ref=old['reference_controls'];clock=old['clock'];f=old['log_metric'];fd=int(old['log_metric_denominator']);d=int(old['spatial_denominator']);rd=int(old['reference_spatial_denominator']);prod=tuple(map(int,old['initial_product']))
        if int(old['choice'])!=j or int(new['choice'])!=k or hashlib.sha256(Y.tobytes(order='C')).hexdigest()!=str(new['world_sha256'].item()) or hashlib.sha256(K.tobytes(order='C')).hexdigest()!=str(old['world_sha256'].item()) or not np.array_equal(ref,start['controls'][[0,-1]]) or not np.array_equal(clock,start['clock']):raise ValueError('physical arrays or product reference changed')
        for label in ['clock','reference_controls','spatial_denominator','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product']:
            if not np.array_equal(new[label],old[label]):raise ValueError(('changed held input',label))
        if not np.array_equal(new['coefficients'],np.asarray(tr['coeff'])) or len(clock)!=436 or not np.array_equal(f.ravel(),r0['f']):raise ValueError('different accepted controls or target')
    changed=np.where(np.any(Y!=K,axis=(1,2,3)))[0];same={i for i in range(435) if np.array_equal(K[i:i+2],Y[i:i+2])}
    if changed.tolist()!=tr['changed_knots'] or same!=set(tube['inherited']) or not (len(same)==155 and len(set(range(435))-same)==280):raise ValueError('the inherited physical leaf ledger does not match the literal arrays')
    w=F(prod[0],8);c=F(prod[1],prod[2]);newr=choose(Y,d,ref,rd,w,c,f,fd,tr['independent']);parent=max(F(float(z[0])) for z in prior['changed_directed_points'])
    strict=F((parent.numerator*8192-1)//parent.denominator,8192);fresh=max(F(float(z[0])) for z in newr)
    threshold=strict if fresh<strict else F((fresh.numerator*128)//fresh.denominator+2,128)
    if not 0<threshold<1:raise ValueError('invalid finite comparison')
    # The original initial diameter generator compares squared distances to a directed binary64 lower endpoint.
    if not 4<hc*hc<8:raise ValueError('new squared diameter exponent changed')
    ceiling=F((hc*hc*2**50).__floor__(),2**50);margin=(hc*hc-ceiling)/(20*hc)
    ret=dict(finished=False,run=NEWRUN,archive=NEWZIP,choice=k,crossover=RUN,changed_knots=changed.tolist(),changed_slabs=435-len(same),physical_initial_changed=not np.array_equal(K[0],Y[0]),endpoint=tr['endpoint'],tube_margin=[str(margin.numerator),str(margin.denominator)],fixed_curvature=[prior['normalized_curvature_bound'],prior['positive_curvature_mass']],new_points=newr,old_points=prior['changed_directed_points'],threshold=[threshold.numerator,threshold.denominator])
    def save():(o/OUT).write_text(json.dumps(ret))
    save();print('accepted physical patches on fixed conformal world',ret['endpoint'],len(changed),ret['changed_slabs'],float(margin),float(fresh),float(parent),threshold,flush=True)
    Path('static-log-factor.meta').write_text(f'{f.shape[0]} {f.shape[1]} {fd}\n'+' '.join(str(int(x)) for x in f.ravel())+'\n')
    header=Path('frozen_product_tile.hpp');saveh=header.read_text();cpp=Path('joined_metric.cpp');savec=cpp.read_text()
    line='I lo=(I(1)-I(tolerance))*I(factor),hi=(I(1)+I(tolerance))*I(factor);'
    scale='I fv=exp_logjet(logjet(i,j,I(t.x0,t.x1),I(t.y0,t.y1),0,0));I lo=(I(1)-I(tolerance))*I(factor)*fv,hi=(I(1)+I(tolerance))*I(factor)*fv;'
    point='    rest.open("world/continuous-joined-material-boxes-remaining.txt");'
    visit='    if(pass(i,j,t)){c.leaves++;return;}'
    if saveh.count(line)!=1 or savec.count(point)!=1 or savec.count(visit)!=1:raise ValueError('unknown registered metric source')
    header.write_text('#include "static_log_factor.hpp"\n'+saveh.replace(line,scale)+'\n#include "centered_conformal_minors.hpp"\n')
    patch=visit+'''
    if(t.k1==t.k0+1 && t.level>=21){
        bool negative=false;
        if(centered_minor_test(i,j,t,negative)){c.leaves++;return;}
        if(negative){
            remaining(i,j,t,c);
            #pragma omp critical(bad_center)
            {ofstream zz("world/confirmed-central-violations.txt",ios::app);zz<<i<<" "<<j<<" "<<setprecision(17)<<(t.x0+t.x1)*.5<<" "<<(t.y0+t.y1)*.5<<" "<<t.k0<<" "<<(t.a+t.b)*.5<<endl;}
            return;
        }
    }'''
    cpp.write_text(savec.replace(point,point+'\n    read_logfactor();').replace(visit,patch))
    try:vis,n,left=complete_window(Y,ref,w,c,threshold,net_den=d,reference_den=rd)
    finally:header.write_text(saveh);cpp.write_text(savec)
    neg=o/'confirmed-central-violations.txt';bad=neg.read_text().splitlines() if neg.exists() else []
    if left==0 and bad:raise ArithmeticError('contradictory material proof')
    ret.update(finished=True,visits=vis,leaves=n,remaining=left,violations=bad,strict_below_crossover=left==0 and threshold<parent);save()
    print('all physical-patch intervals at the certified crossover threshold',vis,n,left,threshold,ret['strict_below_crossover'],bad[:3],flush=True)
if __name__=='__main__':main()
