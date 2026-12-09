"""Use the verified time-L1 flux prices on their native steps and the actual local material tests."""
import json
import math
from fractions import Fraction
from pathlib import Path
import numpy as np

from r623_negative_material_loads import ACTUAL_SHA,checked_packets,original_shapes
from r623_correlated_material_tests import DIRECTIONS,M,HZ,UP,SMALL,rows,sha,mode_bounds

def raw_prices(verified,actual,di):
    short={'south-to-north':'sn','north-to-south':'ns'}[di]
    p,=actual.rglob(short+'-physical-source.npz')
    if sha(p)!=ACTUAL_SHA[short]:raise ValueError('different physical generator')
    with np.load(p,allow_pickle=False) as z:
        times=z['times'];full=z['fees']
    receipts=checked_packets(verified,di,False)
    if len(receipts)!=8:raise ValueError('incomplete eight native packets')
    off=0;priced=[];F=Fraction
    for meta,path in receipts:
        with np.load(path,allow_pickle=False) as z:data=z['rows']
        if (not np.array_equal(times[off:off+len(data)],data[:,1:4]) or meta['cells']!=len(data)):
            raise ValueError('mismatched wave substeps')
        for row,fee in zip(data,full[off:off+len(data)],strict=True):
            width=F(row[3]);g,ga,r=[F(a)-width*F(b) for a,b in zip(fee[3:6],row[4:7],strict=True)]
            h,ht,ha,hta,haa=map(F,row[[11,13,15,16,17]])
            if min(g,ga,r)<0 or min(width,h,ht,ha,hta,haa)<F('1e-101'):
                raise ArithmeticError('exact positive decomposition')
            # The original generator formed av_i=sqrt(width*integral Delta_i^2).
            # g bounds av_D ht + av_S ha. Both derivative/value witnesses
            # bound av_S, and the nonnegative summands in r include av_G haa.
            s=min(g/ha,ga/haa,r/hta)
            angular=r*ha/haa+max(F(0),ht-ha*hta/haa)*s
            # Original r also contains av_V h, bounded without dividing by h.
            priced.append((row[1],row[2],float(g)*UP+SMALL,float(angular)*UP+SMALL,float(r)*UP+SMALL,*(float(z)*UP+SMALL for z in (g/ht,s,r/haa,r/h))))
        off+=len(data)
    if off!=len(times):raise ValueError('missing wave times')
    return np.asarray(sorted(priced,key=lambda a:(a[0],a[1])))

def evaluate(fields,verified,actual,out):
    meta,nodes,ends,ins=rows(fields);count=len(DIRECTIONS)
    totals=np.zeros((2,2,3,count));selfFees=np.zeros((len(nodes)-1,2,2,4,count));peak=np.zeros((len(nodes)-1,2,count))
    for k,di in enumerate(('south-to-north','north-to-south')):
        dat=raw_prices(verified,actual,di)
        if not np.all(dat[:,1]>dat[:,0]) or not np.all(np.diff(dat[:,1])>=0):
            raise ValueError('unordered physical wave')
        bounds=np.zeros((len(dat),2,3,count));coverage=np.zeros(len(dat))
        for i,(l,r) in enumerate(zip(nodes,nodes[1:])):
            low=np.searchsorted(dat[:,1],l-3e-14,'left');hi=np.searchsorted(dat[:,0],r+3e-14,'right')
            ids=np.arange(low,hi);A=np.maximum(l,dat[ids,0]-3e-14);B=np.minimum(r,dat[ids,1]+3e-14)
            use=A<B;ids=ids[use];A=A[use];B=B[use]
            if not len(ids):continue
            h=r-l;mid=((A-l)+(B-r))/h;dx=(B-A)/2+3e-14
            phi,dp=original_shapes(mid,h)
            coverage[ids]+=B-A
            for ori in range(2):
                coeff=np.concatenate((ends[i:i+2],ins[i]),axis=0)[:,:,2*ori:2*ori+2]
                v=(coeff@DIRECTIONS.T)*M[None,:,None]
                orig=(abs(coeff)@abs(DIRECTIONS.T))*M[None,:,None]
                sh=orig.sum(axis=0)
                ev=3e-12*sh+SMALL;ep=6e-12*sh/h+SMALL
                vm,tm=mode_bounds(v,h);vm=vm*UP+ev;tm=tm*UP+ep
                k2=np.arange(2,7,dtype=float)
                sm=(2/h**2)*np.einsum('s,sjk->jk',k2*(k2-1),abs(v[2:]))*UP+2.e-10*sh/h**2+SMALL
                val=(phi@v.reshape(7,-1)).reshape(len(A),355,count)
                der=(dp@v.reshape(7,-1)).reshape(len(A),355,count)
                def sup(sample,err,slope,full):
                    local=np.abs(sample)+err[None]+dx[:,None,None]*slope[None]
                    return np.linalg.norm(np.minimum(local,full[None]),axis=1)*UP+SMALL
                vv=sup(val,ev,tm,vm);tt=sup(der,ep,sm,tm)
                angular=sup(val*HZ[None,:,None],ev*HZ[:,None],tm*HZ[:,None],vm*HZ[:,None])
                obs=np.stack([tt,angular,vv],axis=1)
                bounds[ids,ori]=np.maximum(bounds[ids,ori],obs)
                products=np.stack((tt*tt,2*tt*angular,angular*angular,vv*vv),axis=1)
                selfFees[i,k,ori]=np.sum(dat[ids,5:,None]*products,axis=0)*UP+SMALL
                peak[i,ori]=np.maximum(peak[i,ori],np.max(vv,axis=0)*UP)
        use=(dat[:,0]-2e-14<nodes[-1])&(dat[:,1]+2e-14>nodes[0])
        exact=np.maximum(0.,np.minimum(dat[:,1],nodes[-1])-np.maximum(dat[:,0],nodes[0]))
        if np.any(coverage[use]+1e-14<exact[use]) or not np.all(np.isfinite(bounds)):
            raise ValueError('incomplete step coverage')
        for ori in range(2):
            terms=dat[use,2:5,None]*bounds[use,ori]
            totals[k,ori]=np.sum(terms,axis=0)*UP+SMALL
        print('PHYSICAL_NATIVE_FLUX_OBSERVATIONS',meta['side'],di,int(np.count_nonzero(use)),flush=True)
    out.mkdir(parents=True,exist_ok=True);dest=out/(meta['side']+'-native-flux-tests.npz')
    np.savez_compressed(dest,first=meta['first'],end=meta['end'],directions=DIRECTIONS,upper=totals,selfCoefficientFees=selfFees,heightPeak=peak)
    print('ACTUAL_NATIVE_STEP_TESTS',meta['side'],sha(dest),totals.sum(axis=2).tolist(),flush=True)

if __name__=='__main__':
    import sys
    evaluate(*(Path(p) for p in sys.argv[1:]))
