"""Whole-face supporting planes and exact integer comparisons for both ordered PL distances."""
from fractions import Fraction
from math import isqrt
import numpy as np
from scipy.spatial import cKDTree
SCALE=1<<24
NORMAL_SCALE=1<<26


def rotate(x,yaw):
    a,b,d=map(int,yaw)
    if d<=0 or a*a+b*b!=d*d:raise ValueError('the chosen physical yaw is not exactly circular')
    v=np.asarray(x);out=v.copy()
    out[...,0]=(a*v[...,0]-b*v[...,1])/d
    out[...,1]=(b*v[...,0]+a*v[...,1])/d
    return out


def nearest_vectors(p,tri):
    """Project separately onto every closed triangle, including all its edges."""
    ab=tri[:,1]-tri[:,0];ac=tri[:,2]-tri[:,0]
    n=np.cross(ab,ac);sq=np.sum(n*n,axis=1)
    h=p-tri[:,0];a=np.einsum('ij,ij->i',np.cross(h,ac),n)
    b=np.einsum('ij,ij->i',np.cross(ab,h),n)
    interior=(sq>0)&(a>=0)&(b>=0)&(a+b<=sq)
    cp=tri[:,0].copy()
    cp[interior]+=(a[interior,None]*ab[interior]+b[interior,None]*ac[interior])/sq[interior,None]
    best=np.sum((p-cp)**2,axis=1)
    for j in range(3):
        start=tri[:,j];edge=tri[:,(j+1)%3]-start
        den=np.sum(edge*edge,axis=1)
        t=np.divide(np.sum((p-start)*edge,axis=1),den,out=np.zeros_like(den),where=den>0)
        hit=start+edge*np.clip(t,0.,1.)[:,None]
        dist=np.sum((p-hit)**2,axis=1);better=dist<best
        cp[better]=hit[better];best[better]=dist[better]
    ray=p-cp;length=np.linalg.norm(ray,axis=1)
    if not np.isfinite(length).all():raise ValueError('nonfinite closed-face projection')
    normal=np.divide(ray,length[:,None],out=np.zeros_like(ray),where=length[:,None]>0.)
    # A zero distance cannot give a positive baseline witness. An actual unit vector
    # still defines valid plane cuts at later heights.
    normal[length==0.,2]=1.
    return normal,length


def witness(grid,columns,index,yaw,order):
    faces=np.asarray(grid['faces']);labels=np.asarray(grid['piece'])
    x=np.asarray(grid['vertices']);moving=np.all(labels[faces]<=1,axis=1)
    if not np.any(np.any(faces[moving]==index,axis=1)):raise ValueError('inactive source was selected')
    p=x[index];target=x[faces].copy()
    if order=='forward':p=rotate(p,yaw)
    elif order=='reverse':target[moving]=rotate(target[moving],yaw)
    else:raise ValueError('unknown ordering')
    normals,dist=nearest_vectors(p,target)
    offsets=np.einsum('ij,ikj->ik',normals,p-target)
    return dict(order=order,index=int(index),yaw=list(map(int,yaw)),normal=normals,offset=offsets,
                base=float(np.min(dist)),faces=faces,moving=moving,basis=columns)


def variations(w,ids,faces):
    """Physical position Jacobians for the named source and opposing target vertices."""
    B=w['basis'];ix=w['index'];a,b,d=w['yaw']
    rot=np.array([[a,-b,0],[b,a,0],[0,0,d]],float)/d
    normal=w['normal'][faces]
    bs=(normal@rot if w['order']=='forward' else normal)@B[ix]
    nt=normal.copy()
    if w['order']=='reverse':
        keep=w['moving'][faces];nt[keep]=normal[keep]@rot
    return bs-np.einsum('fc,fck->fk',nt,B[ids])


def options(grid,B,count,yaw_count,trust):
    facts=sorted(grid['stats']['per_yaw'],key=lambda v:Fraction(v['num'],v['den']),reverse=True)
    P=np.asarray(grid['vertices']);F=np.asarray(grid['faces'])
    moving=np.all(np.asarray(grid['piece'])[F]<=1,axis=1)
    ids=np.unique(F[moving]);tree=cKDTree(P[np.unique(F)])
    shift=np.linalg.norm(np.sum(abs(B[ids])*trust[None,None,:],axis=-1),axis=-1)
    raw=[];seen=set()
    for v in facts[:yaw_count]:
        f=tuple(map(int,v['rotation_cos_sin_den']))
        if f[0]==f[2] and f[1]==0:continue
        candidates=[int(v['source_vertex'])]
        upper,_=tree.query(rotate(P[ids],f))
        likely=np.argsort(-(upper+shift),kind='stable')
        candidates.extend(int(ids[j]) for j in likely[:2] if shift[j]>0.)
        for order,y in [('forward',f),('reverse',(f[0],-f[1],f[2]))]:
            for ix in candidates:
                key=(ix,order,y)
                if key in seen:continue
                seen.add(key);w=witness(grid,B,ix,y,order)
                i,j=np.unravel_index(np.argmin(w['offset']),w['offset'].shape)
                grad=variations(w,np.array([F[i,j]]),np.array([i]))[0]
                w['score']=w['base']+float(np.abs(grad)@trust)
                raw.append(w)
    if not raw:raise ValueError('no positive-yaw moving witness')
    kept=[]
    for order in ('forward','reverse'):
        pool=[w for w in raw if w['order']==order]
        if pool:kept.append(max(pool,key=lambda w:w['base']))
    names={(w['order'],w['index'],tuple(w['yaw'])) for w in kept}
    for w in sorted(raw,key=lambda z:-z['score']):
        key=(w['order'],w['index'],tuple(w['yaw']))
        if key not in names:kept.append(w);names.add(key)
        if len(kept)>=count:break
    return kept


def args(w):
    return dict(order=w['order'],index=w['index'],yaw=w['yaw'],baseline_separation=w['base'])


def integer_mesh(P,faces):
    x=np.asarray(P,float)
    if not np.isfinite(x).all() or np.max(np.abs(x))*SCALE>=2**28:
        raise ValueError('working range of the directed int64 diameter was exceeded')
    v=np.rint(x*SCALE).astype(np.int64)
    ids=np.unique(faces);others=v[ids]
    d2=-1;pair=None
    for start in range(0,len(ids),96):
        diff=others[start:start+96,None,:]-others[None,:,:]
        sq=np.einsum('ijk,ijk->ij',diff,diff)
        i,j=np.unravel_index(np.argmax(sq),sq.shape)
        if int(sq[i,j])>d2:d2=int(sq[i,j]);pair=[int(ids[start+i]),int(ids[j])]
    root=isqrt(d2)
    return v,root+(root*root<d2)+2,pair,d2


def certificate(w,v,diam,pair,d2):
    fi=w['faces'];a,b,d=w['yaw'];m=np.rint(w['normal']*NORMAL_SCALE).astype(np.int64)
    if np.any(~np.any(m,axis=1)):raise ValueError('zero integer face covector')
    def image(row,turn):
        x,y,z=map(int,row)
        if turn:return (a*x-b*y,b*x+a*y,d*z)
        return (d*x,d*y,d*z)
    src=image(v[w['index']],w['order']=='forward')
    lo=None;limiting=None
    for i,face in enumerate(fi):
        normal=tuple(map(int,m[i]));n2=sum(j*j for j in normal)
        n=isqrt(n2);n+=n*n<n2
        tight=None;vertex=None
        for j in face:
            x=image(v[int(j)],w['order']=='reverse' and bool(w['moving'][i]))
            dot=sum(k*(s-y) for k,s,y in zip(normal,src,x,strict=True))
            if tight is None or dot<tight:tight,vertex=dot,int(j)
        val=Fraction(max(0,tight),n*d)
        if lo is None or val<lo:lo,limiting=val,[i,vertex]
    left=max(Fraction(0),lo-2);ratio=left/diam
    return dict(**args(w),all_target_triangles=len(fi),limiting_face_vertex=limiting,
                lower=str(left/SCALE),diameter_upper=str(Fraction(diam,SCALE)),integer_diameter_pair=pair,
                integer_squared_diameter=d2,dyadic_scale=SCALE,lower_ratio=str(ratio),
                at_least_three_tenths=ratio>=Fraction(3,10),smooth_transfer_required=True)


def check_at(grid,wlist):
    v,d,pair,d2=integer_mesh(grid['vertices'],grid['faces'])
    return [certificate(w,v,d,pair,d2) for w in wlist]
