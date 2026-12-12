"""Apply actual six-dimensional rotations to paired Cartesian worlds and certify the three-dimensional projections."""
from fractions import Fraction as F
from itertools import permutations,product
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

OUT='paired_physical_world_rotations_on_the_genuine_six_dimensional_product_metric_movie.json'
PAR='accepted_exact_paired_world_rotations_and_their_original_frozen_endpoint_product_metric.npz'
EXTRA=22
UNIT=1<<EXTRA

def directions():
    choices={(3,0,0),(0,3,0),(0,0,3)}
    for abc in set(permutations((1,2,2))):
        for sign in product((1,-1),repeat=2):
            choices.add((abc[0],abc[1]*sign[0],abc[2]*sign[1]))
    return np.array(sorted(choices),dtype=np.int64)

def law_matrix(a,b,n,d):
    if int(a@a)!=9 or int(b@b)!=9:raise ValueError('nonunit material-independent world axes')
    M=9*(n*n+d*d);L=np.eye(6,dtype=np.int64)*M
    L[:3,:3]-=2*d*d*np.outer(a,a);L[3:,3:]-=2*d*d*np.outer(b,b)
    L[:3,3:]+=2*d*n*np.outer(a,b);L[3:,:3]-=2*d*n*np.outer(b,a)
    if not np.array_equal(L@L.T,M*M*np.eye(6,dtype=np.int64)):raise ArithmeticError('failure of the exact common Gram sum')
    return M,L

def physical(K,L):
    maximum=int(np.abs(K.astype(np.int64)).max())
    if maximum*int(np.abs(L).sum(axis=1).max())>=2**53:raise ArithmeticError('net may exceed exact floating input range')
    N=len(K);Y=np.empty(K.shape,dtype=np.int64)
    for i in range(N//2):
        pair=np.concatenate([K[i],K[N-1-i]],axis=-1)@L.T
        Y[i]=pair[:,:,:3];Y[N-1-i]=pair[:,:,3:]
    return Y

def coarse_data(K,w,c,history=None,extrema=None):
    N=len(K);sets=[law.grid((29,31),.319),law.grid((25,29),.753)]
    N=len(K);target_times=[]
    if history is not None:
        fine=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
        centers=[]
        for prior in [extrema,*[x['actual'] for x in history['trials'] if 'actual' in x]]:
            for k,u,site in prior['arg']:
                centers.append(fine[int(site)])
                if k==N-1:k=N-2;u=1.
                if k>=N//2:k=N-2-k;u=1-u
                if k<N//2-1:target_times.extend((kk,float(u)) for kk in range(max(0,k-2),min(N//2-2,k+2)+1))
        if not centers:raise ValueError('missing true fine-grid extrema')
        centers=np.unique(np.asarray(centers),axis=0)
        for dx,dy in product((-.003,0.,.003),repeat=2):sets.append((centers+[dx,dy])%1)
    q=np.unique(np.vstack(sets),axis=0);B=law.Basis(q,*law.SH,1);base=law.parent.DEN
    def frame(k):return B.jets(K[k].astype(float)/base)[:,1:3]
    ti,tj=frame(0),frame(-1);g=(1-w)*law.gram(ti)+w*law.gram(tj);W=np.linalg.inv(np.linalg.cholesky(c*g))
    ii=np.unique(np.r_[np.arange(0,N//2,11),N//2-1])
    if history is None:z=np.stack([np.stack((W@frame(i),W@frame(N-1-i))) for i in ii])
    else:
        nodes=sorted(set([(int(i),0.) for i in ii]+[(int(i),.5) for i in ii if i<N//2-1]+target_times))
        def pair(k,u):
            if u==0:return np.stack((W@frame(k),W@frame(N-1-k)))
            return np.stack((W@((1-u)*frame(k)+u*frame(k+1)),W@((1-u)*frame(N-1-k)+u*frame(N-2-k))))
        z=np.stack([pair(k,u) for k,u in nodes])
        print('actual independent extrema and restored material neighborhoods',len(centers),len(nodes),len(q),flush=True)
    forces=[];levels=[]
    for left,right in z:
        for first,second,rev in ((left,right,False),(right,left,True)):
            e,v=np.linalg.eigh(law.gram(first))
            for k,side in ((0,-1),(1,1)):
                costs=side*(e[:,k]-1);batch=np.argsort(costs)[-48:]
                vv=v[batch,:,k];x=np.einsum('pi,pij->pj',vv,first[batch]);y=np.einsum('pi,pij->pj',vv,second[batch])
                rows=(2*side)*x[:,:,None]*y[:,None,:]
                if rev:rows=-rows.swapaxes(1,2)
                forces.extend(rows);levels.extend(costs[batch])
    f=np.array(forces);e=np.array(levels);axis=directions();pairs=[]
    for temperature in (.012,.025,.055):
        weights=np.exp((e-e.max())/temperature);J=np.tensordot(weights/weights.sum(),f,axes=1)
        slopes=axis@J@axis.T/9
        for i,j in np.array(np.unravel_index(np.argsort(abs(slopes).ravel())[-6:],slopes.shape)).T:
            ij=(int(i),int(j),-1 if slopes[i,j]>0 else 1)
            if ij not in pairs:pairs.append(ij)
    return z,axis,pairs

def stretch(U):
    T=U.reshape(-1,2,3);l,h=law.eig(T,np.eye(2))
    return float(l.min()),float(h.max())

def shortlist(z,axis,pairs,c):
    pilot=np.concatenate([z[:,0],z[:,1]],axis=-1)
    l0,h0=stretch(z);old=max(1-l0,h0-1);proposals={}
    for i,j,sgn in pairs:
        a,b=axis[i],axis[j]
        for angle in (.004,.013,.042,.092,.17,.29):
            theta=sgn*angle/2
            for scale in (1.,np.sqrt(2/(l0+h0)),np.sqrt(c)):
                length=np.sqrt(UNIT*scale/9);n=int(round(length*np.cos(theta)));d=int(round(length*np.sin(theta)))
                if not d:continue
                key=(i,j,n,d)
                if key in proposals:continue
                M,L=law_matrix(a,b,n,d);Y=pilot@(L.astype(float)/UNIT).T
                lo1,hi1=stretch(Y[...,:3]);lo2,hi2=stretch(Y[...,3:])
                peak=max(1-min(lo1,lo2),max(hi1,hi2)-1)
                proposals[key]=(peak,lo1,hi1,lo2,hi2)
    return old,sorted((v,k) for k,v in proposals.items())

def main(previous_report=None):
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=195
    raw=json.loads((p/law.parent.OUT).read_text());donor=json.loads((p/law.OUT).read_text())
    if not raw['entire_tube'] or donor['parent']!=law.RUN or donor['parent_sha256']!=law.HASH or not donor['finished'] or donor['weight_eighths']!=4:raise ValueError('unidentified original physical torus or fixed product metric')
    with np.load(p/law.parent.PAR,allow_pickle=False) as zz:
        K=zz['controls'];clock=zz['clock']
        if int(zz['source'])!=law.parent.RUN or int(zz['choice'])!=law.parent.CHOICE or int(zz['spatial_denominator'])!=law.DEN or int(zz['clock_denominator'])!=law.parent.TD or len(K)!=436 or len(clock)!=len(K):raise ValueError('different pair of Cartesian worlds')
    base=law.DEN;w=donor['weight_eighths']/8;c=donor['scalar_numerator']/donor['scalar_denominator']
    past=None;used=set()
    if previous_report:
        past=json.loads((p/previous_report).read_text())
        if not past['finished'] or past['selected'] is not None or past['parent']!=RUN or past['parent_zip']!=HASH or len(past['trials'])!=16:raise ValueError('unidentified earlier paired candidates')
        used={(int(x['axes'][0]),int(x['axes'][1]),int(x['n']),int(x['d'])) for x in past['trials']}
        print('previously tested planes: candidate, endpoint, independent metric',[(x['axes'],x['n'],x['d'],x['endpoint']['valid'],x.get('actual',{}).get('peak')) for x in past['trials']],flush=True)
    z,axes,pairs=coarse_data(K,w,c,past,donor['independent_parent']);pilot,queue=shortlist(z,axes,pairs,c);del z
    if past is not None:queue=[x for x in queue if x[1] not in used]
    fine=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    b=law.Basis(fine,*law.SH,1);g,_=law.metric(b.jets(K[0]/base),b.jets(K[-1]/base),w);W=np.linalg.inv(np.linalg.cholesky(c*g))
    baseline=donor['independent_parent']
    D=dict(finished=False,parent=RUN,parent_zip=HASH,selected=None,original_spatial_denominator=base,scale_denominator=UNIT,pilot_baseline=pilot,pilot_trials=len(queue),pilot_axes=axes.tolist(),fixed_product=[4,donor['scalar_numerator'],donor['scalar_denominator']],baseline=baseline,trials=[])
    def save():(o/OUT).write_text(json.dumps(D))
    save();print('independent paired rotations at all opposite real times',len(pairs),len(queue),pilot,queue[:4],flush=True)
    cert=law.parent.certified;cover=law.parent.cover
    cert.DEN=base*UNIT;cover.DEN=base*UNIT;law.DEN=base*UNIT;cert.prepare();ray=cover.Grid(91,103,(.316,.708))
    stop=int(os.environ['BOUR_SCIENCE_START'])+306*60;tried=set()
    # Compare candidates in different planes, then the strongest remaining candidates.
    separated=[]
    for k,(pr,key) in enumerate(queue):
        if key[:2] not in tried:
            separated.append(k);tried.add(key[:2])
    order=list(dict.fromkeys([*range(min(3,len(queue))),*separated[:5],*range(min(16,len(queue)))]))
    for entry in order:
        if time.time()>stop-18*60:break
        price,key=queue[entry]
        if price[0]>=pilot-1.e-7:continue
        i,j,n,d=key;M,L=law_matrix(axes[i],axes[j],n,d);Y=physical(K,L);idx=len(D['trials'])
        row=dict(axes=[i,j],n=n,d=d,scale_numerator=M,pilot=price,matrix=L.tolist());D['trials'].append(row)
        cap=cert.diameter(Y[0]);low,_=cert.diameter_lower(Y[0]);ep=law.endpoints(Y,raw,cap)
        row.update(endpoint=ep,initial_lower=[low.numerator,low.denominator]);save()
        if previous_report:print('new paired world endpoint',idx,key,ep['valid'],ep['signed'],flush=True)
        if not ep['valid']:continue
        act=law.prices(Y,b,W);row['actual']=act;save()
        if previous_report:print('new independent physical pair',idx,key,act,flush=True)
        if act['peak']>=baseline['peak']-1.e-8:continue
        indices=sorted(set([0,216,217,218,434,*range(0,435,14),*(min(434,int(v[0])) for v in act['arg'])]))
        hot=[];failure=None
        for k in indices:
            A=ray.jets(Y[k].astype(float)/law.DEN);B=ray.jets(Y[k+1].astype(float)/law.DEN)
            for blend in (0.,.5,1.):
                for item in cover.sample(ray,(1-blend)*A+blend*B,float(cap/10)):
                    hot.append((item['price'],k))
                    if item['price']<=1.000001:continue
                    if item['kind']=='focal':bad=cert.certify_overload(Y[k],Y[k+1],F(blend),item['q'],item['direction'],low/10)
                    else:bad=cert.certify_overload(Y[k],Y[k+1],F(blend),item['q'],None,low/10,item['other'],item['sign'])
                    if bad:failure=[k,blend,item];break
                if failure:break
            if failure:break
        row['necessary_violation']=failure;row['largest_sampled_contact']=float(max(hot)[0]);save()
        print('projected physical pair',idx,key,M/UNIT,act['peak'],ep['signed'],row['largest_sampled_contact'],bool(failure),flush=True)
        if failure:continue
        geometry={};row['tube']=geometry
        if not full_cover(cover,Y,ep,[k for _,k in sorted(hot,reverse=True)],min(stop,int(time.time())+50*60),geometry,save,'paired-rotation-'+str(idx)):continue
        digest=hashlib.sha256(Y.tobytes(order='C')).hexdigest()
        np.savez_compressed(o/PAR,controls=Y,clock=clock,spatial_denominator=law.DEN,clock_denominator=law.parent.TD,reference_controls=K[[0,-1]],reference_spatial_denominator=base,weight_eighths=4,scalar_numerator=donor['scalar_numerator'],scalar_denominator=donor['scalar_denominator'],source=RUN,choice=idx,net_sha256=digest,paired_matrix=L,paired_scale_numerator=M,paired_scale_denominator=UNIT)
        D['selected']=idx;break
    D['finished']=True;save();print('complete projected physical family and fixed metric',D['selected'],len(D['trials']),flush=True)
if __name__=='__main__':main()
