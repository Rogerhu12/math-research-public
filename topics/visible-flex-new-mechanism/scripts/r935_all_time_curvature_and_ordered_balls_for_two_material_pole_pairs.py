"""Time-cell tests on actual curved material rows and both sources of selected ball partners."""
from math import comb
import numpy as np
from scipy.spatial import cKDTree
from r935_two_crossed_material_clocks_and_their_actual_cartesian_position_jets import full_numerator,evalp,recip
from r935_positive_material_time_denominator_and_true_projective_spatial_jets import product
from r935_the_finite_cayley_rotation_of_the_actual_projective_cartesian_taylor_jet import bernstein


def bprod(a,b,fn):
    m=len(a)-1;n=len(b)-1
    out=np.zeros((m+n+1,)+fn(a[0],b[0]).shape)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=float(comb(m,i)*comb(n,j)/comb(m+n,i+j))*fn(x,y)
    return out


def dot(x,y):return np.sum(x*y,axis=-1)
def scale(s,v):return s[...,None]*v
def Bscalar(x,y):return bprod(x,y,np.multiply)
def Bvec(x,y):return bprod(x,y,scale)


def raise_degree(a,n):
    p=len(a)-1
    if p==n:return a
    if p>n:raise ValueError('cannot lower a Bernstein degree by elevation')
    one=np.ones((n-p+1,)+(1,)*(a.ndim-1))
    return Bscalar(a,one)


def minus(a,b):
    d=max(len(a),len(b))-1
    return raise_degree(a,d)-raise_degree(b,d)


def points(N,D,t):
    return product(recip(evalp(D,t)),evalp(N,t))


def featured(N,D,tau,times,count):
    nodes=set();pairs=set()
    for t in times:
        y=points(N,D,t)
        T=y[:,1:3];W=np.cross(T[:,0],T[:,1]);w=np.linalg.norm(W,axis=1)
        if np.any(w<=0):raise ValueError('singular held material at a feature load')
        normal=W/w[:,None];C=T@T.transpose(0,2,1);L=np.linalg.inv(np.linalg.cholesky(C))
        A=np.einsum('nij,nj->ni',y[:,3:],normal)
        H=np.stack((A[:,0],A[:,1],A[:,1],A[:,2]),axis=-1).reshape(-1,2,2)
        eig=np.linalg.eigvalsh(L@H@L.transpose(0,2,1))
        for i in np.argsort(np.max(abs(eig),axis=1))[-count:]:nodes.add(int(i))
        pos=y[:,0];tree=cKDTree(pos);ix=np.arange(len(pos))
        for sign in (-1,1):
            dist,nb=tree.query(pos+sign*tau*normal,k=2)
            j=np.where(nb[:,0]==ix,nb[:,1],nb[:,0])
            v=pos[j]-pos
            residual=np.sum(v*v,axis=1)-2*sign*tau*np.sum(normal*v,axis=1)
            for i in np.argsort(residual)[:count]:
                pairs.update(((int(i),int(j[i])),(int(j[i]),int(i))))
    return sorted(nodes),sorted(pairs)


def terms(N,D):
    d=D[:,:,0];X=N[:,:,0];Td=[]
    for i in (1,2):Td.append(minus(Bvec(d,N[:,:,i]),Bvec(D[:,:,i],X)))
    W=bprod(Td[0],Td[1],np.cross)
    d2=Bscalar(d,d);U=[]
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
        v=minus(Bvec(d2,N[:,:,k]),Bvec(Bscalar(d,D[:,:,k]),X))
        v=minus(v,Bvec(Bscalar(d,D[:,:,i]),N[:,:,j]))
        v=minus(v,Bvec(Bscalar(d,D[:,:,j]),N[:,:,i]))
        v=minus(v,-2*Bvec(Bscalar(D[:,:,i],D[:,:,j]),X))
        U.append(v)
    return d,X,Td,W,U


def all_time(c,p,x,spec,tau,cfg):
    N,D=full_numerator(c,p,x,spec)
    bending,pairs=featured(N,D,tau,cfg['feature_loads'],cfg['feature_count'])
    chosen=sorted(set(bending)|{k for pair in pairs for k in pair});index={k:j for j,k in enumerate(chosen)}
    bi=np.asarray([index[k] for k in bending],int)
    a=np.asarray([index[i] for i,j in pairs],int);b=np.asarray([index[j] for i,j in pairs],int)
    N=N[:,chosen];D=D[:,chosen];report=[]
    for l,r in zip(cfg['cuts'][:-1],cfg['cuts'][1:]):
        NN=bernstein(N,(l,r));DD=bernstein(D,(l,r))
        d,X,T,W,U=terms(NN,DD)
        mid=points(N,D,(l+r)/2);v=np.cross(mid[:,1],mid[:,2]);v/=np.linalg.norm(v,axis=1)[:,None]
        projected=np.sum(v[None]*W,axis=-1)
        G=[Bscalar(projected[:,bi],bprod(T[i][:,bi],T[j][:,bi],dot))
           for i,j in ((0,0),(0,1),(1,1))]
        B=[tau*Bscalar(d[:,bi],bprod(W[:,bi],u[:,bi],dot)) for u in U]
        km=[]
        for sign in (-1,1):
            v0,v1,v2=[minus(g,sign*z) for g,z in zip(G,B)]
            H=np.stack((v0,v1,v1,v2),axis=-1).reshape(v0.shape+(2,2))
            L=c.L[np.asarray(bending)]
            km.append(np.linalg.eigvalsh(L[None]@H@L.transpose(0,2,1)[None])[...,0])
        # Explicitly selected ordered sources include both orientations from the independent feature samples.
        E=minus(Bvec(d[:,a],X[:,b]),Bvec(d[:,b],X[:,a]))
        e2=bprod(E,E,dot);den=Bscalar(d[:,a],d[:,b])
        left=Bscalar(projected[:,a],e2);coupled=2*tau*Bscalar(den,bprod(W[:,a],E,dot))
        bm=[minus(left,sign*coupled) for sign in (-1,1)]
        curvature_min=float(min(np.min(q) for q in km));ball_min=float(min(np.min(q) for q in bm))
        area_min=float(np.min(projected));squared_min=float(np.min(e2))
        report.append(dict(interval=[l,r],minimum_projected_area_coefficient=area_min,
                   minimum_curvature_PSD_coefficient=curvature_min,minimum_two_sign_ball_coefficient=ball_min,
                   minimum_distinct_squared_chord_coefficient=squared_min,
                   sufficient_floating_curvature_pass=area_min>0 and curvature_min>=0,
                   sufficient_floating_ball_pass=area_min>0 and ball_min>=0 and squared_min>0))
    return dict(material_indices=bending,material_labels=c.labels[bending].tolist(),ordered_pairs=pairs,
                pair_labels=[[c.labels[i].tolist(),c.labels[j].tolist()] for i,j in pairs],
                interval_rows=report,whole_material_enclosure=False,directed_rounding=False)
