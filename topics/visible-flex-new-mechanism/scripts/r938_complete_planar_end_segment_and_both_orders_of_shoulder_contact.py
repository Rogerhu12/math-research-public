"""Exact disk-segment closest points in both rolling-ball orders for every registered side vertex."""
import numpy as np
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import profile,RAD,MAXANGLE,MUMIN,START,R

def flat_panel(t):
    mu=MUMIN+(1-MUMIN)*t;ell,pol=profile(RAD,MAXANGLE,mu);cut=START+ell
    cs=np.cos(mu*MAXANGLE);sn=np.sin(mu*MAXANGLE);T=np.array([cs,0.,-sn]);N=np.array([-sn,0.,-cs])
    C=START+float(pol[0](ell)-pol[0](0));J=float(pol[1](ell)-pol[1](0))
    O=np.array([C,0.,-1-J])-cut*T
    return O,T,N,cut

def nearest(P,frame):
    O,T,N,cut=frame
    u=(P-O)@T;v=P[:,1];rr=np.hypot(u,v);f=np.minimum(1.,R/np.maximum(1.e-300,rr))
    uu=u*f;vv=v*f;ld=uu<cut
    uu=np.where(ld,cut,uu);vv=np.where(ld,np.clip(v,-np.sqrt(R*R-cut*cut),np.sqrt(R*R-cut*cut)),vv)
    return O+uu[:,None]*T+np.column_stack((np.zeros(len(v)),vv,np.zeros(len(v)))),uu,vv

def inspect(mesh,q,t,tau,with_rows=False,count=24):
    info,packet=mesh.sample(q,t,tau);Y,n,G,_,_,_,_,_,_,_=packet;idx=mesh.moving
    X=Y[idx,0];n=n[idx];F=flat_panel(t);N=F[2]
    Q,u0,v0=nearest(X,F);D=X-Q;dist=np.linalg.norm(D,axis=1);coincides=np.flatnonzero(dist==0)
    trace=[];statistics={};rows=[];rhs=[];dual=np.linalg.solve(G[idx],Y[idx,1:3])
    def bill(name,target,centers,uu,vv,rad,own):
        E=target-centers;L=np.linalg.norm(E,axis=1);excess=rad-L
        ids=np.argsort(-excess)[:count];j=int(ids[0]);i=idx[j]
        statistics[name]=dict(penetration=float(excess[j]),material=mesh.label(i),disk_parameters=[float(uu[j]),float(vv[j])],
                            squared_margin=float((E[j]@E[j])-rad*rad))
        if not with_rows:return
        for j in ids:
            if excess[j]<=-.002:continue
            # For positive separation the direction supports the entire translated convex planar segment.
            # At an exact center choose the indicated geometric side and keep the explicit collision.
            U=E[j]/L[j] if L[j]>0 else (-N if own>=0 else N)
            i=idx[j];D=mesh.covector(t,i,0,U)
            if own:
                D-=own*tau*mesh.covector(t,i,1,n[j])*(U@dual[j,0])
                D-=own*tau*mesh.covector(t,i,2,n[j])*(U@dual[j,1])
            rows.append(D);rhs.append(max(0.,float(excess[j])))
    for sign in (-1,1):
        bill('hard source '+str(sign),X,Q+sign*tau*N,u0,v0,tau,0)
        C=X+sign*tau*n;Q1,u,v=nearest(C,F)
        bill('return source '+str(sign),C,Q1,u,v,tau,sign)
        # P+sign*tau*n and Q-sign*tau*N are opposite complementary components.
        bill('opposed center '+str(sign),C,Q1-sign*tau*N,u,v,2*tau,sign)
    i=int(np.argmax(np.abs(D@N)/np.maximum(dist*dist,1.e-300)))
    statistics['forward_ratio']=float(2*tau*abs(D[i]@N)/max(dist[i]**2,1.e-300))
    statistics['forward_ratio_labels']=[mesh.label(idx[i]),[float(u0[i]),float(v0[i])]]
    statistics['coincidences']=[mesh.label(idx[i]) for i in coincides[:8]]
    statistics['worst_penetration']=max(r['penetration'] for r in statistics.values() if isinstance(r,dict))
    return statistics,rows,rhs
