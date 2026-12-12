"""Follow new physical paths through the accepted eigenvector-patch and crossover worlds on their one fixed conformal metric."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,os
import numpy as np
from flint import ctx
import physical_product_coframe_update as law
import physical_bottleneck as movie
from actual_conformal_crossover import RUN,HASH,REPORT,PARAMETERS
from returned_marked_physical_shears import target
from returned_conformal_control_patches import focus
from accepted_cartesian_patch_world import NEWRUN,NEWZIP,NEWREPORT,NEWPAR
OUT='new_physical_clock_for_the_cartesian_patches_across_the_entire_conformal_crossover.json'
PAR='actual_retained_cartesian_patches_with_independent_gain_at_every_physical_knot.npz'
WEIGHTS=np.array([-4,0,2,4,6,8,10,12,16,20],dtype=np.int64)
def tables(A,B,den,basis,W):
    def frame(k):
        a=W@basis.jets(A[k]/den)[:,1:3];d=W@basis.jets((B[k]-A[k])/den)[:,1:3]
        return a+WEIGHTS[:,None,None,None]*d/8
    previous=frame(0);lo,hi=movie.eig(previous);layers=[];edges=[]
    for k in range(1,len(B)):
        n=frame(k);ll,uu=movie.eig(n);tab=np.empty((len(WEIGHTS),len(WEIGHTS)))
        for j,T in enumerate(previous):
            _,c=movie.eig(n-T);a=ll-lo[j]
            u=np.divide(c-a,2*c,out=np.zeros_like(c),where=c>0);u=np.clip(u,0,1)
            low=lo[j]+u*a-c*u*(1-u)
            tab[j]=np.maximum(1-low.min(axis=1),np.maximum(hi[j].max(),uu.max(axis=1))-1)
        layers.append(np.maximum(1-lo.min(axis=1),hi.max(axis=1)-1));edges.append(tab);previous=n;lo=ll;hi=uu
    return np.array(edges),np.vstack([layers,np.maximum(1-lo.min(axis=1),hi.max(axis=1)-1)])
def choose(table,layers):
    n,m,_=table.shape;ans={}
    for jump in (2,4,8):
        allowed=abs(WEIGHTS[:,None]-WEIGHTS[None,:])<=jump
        for first in range(m):
            peaks=np.full(m,np.inf);peaks[first]=0.
            for mat in table:peaks=np.min(np.where(allowed,np.maximum(peaks[:,None],mat),np.inf),axis=0)
            for last in range(m):
                for slack in (5.e-8,.0005):
                    level=peaks[last]+slack;cost=np.full(m,np.inf);cost[first]=0.;pars=[]
                    for k,mat in enumerate(table):
                        step=.012*abs(WEIGHTS[:,None]-WEIGHTS[None,:])/8+.0003*((WEIGHTS!=0)&(WEIGHTS!=8))[None,:]+mat+.25*layers[k+1][None,:]
                        total=np.where(allowed&(mat<=level),cost[:,None]+step,np.inf)
                        p=total.argmin(axis=0);cost=total[p,np.arange(m)];pars.append(p)
                    if not np.isfinite(cost[last]):continue
                    ids=np.zeros(n+1,dtype=int);ids[-1]=last
                    for k in range(n-1,-1,-1):ids[k]=pars[k][ids[k+1]]
                    gains=WEIGHTS[ids];peak=table[np.arange(n),ids[:-1],ids[1:]].max()
                    key=gains.astype('i1').tobytes();ans[key]=(float(peak),float(cost[last]),gains)
    return sorted(ans.values(),key=lambda v:v[:2])
def interpolate(A,B,gain):
    # The new physical world has exactly the original dyadic spatial denominator.
    # Round the integer numerator divided by eight to nearest integer, ties deterministically upwards.
    return A+((gain[:,None,None,None]*(B-A)+4)//8)
def main():
    ctx.prec=200;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    raw=json.loads((p/law.parent.OUT).read_text());h0=json.loads((p/REPORT).read_text());h1=json.loads((p/NEWREPORT).read_text());j,k=h0['selected'],h1['selected']
    p0=h0['trials'][j];p1=h1['trials'][k];end=[p0['ep'],p1['endpoint']]
    if k!=2 or not(h0['finished'] and h1['finished'] and all(r['valid'] for r in end)) or h1['source']!=RUN or h1['archive']!=HASH or any(set(x['tube']['certified_slabs'])!=set(range(435)) or x['tube']['remaining_box_counts']!=[0,0] for x in (p0,p1)):raise ValueError('two actual geometrically certified parents required')
    with np.load(p/PARAMETERS,allow_pickle=False) as a,np.load(p/NEWPAR,allow_pickle=False) as b:
        for n in ('clock','reference_controls','spatial_denominator','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product'):
            if not np.array_equal(a[n],b[n]):raise ValueError(('different held input',n))
        A=a['controls'];B=b['controls'];ref=a['reference_controls'];d=int(a['spatial_denominator']);rd=int(a['reference_spatial_denominator']);f=a['log_metric'];fd=int(a['log_metric_denominator']);prod=tuple(map(int,a['initial_product']));clock=a['clock']
        for z,K,idx in ((a,A,j),(b,B,k)):
            if int(z['choice'])!=idx or hashlib.sha256(K.tobytes(order='C')).hexdigest()!=str(z['world_sha256'].item()):raise ValueError('unmatched physical integer net')
    cap=[F(*e['D_rational']) for e in end];w=prod[0]/8;c=prod[1]/prod[2];law.DEN=d;cert=law.parent.certified;cert.DEN=d;cert.prepare();cover=law.parent.cover;cover.DEN=d
    fine=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    hot=[fine[v[2]] for r in (p0,p1) for v in r['independent']['arg']]+[np.array([.07113659381866455,.0384242981672287]),np.array([.5542705804109573,.3491900861263275])]
    extra=np.vstack([[(q+np.array([u,v]))%1 for u in (-.002,0,.002) for v in (-.002,0,.002)] for q in hot])
    q=np.vstack([law.grid((45,47),.349),law.grid((43,37),.667),extra]);W=target(q,ref,rd,w,c,f,fd)
    edges,layers=tables(A,B,d,law.Basis(q,*law.SH,1),W);paths=choose(edges,layers)
    fine=np.vstack([fine,extra]);bf=law.Basis(fine,*law.SH,1);wf=target(fine,ref,rd,w,c,f,fd)
    bas=[law.prices(K,bf,wf) for K in (A,B)]
    rr=dict(finished=False,source=NEWRUN,archive=NEWZIP,donors=bas,trials=[],selected=None);save=lambda:(o/OUT).write_text(json.dumps(rr))
    save();print('two true Cartesian donors on extended independent fixed-metric net',bas,flush=True)
    candidates=[];seen=set();ends={};ex=np.any(A!=B,axis=(1,2,3))
    for peak,cost,gains in paths:
        signature=gains[ex].astype('i1').tobytes()
        if signature in seen or np.all(gains[ex]==0) or np.all(gains[ex]==8):continue
        seen.add(signature);pair=(int(gains[0]),int(gains[-1]))
        # Include distinct start/end choices and a second path when only its interior changes.
        if ends.get(pair,0)>=2:continue
        ends[pair]=ends.get(pair,0)+1
        Y=interpolate(A,B,gains);D=cap[0] if np.array_equal(Y[0],A[0]) else cap[1] if np.array_equal(Y[0],B[0]) else cert.diameter(Y[0])
        ep=law.endpoints(Y,raw,D);i=len(rr['trials']);r=dict(training=peak,cost=cost,gains=gains.tolist(),endpoint=ep);rr['trials'].append(r);save()
        if not ep['valid']:continue
        actual=law.prices(Y,bf,wf);r['independent']=actual;save();print('true all-knot Cartesian gain clock',i,pair,peak,actual,D,ep['signed'],flush=True)
        if actual['peak']<min(z['peak'] for z in bas)-1.e-9:candidates.append((actual['peak'],i,gains,D))
        if sum('independent'in z for z in rr['trials'])>=9:break
    stop=int(os.environ['BOUR_SCIENCE_START'])+307*60
    hotq=np.vstack([law.grid((61,67),.5),extra]);check=law.Basis(hotq,*law.SH,2)
    for _,i,gains,D in sorted(candidates,key=lambda z:z[0]):
        Y=interpolate(A,B,gains);r=rr['trials'][i];inh={}
        for a in range(435):
            for idx,X in enumerate((A,B)):
                if D<=cap[idx] and np.array_equal(Y[a:a+2],X[a:a+2]):inh[a]=idx;break
        first=[int(z[0]) for z in r['independent']['arg']];bad=None
        for a in dict.fromkeys(first+list(range(435))):
            if a in inh:continue
            for u in (0.,.5,1.):
                X=check.jets(((1-u)*Y[a]+u*Y[a+1])/d);_,_,ev,V=focus(X);n,side=np.unravel_index(np.abs(ev).argmax(),ev.shape)
                if float(D/10)*abs(ev[n,side])>1 and cert.certify_overload(Y[a],Y[a+1],F(u),hotq[n],V[n,side],D/10):bad=[a,u,hotq[n].tolist(),V[n,side].tolist()];break
            if bad is not None:break
        if bad is not None:r['directed_focal_failure']=bad;save();continue
        tube=dict(inherited=inh);r['tube']=tube;save()
        if not movie.geometry(cover,Y,r['endpoint'],inh,first,stop,tube,save,'free-eigenpatch-clock-'+str(i)):continue
        rr['selected']=i;np.savez_compressed(o/PAR,controls=Y,spatial_denominator=d,reference_spatial_denominator=rd,reference_controls=ref,clock=clock,initial_product=prod,log_metric=f,log_metric_denominator=fd,gains=gains,world_sha256=hashlib.sha256(Y.tobytes(order='C')).hexdigest(),choice=i)
        save();break
    rr['finished']=True;save();print('retained physical world on independent patch-gain clocks',rr['selected'],flush=True)
if __name__=='__main__':main()
