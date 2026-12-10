"""Move the initial embedding and its actual induced metric in the same finite cones as the movie."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack
from affine_gauss_measure import audit as curvature_audit,source as curvature_source,values as curvature_values,spans as curvature_spans
from coupled_affine_and_local_physical_cones import (
    restore,actual_matrix,columns,groups,period_loads,MATS,bound_rows)
from mixed_affine_displacement_metric_cones import factors,physical_jets
from protect_tensor_peaks_and_move_actual_marked_periods import (
    curve,DEN,jets,terminal_budget,distances)
from actual_integrable_bent_cylinder_torus_step import points,unique_rows,sample_disks,period_record,report
from finite_cylindrical_world_cones import spectrum,shape
from affine_conformal_rows import Periods
from true_scale_gram_windows import intervals,window_peak


def actual_parent(p,run):
    B,data,prev,radius,check=restore(p,expected_run=run)
    rec=json.loads((p/'physical_affine_and_local_displacement_fields_fitted_together_on_the_fixed_first_metric.json').read_text())
    ar=np.load(p/'integrable_affine_and_dual_displacement_controls_for_the_actual_first_metric.npz')
    i=rec['chosen'];gain=rec['gains'][i]
    if (rec['actual_parent']['run']!=48497379316 or rec['incoming_world']!=prev['selected']
            or int(ar['incoming'])!=prev['selected'] or (i and i not in rec['physically_eligible'])
            or ar['world'][0].any() or ar['matrix'][0].any() or int(ar['denominator'])!=DEN):
        raise ArithmeticError('accepted affine and local field identity')
    old=B.jets;oldadd=B.added_tangents
    if i:
        def build(t,q):
            P=actual_matrix(gain*curve(ar['matrix'],t,ar['clock']))
            D=jets(q,ar['centers'],float(ar['radius']))@(gain*curve(ar['world'],t,ar['clock']))
            return D,P
        def full(t,q):
            D,P=build(t,q)
            return physical_jets(old(t,q),D,P)
        def addition(t,q):
            D,P=build(t,q)
            return physical_jets(oldadd(t,q),D[:,1:3],P)
        B.jets=full;B.added_tangents=addition
    cap=arb(rec['immutable_diameter'])
    B.endpoint=dict(B.endpoint,signed=[str((arb(a).lower()*cap.lower()/B.cap).lower()) for a in rec['signed'][i]],image=rec['image'][i])
    k=bound_rows(ar['matrix'][-1]).upper()*gain
    radius=(1+k).sqrt()*radius+gain*terminal_budget(ar['world'][-1],ar['centers'],float(ar['radius']))/(1-k).sqrt()
    return B,data,rec,radius.upper(),check


def features(a):
    return np.einsum('...i,kij,...j->...k',a,MATS,a)


def geometry_planes(Y,fun,r,count):
    score,(_,normal,_,v,_,chord,l2,_)=shape(Y,fun,r)
    p,k=np.unravel_index(np.argsort(score.ravel())[-count:],score.shape)
    sg=k%2
    a=np.einsum('pi,pij->pj',v[p,:,sg],Y[p,1:3])
    mask=k>=2
    a[mask]=chord[p[mask],sg[mask]]/np.sqrt(l2[p[mask],sg[mask]])[:,None]
    h=score[p,k]
    # The tangent upper bound for (n P^{-1} n)^(-1/2) at identity is (1+n P n)/2.
    return .5*h[:,None]*features(normal[p])-features(a),np.maximum(.99975,h+1e-8)-h


def hdata(Y,hg):
    n=len(Y);blank=np.empty((n,6,0));axes=np.tile(np.eye(3),(6,1))
    H,A,flat=period_loads(Y,columns(Y,blank),axes,hg)
    return H,groups(flat,0)[:3]


def ray_energies(T,P):
    U=T@P
    return U@T.swapaxes(-1,-2)


def both_rays(T0,T,c0,c,lim,count):
    H=ray_energies(T0,actual_matrix(c0))
    L=np.linalg.inv(np.linalg.cholesky(H))
    U=L@T
    eig,V=np.linalg.eigh(ray_energies(U,actual_matrix(c)))
    error=np.column_stack((1-eig[:,0],eig[:,1]-1))
    p,k=np.unravel_index(np.argsort(error.ravel())[-count:],error.shape)
    a=np.einsum('pi,pij->pj',V[p,:,k],L[p])
    w0=np.einsum('pi,pij->pj',a,T0[p]);w=np.einsum('pi,pij->pj',a,T[p])
    sign=2*k-1;mult=1+sign*lim
    C0=-sign[:,None]*mult[:,None]*features(w0);C=sign[:,None]*features(w)
    b=-sign*(np.einsum('pi,pi->p',w,w)-mult*np.einsum('pi,pi->p',w0,w0))
    return error.max(),C0,C,b


class LinearWindows:
    def __init__(self,count):
        self.count=count
        self.rows=[];self.cols=[];self.values=[];self.rhs=[];self.penalty=[]
    def add(self,parts,b,soft=False):
        n=len(b);r=np.arange(n)+len(self.rhs)
        for index,a in parts:
            self.rows.extend(np.repeat(r,6));self.cols.extend(np.tile(6*index+np.arange(6),n));self.values.extend(a.ravel())
        self.rhs.extend(b);self.penalty.extend([float(soft)]*n)
    def solve(self,bounds):
        matrix=csr_matrix((self.values,(self.rows,self.cols)),shape=(len(self.rhs),6*self.count))
        if any(self.penalty):
            matrix=hstack((matrix,-csr_matrix(np.asarray(self.penalty)[:,None])),format='csr')
            return linprog(np.r_[np.zeros(6*self.count),1.],A_ub=matrix,b_ub=self.rhs,bounds=bounds+[(0.,None)],method='highs')
        return linprog(np.zeros(6*self.count),A_ub=matrix,b_ub=self.rhs,bounds=bounds,method='highs')


def fit(B,times,q,gq,hq,hg,initial_rows=None,motion=None):
    n=len(times);T=[B.jets(t,q)[:,1:3] for t in times]
    shapes=[geometry_planes(B.jets(t,gq),B.g['fun'],float(B.cap)/10,100) for t in times]
    HJ=[hdata(B.jets(t,hq),hg) for t in times];H0,J0=HJ[0]
    a=np.linspace(0,np.pi,16,endpoint=False)
    x,y=np.cos(a),np.sin(a);dirs=np.column_stack((x*x,2*x*y,y*y))
    def target(H,J):
        e=dirs@H[[0,0,1],[0,1,1]]
        return np.log(e),(dirs@J)/e[:,None]
    eh0,dh0=target(H0,J0)
    harmonic=[target(H,J) for H,J in HJ]
    hcap=max(float(abs(e-eh0).max()) for e,_ in harmonic)
    eye=np.zeros((n,6));base=max(both_rays(T[0],v,eye[0],eye[j],0.,2)[0] for j,v in enumerate(T))
    history=[];best=eye.copy();upper=base;lower=max(0.,base-.17)
    limits=[.059 if motion is not None else (.010 if j in (0,n-1) else .042) for j in range(n)]
    bounds=[(-u,u) for u in limits for _ in range(6)]
    curv=None
    if motion is not None:
        curv=[curvature_values(curvature_source(B.jets(t,hq),hq,float(B.cap)/10),np.eye(3),MATS) for t in times]
    fallback=(base,eye.copy());raw=[];checkpoint=Path('world')/'all_nonzero_affine_world_candidates_before_full_pricing.npz'
    for tune in range(7):
        eps=.5*(lower+upper);bank=LinearWindows(n)
        if initial_rows is None:
            for i,(j,k) in enumerate(((3,4),(3,5),(4,5))):
                a=np.zeros((4,6));a[:,i]=1
                a[:,j]=[-1,-1,1,1];a[:,k]=[-1,1,-1,1]
                bank.add([(0,a)],np.zeros(4))
        else:
            a,rhs=initial_rows
            bank.add([(0,a)],rhs)
        for j,(f,b) in enumerate(shapes):
            bank.add([(j,f)],b)
            if j:
                if curv is not None:
                    a,A=curv[j];b,Q=curv[0];d=a[1:]-b[1:]
                    bank.add([(j,np.vstack((A[1:],-A[1:]))),(0,np.vstack((-Q[1:],Q[1:])))],np.r_[-d,d],soft=True)
                e,J=harmonic[j];d=e-eh0
                local=hcap if times[j]!=B.ts[328] else min(hcap,float(abs(d).max())*.995)
                bank.add([(j,np.vstack((J,-J))),(0,np.vstack((-dh0,dh0)))],np.r_[local-d,local+d]+1e-6)
        chosen=best.copy();feasible=False;score=None
        for it in range(25):
            score=0.
            for j in range(1,n):
                peak,a,b,c=both_rays(T[0],T[j],chosen[0],chosen[j],eps,20)
                score=max(score,peak)
                if peak>eps+1e-6:bank.add([(0,a),(j,b)],c)
            motion_gap=0.
            if motion is not None:
                for gap,f0,f1,b0 in motion.cuts(chosen[0],chosen[-1]):
                    motion_gap=max(motion_gap,gap)
                    if gap>2e-8 or not it:bank.add([(0,f0[None,:]),(n-1,f1[None,:])],np.array([b0]))
            if score<fallback[0]-1e-9 and motion_gap<=5e-6:
                fallback=score,chosen.copy()
            if it and score<=eps+1e-6 and motion_gap<=2e-8:
                feasible=True;break
            lp=bank.solve(bounds)
            if not lp.success:break
            chosen=lp.x[:6*n].reshape(n,6)
            if np.any(chosen):raw.append(np.rint(chosen*DEN).astype(np.int64))
        if raw:
            np.savez_compressed(checkpoint,clock=times,ticks=np.stack(raw),denominator=DEN)
        history.append([eps,score,feasible,it+1,len(bank.rhs)])
        if feasible and score<upper:
            upper=score;best=chosen.copy()
        else:lower=eps
    if upper>=base-1e-9 and fallback[0]<base-1e-9:
        best=fallback[1]
        history.append(['raw physical candidate sent to the unchanged independent gates',fallback[0]])
    return np.rint(best*DEN).astype(np.int64),history,base


def initial_factor(row):
    a,b,c,d,e,f=map(int,row)
    return arb(max(a+abs(d)+abs(e),b+abs(d)+abs(f),c+abs(e)+abs(f)))/DEN


def endpoints(B,ts,ticks,rend,gains,gauge=None):
    signed=[];image=[];caps=[];rho=[]
    for h in gains:
        k0=h*bound_rows(ticks[0]);k1=h*bound_rows(ticks[-1]);e0=k0/(1+(1-k0).sqrt());e1=k1/(1+(1-k1).sqrt())
        cap=((1+h*initial_factor(ticks[0])).sqrt()*B.cap).upper()
        if gauge is not None:cap=gauge.upper(ticks[0],h,cap)
        # Each window is weighted RMS modulo a free translation. Its initial centered radius is <=D0/sqrt(2).
        loss=e0*B.cap/arb(2).sqrt()+e1*rend
        signed.append([str(((arb(a).lower()*B.cap-loss)/cap).lower()) for a in B.endpoint['signed']])
        if getattr(gauge,'motion',None) is not None:
            direct=gauge.motion.certified(ticks[0],ticks[-1],h,cap)
            signed[-1]=[str(max(arb(v).lower(),a.lower())) for v,a in zip(signed[-1],direct)]
        image.append(str((arb(B.endpoint['image']).lower()-e0*B.cap-e1*rend).lower()))
        caps.append(str(cap));rho.append(float(np.nextafter(float((cap/10).upper()),np.inf)))
    return signed,image,caps,rho


def prices(B,times,q,clock,ticks,gains,robust):
    T0=B.jets(0.,q)[:,1:3]
    H=[];I0=[];fixed=B.added_tangents(0.,q)
    for h in gains:
        A,_=factors(actual_matrix(h*curve(ticks,0.,clock)))
        t0=T0@A;H.append(t0@t0.swapaxes(-1,-2))
        if robust:I0.append(intervals((T0-fixed)@A,fixed@A,B.true_scales.ratio(0.)))
    hi=np.zeros((len(gains),2));win=hi.copy();where=np.zeros((len(gains),2,3))
    for t in times:
        if t==0:continue
        base=B.jets(t,q)[:,1:3];pc=curve(ticks,t,clock)
        if robust:add=B.added_tangents(t,q);ratio=B.true_scales.ratio(t)
        for j,h in enumerate(gains):
            A,_=factors(actual_matrix(h*pc));e=spectrum(base@A,H[j])[0]
            for k in (0,1):
                p=int(e[:,k].argmax())
                if e[p,k]>hi[j,k]:hi[j,k]=e[p,k];where[j,k]=[t,*q[p]]
            if robust:
                val,_=window_peak(I0[j],intervals((base-add)@A,add@A,ratio))
                win[j]=np.maximum(win[j],val.max(0))
    return hi,win,where


def main(expected,gauge_class=None):
    ctx.prec=176
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    B,data,old,rend,check=actual_parent(p,expected)
    act=np.asarray(old['worst']).reshape(-1,3)
    q=unique_rows(np.vstack((act[:,1:],points((37,45),.335),data['material_sites'][::8],sample_disks(B.patches,13))))
    gq=unique_rows(np.vstack((points((39,47),.711),B.g['q'][::5],sample_disks(B.patches,21))))
    clock=np.unique(np.r_[B.ts[::12],B.ts[[0,1,2,23,139,140,164,194,227,230,291,327,328,-1]],act[:,0]])
    gauge=gauge_class(B,data,p) if gauge_class is not None else None
    initial_rows=None if gauge is None else gauge.rows(B.jets(0.,unique_rows(np.vstack((q,points((71,79),.473)))))[:,0],features)
    hg=(31,37);ticks,history,work0=fit(B,clock,q,gq,points(hg),hg,initial_rows,getattr(gauge,'motion',None))
    if max(bound_rows(row).upper() for row in ticks)>=arb(1)/5:raise ArithmeticError('affine matrix path lost strict positivity')
    np.savez_compressed(out/'free_initial_and_moving_physical_affine_controls_on_the_accepted_frozen_world.npz',clock=clock,ticks=ticks,denominator=DEN)
    gains=[0.,1.,.5,.25,.125,.0625];signed,image,caps,radii=endpoints(B,clock,ticks,rend,gains,gauge)
    qw=np.unique(np.r_[clock,(np.arange(61)+.581)/61,B.ts[::5]])
    vals,_,_=prices(B,qw,q,clock,ticks,gains,False)
    candidates=[0]+[j for j in range(1,len(gains)) if vals[j].max()<vals[0].max()-1e-8 and min(map(arb,signed[j]))>arb(3)/10 and arb(image[j])>0]
    hg=(45,51);hs=points(hg);ht=np.unique(np.r_[data['period_times'],clock,(np.arange(39)+.293)/39])
    allH=[]
    for t in ht:
        T=B.jets(t,hs)[:,1:3];c=curve(ticks,t,clock)
        allH.append([Periods(((T@factors(actual_matrix(gains[j]*c))[0]).reshape(*hg,2,3))).H for j in candidates])
    allH=np.array(allH);hrec={}
    for k,j in enumerate(candidates):
        mats=allH[:,k];idx=int(np.flatnonzero(ht==B.ts[328])[0])
        hrec[j]=[float(distances(mats,mats[0]).max()),*period_record(mats,ht,B.ts),float(distances(mats[idx:idx+1],mats[0])[0])]
    selected=[j for j in candidates if j==0 or hrec[j][0]<=hrec[0][0]+1e-7]
    chosen=sorted(selected[1:],key=lambda j:vals[j].max())[:2];ids=[0,*chosen]
    hq=unique_rows(np.vstack((q,data['material_sites'],points((53,63),.423))))
    held_time=np.unique(np.r_[data['reference_times'],clock,(np.arange(87)+.257)/87])
    held,wide,contact=prices(B,held_time,hq,clock,ticks,[gains[j] for j in ids],True)
    keep=[k for k,j in enumerate(ids) if j and held[k].max()<held[0].max()-1e-8]
    gq=unique_rows(np.vstack((gq,points((57,63),.519),sample_disks(B.patches,39))))
    gt=np.unique(np.r_[B.ts,ht,(np.arange(81)+.715)/81])
    good=[];geo={}
    for k in keep:
        j=ids[k];maximum=np.zeros(4)
        for t in gt:
            Y=B.jets(t,gq);A,_=factors(actual_matrix(gains[j]*curve(ticks,t,clock)))
            cost=shape(Y@A,B.g['fun'],radii[j])[0].max(0)
            if not np.all(np.isfinite(cost)):raise ArithmeticError('nonfinite physical focal or foot')
            maximum=np.maximum(maximum,cost)
            if maximum.max()>=1:break
        geo[j]={'maxima':maximum.tolist(),'last_time':float(t)}
        if maximum.max()<1:good.append(k)
    pick=ids[min(good,key=lambda k:(wide[k].max(),held[k].max()))] if good else 0
    gaussian={}
    if gauge is not None and getattr(gauge,'motion',None) is not None:
        grid=points((51,55))
        gaussian['six_world_jet_check']=curvature_audit(B.jets(B.ts[328],grid),grid,MATS,float(B.cap)/10)
        gaussian['absolute_peaks_from_own_initial']=curvature_spans(B,ht,grid,clock,ticks,gains,ids,actual_matrix,curve)
    rec=dict(curvature_measure_diagnostics=gaussian,parent=B.bound,prior_selected=old['chosen'],whole_static_metric='actual induced metric of the new initial affine world',
             initial_gauge=([None] if gauge is None else gauge.receipts),support_and_period_cuts=history,scalar_initial_diameter_caps=caps,signed=signed,image=image,work_baseline=work0,
             clock=clock.tolist(),gains=gains,working=vals.tolist(),working_grid=[len(qw),len(q)],periods=hrec,
             held_ids=ids,held=held.tolist(),area_windows=wide.tolist(),contacts=contact.tolist(),held_grid=[len(held_time),len(hq)],
             geometry=geo,geometry_grid=[len(gt),len(gq)],accepted=[ids[k] for k in good],chosen=pick)
    report(out,'jointly_released_initial_and_moving_world_matrices_with_one_actual_initial_metric.json',rec)
    print('coupled physical initial-metric and later affine verdict',rec,flush=True)


if __name__=='__main__':
    binding=json.loads((Path('previous')/'bound_complete_physical_parent.json').read_text())
    main(int(binding['run']))
