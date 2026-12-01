"""Floating complete-time polynomial estimates on the actual selected material sites of an all-axis position."""
from copy import copy
from types import SimpleNamespace
import numpy as np
from r940b_all_time_Gram_curvatures_and_selected_true_ball_partners_of_the_projective_sphere import interpolation_error


def section(path,ids):
    obj=copy(path);c=path.chart
    obj.chart=SimpleNamespace(X=c.X[ids],L=c.L[ids],labels=c.labels[ids])
    obj.low=path.low[:,ids];obj.B=path.B[ids];obj._terminal=path._terminal[ids]
    if path.endpoint_gap is not None:obj.endpoint_gap=path.endpoint_gap[ids]
    return obj


def complete_time(path,rows,radius):
    original={tuple(v):i for i,v in enumerate(path.chart.labels)}
    ids=set();pairs=set()
    for r in rows:
        ids.add(original[tuple(r['curvature_label'])])
        for g in r['worst_grams']:ids.add(original[tuple(g['label'])])
        _,a,b=r['ball_pair'];p=original[tuple(a)];q=original[tuple(b)]
        ids.update((p,q))
        if p!=q:pairs.update(((p,q),(q,p)))
    order=sorted(ids);to_local={i:j for j,i in enumerate(order)}
    path=section(path,np.array(order,int));ch=path.chart
    pairs=[(to_local[i],to_local[j]) for i,j in sorted(pairs)]
    a=np.array([i for i,j in pairs],int);b=np.array([j for i,j in pairs],int)
    n=path.degree;m=1
    while m<=20*n+1:m*=2
    grams=[];areas=[];curv=[];contacts=[];dist=[]
    for theta in 2*np.pi*np.arange(m)/m:
        y=path.six(theta);T=ch.L@y[:,1:3];G=T@T.swapaxes(1,2)
        N=np.cross(T[:,0],T[:,1]);det=np.sum(N*N,axis=1)
        beta=np.einsum('nd,njd->nj',N,y[:,3:])
        B=ch.L@beta[:,[0,1,1,2]].reshape(-1,2,2)@ch.L.swapaxes(1,2)
        C=G[:,::-1,::-1].copy();C[:,0,1]*=-1;C[:,1,0]*=-1
        curv.append(det[:,None,None]**2*G-radius**2*(B@C@B))
        grams.append(G-np.eye(2));areas.append(det)
        if len(a):
            d=y[b,0]-y[a,0];sq=np.sum(d*d,axis=1);dot=np.sum(d*N[a],axis=1)
            contacts.append(sq**2*det[a]-4*radius**2*dot**2);dist.append(sq)
    def bounds(samples,k,op=False,upper=False):
        data=np.asarray(samples);err,tail=interpolation_error(data,k,op)
        if op:
            ev=np.linalg.eigvalsh(data)
            if upper:z=np.max(abs(ev),axis=-1)
            else:z=ev[:,:,0]
        else:z=data
        vals=np.max(z,axis=0)+err if upper else np.min(z,axis=0)-err
        j=int(np.argmax(vals) if upper else np.argmin(vals))
        return float(vals[j]),j,tail
    g,gi,tg=bounds(grams,2*n,True,True);area,ai,ta=bounds(areas,4*n)
    k,ki,tk=bounds(curv,10*n,True)
    out=dict(degrees=dict(position=n,Gram=2*n,area=4*n,curvature=10*n,ordered_ball=8*n),
        material_sites=len(order),time_samples=m,floating_only=True,
        relative_Gram_upper=g,metric_label=ch.labels[gi],area_vector_squared_lower=area,
        curvature_PSD_lower=k,curvature_label=ch.labels[ki],discarded_Fourier_tails=[tg,ta,tk])
    if len(pairs):
        ball,bi,tb=bounds(contacts,8*n);length,di,td=bounds(dist,2*n)
        i,j=pairs[bi]
        out.update(both_sign_ordered_ball_lower=ball,source=ch.labels[i],target=ch.labels[j],
            squared_distinct_chord_lower=length,ordered_pair_count=len(pairs),contact_tail=[tb,td])
    return out
