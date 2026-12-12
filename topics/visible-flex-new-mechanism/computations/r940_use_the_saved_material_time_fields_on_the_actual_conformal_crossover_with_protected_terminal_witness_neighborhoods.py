"""Apply saved integrable material-time control fields to the genuinely different certified crossover with its frozen log metric."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,os,time
import numpy as np
from scipy.ndimage import distance_transform_edt
from flint import ctx
import physical_bottleneck as movie
import material_time_fields as timefield
from actual_conformal_crossover import RUN,HASH,REPORT,PARAMETERS
from original_material_time_directions import DIRECTION_RUN,DIRECTION_HASH,DIRECTION_RECEIPT
law=movie.law
OUT='material_time_fields_on_the_true_conformal_crossover_with_its_actual_marked_endpoint_footprints.json'
PAR='rolling_mark_preserving_material_time_change_of_the_certified_conformal_crossover.npz'
def guard(labels,shape):
    mask=np.ones(shape,dtype=bool)
    for x,y in labels:
        i,j=np.floor(np.array([x,y])*shape).astype(int)
        for a in range(-2,4):
            for b in range(-2,4):mask[(i+a)%shape[0],(j+b)%shape[1]]=False
    dx,dy=shape
    dist=distance_transform_edt(np.tile(mask,(3,3)),sampling=(1/dx,1/dy))[dx:2*dx,dy:2*dy]
    u=np.minimum(dist/.05,1.);z=u**3*(10-15*u+6*u*u)
    if np.max(abs(z[~mask]),initial=0.)!=0:raise ArithmeticError('protected spline stencil moved')
    return z
def velocity(K,H,model,first,last):
    kn=model['knots'];coef=np.array(model['coefficients']);span=model['stride'];n=len(K)
    V=np.empty_like(K,dtype=np.int64)
    for k in range(n):
        i=min(len(kn)-2,max(0,int(np.searchsorted(kn,k,side='right')-1)));u=(k-kn[i])/(kn[i+1]-kn[i])
        a=((1-u)*coef[i]+u*coef[i+1]).reshape(2,-1)
        deltas=timefield.secants(K,k,span);v=sum((H@f).reshape(*law.SH,1)*d for f,d in zip(a,deltas))
        t=min(1,k/30);lift=t*t*(3-2*t);z=first+(1-first)*lift
        t=min(1,(n-1-k)/30);lift=t*t*(3-2*t);z*=last+(1-last)*lift
        V[k]=np.rint(v*z[:,:,None]).astype(np.int64)
    return V
def body(K,V,divisor):
    return K+np.rint(V/divisor).astype(np.int64)
def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    history=json.loads((p/DIRECTION_RECEIPT).read_text());proof=json.loads((p/REPORT).read_text());old=proof['trials'][proof['selected']];raw=json.loads((p/law.parent.OUT).read_text())
    if not history['finished'] or len(history['models'])!=3 or history['selected'] is not None or not proof['finished'] or not old['ep']['valid'] or set(old['tube']['certified_slabs'])!=set(range(435)) or old['tube']['remaining_box_counts']!=[0,0]:raise ValueError('incomplete physical or field parents')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]];clock=z['clock']
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'].astype(np.int64);f=z['log_metric'];fd=int(z['log_metric_denominator']);d=int(z['spatial_denominator']);rd=int(z['reference_spatial_denominator']);prod=tuple(map(int,z['initial_product']))
        if int(z['choice'])!=proof['selected'] or str(z['world_sha256'].item())!=hashlib.sha256(K.tobytes(order='C')).hexdigest() or not np.array_equal(z['reference_controls'],ref) or not np.array_equal(z['clock'],clock) or list(f.ravel())!=old['f']:raise ValueError('wrong fixed world or log metric')
    if d!=8*rd or rd!=2**28:raise ArithmeticError('unexpected dyadic coefficient scale')
    w=prod[0]/8;c=prod[1]/prod[2];q=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)]);B=law.Basis(q,*law.SH,1)
    gg,_=law.metric(B.jets(ref[0]/rd),B.jets(ref[1]/rd),w)
    f0=law.Basis(q,*f.shape,0).jets(f/fd)[:,0,0];W=np.linalg.inv(np.linalg.cholesky(c*gg))*np.exp(-f0[:,None,None]/2)
    H=law.Basis(law.grid(law.SH,0.),*timefield.FS,0).b[0];marks=[q for sec in raw['weighted_marks'] for q in sec['points']]
    first=guard(marks,law.SH);last=guard(marks+old['ep']['terminal_pair'],law.SH)
    cap=F(*old['ep']['D_rational']);cert=law.parent.certified;cover=law.parent.cover;law.DEN=d;cert.DEN=d;cover.DEN=d;cert.prepare()
    trials=[];out=dict(finished=False,source=RUN,source_zip=HASH,direction_source=DIRECTION_RUN,direction_zip=DIRECTION_HASH,previous=old['independent'],trials=trials,selected=None)
    def save():(o/OUT).write_text(json.dumps(out))
    print('original material-time trials with protected-geometry rejection',[(a['model'],a['gain'],a.get('endpoint'),a.get('tube',{}).get('remaining_box_counts')) for a in history['trials'] if 'endpoint' in a],flush=True)
    stop=int(os.environ['BOUR_SCIENCE_START'])+308*60
    for mid in (0,1,2):
        if out['selected'] is not None or time.time()>stop-19*60:break
        V=velocity(K,H,history['models'][mid],first,last);scores=[]
        for div in (8,16,32,64,128):
            Z=body(K,V,div);act=law.prices(Z,B,W);idx=len(trials);rec=dict(model=mid,divisor=div,actual=act);trials.append(rec);save()
            print('physical time fields on same static log metric',idx,div,act['peak'],flush=True)
            if act['peak']<old['independent']['peak']-1.e-8:scores.append((act['peak'],idx))
        for _,idx in sorted(scores):
            if time.time()>stop-19*60:break
            rec=trials[idx];Z=body(K,V,rec['divisor']);DC=cap if np.array_equal(Z[0],K[0]) else cert.diameter(Z[0]);ep=law.endpoints(Z,raw,DC);rec['endpoint']=ep;save()
            if not ep['valid']:continue
            inherited={k:0 for k in range(435) if DC<=cap and np.array_equal(Z[k:k+2],K[k:k+2])};geo=dict(inherited_from_same_physical_net=inherited);rec['tube']=geo;save()
            hot=list(dict.fromkeys([0,13,283,284,326,327,392,393,*[min(434,int(u[0])) for u in rec['actual']['arg']]]))
            if not movie.geometry(cover,Z,ep,inherited,hot,stop,geo,save,'changed-material-clock-'+str(idx)):continue
            rec['marked_period_samples']=movie.periods(Z,ref,w,c,rd)
            np.savez_compressed(o/PAR,controls=Z,clock=clock,spatial_denominator=d,reference_controls=ref,reference_spatial_denominator=rd,initial_product=prod,log_metric=f,log_metric_denominator=fd,choice=idx,world_sha256=hashlib.sha256(Z.tobytes(order='C')).hexdigest())
            out['selected']=idx;print('retained new physical material-time crossover',idx,rec['actual'],ep,flush=True);break
    out['finished']=True;save()
if __name__=='__main__':main()
