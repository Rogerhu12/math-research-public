"""Use products of actual directional lengths to eliminate two pointwise conformal factors and two ambient affine maps."""
from fractions import Fraction as Q

import numpy as np
from scipy.linalg import qr


def ambient_rows(x):
    a,b,c=x.transpose(2,0,1)
    return np.stack((a*a,2*a*b,2*a*c,b*b,2*b*c,c*c),axis=2)


def exact_positive(den,p,q,level,damage):
    # At each sample the entries of D_- and D_+ are represented by dyadic integers.
    # The proposed matrix is average(D_- D_-^T - level^2 D_+ D_+^T) - damage I.
    n=len(p);dim=p.shape[1];P=np.asarray(p,dtype=object);M=np.asarray(q,dtype=object)
    D=(P.T@P)*level.denominator**2-(M.T@M)*level.numerator**2
    scale=n*den**2*level.denominator**2
    # Bareiss elimination gives the leading principal minors of this symmetric
    # integer matrix; scaling by the common positive factor leaves their signs.
    C=D*damage.denominator
    for i in range(dim):C[i,i]-=scale*damage.numerator
    div=1;piv=[]
    for k in range(dim):
        v=int(C[k,k])
        if v<=0:return None
        piv.append(v.bit_length())
        if k+1==dim:break
        active=C[k+1:,k+1:]*v-C[k+1:,k,None]*C[None,k,k+1:]
        C[k+1:,k+1:]=active//div;div=v
    return piv


def run(x,y,q,directions):
    A=ambient_rows(x);B=ambient_rows(y)
    # Each material pair contains two directions at the exact same label.
    pairs=[(0,1),(0,2),(1,2),(2,3),(4,6),(5,7)]
    minus=[];plus=[];powers=[]
    for a,b in pairs:
        H=np.einsum('pi,pj->pij',A[:,a],B[:,b]).reshape(-1,36)
        T=np.einsum('pi,pj->pij',A[:,b],B[:,a]).reshape(-1,36)
        e=np.ceil(np.log2(np.maximum(abs(H).max(1),abs(T).max(1)))).astype(int)
        coef=np.exp2(-e)[:,None];minus.append((H-T)*coef);plus.append((H+T)*coef);powers.extend(e.tolist())
    P=np.vstack(minus);S=np.vstack(plus);_,_,ip=qr(P.T,mode='economic',pivoting=True)
    ids=list(map(int,ip[:36]))
    for j in range(74):
        u=np.linalg.eigh(P[ids].T@P[ids])[1][:,0];v=abs(P@u);v[ids]=-1.
        ids.append(int(np.argmax(v)))
    p=P[ids];s=S[ids];eig=np.linalg.eigvalsh(p.T@p/len(ids));l=max(0.,eig[0])
    maximum=np.linalg.eigvalsh(s.T@s/len(ids))[-1]
    out=dict(stations=len(q),used_direction_pairs=len(ids),smallest_mean_square=float(l),
             largest_positive_mean_square=float(maximum),certified=False)
    if l<=0. or maximum<=0.:return out
    den=2**34;pr=np.rint(p*den).astype(np.int64);sr=np.rint(s*den).astype(np.int64)
    # dyadic approximation plus permitted perturbation of each normalized
    # product-difference/product-sum coefficient, after choosing its scale.
    et=Q(1,10**11)+Q(1,2*den)
    metric=Q(max(1,int(.45e10*np.sqrt(l/maximum))),10**10)
    for delta in (2*metric,metric,metric/3,Q(2,10**6)):
        Pmax=Q(int(np.max(abs(pr))),den);Smax=Q(int(np.max(abs(sr))),den)
        dmg=36*((2*Pmax*et+et*et)+delta**2*(2*Smax*et+et*et))
        d=exact_positive(den,pr,sr,delta,dmg)
        if d is not None:
            floor=delta/2
            out.update(certified=True,common_metric_error_floor=str(floor),ratio_product_error_floor=str(delta),
                       normalized_input_coefficient_radius=str(Q(1,10**11)),integer_denominator=den,
                       positive_leading_minor_bit_lengths=d,direction_rows=[
                dict(material=q[i%len(q)].tolist(),a=directions[pairs[i//len(q)][0]].tolist(),
                     b=directions[pairs[i//len(q)][1]].tolist(),binary_scale_exponent=int(powers[i]),
                     product_difference=pp.tolist(),product_sum=ss.tolist()) for i,pp,ss in zip(ids,pr,sr)])
            break
    return out
