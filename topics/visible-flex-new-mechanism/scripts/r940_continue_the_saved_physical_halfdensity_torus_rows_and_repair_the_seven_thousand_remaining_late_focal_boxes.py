"""Continue the saved twelve true halfdensity trials after their last material node, and repair the previously covered late candidate itself."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import math
import os
import numpy as np
from flint import ctx
import halfdensity_shape_loads as half
import localized_focal_scale_repairs as fixed
from prior_conformal_metric_rays import exact_site
from actual_two_new_physical_tori import REPORT,PARAMETERS,NEWREPORT,NEWPAR,NEWRUN,NEWZIP,RUN,ZIP
HALF_RUN=48984406878
HALF_ZIP='00a970d0a07b40b20cefd42e8492c70014c1fb327ecca663052942d637a5fe2d'

OUT='remaining_true_halfdensity_trials_and_the_complete_locally_dilated_trial_with_saved_late_focal_addresses.json'
PAR='selected_complete_halfdensity_torus_continued_from_the_saved_literal_trial_controls.npz'
SCALED='late_dilated_fourth_halfdensity_torus_with_its_original_initial_diameter.npz'
EARLY=np.array([[.651397705078125,.24993896484375],[.742156982421875,.43426513671875],
                [.843231201171875,.48040771484375]])
def rays(Y,d,meta):
    results=[]
    q=(EARLY+[3,70])/[97,101]
    pr=meta['initial_product'];w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]));rd=int(meta['reference_spatial_denominator'])
    W=half.target(q,meta['reference_controls'],rd,float(w),float(c),meta['log_metric'],int(meta['log_metric_denominator']))
    t=.9998779296875
    T=half.law.Basis(q,*half.law.SH,1).jets(((1-t)*Y[0]+t*Y[1])/d)[:,1:3]
    B=W@T;_,U=np.linalg.eigh(B@B.swapaxes(-1,-2))
    for j,pt in enumerate(q):
        p=np.rint(pt*2**30)/2**30
        for side in (0,1):
            direction=U[j,:,side]@W[j]
            iv=np.rint(direction/np.max(abs(direction))*2**22).astype(int)
            val,rec=exact_site(Y,d,meta['reference_controls'],rd,w,c,meta['log_metric'],int(meta['log_metric_denominator']),0,t,p,iv)
            lb=math.nextafter(float(((2*side-1)*(val-1)).lower()),-math.inf)
            results.append([lb,rec])
    return results

def main():
    ctx.prec=196;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    original=json.loads((p/'incomplete-halfdensity-trials.json').read_text())
    if original['finished'] or original['selected'] is not None or len(original['trials'])!=12 or (original['patch'],original['fourier'])!=(NEWRUN,RUN) or (original['patch_archive'],original['fourier_archive'])!=(NEWZIP,ZIP):
        raise ValueError('different saved halfdensity checkpoint')
    donors=[json.loads((p/n).read_text()) for n in (REPORT,NEWREPORT)]
    if any(not h['finished'] or h['selected']!=0 for h in donors):raise ValueError('missing certified source movies')
    donor=donors[0]['trials'][0];cap=F(*donor['endpoint']['D_rational'])
    with np.load(p/PARAMETERS,allow_pickle=False) as a,np.load(p/NEWPAR,allow_pickle=False) as z:
        K=a['controls'];meta={k:a[k] for k in ('clock','reference_controls','reference_spatial_denominator','spatial_denominator','log_metric','log_metric_denominator','initial_product')}
        if any(not np.array_equal(z[k],v) for k,v in meta.items()) or int(a['choice'])!=0 or hashlib.sha256(K.tobytes(order='C')).hexdigest()!=str(a['world_sha256'].item()):raise ValueError('different fixed metric or Cartesian donor')
    table=np.loadtxt(p/'saved-hd-fourth-slab-counts.txt',dtype=np.int64,ndmin=2)
    addr=np.loadtxt(p/'saved-hd-fourth-focal-boxes.txt',dtype=np.int64,ndmin=2)
    bad={430:3760,431:3977}
    if table.shape!=(435,13) or set(table[:,0])!=set(range(435)) or np.any(table[:,-1]) or {int(t[0]):int(t[5]) for t in table if t[5]}!=bad:raise ValueError('wrong focal and two-foot ledger')
    if addr.shape!=(7737,4) or len(set(map(tuple,addr)))!=7737 or {int(k):int((addr[:,0]==k).sum()) for k in np.unique(addr[:,0])}!=bad:raise ValueError('missing adverse boxes')
    old4=original['trials'][4]['tube']
    if old4['inherited'] or old4['remaining_box_counts']!=[7737,0] or set(old4['certified_slabs'])!=set(range(435))-{430,431}:raise ValueError('wrong saved fourth actual trial')
    law=half.law;d=int(meta['spatial_denominator']);rd=int(meta['reference_spatial_denominator']);pr=meta['initial_product']
    ref=meta['reference_controls'];f=meta['log_metric'];fd=int(meta['log_metric_denominator'])
    w=pr[0]/8;c=pr[1]/pr[2]
    raw=json.loads((p/law.parent.OUT).read_text());cert=law.parent.certified;cover=law.parent.cover
    law.DEN=d;cert.DEN=d;cover.DEN=d;cert.prepare()
    shape=(47,53);q=law.grid(shape,.293);B=law.Basis(q,*law.SH,1);W=half.target(q,ref,rd,w,c,f,fd)
    cb=law.Basis(law.grid(law.SH,0.),*law.SH,1)
    modes=[]
    for k in half.KNOT:
        X=K[k]/d;T=cb.jets(X)[:,1:3];N=np.cross(T[:,0],T[:,1]);N=(N/np.linalg.norm(N,axis=1)[:,None]).reshape(*law.SH,3)
        modes.append(half.loads(X,B,W,N,shape)[2])
    modes=np.array(modes)
    def rebuild(j):
        row=original['trials'][j];pars=np.array(row['coefficients'])
        if row['scale']!=1. or pars.shape!=modes.shape[:2]:raise ValueError('different physical load or scale')
        Y=half.rotate_clock_loads(K,modes,pars,d)
        if law.endpoints(Y,raw,cert.diameter(Y[0]))!=row['endpoint']:raise ValueError(('different exact reconstructed endpoints',j))
        return Y
    report=dict(finished=False,source=HALF_RUN,archive=HALF_ZIP,reused_twelve_physical_trials=True,
                original_parent=original['baseline'][0],parent_directed_early_rays=rays(K,d,meta),remaining={},selected=None)
    def save():(out/OUT).write_text(json.dumps(report))
    save();b0=max(original['baseline'][0]['peak'],max(x[0] for x in report['parent_directed_early_rays']))
    stop=int(os.environ['BOUR_SCIENCE_START'])+308*60
    real=[(v['independent']['peak'],i) for i,v in enumerate(original['trials']) if i!=4 and v['endpoint']['valid'] and v['independent']['peak']<original['baseline'][0]['peak']-1.e-10]
    for peak,j in sorted(real):
        Y=rebuild(j);base=original['trials'][j];ep=base['endpoint'];rec=dict(endpoint=ep,old_independent=base['independent'],coefficients=base['coefficients'],early_rays=rays(Y,d,meta))
        report['remaining'][str(j)]=rec;save()
        if max(peak,max(v[0] for v in rec['early_rays']))>=b0:rec['comparison']='the extended parent spectrum does not improve';save();continue
        hi=F(*ep['D_rational']);inh={k:0 for k in range(435) if hi<=cap and np.array_equal(Y[k:k+2],K[k:k+2])}
        first=list(dict.fromkeys([min(434,int(a[0])) for a in base['independent']['arg']]+[430,431]))
        tube=dict(inherited=inh);rec['tube']=tube;save()
        if not half.movie.geometry(cover,Y,ep,inh,first,stop,tube,save,'continued-halfdensity-'+str(j)):continue
        report['selected']=j
        rec['independent_intrinsic']=base.get('independent_intrinsic') or half.audit(Y,d,(53,59),.721,ref,rd,w,c,f,fd,np.unique(np.r_[half.KNOT,np.arange(18,435,48)]))
        np.savez_compressed(out/PAR,controls=Y,choice=j,world_sha256=hashlib.sha256(Y.tobytes(order='C')).hexdigest(),coefficients=np.array(base['coefficients']),**meta)
        save();break
    Y=rebuild(4);row=original['trials'][4];case=dict(source_trial=4,original_focal_residual=bad,old_spectrum=row['independent'],endpoint=row['endpoint'],early_rays=rays(Y,d,meta))
    report['fourth_local_scale']=case;save()
    fixed.compile_local()
    units=fixed.checkcap(Y,meta,row,addr,case,save)
    if units is not None:
        chosen=fixed.spectrum(Y,meta,units,case);case['first_safe']=units;case['selected_gain']=[fixed.DEN+chosen,fixed.DEN];case['full_rolling']=True
        np.savez_compressed(out/SCALED,controls=Y,choice=4,world_sha256=hashlib.sha256(Y.tobytes(order='C')).hexdigest(),
                            gain_numerator=fixed.DEN+chosen,gain_denominator=fixed.DEN,scale_ramp=np.array([429,430,432,433]),**meta)
    report['finished']=True;save()
    print('retained true halfdensity worlds and isolated two-slab repair',report['selected'],case.get('selected_gain'),case.get('spectral'),flush=True)
if __name__=='__main__':main()
