"""Release the physical first surface and all later surfaces together by odd Gauss support fields."""
import json
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from actual_integrated_conormal_change import Parent,support
from true_odd_endpoint_witnesses import Motion
from affine_and_odd_support_on_the_true_fullstep import modes,curvature,endpoint_loss
from actual_whole_ruled_torus_step import H_and_area
from actual_integrable_bent_cylinder_torus_step import points,unique_rows,distances,period_record,report
from finite_cylindrical_world_cones import spectrum
from protect_tensor_peaks_and_move_actual_marked_periods import DEN,curve
from affine_conformal_rows import Periods


def sym(T,D):
    q=D@T.swapaxes(-1,-2)
    return q+q.swapaxes(-1,-2)


def site(A,t,q,md):
    _,T,n,N=A.query(t,q);_,D=support(n,N,md)
    return T,D


def principal(A,t,q,md):
    _,T,n,N=A.query(t,q)
    l=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
    E=l@T;W=-(l@N)@E.swapaxes(-1,-2)
    k,V=np.linalg.eigh(.5*(W+W.swapaxes(-1,-2)))
    a=md[:,1:].astype(float);a/=np.linalg.norm(a,axis=1)[:,None]
    p=V.swapaxes(-1,-2)@E@a.T;z=n@a.T;d=md[:,0]
    C=np.einsum('pm,pim,pjm->pijm',z**(d[None,:]-2),p,p)-np.eye(2)[None,:,:,None]*(z**d[None,:]/d)[:,None,None]
    return k,C


def modes_at(S0,St,c0,ct,eps,count):
    T0,D0=S0;T,D=St
    z0=D0@c0;zt=D@ct;G0=T0@T0.swapaxes(-1,-2);G=T@T.swapaxes(-1,-2)
    W0=T0+z0;Wt=T+zt
    dev=[(1-eps)*(W0@W0.swapaxes(-1,-2))-G-sym(T,zt),
         Wt@Wt.swapaxes(-1,-2)-(1+eps)*(G0+sym(T0,z0))]
    L=np.linalg.inv(np.linalg.cholesky(G0))
    eig=[];vec=[]
    for d in dev:
        e,V=np.linalg.eigh(L@d@L.swapaxes(-1,-2))
        eig.append(e[:,1]);vec.append(np.einsum('pi,pij->pj',V[:,:,1],L))
    e=np.stack(eig,axis=1);p,k=np.unravel_index(np.argsort(e.ravel())[-count:],e.shape);v=np.stack(vec,axis=1)[p,k]
    def rows(S,Q):
        return 2*np.einsum('pi,piam,pa->pm',v,Q[p],np.einsum('pi,pia->pa',v,S))
    d0=np.where(k[:,None]==0,(1-eps)*rows(W0[p],D0),-(1+eps)*rows(T0[p],D0))
    dt=np.where(k[:,None]==0,-rows(T[p],D),rows(Wt[p],D))
    return e[p,k],d0,dt


class Cuts:
    def __init__(self,n,m):self.n=n;self.m=m;self.row=[];self.col=[];self.val=[];self.b=[]
    def add(self,parts,b):
        n=len(b);r=len(self.b)+np.arange(n)
        for j,a in parts:
            i,k=np.nonzero(a);self.row.extend(r[i]);self.col.extend(self.m*j+k);self.val.extend(a[i,k])
        self.b.extend(b)
    def solve(self):
        d=csr_matrix((self.val,(self.row,self.col)),shape=(len(self.b),self.n*self.m))
        bounds=[(-(.015 if j in (0,self.n-1) else .042),(.015 if j in (0,self.n-1) else .042)) for j in range(self.n) for _ in range(self.m)]
        return linprog(np.zeros(self.n*self.m),A_ub=d,b_ub=self.b,bounds=bounds,method='highs')


def fit(A,clock,md,q,gq,hq,hg,motion):
    sites=[site(A,t,q,md) for t in clock];shape=[principal(A,t,gq,md) for t in clock]
    H0=None;rows=[]
    v=np.arange(10)*np.pi/10;u=np.column_stack((np.cos(v),np.sin(v)))
    for t in clock:
        T,D=site(A,t,hq,md);H,raw,J=H_and_area(T,hg,u,D)
        rows.append((raw,J))
    ref=rows[0][0];cap=max(abs(a[:-1]-ref[:-1]).max() for a,b in rows);m=len(md);n=len(clock)
    base=max(spectrum(T,sites[0][0]@sites[0][0].swapaxes(-1,-2))[0].max() for T,_ in sites)
    best=np.zeros((n,m));lo=max(0.,base-.22);hi=base;history=[]
    for step in range(6):
        eps=.5*(hi+lo);bank=Cuts(n,m)
        for j,(v,J) in enumerate(rows):
            if not j:continue
            delta=v[:-1]-ref[:-1];cut=cap if clock[j]!=A.ts[328] else min(cap,abs(delta).max()*.997)
            bank.add([(j,np.vstack((J[:-1],-J[:-1]))),(0,np.vstack((-rows[0][1][:-1],rows[0][1][:-1])))],np.r_[cut-delta,cut+delta]+2e-6)
            rel=np.exp(v[-1]-ref[-1]);c=rel*J[-1];c0=rows[0][1][-1]
            tol=max(.0005,abs(rel-1.)+.00015)
            bank.add([(j,np.stack((c,-c))),(0,np.stack((-c0,c0)))],np.array([tol-(rel-1),tol+(rel-1)]))
        cur=best.copy();feasible=False;violation=None
        for it in range(18):
            top=0.
            for j in range(n):
                z,R=curvature(*shape[j],cur[j],A.r,25)
                top=max(top,z.max()-1.)
                if z.max()>1+2e-8 or it==0:bank.add([(j,R)],1.-z+R@cur[j])
                if not j:continue
                v,d0,d=modes_at(sites[0],sites[j],cur[0],cur[j],eps,28)
                top=max(top,v.max())
                if v.max()>2e-8 or it==0:
                    bank.add([(0,d0),(j,d)],d0@cur[0]+d@cur[j]-v)
            for gap,d0,d1 in (motion.cuts(cur[0],cur[-1],.3*float(A.D)) if motion is not None else ()):
                top=max(top,gap)
                if gap>2e-8 or it==0:
                    bank.add([(0,d0[None,:]),(n-1,d1[None,:])],np.array([d0@cur[0]+d1@cur[-1]-gap]))
            violation=float(top)
            if it and top<=2e-7:feasible=True;break
            lp=bank.solve()
            if not lp.success:break
            cur=lp.x.reshape(n,m)
        if feasible:best=cur;hi=eps
        else:lo=eps
        history.append([eps,feasible,it+1,violation,len(bank.b)])
    return np.rint(DEN*best).astype(np.int64),history,float(base)


def price(A,times,q,md,bank,clock,gains):
    T0,D0=site(A,0.,q,md);first=D0@(bank[0]/DEN)
    targets=[]
    for g in gains:
        Y=T0+g*first;targets.append(Y@Y.swapaxes(-1,-2))
    peaks=np.zeros((len(gains),2));at=np.zeros((len(gains),2,3))
    for t in times:
        if t==0:continue
        T,D=site(A,t,q,md);w=D@curve(bank,t,clock)
        for i,h in enumerate(gains):
            a=spectrum(T+h*w,targets[i])[0];p=a.argmax(axis=0);val=a[p,np.arange(2)]
            for j in (0,1):
                if val[j]>peaks[i,j]:peaks[i,j]=val[j];at[i,j]=[t,*q[p[j]]]
    return peaks,at


def main(fitter=fit,parent_builder=Parent):
    ctx.prec=176;o=Path('world');o.mkdir(exist_ok=True);A=parent_builder(Path('previous'))
    md=modes()[::3];q=unique_rows(np.vstack((points((33,37),.397),A.B.qh[::16])))
    if hasattr(A,'extra_q'):q=unique_rows(np.vstack((q,A.extra_q)))
    gq=unique_rows(np.vstack((points((43,49),.581),A.B.g['BG'].x[::4],[[.22961830252913165,.5311241889233471]])))
    hg=(29,33);hq=points(hg);clock=np.unique(np.r_[A.ts[::13],A.ts[[0,1,2,3,139,140,144,164,191,193,195,227,229,230,327,328,-1]],(np.arange(13)+.39)/13])
    if hasattr(A,'extra_t'):clock=np.unique(np.r_[clock,A.extra_t])
    evidence=None
    try:motion=Motion(A,md)
    except ArithmeticError as err:
        evidence=str(err)
        print('directed endpoint unavailable; retain original signed motion bounds with both endpoint losses',evidence,flush=True)
        motion=None
    ticks,trace,base=fitter(A,clock,md,q,gq,hq,hg,motion)
    np.savez_compressed(o/'shared_initial_and_later_odd_support_controls_on_the_actual_torus.npz',clock=clock,ticks=ticks,denominator=DEN,modes=md)
    gains=getattr(A,'gains',[0.,1.,.5,.25,.125,.0625]);L0=endpoint_loss(ticks[0],md);L1=endpoint_loss(ticks[-1],md)
    signed=[[str((arb(v).lower()-h*(L0+L1)/A.D).lower()) for v in A.signed] for h in gains]
    # The Hausdorff triangle inequality survives any best initial or terminal rigid motion.
    image=[str((arb(A.image).lower()-h*(L0+L1)).lower()) for h in gains]
    caps=[(A.D+2*h*L0).upper() for h in gains]
    robust_signed=[[str(((arb(v).lower()*A.D-h*(L0+L1))/cap).lower()) for v in A.signed] for h,cap in zip(gains,caps)]
    direct=[motion.exact(ticks[0],ticks[-1],h,cap) for h,cap in zip(gains,caps)] if motion is not None else [['0','0'] for _ in gains]
    robust_signed=[[str(max(arb(a).lower(),arb(b).lower())) for a,b in zip(old,new)] for old,new in zip(robust_signed,direct)]
    wt=np.unique(np.r_[clock,A.ts[::5],(np.arange(37)+.517)/37])
    work,wa=price(A,wt,q,md,ticks,clock,gains)
    ids=[0]+[i for i in range(1,len(gains)) if work[i].max()<work[0].max()-1e-8 and min(map(arb,robust_signed[i]))>arb(3)/10 and arb(image[i])>0]
    hh=(43,49);xy=points(hh);ht=np.unique(np.r_[A.ts[::2],clock,(np.arange(31)+.67)/31]);H=[];area=[]
    for t in ht:
        T,D=site(A,t,xy,md);d=D@curve(ticks,t,clock)
        per=[Periods((T+gains[i]*d).reshape(*hh,2,3)) for i in ids]
        H.append([a.H for a in per]);area.append([float(a.density.mean()) for a in per])
    H=np.asarray(H);area=np.asarray(area);harm={}
    for j,i in enumerate(ids):
        h=H[:,j];harm[i]=[float(distances(h,h[0]).max()),*period_record(h,ht,A.ts),float(abs(np.log(area[:,j]/area[0,j])).max())]
    heldids=[0]+sorted([i for i in ids if i and harm[i][0]<=harm[0][0]+2e-7],key=lambda i:work[i].max())[:2]
    qq=unique_rows(np.vstack((A.B.qh,gq,points((57,61),.797),wa.reshape(-1,3)[:,1:])))
    tt=np.unique(np.r_[A.ts,clock,(np.arange(73)+.611)/73])
    held,at=price(A,tt,qq,md,ticks,clock,[gains[i] for i in heldids]);geo={}
    for j,i in enumerate(heldids):
        if not i or held[j].max()>=held[0].max()-1e-8:continue
        top=0.;where=None
        for t in np.unique(np.r_[tt,[.0004380943670345601]]):
            v=curvature(*principal(A,t,qq,md),gains[i]*curve(ticks,t,clock),float(np.nextafter(float((caps[i]/10).upper()),np.inf)),1)[0]
            if v[0]>top:top=float(v[0]);where=float(t)
            if top>=1:break
        geo[i]=[top,where]
    eligible=[j for j,i in enumerate(heldids) if i in geo and geo[i][0]<1]
    selected=heldids[min(eligible,key=lambda j:held[j].max())] if eligible else 0
    rec=dict(parent=A.B.bound,prior_support_gain=A.h,frozen_metric='each candidate own single actual initial embedding',
       diameter_condition='odd support through a regular embedded branch leaves the diameter exactly unchanged',
       baseraw=base,cone_fit=trace,initial_support_loss=str(L0),terminal_support_loss=str(L1),
       initial_diameter_bound_if_embedded=str(A.D),unconditional_diameter_caps=list(map(str,caps)),unconditional_signed=robust_signed,direct_material_signed=direct,directed_endpoint_hulls=motion.hulls if motion is not None else [],endpoint_chart_check=evidence,signed_if_embedded=signed,image=image,gains=gains,work=work.tolist(),held_ids=heldids,held=held.tolist(),
       locations=at.tolist(),harmonic_area=harm,geometry=geo,held_grid=[len(tt),len(qq)],selected=selected)
    report(o,'simultaneous_physical_first_and_later_odd_supports_against_their_single_realized_initial_metric.json',rec)
    print('joint physical initial and return odd support verdict',selected,trace,held.tolist(),harm,geo,flush=True)

if __name__=='__main__':main()
