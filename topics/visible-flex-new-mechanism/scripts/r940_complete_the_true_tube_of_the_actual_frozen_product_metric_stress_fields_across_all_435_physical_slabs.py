"""Complete the actual geometry of product-reference stress proposals whose earlier call contained only peak-slab addresses."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import os
import time
import numpy as np
from flint import ctx
import physical_product_coframe_update as law
from actual_product_metric_receipt import RUN,HASH
from independent_complete_contact_ledger import full_cover

OUT='complete_separate_physical_tube_checks_for_the_retained_product_reference_stress_fields.json'
PAR='accepted_full_contact_product_metric_and_quintic_spacetime_controls.npz'
BANK='integer_spatial_world_banks_for_the_frozen_product_torus_after_coframe_projection.npz'
def main(saved=None):
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=190
    raw=json.loads((p/law.parent.OUT).read_text());d=json.loads((p/law.OUT).read_text())
    if d['selected'] is not None or d['parent']!=law.RUN or d['parent_sha256']!=law.HASH or not d['finished'] or not raw['entire_tube']:raise ValueError('unknown returned trial set')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:
        K=z['controls'].copy();clock=z['clock'].copy()
        if int(z['spatial_denominator'])!=law.DEN or int(z['clock_denominator'])!=law.parent.TD:raise ValueError('wrong dyadic body')
    w=d['weight_eighths']/8;c=d['scalar_numerator']/d['scalar_denominator'];ts=clock/law.parent.TD
    rows={}
    if saved is None:
        bank,_=law.build(K,ts,w,c);banksha=hashlib.sha256(bank.tobytes(order='C')).hexdigest()
        np.savez_compressed(o/BANK,controls=bank,sha256=banksha,source=RUN,denominator=law.DEN,clock=clock)
    else:
        old_json,old_bank=saved
        state=json.loads((p/old_json).read_text())
        with np.load(p/old_bank,allow_pickle=False) as z:
            bank=z['controls'];banksha=hashlib.sha256(bank.tobytes(order='C')).hexdigest()
            if int(z['source'])!=RUN or int(z['denominator'])!=law.DEN or not np.array_equal(z['clock'],clock) or str(z['sha256'])!=banksha:raise ValueError('different saved real directions')
        if state['parent']!=RUN or state['zip']!=HASH or state['bank_sha256']!=banksha or state['selected'] is not None:raise ValueError('unidentified physical continuation')
        rows={(int(r['bank']),float(r['gain'])):r for r in state['trials']}
    fine=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    bf=law.Basis(fine,*law.SH,1);g,_=law.metric(bf.jets(K[0]/law.DEN),bf.jets(K[-1]/law.DEN),w);W=np.linalg.inv(np.linalg.cholesky(c*g))
    m=d['independent_parent'];new=[]
    for gain in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
        for j in (1,3,0,2):
            match=[z for z in d['proposals'] if z['bank']==j and z['amplitude']==gain]
            pro=match[0] if match else {}
            predicted=pro.get('actual',pro.get('coarse',{})).get('peak',m['peak']-.0002*gain)
            new.append((predicted,j,gain,pro))
    cert=law.parent.certified;cert.DEN=law.DEN;cert.prepare();cover=law.parent.cover;cover.DEN=law.DEN
    parentcap=F(*raw['endpoint']['D_rational']);parentlo=F(*raw['initial_lower'])
    ray=cover.Grid(93,103,(.317,.709))
    stop=int(os.environ['BOUR_SCIENCE_START'])+305*60
    D=dict(finished=False,parent=RUN,zip=HASH,bank_sha256=banksha,initial_target=[d['weight_eighths'],d['scalar_numerator'],d['scalar_denominator']],parent_score=m,selected=None,trials=[])
    def save():(o/OUT).write_text(json.dumps(D))
    save();n=len(K)-1
    for _,j,h,pro in sorted(new,key=lambda z:z[0]):
        if time.time()>stop-14*60:break
        Y=law.changed(K,bank,j,h);idx=len(D['trials']);digest=hashlib.sha256(Y.tobytes(order='C')).hexdigest()
        rec=dict(bank=j,gain=h,net_sha256=digest);D['trials'].append(rec);save()
        known=rows.get((int(j),float(h)))
        if known and known.get('net_sha256')!=digest:raise ValueError('the retained physical trial differs')
        if known and (known.get('endpoint',{}).get('valid') is False or known.get('necessary_violation')):
            rec.update(known);save();continue
        if known and 'actual' in known:
            rec.update(known);ep=rec['endpoint'];actual=rec['actual']
            records=[(1.,int(item[0])) for item in m['arg']]
            if not ep['valid'] or rec.get('necessary_violation'):raise ValueError('incompatible saved physical screen')
        else:
            if np.array_equal(Y[0],K[0]):cap,lo=parentcap,parentlo
            else:cap=cert.diameter(Y[0]);lo,_=cert.diameter_lower(Y[0])
            ep=law.endpoints(Y,raw,cap);rec['endpoint']=ep;rec['initial_lower']=[lo.numerator,lo.denominator];save()
            if not ep['valid']:continue
            r=float(cap/10);indices=np.unique(np.r_[0,n-1,np.arange(0,n,11),*[min(n-1,int(a[0])) for a in m['arg']]])
            records=[];reject=None;observed=np.zeros(3)
            for i in indices:
                X=ray.jets(Y[i]/law.DEN);T=ray.jets(Y[i+1]/law.DEN)
                for f in (0.,.5,1.):
                    vals=cover.sample(ray,(1-f)*X+f*T,r)
                    observed=np.maximum(observed,[v['price'] for v in vals])
                    for v in vals:
                        records.append((v['price'],int(i)))
                        if v['price']<=1.000001:continue
                        if v['kind']=='focal':
                            real=cert.certify_overload(Y[i],Y[i+1],F(f),v['q'],v['direction'],lo/10)
                        else:real=cert.certify_overload(Y[i],Y[i+1],F(f),v['q'],None,lo/10,v['other'],v['sign'])
                        if real:reject=dict(knot=int(i),blend=f,kind=v);break
                    if reject:break
                if reject:break
            rec['screen_max']=observed.tolist();rec['necessary_violation']=reject;save()
            if reject is not None:continue
            # Reconstructed integers are checked against prior saved numerator sites where available.
            actual=law.prices(Y,bf,W);rec['actual']=actual;save()
            if pro.get('actual') and max(abs(actual[v]-pro['actual'][v]) for v in ('lower','upper'))>2e-8:raise ArithmeticError('saved stress coefficients no longer reproduce the directed proposal price')
        if actual['peak']>=m['peak']-1.e-9:continue
        geom={};rec['tube']=geom
        order=[i for _,i in sorted(records,reverse=True)];order+=list(range(n))
        ok=full_cover(cover,Y,ep,order,min(stop,int(time.time())+40*60),geom,save,'candidate-'+str(idx))
        if not ok:continue
        np.savez_compressed(o/PAR,controls=Y,clock=clock,spatial_denominator=law.DEN,clock_denominator=law.parent.TD,reference_controls=K[[0,-1]],weight_eighths=d['weight_eighths'],scalar_numerator=d['scalar_numerator'],scalar_denominator=d['scalar_denominator'],source=RUN,choice=idx,net_sha256=digest)
        D['selected']=idx;print('certified physical product-metric stress candidate',idx,j,h,m,actual,ep,geom['remaining_box_counts'],len(geom['certified_slabs']),flush=True);break
    D['finished']=True;save()
    print('physical candidate statuses',[(v['bank'],v['gain'],v.get('screen_max'),v.get('actual',{}).get('peak'),bool(v.get('necessary_violation')),len(v.get('tube',{}).get('certified_slabs',[]))) for v in D['trials']],flush=True)
if __name__=='__main__':main()
