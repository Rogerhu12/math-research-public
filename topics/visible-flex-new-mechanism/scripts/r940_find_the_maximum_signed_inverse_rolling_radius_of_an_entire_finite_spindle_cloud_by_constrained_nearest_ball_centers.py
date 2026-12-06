"""Ordered rolling-ball tests over every pair outside a prescribed small coincidence radius."""
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree


class Cloud:
    def __init__(self,P,N,minimum_chord=1.e-4):
        self.P=np.asarray(P,float)
        normals=np.asarray(N,float)
        if self.P.shape!=normals.shape or self.P.ndim!=2 or self.P.shape[1]!=3 or len(self.P)<2:
            raise ValueError('A finite cloud needs paired points and normals')
        length=np.linalg.norm(normals,axis=1)
        if not np.isfinite(self.P).all() or not np.isfinite(length).all() or np.min(length)<=0:
            raise ValueError('Invalid physical point or normal')
        self.N=normals/length[:,None]
        self.delta=float(minimum_chord)
        if self.delta<=0:raise ValueError('The coincidence exclusion must be positive')
        self.tree=cKDTree(self.P)

    def nearest(self,t,sign,ids):
        ids=np.asarray(ids,int)
        P=self.P[ids]
        center=P+sign*t*self.N[ids]
        n=len(self.P);best=np.full(len(ids),-1,int);pending=np.arange(len(ids))
        k=min(4,n)
        while len(pending):
            # Bound temporary storage even in a needle-thin cluster of repeated points.
            next_pending=[]
            batch=max(1,131072//k)
            for off in range(0,len(pending),batch):
                group=pending[off:off+batch]
                _,targets=self.tree.query(center[group],k=k,eps=0)
                targets=np.asarray(targets,int).reshape(len(group),k)
                d=self.P[targets]-P[group,None,:]
                good=np.einsum('nki,nki->nk',d,d)>=self.delta**2
                found=good.any(axis=1);which=np.argmax(good,axis=1)
                best[group[found]]=targets[np.flatnonzero(found),which[found]]
                next_pending.extend(group[~found])
            pending=np.asarray(next_pending,int)
            if k==n:
                break
            k=min(n,2*k)
        return best

    def trial(self,t):
        if not t>0:raise ValueError('The tested radius must be positive')
        result=[]
        for sign in (-1,1):
            best_gap=-np.inf;best_ratio=-np.inf;gap_witness=ratio_witness=None;total=0
            for i in range(0,len(self.P),1536):
                ids=np.arange(i,min(len(self.P),i+1536))
                target=self.nearest(t,sign,ids)
                active=target>=0;source=ids[active];target=target[active]
                if not len(source):continue
                d=self.P[target]-self.P[source]
                dd=np.einsum('ni,ni->n',d,d)
                linear=sign*np.einsum('ni,ni->n',self.N[source],d)
                gap=2*t*linear-dd
                ratio=2*linear/dd
                a=int(np.argmax(gap));b=int(np.argmax(ratio));total+=len(source)
                if gap[a]>best_gap:
                    best_gap=float(gap[a]);gap_witness=(int(source[a]),int(target[a]))
                if ratio[b]>best_ratio:
                    best_ratio=float(ratio[b]);ratio_witness=(int(source[b]),int(target[b]))
            if total==0:raise ValueError('The finite cloud contains no separated point pair')
            def details(pair):
                i,j=pair;d=self.P[j]-self.P[i]
                q=float(d@d);k=2*sign*float(self.N[i]@d)/q
                dist=float(np.linalg.norm(d-sign*t*self.N[i]))
                gap=t*q*k-q
                return dict(source=i,target=j,chord=np.sqrt(q),inverse=k,
                            penetration=gap/(t+dist),source_point=self.P[i].tolist(),normal=self.N[i].tolist(),target_point=self.P[j].tolist())
            result.append(dict(sign=sign,source_count=total,gap=best_gap,nearest_ratio=best_ratio,
                               gap_witness=details(gap_witness),ratio_witness=details(ratio_witness)))
        return result

    def maximum(self,radius,steps=9,roundoff_allowance=2.e-13,initial_trial=None):
        # In exact arithmetic delta² (k/K - 1) <= max_gap whenever k>=K.
        # The numerical allowance is explicit. No directed enclosure of the
        # spatial samples, arithmetic or tree comparisons is asserted here.
        K=1./float(radius);lower=-np.inf;upper=np.inf;records=[];witness=None
        for step in range(steps):
            current=initial_trial if step==0 and initial_trial is not None else self.trial(1/K)
            best=max(current,key=lambda d:d['nearest_ratio'])
            if best['nearest_ratio']>lower:
                lower=best['nearest_ratio'];witness=best['ratio_witness']
            gap=max(d['gap'] for d in current)
            upper=min(upper,K*(1+max(0.,gap+roundoff_allowance)/self.delta**2))
            records.append(dict(K=K,largest_gap=gap,lower=lower,upper=upper,signs=current))
            if gap<=roundoff_allowance:
                if 0<lower<K*(1-2e-10) and len(records)==1:
                    # The supplied first trial can already exceed every pair.
                    # Restart from a witnessed positive lower endpoint.
                    K=lower
                    continue
                break
            if lower<=K*(1+2e-14):
                break
            K=lower
        return dict(lower=float(lower),upper=float(upper),witness=witness,coordinates=len(self.P),
                    ordered_pairs_before_exclusion=len(self.P)*(len(self.P)-1),minimum_chord=self.delta,
                    numerical_gap_allowance=roundoff_allowance,iterations=records)


def fixture():
    u=2*np.pi*(np.arange(72)+.21)/72
    p=np.column_stack((.83*np.cos(u),1.22*np.sin(u),.07*np.cos(3*u)))
    n=np.column_stack((np.cos(u)/.83,np.sin(u)/1.22,.06*np.cos(2*u)))
    p=np.vstack((p,p[:5]+[2e-7,-3e-7,4e-7]));n=np.vstack((n,n[:5]))
    cloud=Cloud(p,n,.0001)
    d=p[None,:,:]-p[:,None,:];dd=np.einsum('ijk,ijk->ij',d,d)
    nd=np.einsum('ijk,ik->ij',d,cloud.N)
    k=float(np.max(np.where(dd>=cloud.delta**2,2*abs(nd)/np.maximum(dd,cloud.delta**2),-np.inf)))
    t=.73
    trial=cloud.trial(t)
    direct=[float(np.max(np.where(dd>=cloud.delta**2,2*t*sg*nd-dd,-np.inf))) for sg in (-1,1)]
    if max(abs(v['gap']-w) for v,w in zip(trial,direct))>2e-14:
        raise ArithmeticError('The finite center search lost a separated ordered pair')
    result=cloud.maximum(t)
    if abs(result['lower']-k)>2e-10 or k>result['upper']+1.e-10:
        raise ArithmeticError(('The iterated inverse-radius test disagrees with the exhaustive fixture',result,k))
    return dict(points=len(p),exhaustive_k=k,computed_lower=result['lower'],rounds=len(result['iterations']))

if __name__=='__main__':print(fixture())
