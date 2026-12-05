"""Opposite interior/exterior ball separation on stored true jets. Point-to-ball checks use a different inequality."""
from fractions import Fraction
import numpy as np
from scipy.spatial import cKDTree
from flint import arb,ctx
import r939_repair_ordered_ball_contacts_by_independent_finite_polar_rotations_and_all_three_cartesian_bridge_displacements as original


def frame(j,p,nn):
    z=original.augment(j,p,nn)
    x=z[0]
    normal=np.cross(z[2],z[1])
    normal/=np.linalg.norm(normal,axis=-1)[:,None]
    return z,x,normal


def pairs(x,n,r,count=25):
    tree=cKDTree(x-r*n)
    dist,ids=tree.query(x+r*n,k=3)
    rows=np.arange(len(x))
    first=np.where(ids[:,0]==rows,1,0)
    other=ids[rows,first]
    v=2*r-dist[rows,first]
    picks=np.argsort(v)[-min(len(v),max(5*count,100)):]
    order=picks[::-1]
    out=[]
    for i in order:
        q=other[i]
        if all(np.linalg.norm(x[i]-x[a])>.10 or np.linalg.norm(x[q]-x[b])>.10 for a,b in out):
            out.append((i,q))
        if len(out)==count:break
    if len(out)==0:raise ValueError('no distinct normal pair')
    return v.max(),np.array(out,dtype=int)


def radius_bound(x,n,i,k):
    d=x[i]-x[k]
    ds=np.sum(d*d,axis=-1)
    a=np.abs(np.einsum('ij,ij->i',d,n[i]+n[k]))
    b=np.sum((n[i]-n[k])**2,axis=-1)
    den=a+np.sqrt(a*a+ds*b)
    return ds/np.maximum(den,1e-300)


def scan(j,p,nn,target):
    z,x,n=frame(j,p,nn)
    v,pick=pairs(x,n,target)
    lo=0.;hi=1.3*target
    _,large=pairs(x,n,hi)
    seen=[pick,large]
    for _ in range(12):
        mid=(lo+hi)/2
        q,ids=pairs(x,n,mid,5);seen.append(ids)
        if q>1e-12:hi=mid
        else:lo=mid
    combos=np.concatenate(seen)
    rs=radius_bound(x,n,combos[:,0],combos[:,1]);a,b=combos[rs.argmin()]
    return dict(target=float(target),excess=float(v),bracket=[float(lo),float(hi)],
                radius_upper_pair=float(rs.min()),ids=[int(a),int(b)],distance=float(np.linalg.norm(x[a]-x[b])))


def cert(j,p,nn,ids):
    def cast(x):
        f=Fraction.from_float(float(x))
        return arb(f.numerator)/f.denominator
    def dot(x,y):return sum(a*b for a,b in zip(x,y))
    def side(i):
        if i>=len(j[0]):return list(map(cast,p[i-len(j[0])])),list(map(cast,nn[i-len(j[0])]))
        t=list(map(cast,j[1,i]));u=list(map(cast,j[2,i]))
        return list(map(cast,j[0,i])),[u[(k+1)%3]*t[(k+2)%3]-u[(k+2)%3]*t[(k+1)%3] for k in range(3)]
    ctx.prec=160
    x,n=side(ids[0]);y,m=side(ids[1])
    ln,lm=dot(n,n).sqrt(),dot(m,m).sqrt()
    n=[v/ln for v in n];m=[v/lm for v in m]
    d=[a-b for a,b in zip(x,y)]
    ds=dot(d,d);a=abs(dot(d,[i+j for i,j in zip(n,m)]));v=[i-jj for i,jj in zip(n,m)]
    b=dot(v,v)
    return str(ds/(a+(a*a+ds*b).sqrt()))


def rows(j,p,nn,model,t,r,count):
    z,x,n=frame(j,p,nn)
    model.pieces(z,p)
    _,pick=pairs(x,n,r,count)
    i,b=pick.T
    chord=x[i]-x[b]+r*(n[i]+n[b])
    length=np.linalg.norm(chord,axis=-1)
    unit=chord/length[:,None]
    def contribution(ids,sign):
        P=np.stack([z[1,ids],z[2,ids]],axis=-1)
        Q=np.linalg.inv(P.swapaxes(-1,-2)@P)
        tangent=np.einsum('nij,naj,na->ni',Q,P,unit)
        Z=model.columns(ids)
        dn=-np.einsum('nma,na->nm',tangent[:,0,None,None]*Z[1]+tangent[:,1,None,None]*Z[2],n[ids])
        return sign*np.einsum('nma,na->nm',Z[0],unit)+r*dn
    grad=-(contribution(i,1)+contribution(b,-1))
    return (model.time(t)[None,:,None]*grad[:,None,:]).reshape(len(i),-1),2*r-length
