"""Full signed world variations, all nonzero angular residuals and a fixed-target QR operator."""
import numpy as np
from scipy.linalg import qr,svd
from r885_complete_named_scientific_operands import aid,raw,sha
from r892_three_component_latitude_metric import gram,recover_metric
from r892_complete_cap_material_and_heat_observations import read,vector,address

def operator(book,src,labs,q,x,phi,opt,freeze,base,geometry,heat_phi):
    ft=[] if freeze is None else freeze['identity']
    key=[address(labs,q),aid(x),aid(phi),aid(heat_phi),ft,sha(raw(geometry['tests']))]
    R,mask=book.unit('base_full_angular_and_physical_residual',key,
                      lambda:vector(base,geometry,None,opt['weights']))
    def diff(direction,step,label):
        both=[]
        for sign in (-1.,1.):
            both.append(read(book,src,labs,q+sign*step*direction,x,phi,opt['work_paths'],opt,freeze,heat_phi))
        def subtract():
            minus,plus=both
            rays=[vector(v,geometry,mask,opt['weights'])[0] for v in both]
            dy=(plus['world']['six']-minus['world']['six'])/(2*step)
            # Verify reversible design reduction including both true off-diagonal entries.
            a,b=base['world']['six'][:,1],base['world']['six'][:,2]
            da,db=dy[:,1],dy[:,2]
            dg=np.stack((2*np.sum(a*da,axis=-1),np.sum(a*db+da*b,axis=-1),
                         2*np.sum(b*db,axis=-1)),axis=-1)
            dm=(plus['metric']['mean_tensor']-minus['metric']['mean_tensor'])/(2*step)
            prediction=recover_metric(gram(base['world']['six']),base['metric']['mean_tensor'],(dg,dm))
            obs=(plus['metric']['rows']-minus['metric']['rows'])/(2*step)
            return dict(col=(rays[1]-rays[0])/(2*step),six=dy,thermal=(plus['heat']['rows']-
                  minus['heat']['rows'])/(2*step),donor_derivative=dm,normalized_Gram=obs,
                  predicted_normalized_Gram=prediction,
                  cholesky_error=float(np.linalg.norm(obs-prediction)/max(1.,np.linalg.norm(obs))),
                  plus=aid(q+step*direction),minus=aid(q-step*direction))
        return book.unit('complete_two_signed_perturbations_and_shared_world_response',
                         [key,step,label],subtract)
    cols=[]
    for i in range(len(q)):
        e=np.zeros(len(q));e[i]=1.
        cols.append(diff(e,opt['column_step'],['control',i]))
    def reduce():
        J=np.stack([z['col'] for z in cols],axis=1)
        Q,T=qr(J,mode='economic',check_finite=True)
        V,S,W=svd(T,full_matrices=False,lapack_driver='gesvd')
        return dict(J=J,s=S,Vh=W,b=V.T@(Q.T@R),R=R,
                    complete_labels=list(map(list,labs)))
    op=book.unit('entire_physical_operator_full_QR_and_singular_spectrum',key,reduce)
    checks=[]
    for seed in opt['seeds']:
        rng=np.random.default_rng(seed);e=rng.normal(size=len(q));e/=np.linalg.norm(e)
        d=diff(e,opt['check_step'],['independent',seed])
        def compare():
            six=sum(z['six']*w for z,w in zip(cols,e,strict=True))
            heat=sum(z['thermal']*w for z,w in zip(cols,e,strict=True))
            j=op['J']@e
            def rel(a,b):return float(np.linalg.norm(a-b)/max(1e-12,np.linalg.norm(a),np.linalg.norm(b)))
            return dict(direction=e,fd=d['col'],Jd=j,fd_six=d['six'],Jd_six=six,fd_heat=d['thermal'],
                        Jd_heat=heat,row=rel(d['col'],j),world=rel(six,d['six']),
                        heat=rel(heat,d['thermal']),cholesky=d['cholesky_error'])
        ans=book.unit('independently_measured_complete_operator_and_two_jets',[key,seed],compare)
        checks.append([seed,ans['row'],ans['world'],ans['heat'],ans['cholesky']])
    return op,checks
