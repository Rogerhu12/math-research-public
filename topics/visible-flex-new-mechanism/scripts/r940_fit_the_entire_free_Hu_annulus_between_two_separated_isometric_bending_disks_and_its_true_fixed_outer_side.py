"""Fit all annular world coordinates, while the protected disks certify both macro distances."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack

import r940_replace_the_incompatible_initial_and_terminal_hu_cores_by_bending_one_complete_material_disk_with_its_true_waist as bend
import r940_certify_one_whole_isometric_hu_bending_disk_with_both_macro_distances_and_all_core_and_hard_rolling_contacts as exact

old=bend.old
core,shared,broad,net=old.core,old.shared,old.broad,old.net
a,b,lam,mu=map(float,(exact.A,exact.B,exact.LAM,exact.MU))
NA=12
NR=3
K=NA*NR


def step(t):return t**3*(10+t*(-15+6*t))


def disk(mat,t,frame):
    s=step(float(np.clip(2*t,0.,1.)));u=step(float(np.clip(2*t-1.,0.,1.)))
    k=float(exact.K)*(1-u);h=.315+.585*s
    X=lam*mat[:,:,0];Y=mu*mat[:,:,1];v=k*X[0];cs,sn=np.cos(v),np.sin(v)
    z=np.zeros((*X.shape,3));z[:,:,1]=Y
    z[0,:,0]=X[0]*np.sinc(v/np.pi)
    z[0,:,2]=h+.5*k*X[0]**2*np.sinc(v/(2*np.pi))**2
    z[1:,:,0]=cs*X[1:];z[1:,:,2]=sn*X[1:]
    for i,(j,l) in enumerate(((1,1),(1,2),(2,2)),3):
        z[i,:,0]-=k*sn*X[j]*X[l];z[i,:,2]+=k*cs*X[j]*X[l]
    return z@frame.T


def product(f,g):
    out=f*g[0]+g*f[0];out[0]=f[0]*g[0]
    for i,(j,l) in enumerate(((1,1),(1,2),(2,2)),3):out[i]+=f[j]*g[l]+f[l]*g[j]
    return out


def scalar_times(f,z):
    yy=z*f[0,None,:,None]
    for j in (1,2):yy[j]+=f[j,:,None]*z[0]
    for i,(j,k) in enumerate(((1,1),(1,2),(2,2)),3):
        yy[i]+=f[i,:,None]*z[0]+f[j,:,None]*z[k]+f[k,:,None]*z[j]
    return yy


def fields(rad,angle):
    n=len(rad);d=(rad-a)/(b-a);p=np.clip(d,0.,1.);one=np.zeros((6,n));one[0]=1.
    W=np.zeros_like(one);W[0],W[1],W[3]=broad.cutoff(rad,a,b)
    outer=product(one-W,one-W);inner=product(W,W);mix=2*product(W,one-W)
    rb=np.array([(1-p)**2,2*p*(1-p),p**2])
    rb1=np.array([-2+2*p,2-4*p,2*p])/(b-a)
    rb2=np.broadcast_to(np.array([2.,-4.,2.])[:,None]/(b-a)**2,rb.shape)
    bank=[]
    for j in range(NR):
        for l in range(NA):
            x=(NA*angle/(2*np.pi)-l+NA/2)%NA-NA/2
            d=np.abs(x);inside=d<1;edge=(d>=1)&(d<2)
            B=np.where(inside,(4-6*d*d+3*d**3)/6,np.where(edge,(2-d)**3/6,0.))
            Bu=np.sign(x)*np.where(inside,(-12*d+9*d*d)/6,np.where(edge,-(2-d)**2/2,0.))*NA/(2*np.pi)
            Buu=np.where(inside,-2+3*d,np.where(edge,2-d,0.))*(NA/(2*np.pi))**2
            z=np.stack((rb[j]*B,rb1[j]*B,rb[j]*Bu,rb2[j]*B,rb1[j]*Bu,rb[j]*Buu))
            bank.append(product(mix,z))
    H=np.stack(bank,axis=2)
    if np.max(abs(H.sum(axis=2)-mix))>2.e-10 or min(H[0].min(),inner[0].min(),outer[0].min())< -1.e-13:raise ArithmeticError('quadratic annular partition failed')
    return outer,inner,H


def clock(t,knots):
    r=np.zeros(len(knots));k=int(np.clip(np.searchsorted(knots,t)-1,0,len(knots)-2))
    r[k+1]=(t-knots[k])/(knots[k+1]-knots[k]);r[k]=1-r[k+1]
    return r


def tangent(z):return z[1:3].transpose(1,0,2)


def whiten(G):
    w,V=np.linalg.eigh(G)
    return (V*(1/np.sqrt(np.maximum(1.e-14,w)))[:,None,:])@V.swapaxes(1,2)


def best(v,k):return np.argsort(v,kind='stable')[-min(k,len(v)):]


def bank(z,ref,H,time,r,project):
    T=tangent(z);T0=tangent(ref);G=T@T.swapaxes(1,2);G0=T0@T0.swapaxes(1,2)
    N=old.normalize(np.cross(T[:,0],T[:,1]));D=np.linalg.pinv(G)@T
    L0=whiten(G0);L=whiten(G);II=np.einsum('ipd,pd->pi',z[3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    A=[];data=[];kinds=[];peak=[0.,0.,0.,0.]
    def append(R,X,tag,J0=None):
        if project:
            M=R[:,None,:,:]*time[None,:,None,None]
            if J0 is not None:M[:,0]+=J0
            A.append(csr_matrix(M.reshape(len(R),-1)));data.extend(X);kinds.extend([tag]*len(X))
        peak[tag]=max(peak[tag],float(max(X,default=0.)))
    def deriv(i,v,T):
        w=np.einsum('pj,jpk->pk',v,H[1:3,i]);u=np.einsum('pi,pia->pa',v,T[i])
        return 2*w[:,:,None]*u[:,None,:]
    def eigen(W,B):
        w,V=np.linalg.eigh(W@B@W.swapaxes(1,2));return w,W.swapaxes(1,2)@V
    e,U=eigen(L0,G)
    for k,sg in ((0,-1),(1,1)):
        val=sg*(e[:,k]-1);ix=best(val,26);v=U[ix,:,k]
        append(sg*deriv(ix,v,T),val[ix],0,-sg*e[ix,k,None,None]*deriv(ix,v,T0))
    e,U=eigen(L,II)
    for k,sg in ((0,-1),(1,1)):
        val=sg*r*e[:,k];ix=best(val,35);v=U[ix,:,k];v2=np.c_[v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2]
        acc=np.einsum('pi,ipd->pd',v2,z[3:,ix])
        tang=np.einsum('pia,pa->pi',D[ix],acc)
        dw=np.einsum('pi,ipk->pk',v2,H[3:,ix])-np.einsum('pi,ipk->pk',tang,H[1:3,ix])
        B=dw[:,:,None]*N[ix,None,:]-e[ix,k,None,None]*deriv(ix,v,T)
        append(sg*r*B,val[ix],1)
    pair,hard=old.edges(z[0],z,r);n=len(T);points=np.r_[z[0],-z[0],hard,-hard]
    p,q=pair.T;delta=points[q]-points[p];sd=np.sum(delta*delta,axis=1)
    active=sd>1.e-15;p,q,delta,sd=p[active],q[active],delta[active],sd[active]
    dot=np.einsum('ij,ij->i',N[p],delta);ratio=2*r*dot/sd
    for hard_side in (False,True):
        subset=np.flatnonzero((q>=2*n)==hard_side)
        ix=subset[best(abs(ratio[subset]),45)];i,j,d,s=p[ix],q[ix],delta[ix],sd[ix];val=ratio[ix]
        # A field is a scalar basis times an arbitrary actual Cartesian vector.
        jump=-H[0,i].copy();normal=N[i]
        if not hard_side:jump+=np.where(j<n,1.,-1.)[:,None]*H[0,j%n]
        tang=np.einsum('pka,pa->pk',D[i],d)
        moving=jump-np.einsum('pi,ipk->pk',tang,H[1:3,i])
        J=2*r*moving[:,:,None]*normal[:,None,:]/s[:,None,None]-2*val[:,None,None]*jump[:,:,None]*d[:,None,:]/s[:,None,None]
        append(np.sign(val)[:,None,None]*J,abs(val),3 if hard_side else 2)
        if hard_side:
            nom=np.sign(points[j,2]);dot=d[:,2]*nom;v=2*r*dot/s
            nx=np.c_[np.zeros(len(j)),np.zeros(len(j)),nom];J=2*r*jump[:,:,None]*nx[:,None,:]/s[:,None,None]-2*v[:,None,None]*jump[:,:,None]*d[:,None,:]/s[:,None,None]
            append(np.sign(v)[:,None,None]*J,abs(v),3)
    if not project:return np.asarray(peak)
    return vstack(A),np.array(data),np.array(kinds),np.asarray(peak)


def restore(c,folder,make,rad,m):
    native,orbit,disks,_=core.restore(c,folder,make)
    oldsel=json.loads(next(folder.rglob('changed-hu-caps-from-the-opposite-label-chord-and-moving-entire-core.json')).read_text())
    poses=json.loads(next(folder.rglob('full-rigid-hu-core-and-independent-annular-displacement-after-the-two-real-opposite-feet.json')).read_text())
    bent=json.loads(next(folder.rglob('bending-one-whole-common-material-disk-through-a-changed-initial-hu-sphere.json')).read_text())
    allrows=[(model,row) for model in bent['models'] for row in model['independent'] if row['sections'] and row['sections'][-1]['t']==1.]
    if len(allrows)!=9:raise ArithmeticError('the complete nine independent real bending-disk fields are required')
    def merit(pair):
        rows=pair[1]['sections'];p=core.plane.parent_law.peaks(rows)
        return 2*np.log1p(p['focal'])+np.log1p(p['ordinary'])+np.log1p(p['gram'])+.7*np.log1p(p['rim'])
    selected,win=min(allrows,key=merit);bench=next(q for q in poses['fits'] if q['choice']==bent['parent_choice'])
    base0=native(rad,m,179,0.);parent=oldsel['choices'][bent['parent_choice']]
    mat=core.avg.repair.cartesian(rad,m);W=np.repeat(np.array(broad.cutoff(rad,*selected['radii'])),m,axis=1);frame=np.array(bent['frame'])
    def base(t):
        orig=base0 if t==0. else native(rad,m,179,t)
        z=broad.transport(orig,base0,rad,m,t,parent)
        p=bent['parent_gain']*bend.clock(t,np.array(poses['knots']),np.array(bench['coefficients']))
        z=old.apply(z,rad,m,parent['radii'],p)
        q=bend.clock(t,np.array(bent['knots']),np.asarray(win['coefficients']))
        return bend.blend(z,mat,W,q,frame)
    return base,frame,int(abs(orbit[0])),dict(radii=selected['radii'],gain=win['gain'],controls=win['coefficients'])


def run(c,folder,make,geometry,saved):
    cert=exact.proof();_,_,disks,_=core.restore(c,folder,make)
    raw=json.loads(next(folder.rglob('changed-hu-caps-from-the-opposite-label-chord-and-moving-entire-core.json')).read_text())
    rad=np.unique(np.r_[np.linspace(.003,1.058,69),np.linspace(a,b,48),saved,core.reg.rad,
                        np.asarray(c['Plate'].SPANS).ravel(),[v['radius'] for v in disks],raw['witness']['radii'],
                        np.asarray([s['radii'] for s in raw['choices']]).ravel(),[.48,.965,.68,1.025,.79]])
    rad=rad[(rad>.001)&(rad<1.0599)];m=192;N=len(rad)*m
    mat=core.avg.repair.cartesian(rad,m);r=np.repeat(rad,m);ang=np.tile(np.arange(m)*2*np.pi/m,len(rad))
    P,Q,H=fields(r,ang);orig,frame,S,kept=restore(c,folder,make,rad,m)
    knots=np.unique(np.rint(3*S*np.linspace(0,1,5)).astype(int))/(3*S)
    times=np.unique(np.r_[knots,np.rint(3*S*(knots[1:]+knots[:-1])/2).astype(int)/(3*S)])
    cache={};path=c['out']/'annular-Bernstein-world-between-the-two-rigidly-certified-macro-Hu-disks.json'
    def base(t):
        t=float(t)
        if t not in cache:
            oldworld=orig(t);inside=disk(mat,t,frame)
            cache[t]=(scalar_times(P,oldworld)+scalar_times(Q,inside),.5*(oldworld[0]+inside[0]))
        return cache[t]
    co=np.zeros((len(knots),K,3));chosen=[]
    for ir in np.linspace(a,b,NR):
        j=int(np.argmin(abs(rad-ir)));chosen.extend((j*m+np.arange(NA)*m//NA).tolist())
    for i,t in enumerate(knots):co[i]=base(t)[1][chosen]
    co[0]*=np.minimum(1.,1.33/np.maximum(1.e-16,np.linalg.norm(co[0],axis=1)))[:,None]
    result=dict(certificate=cert,retained=kept,knots=knots.tolist(),frame=frame.tolist(),
                initial_controls=co.tolist(),accepted=[],proposals=[],independent=[])
    core.reg.save(path,result)
    radius=float(exact.R)
    ir=np.unique(np.r_[np.linspace(0,len(rad)-1,25).astype(int),np.searchsorted(rad,[a,b]),np.flatnonzero((rad>a)&(rad<b))[::3]])
    def sample(turn,na):
        inds=(ir[:,None]*m+(np.arange(na)*(m//na)+turn)%m).ravel()
        return np.unique(inds)
    def world(t,C,idx):
        return base(t)[0][:,idx,:]+np.einsum('ipk,kd->ipd',H[:,idx,:],np.einsum('t,tkd->kd',clock(t,knots),C))
    def price(C,idx,work):
        ref=world(0.,C,idx);outs=[bank(world(t,C,idx),ref,H[:,idx],clock(t,knots),radius,work) for t in times]
        return outs
    def scores(values):
        p=np.max(values,axis=0);a=np.log1p(p)
        return 2.1*a[1]+1.1*a[2]+a[3]+1.5*a[0],p
    for turn in range(10):
        idx=sample(turn,24 if turn<4 else 32);held=np.unique(np.r_[idx,sample(turn+3,32)])
        rows=price(co,idx,True);A=vstack([x[0] for x in rows]);values=np.concatenate([x[1] for x in rows]);kinds=np.concatenate([x[2] for x in rows])
        pk=np.max([x[3] for x in rows],axis=0);scale=np.maximum(pk,1.)
        Svar=csr_matrix((-scale[kinds],(np.arange(len(kinds)),kinds)),shape=(len(kinds),4))
        trust=(.085 if turn<4 else .048)
        stepcap=np.full(co.shape,trust)
        # Every initial cubic control is independently kept inside the proven
        # centered ball; positivity of the annular partition holds in space.
        room=np.maximum(0.,1.343-np.linalg.norm(co[0],axis=1))/np.sqrt(3)
        stepcap[0]=np.minimum(trust,room[:,None])
        cost=np.r_[np.zeros(co.size),[1.5,2.1,1.1,1.]]
        sol=linprog(cost,A_ub=hstack((A,Svar)),b_ub=np.array([.04,.965,.965,.965])[kinds]-values,
                    bounds=[(-v,v) for v in stepcap.ravel()]+[(0.,None)]*4,method='highs')
        if not sol.success:raise ArithmeticError(sol.message)
        direction=sol.x[:-4].reshape(co.shape);sc,baseline=scores(price(co,held,False))
        tests=[]
        for g in (.08,.19,.38,.66,1.):
            trial=co+g*direction;ss,pe=scores(price(trial,held,False))
            tests.append(dict(gain=g,score=ss,peaks=pe.tolist(),controls=trial.tolist()))
        result['proposals'].append(dict(step=turn,parent=sc,parent_peaks=baseline.tolist(),tested=tests));bestrow=min(tests,key=lambda x:x['score'])
        if bestrow['score']<sc-1.e-6:
            co=np.array(bestrow['controls']);result['accepted'].append(dict(step=turn,**bestrow))
        result['controls']=co.tolist();core.reg.save(path,result)
        print('REAL SOFT ANNULUS WITH BOTH MACRO WITNESSES LOCKED',turn,sc,bestrow['score'],bestrow['peaks'],flush=True)
    idx=np.arange(N);tf=np.unique(np.rint(3*S*np.r_[times,np.linspace(0,1,21)]).astype(int))/(3*S)
    for tag,sel in [('initial-bezier',np.array(result['initial_controls'])),('attained-bezier',co)]:
        emit=dict(name=tag,sections=[]);result['independent'].append(emit);ref=world(0.,sel,idx)
        hard=shared.marks(ref[0,:1],ref[0,:1])[0][1:-32];g=net.network(ref,rad,m,a,hard)
        for t in tf:
            y=world(t,sel,idx);row=core.plane.parent_law.ang.aligned.inspect(y,ref,rad,m,c['flag'],radius,t==1.)
            row['t']=float(t);row['max_initial_control_norm']=float(np.max(np.linalg.norm(sel[0],axis=1)))
            if t==1.:
                stats=net.solve(g,y,44);z=stats['certificate']
                row['free_transition_vertex_energy']=[z['lower'],z['upper'],stats['heuristic_upper']]
            emit['sections'].append(row);core.reg.save(path,result)
        print('COMPLETE INDEPENDENT HU SPHERE WITH ANALYTIC OPEN DISKS AND TWO MACRO DISTANCES',tag,
              core.plane.parent_law.peaks(emit['sections']),'INITIAL',core.plane.parent_law.peaks(emit['sections'][:1]),
              'FREE ANNULUS',emit['sections'][-1]['free_transition_vertex_energy'],flush=True)


if __name__=='__main__':
    folder=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return core.plane.parent_law.ang.aligned.disks.actual.run(c,folder,continuation=run)
    core.plane.parent_law.ang.aligned.disks.actual.world.main(sys.argv[1:-1],experiment=start)
