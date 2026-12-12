"""Choose independent signed material witnesses, then certify their quaternion bounds on the integer nets."""
from fractions import Fraction
from math import isqrt
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack
from scipy.spatial import ConvexHull
from direct_accepted_dyadic_world_and_protected_controls import cert,geom,parent,SH,DEN


def poses(X,Y,w,sign):
    x=X-w@X;y=Y-w@Y
    u,s,v=np.linalg.svd((w[:,None]*y).T@x)
    u[:,-1]*=sign*np.linalg.det(u@v)
    R=u@v;error=y-x@R.T
    return R,error,np.einsum('ic,ic->i',error,error)


def search(X,Y,sign,cap,ids=None):
    n=len(X);idx=np.arange(n)
    if ids is None:
        u=np.ones(n)/n;R,e,r=poses(X,Y,u,sign)
        # Expose spatially separated landmarks as well as the worst sites of the current physical alignment.
        picked=list(np.argpartition(r,-110)[-110:]);picked.extend(np.linspace(0,n-1,190,dtype=int))
        centers=np.column_stack((X,Y))
        nearest=np.full(n,np.inf);j=int(r.argmax())
        for k in range(120):
            picked.append(j);nearest=np.minimum(nearest,np.sum((centers-centers[j])**2,axis=1));j=int(nearest.argmax())
        ids=np.unique(picked)
    x,y=X[ids],Y[ids];m=len(x);w=np.ones(m)/m;best=w.copy();lower=0.;cuts=[];cache={}
    for iteration in range(92):
        R,e,allv=poses(x,y,w,sign);val=float(w@allv)
        if val>lower:best=w.copy();lower=val
        cuts.append(np.r_[-allv,1.])
        if iteration>14 and lower>(.313*cap)**2:break
        lp=linprog(np.r_[np.zeros(m),-1.],A_ub=np.array(cuts),b_ub=np.zeros(len(cuts)),
                   A_eq=np.r_[np.ones(m),0.][None],b_eq=[1.],bounds=[(0.,None)]*m+[(0.,None)],method='highs')
        if not lp.success:break
        if lp.x[-1]-lower<3e-9:break
        v=np.maximum(lp.x[:m],0.);v/=v.sum()
        # The one-dimensional exact-pose objective is concave; a short all-real search avoids degenerate single-site anchors.
        candidates=[v]+[(1-f)*best+f*v for f in (.15,.35,.65)]
        values=[z@poses(x,y,z,sign)[2] for z in candidates]
        w=candidates[int(np.argmax(values))]
        if np.max(abs(w-best))<1e-12:w=v
    integer=np.rint(best*2**30).astype(np.int64);keep=integer>0
    return ids[keep],integer[keep]


def rational_positions(K,q):
    return [cert.exact_point(K,pt) for pt in q]


def positive_definite(matrix):
    # Symmetric rational LDL elimination with positive pivots.
    a=[list(v) for v in matrix]
    for i in range(4):
        d=a[i][i]
        if d<=0:return False
        for j in range(i+1,4):
            for k in range(j,4):
                a[k][j]=a[j][k]=a[j][k]-a[j][i]*a[k][i]/d
    return True


def rigorous(x,y,weights,sign):
    w=[Fraction(int(k),int(sum(weights))) for k in weights]
    x=np.asarray(x,dtype=object);y=np.asarray(y,dtype=object).copy();y[:,2]*=sign
    x=x-np.array(w,dtype=object)@x;y=y-np.array(w,dtype=object)@y
    dot=lambda X,Y:sum(wi*sum(a*b for a,b in zip(s,t)) for wi,s,t in zip(w,X,Y))
    C=(np.array(w,dtype=object)[:,None]*y).T@x;tr=sum(C[i,i] for i in range(3))
    h=[C[2,1]-C[1,2],C[0,2]-C[2,0],C[1,0]-C[0,1]]
    P=[[tr,*h]]+[[h[i]]+[C[i,j]+C[j,i]-(tr if i==j else 0) for j in range(3)] for i in range(3)]
    unit=10**12;z=int(np.ceil(np.linalg.eigvalsh(np.asarray(P,float))[-1]*unit))+2
    while not positive_definite([[(Fraction(z,unit) if i==j else 0)-P[i][j] for j in range(4)] for i in range(4)]):
        z+=max(4,int(abs(z)*1e-12))
    value=dot(x,x)+dot(y,y)-2*Fraction(z,unit)
    return Fraction(isqrt(max(0,value.numerator)*unit**2//value.denominator),unit)


def labels(K,cap):
    sh=((25,29),(47,51),(53,57));off=(0.,.361,.734)
    q=np.unique(np.vstack([parent.points(s,h) for s,h in zip(sh,off)]),axis=0)
    B=geom.Basis(q,*SH,0)
    X,Y=[B.jets(k.astype(float)/cert.DEN)[:,0] for k in (K[0],K[-1])]
    picks=[]
    for sign in (1,-1):
        ix,w=search(X,Y,sign,float(cap))
        x,y=[rational_positions(k,q[ix]) for k in (K[0],K[-1])]
        val=rigorous(x,y,w,sign)
        if val<=Fraction(3,10)*cap:
            # Include all labels with the largest error for a near-optimal pose, not just those in the first finite bank.
            ww=np.zeros(len(X));ww[ix]=w/w.sum();_,_,v=poses(X,Y,ww,sign)
            cand=np.unique(np.r_[ix,np.argpartition(v,-190)[-190:],np.linspace(0,len(X)-1,130,dtype=int)])
            j,a=search(X,Y,sign,float(cap),cand)
            xx,yy=[rational_positions(k,q[j]) for k in (K[0],K[-1])]
            ff=rigorous(xx,yy,a,sign)
            if ff>val:ix,w,val=j,a,ff
        picks.append(dict(sign=sign,q=q[ix].tolist(),weights=list(map(int,w)),absolute=[val.numerator,val.denominator]))
    return picks


def rows(K,guards,cap):
    out=[]
    for item in guards:
        B=geom.Basis(np.array(item['q']),*SH,0)
        X,Y=[B.jets(k.astype(float)/DEN)[:,0] for k in (K[0],K[-1])]
        u=np.array(item['weights'],dtype=float);u/=u.sum();R,e,loss=poses(X,Y,u,item['sign'])
        def line(delta):return csr_matrix((B.b[0].T@delta).T.reshape(1,-1))
        y=line(-2*u[:,None]*e);x=line(2*u[:,None]*(e@R))
        out.append((y,x,float(u@loss-max(.3001*cap,min(.303*cap,np.sqrt(u@loss)*.999))**2)))
    return out


def end_bounds(K,ep,guards):
    cap=cert.diameter(K[0]);lo,q=cert.diameter_lower(K[0]);data=[];signs=[]
    for z in guards:
        x,y=[rational_positions(k,z['q']) for k in (K[0],K[-1])]
        w=np.array(z['weights'],dtype=np.int64);a=rigorous(x,y,w,z['sign'])
        data.append([a.numerator,a.denominator]);signs.append(a/cap)
    # A tested terminal chord gives an absolute image lower bound regardless of the position of its midpoint.
    pair=ep['terminal_pair'];x,y=rational_positions(K[-1],pair);ds=sum((a-b)**2 for a,b in zip(x,y))
    unit=10**11;L=Fraction(isqrt(ds.numerator*unit**2//ds.denominator),unit);image=(L-cap)/2
    return dict(valid=bool(image>0 and min(signs)>Fraction(3,10)),D=str(cert.aq(cap)),D_rational=[cap.numerator,cap.denominator],
                D_lower_rational=[lo.numerator,lo.denominator],D_lower_witness=q,
                signed=[str(cert.aq(s).lower()) for s in signs],image=str(cert.aq(image).lower()),terminal_pair=pair,absolute_signed=data)
