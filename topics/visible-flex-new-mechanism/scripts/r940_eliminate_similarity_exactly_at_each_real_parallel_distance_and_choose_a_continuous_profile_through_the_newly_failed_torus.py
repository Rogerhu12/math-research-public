"""Eliminate the positive scale analytically after pricing the actual offset world and all signed feet."""
import hashlib,json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from flint import arb,ctx
import the_actual_joint_parallel_coordinates as parent
from actual_after_infeasible_parallel_cones import ID,ZIP
from joint_period_physical_torus_step import points,unique_rows,distances,report
from joint_parallel_singular_support import whiten,principal
from full_normal_chord_prices import chords
from affine_conformal_rows import Periods

DEN=parent.DEN
OUTPUT='eliminated_physical_scale_and_true_offset_branches_through_the_last_rejected_joint_normal_ball_cones.json'
COEFF='returned_actual_offset_and_scale_controls_after_full_signed_foot_elimination.npz'


class Source(parent.Actual):
    def __init__(self,path):
        b=json.loads((path/'bound_complete_physical_parent.json').read_text())
        r=json.loads((path/parent.OUTPUT).read_text())
        if b['run']!=ID or b['sha256']!=ZIP or r['selected']!=0 or r['parent']!=parent.ID:
            raise ArithmeticError('unexpected joint-profile source')
        class Prior:
            def __truediv__(self,k):
                if k=='bound_complete_physical_parent.json':
                    return SimpleNamespace(read_text=lambda:json.dumps({'run':parent.ID,'sha256':parent.ZIP}))
                return path/k
            def __fspath__(self):return str(path)
            def __getattr__(self,k):return getattr(path,k)
        super().__init__(Prior())
        with np.load(path/parent.COEFF) as z:
            if int(z['selected'])!=0 or np.any(z['ticks'][0]) or int(z['denominator'])!=DEN:raise ArithmeticError('old nonzero world')
            self.prev_nodes=z['clock'].copy()
        if self.world!=r['world'] or self.ref.sha!=r['target']:raise ArithmeticError('wrong physical movie')
        self.missed=np.asarray(r['witnesses'][0]);self.old=r


def interval(A,t,d,k):
    L=max(.9,float(k));U=1.11
    if t==1.:
        for a,norm,h,threshold in [(float(z),1/np.sqrt(2),abs(d)/float(A.Dlo),.30000005) for z in A.mark]+[(float(A.image),float(A.D),abs(d),1e-6)]:
            for sign in (-1,1):
                c=a-h-sign*norm;rhs=threshold-sign*norm
                if c>0:L=max(L,rhs/c)
                elif c<0:U=min(U,rhs/c)
                elif rhs>0:return np.inf,-np.inf
    return L,U


def tables(A,times,q,f,ds,guard):
    H=A.ref.at(q);sh=(23,27);hq=points(sh);Ht=A.ref.period(sh)
    S=np.full((2,len(times),len(ds)),np.nan);cost=np.full_like(S,np.inf);hodge=np.zeros_like(S[0])
    price=np.full((*S.shape,5),np.nan)
    for i,t in enumerate(times):
        _,T,_,N=A.frame(t,q);X,U,n,V=A.frame(t,f,False);_,P,_,Q=A.frame(t,hq,False)
        C,E=whiten(T,N,H);ks=np.r_[principal(T,N).ravel(),principal(U,V).ravel()]
        for j,d in enumerate(ds):
            if not t and d:continue
            if (1.-d*ks).min()<=.2:continue
            tangent=C+d*E;G=tangent@tangent.swapaxes(1,2);v=np.linalg.eigvalsh(G);m=float(v[:,0].min());M=float(v[:,1].max())
            k=A.r*float(abs(ks/(1.-d*ks)).max());ball,_=chords(X+d*n,n,A.r);p=max(k,*ball[:2])
            chart=Periods((P+d*Q).reshape(*sh,2,3));hodge[i,j]=distances(chart.H[None],Ht)[0]
            for b,margin in enumerate((guard,.99998)):
                L,W=interval(A,float(t),d,p/margin)
                if t==0:s=1.
                elif W<L:continue
                else:s=np.clip(np.sqrt(2/(m+M)),L,W)
                low=1-s*s*m;high=s*s*M-1.
                S[b,i,j]=s;cost[b,i,j]=max(low,high)
                price[b,i,j]=np.r_[low,high,k/s,ball[:2]/s]
    return S,cost,hodge,price


def path(clock,ds,s,cost,hmix,smooth):
    n,m=cost.shape;idx=np.argmin(abs(ds));E=np.full(m,np.inf);E[idx]=cost[0,idx]
    ph=np.full((n,m),-1,int);pk=np.full(m,np.inf);pk[idx]=E[idx]
    for k in range(1,n):
        diff=(ds[:,None]-ds[None,:])/.011
        travel=smooth*diff**2/max(.018,np.sqrt(clock[k]-clock[k-1]))
        v=np.maximum(pk[:,None],cost[k][None,:])+travel+(.002*E[:,None])+hmix[k][None,:]
        ph[k]=v.argmin(0);j=np.arange(m);E=v[ph[k],j];pk=np.maximum(pk[ph[k]],cost[k])
    j=int(np.argmin(E))
    if not np.isfinite(E[j]):return None
    ids=np.zeros(n,int)
    for k in range(n-1,-1,-1):ids[k]=j;j=ph[k,j]
    ss=s[np.arange(n),ids]
    cc=np.stack((ss-1.,ss*ds[ids]),axis=1);cc[0]=0.
    return np.rint(cc*DEN).astype(np.int64),ids


def main():
    ctx.prec=192;pp=Path('previous');o=Path('world');o.mkdir(exist_ok=True);A=Source(pp);raw=A.A.raw
    old=json.loads((pp/parent.old.OUTPUT).read_text())
    hot=np.vstack((A.missed,np.asarray(A.A.source)));observed=np.concatenate([r['peak_times'] for r in old['scale_results']])
    clock=np.unique(np.r_[0.,1.,A.prev_nodes,hot[:,0],observed,A.nodes[::4],raw.ts[::3],(np.arange(41)+.431)/41])
    q=unique_rows(np.vstack((hot[:,1:],raw.qh[::5],points((33,37),.661),points((35,39),.517))))
    f=unique_rows(np.vstack((hot[:,1:],raw.g['BG'].x[::4],points((33,37),.493),points((31,37),.313))))
    ds=np.array([-.009,-.005,-.0025,-.001,-.0004,0.,.0004,.001,.0025,.005,.009])
    s,cost,hodge,prices=tables(A,clock,q,f,ds,.998)
    zero=np.zeros((len(clock),2),np.int64);bank=[zero];branches=[];stats=[]
    for bidx,alpha,beta in ((0,0.,.001),(0,0.,.025),(0,.1,.004),(1,0.,.002),(1,.35,.02)):
        h=alpha*np.maximum(hodge-float(A.old['period_area'][0][0]),0.)
        x=path(clock,ds,s[bidx],cost[bidx],h,beta)
        if x is None:continue
        b,ii=x;bank.append(b);branches.append(ii.tolist())
        stats.append(prices[bidx,np.arange(len(clock)),ii].max(0).tolist())
    bank=np.asarray(bank);_,jj=np.unique(bank.reshape(len(bank),-1),axis=0,return_index=True);bank=bank[np.sort(jj)]
    # A second independent set includes both distinct previously measured physical banks.
    hq=unique_rows(np.vstack((q,raw.qh,points((41,47),.661),points((51,59),.517),points((49,53),.269),points((53,61),.617))))
    hf=unique_rows(np.vstack((f,points((43,47),.313),points((41,45),.543),points((29,33),.293),points((37,41),.859))))
    ts=np.unique(np.r_[clock,raw.ts,A.A.clock,A.nodes,(clock[:-1]+clock[1:])/2,(np.arange(97)+.723)/97,(np.arange(103)+.233)/103])
    values,sites,_=parent.held(A,ts,hq,hf,clock,bank)
    marks=[A.end_bounds(b[-1]) for b in bank]
    good=[i for i in range(1,len(bank)) if max(values[i,2:])<1. and min(map(arb,marks[i][0]))>arb('.3') and arb(marks[i][1])>0]
    i=min(good,key=lambda k:max(values[k,:2])) if good else 0
    _,_,H=parent.held(A,clock,hq[:1],hf[:5],clock,bank[[0,i]],True)
    sha=hashlib.sha256(A.world.encode()+clock.tobytes()+bank[i].tobytes()).hexdigest() if i else A.world
    rec=dict(parent=ID,world=sha,source=A.world,target=A.ref.sha,selected=i,grid=[len(ts),len(hq),len(hf)],baseline=values[0].tolist(),objective=values[i].tolist(),
        all_values=values.tolist(),witnesses=sites.tolist(),terminal_signed=marks[i][0],image=marks[i][1],marked_H_and_area=H.tolist(),D=str(A.D),
        work_shape=[len(clock),len(q),len(f),len(ds)],work_values=stats,unavailable_times=clock[np.all(~np.isfinite(s),axis=(0,2))].tolist())
    report(o,OUTPUT,rec);np.savez_compressed(o/COEFF,clock=clock,offset_grid=ds,denominator=DEN,selected=i,bank=bank,chosen_offsets=branches)
    print('scale eliminated through the real signed parallel shape',dict(selected=i,world=sha,grid=rec['grid'],baseline=rec['baseline'],objective=rec['objective'],
        signed=marks[i][0],image=marks[i][1],H_area=H.tolist(),failed_times=rec['unavailable_times'],all_values=values.tolist()),flush=True)


if __name__=='__main__':main()
