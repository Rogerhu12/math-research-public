"""Resume the saved local Cartesian programs at their first geometric price, using one complete proof ledger per trial."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import os
import time
import numpy as np
from flint import ctx
import physical_product_coframe_update as law
from actual_product_metric_receipt import RUN as PRODUCT,HASH as PRODUCT_HASH
from independent_complete_contact_ledger import full_cover

RUN=48957400960
HASH='053dea4653106e9a98f207dd587e4873d0e4841b43941426e1cc27d0d8a3db0e'
OUT='true_physical_geometry_and_fixed_metric_of_the_saved_compact_cartesian_peak_jet_repairs.json'
PAR='accepted_integer_quintic_movie_from_the_saved_compact_cartesian_peak_jet_response.npz'
BANK='compact_peak_cartesian_world_candidates_before_geometry.npz'
OLD='physical_cartesian_peak_jet_repairs_of_the_quintic_torus_against_its_frozen_product_reference.json'

def main(saved_report=None):
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=190
    raw=json.loads((p/law.parent.OUT).read_text());d=json.loads((p/law.OUT).read_text());past=json.loads((p/OLD).read_text())
    if not raw['entire_tube'] or not d['finished'] or d['selected'] is not None or past['source']!=PRODUCT or past['zip']!=PRODUCT_HASH or past['finished'] or past['chosen'] is not None or len(past['training'])!=3:raise ValueError('different returned physical programs')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:K=z['controls'].copy();clock=z['clock'].copy()
    with np.load(p/BANK,allow_pickle=False) as z:
        if int(z['source'])!=PRODUCT or int(z['denominator'])!=law.DEN:raise ValueError('wrong compact fields')
        bank=z['bank'].copy();cent=z['cent'].copy();span=z['span'].copy();plans=z['plans'].copy()
    if bank.shape!=(64,*law.SH,3) or plans.shape!=(3,64) or not np.all(span>0) or len(cent)!=64:raise ArithmeticError('incomplete actual field bank')
    ts=clock/law.parent.TD;m=d['independent_parent'];w=d['weight_eighths']/8;c=d['scalar_numerator']/d['scalar_denominator'];parent_cap=F(*raw['endpoint']['D_rational'])
    fine=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    B=law.Basis(fine,*law.SH,1);g,_=law.metric(B.jets(K[0]/law.DEN),B.jets(K[-1]/law.DEN),w);W=np.linalg.inv(np.linalg.cholesky(c*g))
    cert=law.parent.certified;cert.DEN=law.DEN;cert.prepare();cover=law.parent.cover;cover.DEN=law.DEN
    ray=cover.Grid(93,103,(.417,.317));n=len(K)-1;stop=int(os.environ['BOUR_SCIENCE_START'])+302*60
    def move(j,h):
        Y=K.copy()
        for i,t in enumerate(ts):
            coeff=h*np.maximum(0.,1-((float(t)-cent)/span)**2)**3*plans[j];idx=np.flatnonzero(abs(coeff)>1.e-12)
            if len(idx):
                add=np.rint(np.tensordot(coeff[idx],bank[idx],axes=1)).astype(np.int64);v=K[i].astype(np.int64)+add
                if np.max(abs(v))>=2**31:raise ArithmeticError('integer control overflow')
                Y[i]=v.astype(np.int32)
        return Y
    stoplist=list(past['proposals'])
    for j in range(len(plans)):
        for a in (1/32,1/64,1/128,1/256):
            stoplist.append(dict(plan=j,gain=a))
    stoplist.sort(key=lambda v:v.get('independent',v.get('coarse',{})).get('peak',m['peak']-.0001*v['gain']))
    D=dict(finished=False,source=RUN,zip=HASH,product=PRODUCT,source_rows=past['states'],models=past['training'],parent_score=m,selected=None,trials=[])
    def save():(o/OUT).write_text(json.dumps(D))
    resumed={}
    if saved_report:
        record=json.loads((p/saved_report).read_text())
        if record['source']!=RUN or record['zip']!=HASH or record['product']!=PRODUCT or record['selected'] is not None:raise ValueError('different partial geometry')
        resumed={(x['plan'],x['gain']):x for x in record['trials']}
    save()
    print('restored compact physical programs',plans.shape,bank.shape,len(stoplist),flush=True)
    for row in stoplist:
        if time.time()>stop-12*60:break
        j,h=row['plan'],row['gain'];Y=move(j,h);idx=len(D['trials'])
        rec=dict(plan=j,gain=h,world_sha256=hashlib.sha256(Y.tobytes(order='C')).hexdigest())
        D['trials'].append(rec);save()
        if 'independent' in row and row['independent']['peak']>=m['peak']-1e-9:continue
        known=resumed.get((j,h))
        if known and known['world_sha256']!=rec['world_sha256']:raise ValueError('different saved compact physical world')
        if known and 'independent' in known and known['endpoint']['valid']:
            rec.update(known);ep=rec['endpoint'];actual=rec['independent'];labels=[(1.,min(n-1,int(t[0]))) for t in actual['arg']]
        else:
            ep=row.get('endpoint')
            if ep is None:
                cap=parent_cap if np.array_equal(Y[0],K[0]) else cert.diameter(Y[0]);ep=law.endpoints(Y,raw,cap)
            else:cap=F(*ep['D_rational'])
            rec['endpoint']=ep;save()
            if not ep['valid']:continue
            locs=np.unique(np.r_[0,n-1,np.arange(0,n,9),*[min(n-1,int(a[0])) for a in m['arg']]])
            labels=[];r=float(cap)/10;bad=False;geo=np.zeros(3)
            for i in locs:
                a=ray.jets(Y[i]/law.DEN);b=ray.jets(Y[i+1]/law.DEN)
                for f in (0.,.5,1.):
                    vals=cover.sample(ray,(1-f)*a+f*b,r)
                    geo=np.maximum(geo,[v['price'] for v in vals]);labels.append((max(v['price'] for v in vals),int(i)))
                    if geo.max()>1.000001:bad=True;break
                if bad:break
            rec['geometry_screen']=geo.tolist();save()
            if bad:continue
            actual=row.get('independent')
            if actual is None:actual=law.prices(Y,B,W)
            rec['independent']=actual;save()
        if actual['peak']>=m['peak']-1e-9:continue
        geom={};rec['cover']=geom;seq=[i for _,i in sorted(labels,reverse=True)]
        if not full_cover(cover,Y,ep,seq,min(stop,int(time.time())+40*60),geom,save,'compact-saved-'+str(idx)):continue
        np.savez_compressed(o/PAR,controls=Y,clock=clock,spatial_denominator=law.DEN,clock_denominator=law.parent.TD,reference_controls=K[[0,-1]],weight_eighths=d['weight_eighths'],scalar_numerator=d['scalar_numerator'],scalar_denominator=d['scalar_denominator'],source=RUN,choice=idx,world_sha256=rec['world_sha256'])
        D['selected']=idx;print('complete physical geometry of the saved Cartesian peak correction',j,h,m,actual,ep,geom['remaining_box_counts'],len(geom['certified_slabs']),flush=True);break
    D['finished']=True;save()
    print('saved local worlds and their actual checks',[(x['plan'],x['gain'],x.get('geometry_screen'),x.get('independent',{}).get('peak'),len(x.get('cover',{}).get('certified_slabs',[]))) for x in D['trials']],flush=True)

if __name__=='__main__':main()
