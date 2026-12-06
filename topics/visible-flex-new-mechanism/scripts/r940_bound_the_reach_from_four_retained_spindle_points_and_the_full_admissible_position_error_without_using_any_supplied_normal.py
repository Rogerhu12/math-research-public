"""Read four retained physical points and bound the radius for which a single unit normal can satisfy all three chord inequalities."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import isqrt
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.spatial import cKDTree

signs=np.array([(1,a,b) for a,b in product((-1,1),repeat=2)])
def q(x):return Q(float(x))
def sub(a,b):return [x-y for x,y in zip(a,b)]
def dot(a,b):return sum((x*y for x,y in zip(a,b)),Q(0))
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def root_upper(a,bits=120):
    s=1<<bits;z=isqrt((a.numerator*s*s)//a.denominator)
    return Q(z+int(z*z*a.denominator<a.numerator*s*s),s)


def exact(points,r,e):
    P=[[q(v) for v in row] for row in points]
    d=[sub(v,P[0]) for v in P[1:]]
    cols=[cross(d[1],d[2]),cross(d[2],d[0]),cross(d[0],d[1])]
    det=dot(d[0],cols[0])
    if not det:return None
    dd=2*e
    b=[dot(t,t)/(2*r) if not dd else (root_upper(dot(t,t))+dd)**2/(2*r)+dd for t in d]
    vv=[]
    for sigma in signs:
        n=[sum(int(s)*h*v[k]/det for s,h,v in zip(sigma,b,cols)) for k in range(3)]
        vv.append(dot(n,n))
    return max(vv)


def candidates(W,N,K,r,limit):
    X=W[0];tree=cKDTree(X);active=[];best={}
    for p in np.argsort(-abs(K).max(axis=1)):
        if len(active)>=limit:break
        if any(np.linalg.norm(X[p]-X[j])<.003 for j in active):continue
        active.append(int(p));ids=np.asarray(tree.query_ball_point(X[p],.052),int);D=X[ids]-X[p];d=np.linalg.norm(D,axis=1)
        keep=(d>.0009)&(d<.052);ids,D,d=ids[keep],D[keep],d[keep]
        if len(ids)<3:continue
        n=N[p];b=W[1,p]/np.linalg.norm(W[1,p]);v=np.cross(n,b)
        angle=np.mod(np.arctan2(D@v,D@b),2*np.pi)
        signed=2*abs(D@n)/d**2
        radial=np.digitize(d,[.0035,.008,.016,.031])
        bins=radial*32+np.minimum(31,(angle*(16/np.pi)).astype(int))
        idx=np.array([t[np.argmax(signed[t])] for group in np.unique(bins) if len(t:=np.flatnonzero(bins==group))])
        # Bound memory by streaming independent triples. No original normal enters their radius test.
        arr=D[idx];dist=d[idx];choices=ids[idx]
        if len(choices)<3:continue
        for i in range(len(arr)-2):
            jj,kk=np.triu_indices(len(arr)-i-1,1);j1=jj+i+1;k1=kk+i+1
            d1,d2,d3=arr[i],arr[j1],arr[k1]
            a=np.cross(d2,d3);b1=np.cross(d3,d1);c=np.cross(d1,d2)
            det=a@d1;mask=abs(det)>1e-16
            if not mask.any():continue
            j1,k1=j1[mask],k1[mask];det,a,b1,c=det[mask],a[mask],b1[mask],c[mask]
            for ep in (0.,1e-7,1e-6,3e-6,1e-5):
                u=((dist+2*ep)**2/(2*r)+2*ep)
                A=(a*(u[i]/det)[:,None]);B=b1*(u[j1]/det)[:,None];C=c*(u[k1]/det)[:,None]
                maxsquare=np.max([np.einsum('ij,ij->i',z,z) for s in signs for z in (A+s[1]*B+s[2]*C,)],axis=0);at=int(np.argmin(maxsquare))
                address=(int(p),int(choices[i]),int(choices[j1[at]]),int(choices[k1[at]]))
                item=(float(maxsquare[at]),address)
                if ep not in best or item<best[ep]:best[ep]=item
    return [(e,v[0],v[1]) for e,v in best.items()],active


def fixture():
    h=Q(1,32);z=h*h/2
    P=np.array([[0,0,0],[float(h),0,-float(z)],[-float(h),0,-float(z)],[0,float(h),-float(z)]])
    expected=(1+h*h/4)**2*(1+h*h)
    if exact(P,Q(1),Q(0))!=expected:raise ArithmeticError("Symmetric dyadic curvature fixture failed")
    if exact(P,Q(2),Q(1,100000000))>=1:raise ArithmeticError("The fixed-radius error absorption fixture failed")
    if exact(np.zeros((4,3)),Q(1),Q(0)) is not None:raise ArithmeticError("A coplanar fixture was counted as full rank")


def main(cfg,src,out):
    fixture()
    tic=time.perf_counter();r=Q(cfg['necessary_radius']);reports=[]
    for case in cfg['fields']:
        with np.load(src/case['file']) as obj:
            W,N,K=obj['W'],obj['N'],obj['K'];uv=obj['coordinate']
        rec,centers=candidates(W,N,K,float(r),cfg['selection_centers']);unique={};items=[]
        for ep,raw,ids in rec:
            if ids not in unique:
                P=W[0,list(ids)];z=exact(P,r,Q(0))
                if z is None:continue
                low=Q(0);high=Q(1,1000)
                if z<1:
                    if exact(P,r,high)<1:raise ArithmeticError("The point-error budget exceeds the search interval")
                    for _ in range(47):
                        m=(low+high)/2
                        if exact(P,r,m)<1:low=m
                        else:high=m
                witness=exact(P,r,low);top=root_upper(z)*r
                unique[ids]=dict(indices=list(ids),material=uv[list(ids)].tolist(),world=P.tolist(),
                    exact_position_radius_upper=str(top),position_radius_float=float(top),
                    Euclidean_error_per_point=str(low),Euclidean_error_float=float(low),
                    outward_unit_norm_squared=str(witness),normal_squared_float=float(witness),
                    center_curvatures=K[ids[0]].tolist(),chord_lengths=np.linalg.norm(P[1:]-P[0],axis=1).tolist())
            items.append(dict(selection_point_error=ep,max_norm_squared_float=raw,certificate=unique[ids]))
        if not items:raise ArithmeticError("No nondegenerate retained four-point stencil")
        best=max((v['certificate'] for v in items),key=lambda row:row['Euclidean_error_float'])
        rr=min((v['certificate'] for v in items),key=lambda row:row['position_radius_float'])
        (out/('four-real-point-stencils-'+case['label']+'.json')).write_text(json.dumps(items,allow_nan=False))
        record=dict(shape=case['label'],centers_examined=len(centers),points=len(uv),best_robust_position_error=best['Euclidean_error_float'],
                    exact_dyadic_cloud_radius_upper=rr['position_radius_float'],material=best['material'],chord_lengths=best['chord_lengths'],
                    actual_geometric_positions_require_separate_enclosures=True)
        reports.append(record);(out/'summary.json').write_text(json.dumps(dict(seconds=time.perf_counter()-tic,radius=str(r),cases=reports)))
        print('REGISTERED_FOUR_RETAINED_POINTS',json.dumps(record,allow_nan=False),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
