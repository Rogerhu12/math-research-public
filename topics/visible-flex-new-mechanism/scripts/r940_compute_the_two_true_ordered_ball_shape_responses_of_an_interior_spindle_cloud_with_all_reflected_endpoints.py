"""First variations of both directed rolling tests on the same labelled physical point cloud."""
from scipy.spatial import cKDTree
import numpy as np


def retain_worst(ids, values, count):
    if len(values)<=count:return np.arange(len(values))
    return np.argpartition(values,len(values)-count)[-count:]


def contacts(states, hard, orientation, r):
    points=np.vstack([*[d['W'][0] for d in states],hard['X']])
    normals=np.vstack([*[orientation*d['N'] for d in states],hard['N']])
    count=len(points)
    refl=np.array([1.,1.,-1.])
    P=np.concatenate((points,points*refl))
    N=np.concatenate((normals,normals*refl))
    base=np.tile(np.arange(count),2)
    side=np.r_[np.zeros(count,int),np.ones(count,int)]
    _,unique=np.unique(P,axis=0,return_index=True)
    P=P[unique];N=N[unique];base=base[unique];side=side[unique]
    tree=cKDTree(P);chosen=set()
    for sign in (-1,1):
        for offset in (r,.94*r,.86*r):
            for start in range(0,len(P),400):
                ix=np.arange(start,min(len(P),start+400))
                _,target=tree.query(P[ix]+sign*offset*N[ix],k=min(13,len(P)))
                source=np.broadcast_to(ix[:,None],target.shape).ravel();target=target.ravel()
                d=P[target]-P[source];h=np.linalg.norm(d,axis=1);ok=h>.001
                source=source[ok];target=target[ok];d=d[ok];h=h[ok]
                score=2*sign*np.sum(N[source]*d,axis=1)/h**2
                pen=r-np.linalg.norm(d-sign*r*N[source],axis=1)
                for q in (score,pen):
                    picks=retain_worst(source,q,14)
                    for a,b in zip(source[picks],target[picks],strict=True):chosen.add((int(a),int(b),sign))
    a,b,s=np.array(sorted(chosen)).T
    D=P[b]-P[a];h2=np.sum(D*D,axis=1);v=D-s[:,None]*r*N[a]
    inv=2*s*np.sum(N[a]*D,axis=1)/h2
    pen=r-np.linalg.norm(v,axis=1)
    selected=[]
    for sign in (-1,1):
        ii=np.flatnonzero(s==sign)
        for values in (inv,pen):
            selected.extend(ii[retain_worst(ii,values[ii],150)])
    take=np.unique(selected);a=a[take];b=b[take];s=s[take]
    return dict(P=P,N=N,original=points,orientation=orientation,base=base,side=side,free_count=count-len(hard['X']),
                a=a,b=b,sgn=s,inv=inv[take],pen=pen[take],radius=r)


def responses(C,fields):
    a,b,s=C['a'],C['b'],C['sgn'];r=C['radius']
    P,N=C['P'],C['N'];base=C['base']
    endpoints=np.unique(np.r_[a,b]);trace=np.full(len(P),-1,int);trace[endpoints]=np.arange(len(endpoints))
    a0,b0=trace[a],trace[b];mapid,reverse=np.unique(base[endpoints],return_inverse=True)
    X=C['original'][mapid];sign=np.ones((len(endpoints),3));sign[:,2]-=2*C['side'][endpoints]
    D=P[b]-P[a];h2=np.sum(D**2,axis=1);nu=N[a]
    direction=D-s[:,None]*r*nu;direction/=np.linalg.norm(direction,axis=1)[:,None]
    I=np.empty((len(a),len(fields)));E=np.empty_like(I)
    for j,f in enumerate(fields):
        stored=f.scalar(X);ids,val,gradient=stored[:3]
        scalar=np.zeros(len(X));g=np.zeros((len(X),3))
        scalar[ids]=np.asarray(val).reshape(-1);g[ids]=gradient
        if np.any(abs(scalar[mapid>=C['free_count']])>1.e-12) or np.any(abs(g[mapid>=C['free_count']])>1.e-11):
            raise ArithmeticError('A proposed support meets a fixed hard point')
        dX=f.e*scalar[reverse,None]*sign
        grad=g[reverse]*sign;axis=f.e*sign;n=N[endpoints]
        dN=-np.sum(axis*n,axis=1)[:,None]*(grad-n*np.sum(n*grad,axis=1)[:,None])
        diff=dX[b0]-dX[a0]
        I[:,j]=(2*s*(np.sum(dN[a0]*D,axis=1)+np.sum(nu*diff,axis=1))-2*C['inv']*np.sum(D*diff,axis=1))/h2
        E[:,j]=-np.sum(direction*(diff-s[:,None]*r*dN[a0]),axis=1)
    return I,E


def new_directions(C,hard,spatial):
    cap=cKDTree(hard['cover']);waist=cKDTree(hard['X'])
    fields=[];centers=[]
    for band in ('inv','pen'):
        for sign in (-1,1):
            a,b=C['a'],C['b']
            order=np.flatnonzero(C['sgn']==sign);order=order[np.argsort(C[band][order])[::-1]]
            selected=0
            for j in order:
                for idx in (a[j],b[j]):
                    i=C['base'][idx]
                    if i>=C['free_count']:continue
                    X=C['original'][i]
                    if any(np.linalg.norm(X-Y)<.045 for Y in centers):continue
                    room=min(cap.query(X)[0]-float(hard['fill']),waist.query(X)[0],X[2]-.052)-.001
                    radii=np.unique(np.minimum([.07,.18],.90*room))
                    radii=radii[radii>.022]
                    if not len(radii):continue
                    centers.append(X);selected+=1
                    mirror=np.array([1.,1.,1.-2*C['side'][idx]])
                    normal=C['N'][idx]*mirror;d=(C['P'][b[j]]-C['P'][a[j]])*mirror
                    tang=d-normal*(d@normal)
                    if np.linalg.norm(tang)<1.e-8:continue
                    tang/=np.linalg.norm(tang)
                    for R in radii:
                        for kind in (1,2):fields.append(spatial.tm.Field(X,normal,tang,float(R),kind))
                        # An opposite pair of displaced linear kernels permits an actual normal displacement
                        # at the contact while cancelling its tangential derivative along the common axis.
                        rside=float(min(R,.65*room))
                        if rside>.022:
                            for side in (-1,1):
                                fields.append(spatial.tm.Field(X+side*.3*rside*tang,normal,tang,rside,1))
                if selected>=5:break
    return fields
