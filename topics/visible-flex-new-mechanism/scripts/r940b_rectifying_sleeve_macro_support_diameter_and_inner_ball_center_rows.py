"""Actual diameter, half-turn support and opposite inner-center linearizations for new sewn strips."""
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import cdist
from r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve import cloud
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import principal_source_points
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class Trace:
    def __init__(self,w):
        self.w=w;self.positions=[];self.labels=[]
    def six(self,k,t,p):
        y=self.w.six(k,t,p)
        if k=='tube':
            self.positions.append(y[:,0]);self.labels.append(np.column_stack((t,p)))
        return y


@measured('sewn_B7_source_diameter_support_and_opposite_inner_ball_center_rows')
def macros(w,fields,rows,geo):
    tr=Trace(w);X,N,H,K,_=cloud(tr,geo['angle_cut']);Z,M,_=principal_source_points(tr,rows)
    X=np.vstack((X,Z));N=np.vstack((N,M));n=len(X);loc=np.vstack((X,H));nm=np.vstack((N,K))
    D=geo['sampled_D'];tau=.1*D
    rot=np.array([-1.,-1.,1.]);Q=np.ones_like(loc);Q[:n]=rot
    opposite=Q*loc;normal=Q*nm
    labels=np.vstack(tr.labels);tree=cKDTree(np.vstack(tr.positions))
    hh=ConvexHull(loc).vertices;top=[]
    for first in range(0,len(hh),192):
        stop=min(first+192,len(hh));dist=cdist(loc[hh[first:stop]],loc[hh[first:]])
        for j in range(stop-first):dist[j,:j+1]=-np.inf
        count=min(8,dist.size);ind=np.argpartition(dist.ravel(),-count)[-count:]
        a,b=np.unravel_index(ind,dist.shape)
        top.extend((float(dist[i,j]),int(hh[first+i]),int(hh[first+j])) for i,j in zip(a,b,strict=True) if np.isfinite(dist[i,j]))
        top=sorted(top,reverse=True)[:8]
    pairs=[(i,j) for _,i,j in top]
    if not top or abs(top[0][0]-D)>1.e-7:
        raise ArithmeticError('diameter used for opposite centers is not the measured diameter')
    axes=[np.asarray(geo['held_axis']),np.array([12.,0.,-5.])/13.]
    partners=[]
    for e in axes:
        source=int(np.argmax(loc@e))
        gap=(loc[source]-opposite)@e
        delta=loc[source]-(opposite-tau*normal);length=np.linalg.norm(delta,axis=1)
        targets=np.argsort(gap)[:24];center=np.argsort(length)[:24]
        partners.append((e,source,gap,length,delta,targets,center))
    chosen=set(int(i) for pair in pairs for i in pair)
    for _,i,_,_,_,targets,center in partners:
        chosen.add(i);chosen.update(int(j) for j in targets);chosen.update(int(j) for j in center)
    idx=np.array(sorted(chosen));ipos={int(x):i for i,x in enumerate(idx)}
    dx=np.zeros((len(idx),3,len(fields)));dn=np.zeros_like(dx)
    d,at=tree.query(loc[idx]);take=(idx<n)&(d<5.e-10)
    # Every moving tube label comes from these exact two routines. All other points
    # belong to the unaltered caps. C2 compact sewing makes any coincident rim derivatives zero.
    if np.any(take):
        t,p=labels[at[take]].T;Y=w.six('tube',t,p)
        nraw=np.cross(Y[:,1],Y[:,2]);mag=np.linalg.norm(nraw,axis=1)
        unit=nraw/mag[:,None];sign=np.sign(np.sum(unit*nm[idx[take]],axis=1))
        if np.any(abs(np.sum(unit*nm[idx[take]],axis=1))<.99999):
            raise ArithmeticError('ambiguous moving normal at a matched macro label')
        for j,b in enumerate(fields):
            v=b.field('tube',t,p,Y);dx[take,:,j]=v[:,0]
            z=np.cross(v[:,1],Y[:,2])+np.cross(Y[:,1],v[:,2])
            dn[take,:,j]=sign[:,None]*(z-unit*np.sum(unit*z,axis=1)[:,None])/mag[:,None]
    ads=[];rhs=[];dis=[]
    for h,j in pairs:
        dvec=loc[h]-loc[j];length=np.linalg.norm(dvec)
        dD=(dvec/length)@(dx[ipos[h]]-dx[ipos[j]])
        dis.append((float(length),dD))
    for e,i,gap,length,delta,tar,center in partners:
        for j in tar:
            u=e@(dx[ipos[i]]-Q[j,:,None]*dx[ipos[j]])
            for D0,dD in dis:
                ads.append(.3*dD-u);rhs.append(gap[j]-.3*D0-.001)
        for j in center:
            v=delta[j]/length[j];move=dx[ipos[i]]-Q[j,:,None]*dx[ipos[j]]
            z=v@(move+tau*Q[j,:,None]*dn[ipos[j]])
            for D0,dD in dis:
                a=.4-.1*(v@normal[j])
                ads.append(a*dD-z);rhs.append(length[j]-.4*D-.001+a*(D-D0))
    report=dict(paired_diameter_anchors=len(pairs),targets_per_support=24,inner_centers_per_support=24,
                axes=axes,baseline=[dict(source=i,point=loc[i],support_gap=float(gap[tar[0]]),inner_margin=float(length[center[0]]-.4*D))
                                      for _,i,gap,length,_,tar,center in partners])
    return np.array(ads),np.array(rhs),report
