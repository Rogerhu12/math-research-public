"""One signed full operator with independent checks for shape, charts and the hard meridian and complete folded disk."""
import numpy as np
from scipy.linalg import qr,svd
from r885_complete_named_scientific_operands import raw,sha,aid
from r912_complete_true_world_cuts_and_frozen_metric_rows import read,residual

def operator(W,par,x,p,base,geo,opt,level):
    labs,q=par;key=[W.tag(par),aid(x),aid(p),sha(raw(geo['tests'])),level]
    R,mask=W.book.unit('R912_full_fixed_target_operator_center',key,lambda:residual(base,geo,None,opt))
    def side(d,h,name):
        for i in range(7):
            h1=h*2.**(-i)
            try:
                mm=read(W,(labs,q-h1*d),x,p,opt,False);pp=read(W,(labs,q+h1*d),x,p,opt,False)
                break
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                why=str(exc)
                W.book.unit('R912_full_material_signed_domain_rejection',[key,name,h1],lambda:dict(reason=why))
                if i==6:raise
        def difference():
            minus=residual(mm,geo,mask,opt)[0];plus=residual(pp,geo,mask,opt)[0]
            def diff(a,b):return (b-a)/(2*h1)
            return dict(row=diff(minus,plus),six=diff(mm['six'],pp['six']),cuts=diff(mm['csix'],pp['csix']),
                        seams=diff(mm['seams'],pp['seams']),fixed_target_debit=diff(mm['metric']['target'],pp['metric']['target']),
                        cut_target=diff(mm['cut']['target'],pp['cut']['target']),paths=diff(mm['paths']['ratio'],pp['paths']['ratio']),minus=aid(q-h1*d),plus=aid(q+h1*d),requested=h,actual=h1)
        return W.book.unit('R912_true_signed_whole_whole_annulus_direction',[key,name,h1],difference)
    units=[]
    for i in range(len(q)):
        d=np.zeros(len(q));d[i]=1.
        units.append(side(d,opt['column_step'],['basis',i]))
    def reduce():
        J=np.stack([z['row'] for z in units],axis=1);Q,R1=qr(J,mode='economic')
        u,sg,v=svd(R1,full_matrices=False,lapack_driver='gesvd')
        return dict(J=J,s=sg,Vh=v,b=u.T@(Q.T@R),all_labels=list(map(list,labs)))
    op=W.book.unit('R912_full_whole_annulus_QR_and_all_singular_values',key,reduce)
    checks=[]
    for seed in opt['seeds']:
        d=np.random.default_rng(seed).normal(size=len(q));d/=np.linalg.norm(d)
        z=side(d,opt['check_step'],['independent',seed])
        def test():
            result=dict(actual_direction=d)
            for k in ('row','six','cuts','seams','fixed_target_debit','cut_target','paths'):
                ref=z[k];actual=sum(a*t[k] for a,t in zip(d,units,strict=True));absmax=float(np.max(abs(ref-actual)))
                err=float(np.linalg.norm(ref-actual)/max(1e-12,np.linalg.norm(ref),np.linalg.norm(actual)))
                result[k]=dict(error=err,absolute=absmax,signed=ref,all_columns=actual)
            return result
        v=W.book.unit('R912_independent_full_signed_material_and_six_jet_test',[key,seed],test)
        checks.append({k:[v[k]['error'],v[k]['absolute']] for k in ('row','six','cuts','seams','fixed_target_debit','cut_target','paths')})
    return op,checks
