"""Minimize a shared spectral slack and retain every physically evaluable world proposal."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack,eye
from actual_integrated_conormal_change import Parent
from joint_first_and_later_torus_odd_supports import main,site,principal,modes_at,curvature,Cuts,DEN,H_and_area,spectrum


class Restored(Parent):
    def __init__(self,p):
        super().__init__(p,expected=48517547142)
        last=json.loads((p/'simultaneous_physical_first_and_later_odd_supports_against_their_single_realized_initial_metric.json').read_text())
        bank=np.load(p/'shared_initial_and_later_odd_support_controls_on_the_actual_torus.npz')
        if last['selected']!=0 or bank['ticks'].any() or last['parent']['run']!=48508192714:
            raise ArithmeticError('the finite-feasibility pass retained a different physical body')
        c=np.asarray(last['locations']).reshape(-1,3)
        self.extra_q=c[:,1:];self.extra_t=c[:,0];self.gains=[0.,1.,.5,.25,.125,.0625,.03125,.015625]


class Epigraph(Cuts):
    def __init__(self,n,m):
        super().__init__(n,m);self.slack=[]
    def rowblock(self,parts,b,which=0):
        self.add(parts,b);self.slack.extend([which]*len(b))
    def propose(self):
        d=self.n*self.m;nr=len(self.b)
        A=csr_matrix((self.val,(self.row,self.col)),shape=(nr,d))
        groups=np.asarray(self.slack)
        extra=csr_matrix(np.column_stack((-(groups==1).astype(float),-(groups==2).astype(float))))
        top=hstack((A,extra,csr_matrix((nr,d))))
        I=eye(d,format='csr');blank=csr_matrix((d,2))
        matrix=vstack((top,hstack((I,blank,-I)),hstack((-I,blank,-I))),format='csr')
        bounds=[(-(.039 if j in (0,self.n-1) else .071),(.039 if j in (0,self.n-1) else .071)) for j in range(self.n) for _ in range(self.m)]
        return linprog(np.r_[np.zeros(d),1.,.14,np.full(d,.015/self.n)],
            A_ub=matrix,b_ub=np.r_[self.b,np.zeros(2*d)],bounds=bounds+[(-.15,.35),(0.,.8)]+[(0.,.071)]*d,
            method='highs')


def fit(A,clock,md,q,gq,hq,hg,motion):
    S=[site(A,t,q,md) for t in clock];shape=[principal(A,t,gq,md) for t in clock]
    n,m=len(clock),len(md)
    u=np.arange(14)*np.pi/14;directions=np.column_stack((np.cos(u),np.sin(u)))
    periods=[]
    for t in clock:
        T,D=site(A,t,hq,md)
        _,v,J=H_and_area(T,hg,directions,D)
        periods.append((v,J))
    v0,J0=periods[0]
    def real(c):
        T0=S[0][0]+S[0][1]@c[0];H=T0@T0.swapaxes(-1,-2)
        return max(float(spectrum(T+D@c[j],H)[0].max()) for j,(T,D) in enumerate(S))
    def foc(c):
        return max(float(curvature(*datum,c[j],A.r,1)[0][0]) for j,datum in enumerate(shape))
    zero=np.zeros((n,m));base=real(zero);baseline_focus=foc(zero)
    eps=max(0.,base-.055)
    cut=Epigraph(n,m)
    for j,(v,J) in enumerate(periods[1:],1):
        delta=v[:-1]-v0[:-1]
        cut.rowblock([(j,np.vstack((J[:-1],-J[:-1]))),(0,np.vstack((-J0[:-1],J0[:-1])))],np.r_[-delta,delta],2)
        ar=np.exp(v[-1]-v0[-1]);d=ar-1;tol=max(.0006,abs(d)+.0003)
        cut.rowblock([(j,np.stack((ar*J[-1],-ar*J[-1]))),(0,np.stack((-J0[-1],J0[-1])))],np.r_[tol-d,tol+d])
    c=zero.copy();banks=[];trials=[];summary=[];best=(base,zero.copy(),-1,0.)
    fallback=None
    out=Path("world")
    for it in range(25):
        for j in range(n):
            z,R=curvature(*shape[j],c[j],A.r,18 if it else 28)
            cut.rowblock([(j,R)],max(1.,baseline_focus)-z+R@c[j])
            if j:
                excess,e0,e=modes_at(S[0],S[j],c[0],c[j],eps,14 if it else 30)
                cut.rowblock([(0,e0),(j,e)],e0@c[0]+e@c[j]-excess,1)
        if motion is not None:
            for gap,r0,r1 in motion.cuts(c[0],c[-1],.3*float(A.D)):
                cut.rowblock([(0,r0[None,:]),(n-1,r1[None,:])],np.array([r0@c[0]+r1@c[-1]-gap]))
        lp=cut.propose()
        if not lp.success:
            summary.append([it,False,str(lp.message),len(cut.b)]);break
        full=np.rint(DEN*lp.x[:n*m].reshape(n,m)).astype(np.int64)
        banks.append(full.copy())
        np.savez_compressed(out/f'spectral_slack_iteration_{it:02d}.npz',ticks=full,clock=clock,modes=md,denominator=DEN,
                            epigraph=lp.x[n*m:n*m+2],row_count=len(cut.b))
        # Score the cardinal world fields themselves, even if their convex majorant has not closed.
        fields=[]
        for gain in (1.,.5,.25,.125,.0625,.03125,.015625):
            tmp=np.rint(gain*full).astype(np.int64)/DEN
            e=real(tmp);z=foc(tmp);sg=0.
            if motion is not None:sg=max(x[0] for x in motion.cuts(tmp[0],tmp[-1],.3*float(A.D)))
            h=max(float(np.max(np.abs(v[:-1]-v0[:-1]+J[:-1]@tmp[j]-J0[:-1]@tmp[0]))) for j,(v,J) in enumerate(periods))
            fields.append([gain,e,z,sg,h])
            if e<base-1e-9:
                debt=max(0.,z-max(1.,baseline_focus),sg)
                ranking=(debt,e)
                if fallback is None or ranking<fallback[0]:fallback=(ranking,(e,tmp.copy(),it,gain))
            if z<=max(1.,baseline_focus)+1e-8 and sg<=2e-8 and e<best[0]-1e-9:
                best=(e,tmp.copy(),it,gain)
        trials.append(fields)
        trace=[it,True,float(lp.x[n*m]),float(lp.x[n*m+1]),len(cut.b),min(z[1] for z in fields),best[0],best[2],best[3]]
        summary.append(trace)
        print('saved minimax cone field',trace,flush=True)
        if len(banks)>1 and np.array_equal(banks[-2],full):break
        c=full/DEN
    use_fallback=best[2]<0 and fallback is not None
    if use_fallback:best=fallback[1]
    allbank=np.stack(banks) if banks else np.empty((0,n,m),np.int64)
    np.savez_compressed(out/'all_physical_first_and_later_odd_support_minimax_iterates.npz',ticks=allbank,clock=clock,modes=md,
                       denominator=DEN,trial_gains=np.array([1.,.5,.25,.125,.0625,.03125,.015625]),trials=np.asarray(trials),
                       physical_choice=np.array([best[2],best[3]]))
    (out/'finite_spectral_slack_exchange_and_actual_nonlinear_scores.json').write_text(json.dumps(dict(frozen_relative_working_threshold=eps,
         origin=base,origin_focus=baseline_focus,iterations=summary,all_physical_trials=trials,
         selected_raw_iteration=best[2],selected_gain=best[3],proposal_used_fallback=use_fallback)))
    return np.rint(DEN*best[1]).astype(np.int64),summary,base


if __name__=='__main__':main(fit,Restored)
