"""Measure the transverse normal symbol at actual material directions of consecutive registered physical shapes."""
import numpy as np


def registered_forms(family,t,sites):
    o=family.station(t);q,J=o.chart(sites);W=o.actual(q)
    T=W[:,1:3];n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    II=np.einsum('pi,pabi->pab',n,W[:,[3,4,4,5]].reshape(-1,2,2,3))
    JT=J.swapaxes(1,2)
    return JT@(T@T.swapaxes(1,2))@J,JT@II@J


def principal_rays(B):
    d,e=np.linalg.eigh(B)
    amin=np.argmin(abs(d),axis=1)
    principal=e[np.arange(len(e)),:,amin];den=abs(d).sum(1)
    v=e[:,:,0]*np.sqrt(abs(d[:,1])/np.maximum(den,1e-30))[:,None]
    w=e[:,:,1]*np.sqrt(abs(d[:,0])/np.maximum(den,1e-30))[:,None]
    mask=(d[:,0]<=0)&(d[:,1]>=0)&(den>1e-30)
    return [principal,np.where(mask[:,None],v+w,principal),np.where(mask[:,None],v-w,principal)]


def audit(family,times,sites,radius):
    forms=[registered_forms(family,t,sites) for t in times]
    G=np.array([p[0] for p in forms]);B=np.array([p[1] for p in forms])
    Q=np.linalg.inv(np.linalg.cholesky(G.mean(0)))
    g=Q@G@Q.swapaxes(1,2)
    b=radius*(Q@B@Q.swapaxes(1,2))
    rays=[principal_rays(x) for x in b]
    sites=np.asarray(sites);worst=np.zeros(len(sites));info=np.zeros((len(sites),7))
    for i in range(len(times)-1):
        candidates=rays[i]+rays[i+1]
        for v in rays[i]:
            for w in rays[i+1]:
                u=v+np.where((v*w).sum(1)[:,None]>=0,w,-w)
                candidates.append(u/np.maximum(np.linalg.norm(u,axis=1)[:,None],1e-20))
        for theta in np.arange(8)*np.pi/8:
            candidates.append(np.broadcast_to((np.cos(theta),np.sin(theta)),(len(sites),2)))
        for v in candidates:
            lo=np.einsum('pi,pij,pj->p',v,b[i],v);hi=np.einsum('pi,pij,pj->p',v,b[i+1],v)
            jump=np.einsum('pi,pij,pj->p',v,g[i+1]-g[i],v)
            score=abs(jump)/(np.hypot(lo,hi)+.015)
            ix=score>worst
            if np.any(ix):
                material_v=np.einsum('pji,pj->pi',Q[ix],v[ix])
                worst[ix]=score[ix]
                info[ix]=np.column_stack([np.full(ix.sum(),times[i]),np.full(ix.sum(),times[i+1]),
                                          lo[ix],hi[ix],jump[ix],material_v])
    return worst,info
