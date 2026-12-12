"""Use the attained initial support tensor and independently correct endpoint values and tangent peaks."""
from pathlib import Path
from fractions import Fraction as F
import json
import os
import time
import numpy as np
from flint import ctx
import attained_odd_initial_support as early

old=early.old
RUN=48949314119
HASH='feb66d942183d7c7a414252a3914fd09925afbaab026a7c5b90de542ea01c6cb'
MASK_RUN=48949059150
MASK_HASH='face7b08392cbf2ae50a7f6c5e7e4041f8ad65697f82f190e2860f877427b8bc'
CHOICE=1
OUT='permitted_terminal_tangent_changes_with_the_actual_width_preserving_initial_support_tensor.json'
PAR='complete_late_physical_control_net_after_the_certified_odd_gauss_initial_change.npz'


def read(p):
    data=early.stored.read(p)
    report=json.loads((p/early.OUT).read_text());failed=json.loads((p/early.stored.OUT).read_text())
    if not report['finished'] or report['selected']!=CHOICE or report['source']!=early.RUN or report['zip']!=early.HASH:
        raise ValueError('incorrect certified initial support')
    if not failed['finished'] or failed['selected'] is not None or failed['source']!=early.stored.RUN or len(failed['trials'])!=20:
        raise ValueError('wrong protected-stencil predecessor')
    with np.load(p/early.PAR,allow_pickle=False) as z:
        if int(z['parent'])!=early.RUN or int(z['unit'])!=early.UNIT or not np.array_equal(z['axes'],early.axes):
            raise ValueError('incorrect odd support coefficients')
        a=z['coefficients'][CHOICE].copy();end=F(*map(int,z['first_time']))
    if list(a)!=[0,0,0,0,0,-917504,0,0,0,0] or not report['endpoints'][CHOICE]['valid']:
        raise ValueError('different physically attained initial metric')
    return data,report,a,float(end)


def tangent(K,t,B2,B1,tk,den,nodes,scales,a,end,r):
    if t>=end:
        return np.interp(t,nodes,scales)/old.UNIT*B1.jets(old.source_at(K,t,tk)/den)[:,1:3]
    T,N,DN=early.raw(K,tk,den,scales,nodes,B2,t)
    return T+early.taper(t,end)*np.tensordot(a/early.UNIT,early.modes(N,DN,r),axes=1)


def correction_space(q,sites,nx,ny,Basis):
    # Independent scalar interpolation of true spline values and two derivatives at the active feet.
    V=Basis(q,nx,ny,1);D=Basis(sites,nx,ny,1)
    mesh=np.stack(np.meshgrid(np.arange(nx)/nx,np.arange(ny)/ny,indexing='ij'),axis=-1)
    width=.095;weights=[]
    for j,c in enumerate(np.vstack([q,sites])):
        delta=(mesh-c+.5)%1-.5
        for h in (width,.165):
            w=np.maximum(0.,1-np.sum(delta**2,axis=2)/h**2)**4
            weights.append(w)
            if j>=len(q):weights.extend([w*delta[:,:,i]/h for i in (0,1)])
    weights=np.asarray(weights)
    def sample(VV):
        return np.vstack([V.jets(VV)[:,0],width*D.jets(VV)[:,1:3].reshape(-1,3)])
    A=np.column_stack([sample(np.repeat(v[:,:,None],3,axis=2))[:,0] for v in weights])
    rhs=np.vstack([np.eye(len(q)),np.zeros((2*len(sites),len(q)))])
    X,_,rank,_=np.linalg.lstsq(A,rhs,rcond=1.e-11)
    err=float(np.max(abs(A@X-rhs)))
    return V,np.tensordot(X.T,weights,axes=1),err,rank


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);ctx.prec=190
    data,report,a,end=read(p);K,tk,den,ep,R,cap,guards,cells,nodes,scales,_=data
    r=float(cap/10);site=old.parent.core.parent.points;Basis=old.parent.core.parent.geom.Basis
    nx,ny=K.shape[1:3];peak=np.asarray(report['worst'][CHOICE])[:,1:]
    def B(q,order):return Basis(q,nx,ny,order)
    def initial(q):return tangent(K,0.,B(q,2),None,tk,den,nodes,scales,a,end,r)
    q=np.unique(np.vstack([site((47,53),.423),site((41,43),.713),peak,
                           report['worst'][0][1][1:],data[-1]['worst'][early.CHOICE][1][1:]]),axis=0)
    b=B(q,1);T=initial(q);H=T@T.swapaxes(1,2)
    tK=b.jets(K[-1].astype(float)/den)[:,1:3];Z=np.linalg.solve(np.linalg.cholesky(H),tK);eig=np.linalg.eigvalsh(Z@Z.swapaxes(1,2))
    high=early.stored.distinct(q,eig[:,1],3,[peak[1]]);low=early.stored.distinct(q,-eig[:,0],2,[peak[0]])
    centers=np.array([*high,*low]);fine=np.unique(np.vstack([q,site((39,47),.827)]),axis=0);geo=B(fine,2)
    marks=early.stored.marks(ep,guards);markb,weights,err,rank=correction_space(marks,centers,nx,ny,Basis)
    mesh=np.stack(np.meshgrid(np.arange(nx)/nx,np.arange(ny)/ny,indexing='ij'),axis=-1)
    dist=np.linalg.norm((mesh[None]-centers[:,None,None,:]+.5)%1-.5,axis=-1)
    center=B(centers,1);Hc=initial(centers);L=np.linalg.cholesky(Hc@Hc.swapaxes(1,2))
    nmode=4*len(centers);bank=np.zeros((len(tk),nmode,nx,ny,3),dtype=np.float32)
    for k in np.flatnonzero(tk>.78):
        t=tk[k];P=K[k].astype(float)/den;J=center.jets(P);Z=np.linalg.solve(L,J[:,1:3])
        _,V=np.linalg.eigh(Z@Z.swapaxes(1,2));tau=np.clip((t-.78)/.16,0.,1.);tau=tau*tau*(3.-2*tau)
        eta=np.clip((t-.89)/.11,0.,1.);eta=eta*eta*(3.-2*eta)
        for j in range(len(centers)):
            high_side=j<len(high);axis=old.norm(V[j,:,-1 if high_side else 0]@Z[j])
            field=(-1. if high_side else 1.)*((P-J[j,0])@axis)[:,:,None]*axis
            for i,rad in enumerate((.17,.34)):
                local=tau*np.maximum(0.,1.-(dist[j]/rad)**2)[:,:,None]**3*field
                values=markb.jets(local)[:,0];corr=np.einsum('qxy,qi->xyi',weights,values)
                # A local compensated field and a genuinely free one are available simultaneously.
                bank[k,4*j+2*i]=local-eta*corr
                bank[k,4*j+2*i+1]=local
    # Keep the terminal marks within their measured displacement budget in the first model.
    pos=np.array([markb.jets(v)[:,0] for v in bank[-1]])*scales[-1]/old.UNIT
    pos-=np.mean(pos,axis=1,keepdims=True)
    signs=np.array([[i,j,k] for i in (-1,1) for j in (-1,1) for k in (-1,1)])
    signed_rows=np.einsum('mqj,sj->qsm',pos,signs).reshape(-1,nmode)
    small=float(cap)*.00038
    models=[(.035,small),(.075,small),(.075,4*small),(.095,None)]
    dirs=[];est=[]
    for tr,v in models:
        extra=[] if v is None else [(signed_rows,np.full(len(signed_rows),v))]
        x,y=old.fit(K,tk,den,bank,b,geo,H,nodes,scales,r,tr,extra);dirs.append(x);est.append(y)
    q0=np.unique(np.vstack([q,site((59,61),.213),site((67,71),.748),site((47,53),.351)]),axis=0);b0=B(q0,1)
    T=initial(q0);W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    late=np.unique(np.r_[tk[tk>.76],nodes[nodes>.76],np.linspace(.76,1.,53)])
    def pre(Y):
        m=np.inf;M=-m
        for t in late:
            s=np.interp(t,nodes,scales)/old.UNIT;G=W@(s*b0.jets(old.source_at(Y,t,tk)/den)[:,1:3]);lo,hi=old.contraction.generalized(G)
            m=min(m,lo.min());M=max(M,hi.max())
        return float(max(1-m,M-1))
    parent_peak=pre(K);rows=[];queue=[];firsts=[]
    for j,x in enumerate(dirs):
        disp=np.tensordot(bank,x,axes=(1,0));firsts.append(x.tolist())
        for y in (1.,.5,.25,.125,.0625):
            Y=K+np.rint((den*y)*disp).astype(np.int64)
            changed=np.flatnonzero(np.any(Y!=K,axis=(1,2,3)))
            if (len(changed) and (changed[0]==0 or tk[changed[0]-1]<=end)) or np.max(abs(Y))>=2**53:raise ArithmeticError('overlapping early and late support or lost dyadic precision')
            cost=pre(Y);idx=len(rows);d=dict(direction=j,fraction=y,peak=cost);rows.append(d)
            if cost>=parent_peak-1.e-8:continue
            measure,_,_=early.end_data(Y,den,guards,ep,scales,cap);sg=measure(a)
            image=old.contraction.endpoint_prices(Y,den,ep,guards)(int(scales[-1]))['image'];d.update(signs=sg,image=image)
            if sg['valid'] and image[0]>0:queue.append((cost,idx))
    D=dict(finished=False,source=RUN,sha256=HASH,initial_choice=CHOICE,masked_source=MASK_RUN,masked_sha256=MASK_HASH,
           diameter=ep['D_rational'],radius=report['radius'],centers=centers.tolist(),terminal_value_kernel=[int(rank),err],
           directions=firsts,estimates=est,pre_parent=parent_peak,trial=rows)
    def save():(out/OUT).write_text(json.dumps(D))
    save()
    stop=int(os.environ['BOUR_SCIENCE_START'])+310*60;accepted={}
    if queue:
        cover=old.base.repair.cover;cover.OUT=out;cover.DEN=den;cover.prove(K,ep,[],stop,{},lambda:None)
    for _,i in sorted(queue):
        if time.time()>stop-35*60:break
        row=rows[i];x=dirs[row['direction']];Y=K+np.rint(den*row['fraction']*np.tensordot(bank,x,axes=(1,0))).astype(np.int64)
        test=old.certify(K,Y,den,ep,cap,cells,scales,stop-30*60,out);row['tube']=test;save()
        if test['complete']:
            accepted[i]=Y
            if len(accepted)>=3:break
    if not accepted:
        D.update(finished=True,selected=None);save();print('no accepted initial-support continuation',parent_peak,est,len(queue),[(i,rows[i].get('tube',{}).get('complete')) for _,i in queue],flush=True);return
    qf=np.unique(np.vstack([q0,site((71,73),.687),site((61,67),.541),marks]),axis=0);bf=B(qf,1);b2=B(qf,2)
    T=initial(qf);W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)));nz=np.unique(np.r_[tk,nodes,(tk[:-1]+tk[1:])/2,(np.arange(169)+.541)/169,(np.arange(137)+.327)/137,np.linspace(0.,end,8)])
    worlds={-1:K,**accepted};values={}
    sh=(35,39);qh=site(sh,.489);bh=B(qh,1);b2h=B(qh,2);modes=old.wave.half_lattice(5)
    ht=np.unique(np.r_[tk[::13],1.,(np.arange(19)+.393)/19,end/2])
    for i,Y in worlds.items():
        lo=np.inf;hi=-lo;where=[None,None]
        for t in nz:
            T=tangent(Y,t,b2,bf,tk,den,nodes,scales,a,end,r);m,M=old.contraction.generalized(W@T);j=np.argmin(m);k=np.argmax(M)
            if m[j]<lo:lo=float(m[j]);where[0]=[float(t),*qf[j].tolist()]
            if M[k]>hi:hi=float(M[k]);where[1]=[float(t),*qf[k].tolist()]
        hist=[]
        for t in ht:
            T=tangent(Y,t,b2h,bh,tk,den,nodes,scales,a,end,r);h=old.wave.Section(T.reshape(*sh,2,3),qh,modes)
            if not hist:h0=h;wh=np.linalg.inv(np.linalg.cholesky(h.h.H))
            hist.append([float(t),old.wave.price(h,h0)[0]['unsmoothed'],float(np.log(np.linalg.eigvalsh(wh@h.h.H@wh.T)[-1])),float(h.h.area)])
        values[i]=dict(lower=lo,upper=hi,peak=max(1-lo,hi-1),worst=where,sections=hist)
        print('independent complete registered odd-initial world',i,lo,hi,max(z[1] for z in hist),max(z[2] for z in hist),flush=True)
    ok=[i for i in accepted if values[i]['peak']<values[-1]['peak']-1.e-8]
    pick=min(ok,key=lambda i:values[i]['peak'],default=None)
    if pick is not None:
        np.savez_compressed(out/PAR,source=RUN,sha256=HASH,choice=pick,denominator=den,controls=accepted[pick],times=tk,scales=scales,nodes=nodes,
                            initial_coefficients=a,first_time=np.asarray(report['collar_end'],dtype=np.int64))
        print('unmasked world selected with both true signs and complete tube',pick,rows[pick]['signs'],rows[pick]['image'],flush=True)
    D.update(finished=True,selected=pick,grid=[len(nz),len(qf)],actual=values);save()


if __name__=='__main__':main()
