"""Exact tangent-space obstruction on rational controls, independent of any reach restriction."""
import json
import math
from pathlib import Path

import numpy as np
import r940_measure_the_complete_affine_gram_response_spaces_of_two_physical_torus_phases_and_differentiate_their_principal_angle as affine_angle


def integer_operator(T):
    a,b=T[:,0],T[:,1]
    cols=[]
    for i,j in affine_angle.PAIRS:
        d0=a[:,i]*a[:,j];d2=b[:,i]*b[:,j];d1=a[:,i]*b[:,j]
        if i!=j:
            d0*=2;d2*=2;d1+=a[:,j]*b[:,i]
        cols.append(np.column_stack([d0,d1,d2]))
    return np.stack(cols,axis=-1)


def sylvester(H):
    a=[list(map(int,row)) for row in H]
    pivots=[];old=1
    for k in range(len(a)):
        p=a[k][k]
        if p<=0:raise ValueError(('nonpositive leading principal minor',k))
        pivots.append(p)
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                v=a[i][j]*p-a[i][k]*a[k][j]
                q,rem=divmod(v,old)
                if rem:raise ArithmeticError('nonexact fraction-free elimination')
                a[i][j]=q
        old=p
    return pivots


def certify(jf,gt,other):
    mats=np.stack([jf[gt,:,:,1,0],jf[gt,:,:,0,1]],axis=-2).reshape(-1,2,3)
    target=np.stack([jf[other,:,:,1,0],jf[other,:,:,0,1]],axis=-2).reshape(-1,2,3)
    f=mats.astype(float)/(2**38)
    local=np.linalg.inv(np.linalg.cholesky(f@f.swapaxes(1,2)))
    L=np.rint(local*2**14).astype(np.int64)
    # Applying this dyadic material congruence to both phases changes no
    # common-metric inequality; omit its fixed denominator in the proof.
    T0=L.astype(object)@mats.astype(object);T1=L.astype(object)@target.astype(object)
    s=float((2**38)*(2**14))
    A=affine_angle.operator(T0.astype(float)/s)
    C=affine_angle.operator(T1.astype(float)/s)
    best,history=affine_angle.weighted(A,C,steps=15)
    w=np.maximum(1,np.rint(best[1]*1e9).astype(np.int64))
    eps=best[0];num=math.floor(.98*eps*1_000_000_000);den=1_000_000_000
    a=integer_operator(T0);c=integer_operator(T1)
    m=np.concatenate([a,-c],axis=2).reshape(-1,12)
    n=np.concatenate([a,c],axis=2).reshape(-1,12)
    sw=(w[:,None]*np.array([1,2,1])[None]).reshape(-1).astype(object)[:,None]
    Q=den**2*(m.T@(sw*m))-num**2*(n.T@(sw*n))
    # Exact integer positive definiteness implies epsilon > num/den for
    # ANY pair of nonzero symmetric world matrices, including all SPD ones.
    minors=sylvester(Q)
    return dict(times=[gt,other],sites=len(w),numerator=num,denominator=den,
        lower=num/den,suggestion=eps,iteration_history=history,
        smallest_positive_pivot_digits=min(len(str(p)) for p in minors)),w,L,Q,minors


def main():
    p=next(Path('saved-registered-inputs').rglob('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz'))
    z=np.load(p)
    if int(z['spatial_denominator'])!=2**38:raise ValueError('rational material denominator')
    J=z['J']
    if J.shape!=(48,96,32,3,3,3):raise ValueError(J.shape)
    summary=[];certs={};arrays={}
    for stage in (18,30,47):
        row,w,L,Q,piv=certify(J,0,stage)
        summary.append(row)
        certs[str(stage)]=dict(matrix=[[str(v) for v in line] for line in Q],
            leading_principal_minors=[str(v) for v in piv])
        arrays['integer_material_weight_'+str(stage)]=w
        arrays['dyadic_local_frame_'+str(stage)]=L
    with open('exact-affine-tangent-space-obstructions-on-the-rational-cropped-torus.json','w') as f:
        json.dump(dict(summary=summary,certificates=certs),f)
    np.savez_compressed('integer-affine-obstruction-material-weights-and-frames.npz',**arrays)
    print('RATIONAL AFFINE RESULT '+json.dumps(summary,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()
