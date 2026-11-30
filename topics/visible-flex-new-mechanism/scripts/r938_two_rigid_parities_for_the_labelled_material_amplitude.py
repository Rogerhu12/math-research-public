"""Labeled minimax rigid alignment at one physical time, including the improper component of E(3)."""
import numpy as np
from fractions import Fraction as Q

def kabsch(a,b,weights,parity):
    w=weights/weights.sum()
    x0=w@a;y0=w@b
    x=a-x0;y=b-y0
    u,s,vh=np.linalg.svd((x*w[:,None]).T@y)
    signs=np.ones(3);signs[2]=parity*np.linalg.det(u@vh)
    R=(u*signs)@vh
    translation=y0-x0@R
    # The residual uses a ROW convention: fitted initial position = x@R+translation.
    return R,translation,(b-a@R-translation)

def component(x,y,parity,loops):
    ids=np.unique(np.r_[np.argmax(x,axis=0),np.argmin(x,axis=0),np.argmax(y,axis=0),np.argmin(y,axis=0),
                       np.argmax(y-x,axis=0),np.argmin(y-x,axis=0)])
    mass=np.zeros(len(x));mass[ids]=1./len(ids);bestlo=-1.;bestup=np.inf
    for k in range(loops):
        ids=np.flatnonzero(mass);wt=mass[ids]
        R,b,res=kabsch(x[ids],y[ids],wt,parity)
        lower=float(np.sqrt(np.sum(wt*np.sum(res*res,axis=1))/wt.sum()))
        if lower>bestlo:
            bestlo=lower;best=(ids.copy(),wt.copy())
        full=y-x@R-b
        norms=np.linalg.norm(full,axis=1);i=int(np.argmax(norms))
        if norms[i]<bestup:
            bestup=float(norms[i]);upper=(R.copy(),b.copy(),i)
        if bestup-bestlo<=1.e-9:break
        # One Frank-Wolfe ascent step in the probability simplex of material labels.
        step=min(.35,2./(k+4));mass*=1-step;mass[i]+=step
    ids,wt=best;R,b,i=upper
    return dict(parity=parity,lower=bestlo,upper=bestup,support=ids.tolist(),weights=wt.tolist(),
                upper_matrix=R.tolist(),upper_translation=b.tolist(),upper_worst_index=i)

def matrix_lower(x,y,parity,weights,L):
    """Exact PSD test on the stated binary samples and rounded, nonnegative dyadic weights."""
    u=np.rint(np.asarray(weights)*2**24).astype(np.int64);mass=sum(map(int,u))
    if not mass:return False
    w=[Q(int(a),mass) for a in u];F=Q.from_float
    x=[[F(float(t)) for t in row] for row in x];y=[[F(float(t)) for t in row] for row in y]
    if parity==-1:
        for row in x:row[0]=-row[0]
    a=[sum(v*r[j] for v,r in zip(w,x)) for j in range(3)]
    b=[sum(v*r[j] for v,r in zip(w,y)) for j in range(3)]
    x=[[r[j]-a[j] for j in range(3)] for r in x];y=[[r[j]-b[j] for j in range(3)] for r in y]
    C=[[sum(v*r[i]*s[j] for v,r,s in zip(w,x,y)) for j in range(3)] for i in range(3)]
    S=sum(v*(sum(a*a for a in r)+sum(b*b for b in s)) for v,r,s in zip(w,x,y))
    T=sum(C[i][i] for i in range(3))
    z=[C[1][2]-C[2][1],C[2][0]-C[0][2],C[0][1]-C[1][0]]
    K=[[T]+z]+[[z[i]]+[C[i][j]+C[j][i]-(T if i==j else 0) for j in range(3)] for i in range(3)]
    H=[[(S-L*L if i==j else 0)-2*K[i][j] for j in range(4)] for i in range(4)]
    for k in range(4):
        if H[k][k]<=0:return False
        for i in range(k+1,4):
            for j in range(k+1,4):
                H[i][j]-=H[i][k]*H[k][j]/H[k][k]
    return True

def registered(x,y,label,exact=False):
    both=[component(x,y,p,24) for p in (1,-1)]
    for d in both:
        d['upper_worst_label']=label(d['upper_worst_index'])
        ids=d['support'];d['material_labels']=[label(i) for i in ids]
        if exact:
            # Directed floor plus one extra millionth, then verify by rational elimination.
            k=max(0,int(np.floor(d['lower']*1.e6))-1);h=Q(k,10**6)
            ok=matrix_lower(x[ids],y[ids],d['parity'],d['weights'],h)
            d['binary_lower_millionths']=k if ok else 0
            d['binary_psd_strict']=bool(ok)
    return dict(lower=min(d['lower'] for d in both),upper=min(d['upper'] for d in both),
                binary_lower_millionths=min(d.get('binary_lower_millionths',0) for d in both),
                components=both)

def support_radius(x,y,w,parity):
    _,_,r=kabsch(x,y,w,parity)
    return float(np.sqrt(np.sum(w*np.sum(r*r,axis=1))/w.sum()))
