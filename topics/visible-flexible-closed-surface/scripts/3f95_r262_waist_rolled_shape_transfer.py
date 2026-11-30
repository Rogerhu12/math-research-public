"""Transfer the actual R419 normal-tube proof through exact common Hermite/Fourier windows."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np


def lower(x): return np.nextafter(x,-np.inf)
def upper(x): return np.nextafter(x,np.inf)
def add(x,y): return lower(x[0]+y[0]),upper(x[1]+y[1])
def neg(x): return -x[1],-x[0]
def sub(x,y): return add(x,neg(y))
def scale(x,c):
    if c<0:return neg(scale(x,-c))
    lo,hi=lower(float(c)),upper(float(c))
    return lower(np.minimum(x[0]*lo,x[0]*hi)),upper(np.maximum(x[1]*lo,x[1]*hi))


REF='8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42'
LIMITS={
    '03e2004d157105bfd6bef09bea1207475714510de50545fd929ad7e8fd99b420':Q(13,10**10),
    '8737f23c0dd6634382a328aa3012a15f8acc65e167069a170aa1fa82a8ac03b4':Q(9,10**11),
    'cd360df6902da9c8d877cddaaa0baaa799792a4b4673a1731796aa8b8b6dfdf1':Q(94,10**13),
    '41949d62510044fe933c1f8978a2041748edcaa2f03b1d2f0ac1f3bbd1517a25':Q(87,10**14),
    '477decdccf8cf70be0e18b3ed231095ce87cb5c528d16eb4bf142d416b77653b':Q(102,10**15),
}
# Round the five independently certified 8f19 Euclidean-norm upper bounds upward.
PHYSICAL_PARENT=[Q(s) for s in ('.101521379072','.028050364433','.614720882258','.167299723130','.102863241596')]


def read(path):
    with np.load(path,allow_pickle=False) as f:
        co,rr=f['coeff'],f['radii']
    if co.dtype!=np.complex128 or co.ndim!=4 or co.shape[0:2]!=(97,3) or co.shape[-1]!=3:
        raise ValueError('Invalid physical coefficient layout')
    if not np.all(np.isfinite(co)) or not np.all(co[0]==0):raise ValueError('Unclamped physical field')
    return co,rr


def certify(reference,path):
    if hashlib.sha256(reference.read_bytes()).hexdigest()!=REF:raise ValueError('Different original shape')
    sha=hashlib.sha256(path.read_bytes()).hexdigest()
    gram=LIMITS[sha]
    old,ro=read(reference);new,rn=read(path)
    if not np.array_equal(ro,rn) or old.shape[2]>new.shape[2]:raise ValueError('Different knots or increasing degree failed')
    rr=[Q(float(x)) for x in ro];rr[0],rr[-1]=Q(51,50),Q(267,250)
    if not all(0<x<y for x,y in zip(rr,rr[1:])):raise ValueError('Unordered physical radii')
    change=new.copy()
    change[:,:,:old.shape[2],:]-=old
    dyadic=change.view(np.float64).reshape(*change.shape,2)
    delta=(lower(dyadic),upper(dyadic))
    k=np.arange(new.shape[2],dtype=np.float64)
    k0=k*0+2;k0[0]=1
    powers=[k0,k0*k,k0*k*k]
    wanted=((1,0),(0,1),(2,0),(1,1),(0,2))
    maximum=np.zeros(len(wanted))
    for i in range(96):
        h=rr[i+1]-rr[i]
        def jet(j,a):return delta[0][j,a],delta[1][j,a]
        P,V,A=[jet(i,j) for j in range(3)];p,v,a=[jet(i+1,j) for j in range(3)]
        ctrl=[P,add(P,scale(V,h/5)),add(add(P,scale(V,2*h/5)),scale(A,h*h/20)),
              add(sub(p,scale(v,2*h/5)),scale(a,h*h/20)),sub(p,scale(v,h/5)),p]
        def diff(v,n):return [scale(sub(b,a),Q(n)/h) for a,b in zip(v,v[1:])]
        first=diff(ctrl,5);second=diff(first,4)
        for j,(da,db) in enumerate(wanted):
            bounds=[np.maximum(-c[0],c[1]) for c in (ctrl,first,second)[da]]
            # Bernstein convexity applies separately to each real/imaginary
            # component; Fourier l1 supplies the entire closed material circle.
            ab=np.max(bounds,axis=0)
            r=upper(upper(ab[:,:,0]+ab[:,:,1])*powers[db][:,None])
            acc=np.zeros(3)
            for term in r:acc=upper(acc+term)
            squared=upper(acc*acc)
            norm=upper(np.sqrt(upper(upper(squared[0]+squared[1])+squared[2])))
            maximum[j]=max(maximum[j],norm)
    v,u,A,B,C=map(lambda x:Q(float(x)),maximum)
    rb=rr[-1];r0=rr[0]
    aug=[v,u,A,rb*B+u,C+rb*v]
    a,b,c,d,e=[p+q for p,q in zip(PHYSICAL_PARENT,aug)]
    K=max(c+d/r0**2,(d+e)/r0**2)/(1-gram)
    ok=a*a+(b/r0)**2<Q('.106')**2 and max(c+d/r0**2,(d+e)/r0**2)<Q('.777')
    if not ok:raise ValueError(('Original complete boundary reach gate',maximum,K))
    return dict(field=sha,reference=REF,increments=maximum.tolist(),
                five_shape_bounds=[upper(float(z)) for z in (a,b,c,d,e)],
                K=upper(float(K)),boundary_reach_lower='81/200',
                exact_squared_horizontal_derivative=str(a*a+(b/r0)**2),
                exact_curvature_upper=str(K))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('reference',type=Path);parser.add_argument('fields',type=Path,nargs='+')
    args=parser.parse_args()
    for f in args.fields:print(json.dumps(certify(args.reference,f)),flush=True)
