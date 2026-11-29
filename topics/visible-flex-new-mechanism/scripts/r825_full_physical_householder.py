"""Every real position, center, cap, and periodic displacement coordinate of the same physical solve.

A residual side, a signed column, each Householder leaf, its merge and the full spectrum
are separate immutable paid objects. A cooperative interruption resumes at the next unit.
"""
import hashlib
import numpy as np
from scipy.linalg import qr,svd
from r785_actual_matched_pose_search import arrays
from r825_paid_cap_and_material_carrier import token


def text(x):return np.frombuffer(str(x).encode(),dtype=np.uint8)


def encoded_side(book,evaluate,key,y,mode):
    def calc():
        try:
            v=evaluate(y,mode)
            return dict(regular=np.array(True),rows=v[0],x=y)
        except (ArithmeticError,FloatingPointError,np.linalg.LinAlgError) as ex:
            return dict(regular=np.array(False),x=y,reason=text(ex))
    return arrays(book,key,calc)


def complete_model(book,tag,x,evaluate,base,cfg,steps):
    rows=base['work_rows'];n=len(x);nr=len(rows)
    batch=cfg['jacobian_rows_per_leaf'];nleaf=(nr+batch-1)//batch
    if nr<n:raise ValueError('Not enough true full residual rows for this requested real space.')
    # Only numeric formation at an actually charged point is a model. Failed physical sides are retained too.
    keys=[];norm=np.empty(n)
    for i in range(n):
        key=tag+f'_column_{i}';side=[]
        if key not in book.data:
            for j,relative in enumerate(steps):
                h=relative*max(1.,abs(x[i]));sign=[]
                for s in (-1,1):
                    y=x.copy();y[i]+=s*h
                    z=encoded_side(book,evaluate,key+f'_attempt{j}_sign{s}_{token(y)}',y,'work')
                    sign.append(z)
                if all(bool(q['regular']) for q in sign):
                    def difference():
                        col=(sign[1]['rows']-sign[0]['rows'])/(2*h)
                        nrm=np.linalg.norm(col)
                        return dict(regular=np.array(np.isfinite(col).all() and np.isfinite(nrm)),
                                    column=col,l2=np.array(nrm),h=np.array(h),x=x)
                    attempt=arrays(book,key+f'_difference_{j}',difference)
                    if bool(attempt['regular']):break
            else:return None,dict(reason='No finite two-sided real column.',column=i)
            # The accepted column has one physical payload. Its canonical key is a receipt pointing to that payload.
            book.once(key,lambda:dict(kind='accepted_column',target=key+f'_difference_{j}'))
            rec=attempt
        else:rec=arrays(book,book.data[key]['target'],lambda:None)
        keys.append(book.data[key]['target']);norm[i]=rec['l2']
    scale=1/np.maximum(norm,cfg['minimum_column_norm'])
    def leaf(i):
        lo=i*batch;hi=min(nr,lo+batch)
        M=np.empty((hi-lo,n+1),order='F')
        for k,key in enumerate(keys):M[:,k]=arrays(book,key,lambda:None)['column'][lo:hi]*scale[k]
        M[:,-1]=rows[lo:hi]
        return dict(R=np.triu(qr(M,mode='r',overwrite_a=True,check_finite=True)[0][:min(hi-lo,n+1)]),
                    start=np.array(lo),stop=np.array(hi))
    cur=[]
    for i in range(nleaf):
        k=tag+f'_householder_leaf_{i}';arrays(book,k,lambda i=i:leaf(i));cur.append(k)
    layers=0
    while len(cur)>1:
        merged=[]
        for i in range(0,len(cur),2):
            if i+1==len(cur):merged.append(cur[i]);continue
            a,b=cur[i:i+2];new=tag+f'_householder_merge_{layers}_{i}'
            def combine(a=a,b=b):
                Z=np.asfortranarray(np.vstack([arrays(book,k,lambda:None)['R'] for k in (a,b)]))
                R=qr(Z,mode='r',overwrite_a=True,check_finite=True)[0]
                return dict(R=np.triu(R[:min(len(Z),n+1)]))
            arrays(book,new,combine);merged.append(new)
        cur=merged;layers+=1
    def factors():
        R=arrays(book,cur[0],lambda:None)['R']
        u,d,vt=svd(R[:,:n],full_matrices=False,check_finite=True,lapack_driver='gesdd')
        proj=u.T@R[:,n];ridge=cfg['ridges']
        directions=np.stack([-vt.T@(d*proj/(d*d+t*t)) for t in ridge])
        return dict(R=R,U=u,d=d,Vt=vt,projected=proj,directions=directions,scale=scale,column_norm=norm,x=x)
    model=arrays(book,tag+'_full_spectrum',factors)
    # Verify both actual signed directions against all rows of Jd, at this exact working representation.
    for j in range(2):
        result_key=tag+f'_complete_check_result_{j}'
        if result_key in book.data:
            result=book.data[result_key]
            if result['passed']:continue
            return None,dict(reason='Independent full-row physical differential did not verify.',direction=j,all_errors=result['actual'])
        vec=np.cos((np.arange(n)+1)*(1.17+0.83*j));vec/=np.linalg.norm(vec)
        dphys=vec*scale;dphys/=max(np.linalg.norm(dphys),1.)
        def prediction():return dict(d=dphys,pred=sum((dphys[k]*arrays(book,key,lambda:None)['column'] for k,key in enumerate(keys)),np.zeros_like(rows)))
        compare=arrays(book,tag+f'_complete_check_prediction_{j}',prediction)
        ok=False;errors=[]
        for k,eps in enumerate(cfg['check_steps']):
            z=[encoded_side(book,evaluate,tag+f'_check_{j}_{k}_side_{s}',x+s*eps*dphys,'work') for s in (-1,1)]
            if not all(bool(q['regular']) for q in z):continue
            def compare_actual():
                val=(z[1]['rows']-z[0]['rows'])/(2*eps);real=np.linalg.norm(val-compare['pred'])
                size=max(np.linalg.norm(val),np.linalg.norm(compare['pred']),1.e-12)
                return dict(eps=float(eps),difference=float(real),size=float(size),
                            passed=bool(real<=cfg['check_atol']+cfg['check_rtol']*size))
            test=book.once(tag+f'_complete_check_{j}_{k}_error',compare_actual)
            errors.append([test['eps'],test['difference'],test['size']])
            if test['passed']:ok=True;break
        book.once(result_key,lambda:dict(passed=ok,actual=errors))
        if not ok:return None,dict(reason='Independent full-row physical differential did not verify.',direction=j,all_errors=errors)
    return model,None
