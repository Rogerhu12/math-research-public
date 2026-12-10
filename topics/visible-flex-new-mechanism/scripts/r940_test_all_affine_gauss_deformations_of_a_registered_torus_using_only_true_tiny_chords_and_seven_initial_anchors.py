"""Test registered affine-Gauss families using small material chords and the required reach."""
import numpy as np
from scipy.linalg import qr
from flint import arb,arb_mat
import sparse_affine_normal_rows as fixed
from joint_period_physical_torus_step import points


def vertices(A,t,q):
    X,_,n,_=A.frame(t,q);return np.column_stack((X,n))


def choose_anchors(A,m):
    q=points((11,13),.246);Z=vertices(A,0.,q)
    if m==6:Z=Z[:,:3]
    z=Z.copy();z[:,3:]*=A.r
    _,_,p=qr((z[1:]-z[0]).T,pivoting=True,mode='economic')
    selected=np.r_[0,p[:z.shape[1]]+1]
    return q[selected],Z[selected]


def cols(diff,r,m):
    return fixed.columns(diff[:,:3],r*diff[:,3:],m)


def uncertainty(z,err,r):
    return [fixed.interval(x,err)*(r if i>=3 else 1) for i,x in enumerate(z)]


def secants(pair,err,r):
    left,right=pair
    return [[b-a for a,b in zip(uncertainty(x,err,r),uncertainty(y,err,r))] for x,y in zip(left,right)]


def row(d,m):
    if m==3:return [sum(x*x for x in d[:3]),2*sum(x*y for x,y in zip(d[:3],d[3:])),sum(y*y for y in d[3:])]
    n=3 if m==6 else 6
    return [d[i]*d[j]*(1 if i==j else 2) for i in range(n) for j in range(i,n)]


def diameter_leverage(anchors,initial,pre):
    n=len(anchors)-1
    U=arb_mat([[anchors[j+1][i]-anchors[0][i] for j in range(n)] for i in range(n)])
    F=pre*U
    error=max(sum((abs(F[i,j]-int(i==j)) for i in range(n)),arb(0)).upper() for j in range(n))
    if not error<1:return None
    return max((sum((abs(sum((pre[i,j]*z[j] for j in range(n)),arb(0))) for i in range(n)),arb(0))/(1-error)).upper() for z in initial)


def interval_correlation(a,b,C,w):
    n=len(a)
    Z=arb_mat([u+[-v for v in t] for u,t in zip(a,b)])*C
    P=arb_mat([u+t for u,t in zip(a,b)])*C
    q=max(sum((abs(Z[i,j]-int(i==j))*w[i]/w[j] for j in range(n)),arb(0)).upper() for i in range(n))
    p=max(sum((abs(P[i,j])*w[i]/w[j] for j in range(n)),arb(0)).upper() for i in range(n))
    return ((1-q)/p).lower() if q<1 and p>0 else None


def true_metric_floor(delta,h):
    if not 0<h<1:return 0.
    lo=0.;hi=min(.99,float(delta.upper()))
    for _ in range(42):
        mid=(hi+lo)*.5;e=fixed.exact_float(mid);gamma=(1+e)/(1-e);k=(gamma.sqrt()*h.asin()).upper()
        if not k<1:
            hi=mid;continue
        ratio=gamma*(k.asin()/k)**2;threshold=(ratio-1)/(ratio+1)
        if delta>threshold:lo=mid
        else:hi=mid
    return lo


def binary_matrix(M):
    return arb_mat([[fixed.exact_float(v) for v in row] for row in M])


def run(A,ta,tb,bank,m,anchor_data):
    q,dirs=bank[:2];anchors,zanchor=anchor_data;r=A.r;R=fixed.exact_float(r)
    augmented=zanchor.copy();augmented[:,3:]*=r
    pre=np.linalg.inv((augmented[1:]-augmented[0]).T);IP=binary_matrix(pre)
    results=[];save={'anchors':anchors,'initial_inverse':pre}
    for power in (8,12,15):
        width=2.**(-power);minus=(q-width*dirs/2)%1.;plus=(q+width*dirs/2)%1.
        both=np.vstack((minus,plus));z0=vertices(A,0.,both)
        def sides(t):return np.split(z0 if t==0 else vertices(A,t,both),2)
        init=np.split(z0,2);left=sides(ta);right=sides(tb)
        a=cols(left[1]-left[0],r,m);b=cols(right[1]-right[0],r,m)
        scale=np.maximum(np.linalg.norm(a,axis=1)+np.linalg.norm(b,axis=1),1e-45)
        a/=scale[:,None];b/=scale[:,None];D=np.column_stack((a,-b))
        if np.linalg.cond(D)>1e15:continue
        C=np.linalg.inv(D);P=abs(np.column_stack((a,b))@C);v=np.ones(len(a))
        for _ in range(80):
            v=P@v+.05*v;v/=v.max();v=np.maximum(v,1e-12)
        W=1/v;save['endpoints_'+str(power)]=both;save['row_scale_'+str(power)]=scale;save['inverse_'+str(power)]=C;save['weights_'+str(power)]=W
        M=binary_matrix(C);sw=list(map(fixed.exact_float,W));ss=list(map(fixed.exact_float,scale));best=[]
        for err in ('0','1e-14','1e-12','1e-10','1e-9','1e-8','1e-7'):
            rad=arb(err);an=[uncertainty(z,rad,R) for z in zanchor];zi=secants(init,rad,R)
            leverage=diameter_leverage(an,zi,IP)
            if leverage is None:break
            a=[[x/ss[i] for x in row(d,m)] for i,d in enumerate(secants(left,rad,R))]
            b=[[x/ss[i] for x in row(d,m)] for i,d in enumerate(secants(right,rad,R))]
            floor=interval_correlation(a,b,M,sw)
            if floor is None:break
            h=(5*leverage).upper();eps=true_metric_floor(floor,h) if floor>0 and h<1 else 0.
            best.append([err,str(floor),str(h),eps])
            if eps<1e-6:break
        results.append(dict(power=power,conditional_bounds=best))
    return results,save
