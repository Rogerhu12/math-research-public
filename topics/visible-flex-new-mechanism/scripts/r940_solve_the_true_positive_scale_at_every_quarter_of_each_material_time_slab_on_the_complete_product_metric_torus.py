"""Construct one true time-dependent similarity law on the complete embedded product-metric torus."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
import physical_product_coframe_update as law
from actual_product_metric_receipt import RUN,HASH
from fixed_metric_rayleigh_witnesses import witnesses
from exact_product_metric_window import complete_window

OUT='complete_product_metric_after_the_continuous_reciprocal_scale_change_with_both_terminal_witnesses.json'
PAR='dyadic_reciprocal_squared_scale_controls_on_four_subintervals_of_each_true_physical_blend.npz'
UNIT=1<<22

def extremes(K,w,c,q,fractions):
    B=law.Basis(q,*law.SH,1);g,_=law.metric(B.jets(K[0]/law.DEN),B.jets(K[-1]/law.DEN),float(w));W=np.linalg.inv(np.linalg.cholesky(float(c)*g))
    previous=W@B.jets(K[0].astype(float)/law.DEN)[:,1:3];result=[]
    def spectrum(z):
        l,u=law.eig(z,np.eye(2));return [float(l.min()),float(u.max())]
    for Fnet in K[1:]:
        current=W@B.jets(Fnet.astype(float)/law.DEN)[:,1:3]
        for u in fractions:result.append(spectrum((1-u)*previous+u*current))
        previous=current
    result.append(spectrum(previous));return np.array(result)

def controls(rows):
    l,h=rows.T;m=min(l[0],l[-1]);H=h.max()
    best=max(np.max((h-l)/(h+l)),(H-m)/(H+m))
    eps=float(best)+1.e-7;lo=h/(1+eps);hi=l/(1-eps)
    start=.5*(lo.max()+min(hi[0],hi[-1]))
    if start<lo.max()-1.e-12 or np.any(lo>np.minimum(hi,start)+1.e-12):raise ArithmeticError('inconsistent scale window')
    law=np.clip((l+h)/2,lo,np.minimum(hi,start));law[0]=law[-1]=start
    law=np.rint(UNIT*law).astype(np.int64)
    if law.min()<=0 or np.max(law)>law[0] or law[-1]!=law[0]:raise ArithmeticError('new diameter, tube or terminal witness would change independently')
    return law,float(best)

def ratio_pair(a):
    q=F(int(a['rayleigh'][0]),int(a['rayleigh'][1]));return q

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=200
    d=json.loads((p/law.OUT).read_text());world=json.loads((p/law.parent.OUT).read_text())
    if not d['finished'] or d['parent']!=law.RUN or d['parent_sha256']!=law.HASH or not world['entire_tube'] or set(world['certified_slabs'])!=set(range(435)):raise ValueError('incomplete physical input')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:
        K=z['controls'];clock=z['clock']
        if int(z['source'])!=law.parent.RUN or int(z['choice'])!=law.parent.CHOICE or int(z['spatial_denominator'])!=law.DEN or len(K)!=436:raise ValueError('different closed family')
    w=F(d['weight_eighths'],8);c=F(d['scalar_numerator'],d['scalar_denominator'])
    train=np.vstack([law.grid((55,61),.313),law.grid((43,47),.719)]);quarters=np.arange(4)*.25
    costs=extremes(K,w,c,train,quarters);hd,best=controls(costs);start=int(hd[0])
    np.savez_compressed(o/PAR,reciprocal_squared_scales=hd,denominator=UNIT,clock=clock,clock_denominator=law.parent.TD,source=law.RUN,source_sha256=law.HASH,frozen_product=[d['weight_eighths'],d['scalar_numerator'],d['scalar_denominator']])
    candidates=witnesses(K,K[[0,-1]],w,c);low,upper=map(lambda b:ratio_pair(b[1]),candidates)
    old=max(F(1)-low,upper-F(1));constant=(upper-low)/(upper+low)
    fine=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    clocks=np.array([0.,.117,.25,.367,.5,.627,.75,.887]);ind=extremes(K,w,c,fine,clocks)
    u=np.r_[np.concatenate([4*k+4*clocks for k in range(435)]),1740.]
    h=np.interp(u,np.arange(len(hd)),hd/UNIT);lo=float(np.min(ind[:,0]/h));hi=float(np.max(ind[:,1]/h));peak=max(1-lo,hi-1)
    best_const=(ind[:,1].max()-ind[:,0].min())/(ind[:,1].max()+ind[:,0].min())
    goals=[q for q in (constant,old) if float(q)>peak+.003]
    limit=min(goals) if goals else None
    step=512
    if limit is None:upper_e=F(int(np.ceil((peak+.011)*step)),step)
    else:
        proposed=min(float(limit)-1.e-5,peak+.68*(float(limit)-peak))
        upper_e=min(F(int(np.ceil(proposed*step)),step),F((limit.numerator*step-1)//limit.denominator,step))
    cap0=F(*world['endpoint']['D_rational']);scale=(arb(UNIT)/arb(start)).sqrt();cap=(scale*arb(cap0.numerator)/cap0.denominator).upper()
    radius=(scale*arb(cap0.numerator)/(10*cap0.denominator)).lower()
    D=dict(finished=False,source=RUN,zip=HASH,product=[d['weight_eighths'],d['scalar_numerator'],d['scalar_denominator']],scale_control_range=[int(hd.min()),int(hd.max())],scale_denominator=UNIT,initial_reciprocal_scale=start,nonconstant=bool(np.any(hd!=start)),training_peak=best,independent_sites=len(fine),independent_times=len(u),new_lower=lo,new_upper=hi,new_peak=peak,independent_best_single_similarity=float(best_const),old_rayleigh=[x[1] for x in candidates],old_exact_lower=[str(old.numerator),str(old.denominator)],old_all_constant_scale_bound=[str(constant.numerator),str(constant.denominator)],diameter_upper=str(cap),rolling_radius_lower=str(radius),signed=world['endpoint']['signed'],image_lower=str((scale*arb(world['endpoint']['image'])).lower()),bound=[upper_e.numerator,upper_e.denominator])
    def save():(o/OUT).write_text(json.dumps(D))
    save();print('true continuously scaled initial diameter, tube and signed endpoints',D['scale_control_range'],D['nonconstant'],D['diameter_upper'],D['rolling_radius_lower'],D['signed'],D['image_lower'],flush=True)
    print('continuously scaled tensor and best common similarity',lo,hi,peak,best_const,float(constant),float(old),upper_e,flush=True)
    v,good,left=complete_window(K,K[[0,-1]],w,c,upper_e,reciprocal=hd/UNIT)
    D.update(finished=True,visits=v,leaves=good,remaining=left,complete=left==0,below_original=left==0 and upper_e<old,below_every_common_similarity=left==0 and upper_e<constant)
    save();print('complete nonconstant scale interval comparison',v,good,left,D['below_original'],D['below_every_common_similarity'],flush=True)

if __name__=='__main__':main()
