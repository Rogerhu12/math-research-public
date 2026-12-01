"""Exact per-cell lower bounds on the labelled rigid amplitude, with simultaneous mobile endpoints."""
from itertools import combinations,product
from fractions import Fraction
import numpy as np

CODES=tuple(product(range(3),repeat=3))

def davenport(C):
    trace=sum(C[i][i] for i in range(3))
    z=[C[1][2]-C[2][1],C[2][0]-C[0][2],C[0][1]-C[1][0]]
    return [[trace,*z]]+[[z[i],*[C[i][j]+C[j][i]-(trace if i==j else 0) for j in range(3)]] for i in range(3)]

def integer_coordinates(x,y):
    vals=np.concatenate((x,y),axis=0)
    if vals.ndim!=2 or vals.shape[1]!=3 or not np.isfinite(vals).all():raise ValueError('invalid material positions')
    rationals=[[float(v).as_integer_ratio() for v in row] for row in vals]
    scale=max(den for row in rationals for num,den in row)
    integers=[[num*(scale//den) for num,den in row] for row in rationals]
    return scale,integers[:len(x)],integers[len(x):]

def matrix(x,y,scale,ids,mass,threshold,parity):
    """Integer multiple of [(S-threshold^2)I-2K] on exactly the selected binary labels."""
    w=list(map(int,mass));total=sum(w)
    if not total or any(v<0 for v in w):raise ValueError('invalid contact weights')
    A=[[parity*x[j][0],x[j][1],x[j][2]] for j in ids];B=[y[j] for j in ids]
    ax=[sum(t*a[k] for t,a in zip(w,A)) for k in range(3)]
    by=[sum(t*b[k] for t,b in zip(w,B)) for k in range(3)]
    S=total*sum(t*sum(i*i+j*j for i,j in zip(a,b)) for t,a,b in zip(w,A,B))-sum(i*i+j*j for i,j in zip(ax,by))
    C=[[total*sum(t*a[i]*b[j] for t,a,b in zip(w,A,B))-ax[i]*by[j] for j in range(3)] for i in range(3)]
    K=davenport(C);num=threshold.numerator;den=threshold.denominator
    g=S*den**2-(num*total*scale)**2
    return [[(g if i==j else 0)-2*den**2*K[i][j] for j in range(4)] for i in range(4)]

def cell_data(axis,depth,index):
    den=1<<depth
    free=[i for i in range(4) if i!=axis]
    a=[den]*4
    for j,v in zip(free,index):a[j]=2*v-den
    return den,free,a

def controls(H,axis,depth,index):
    """Four times the tensor Bernstein coefficients, with the chart multiplied by its integer denominator."""
    _,free,a=cell_data(axis,depth,index)
    g=[sum(h*t for h,t in zip(row,a)) for row in H]
    c0=4*sum(t*v for t,v in zip(a,g))
    result=[]
    for code in CODES:
        v=c0
        for i,k in enumerate(free):
            v+=8*code[i]*g[k]+16*int(code[i]==2)*H[k][k]
            for j in range(i):
                v+=8*code[i]*code[j]*H[k][free[j]]
        result.append(v)
    return result

def pose_num(axis,depth,index):
    den,free,a=cell_data(axis,depth,index)
    for k in free:a[k]+=1
    w,x,y,z=a;norm=sum(v*v for v in a)
    return norm,[[norm-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],
                 [2*(x*y+z*w),norm-2*(x*x+z*z),2*(y*z-x*w)],
                 [2*(x*z-y*w),2*(y*z+x*w),norm-2*(x*x+y*y)]]

def finite_upper(x,y,scale,parity,pose,center):
    n,R=pose
    c=[round(Fraction.from_float(float(v))*scale) for v in center]
    maxsq=0
    for a,b in zip(x,y):
        aq=(parity*a[0],a[1],a[2])
        d=[n*(b[i]-c[i])-sum(v*u for v,u in zip(R[i],aq)) for i in range(3)]
        maxsq=max(maxsq,sum(v*v for v in d))
    return Fraction(maxsq,(n*scale)**2),c

def ball_of_at_most_five(z,labels):
    """Return a numerical proposal. All certified lower and upper signs use subsequent integer checks."""
    local=z[labels];scale=max(1.,float(np.max(abs(local))))
    tol=64*np.finfo(float).eps*scale**2
    candidates=[]
    for size in range(1,min(4,len(labels))+1):
        for chosen in combinations(range(len(labels)),size):
            v=local[list(chosen)]
            if size==1:
                w=np.ones(1);c=v[0]
            else:
                e=v[1:]-v[0];G=e@e.T
                try:mu=np.linalg.solve(G,.5*np.diag(G))
                except np.linalg.LinAlgError:continue
                w=np.r_[1-mu.sum(),mu]
                if w.min() < -1.e-12:continue
                w=np.maximum(w,0);w/=w.sum();c=w@v
            r2=float(np.sum((v[0]-c)**2));all2=np.sum((local-c)**2,axis=1)
            if all2.max()<=r2+tol:
                candidates.append((float(all2.max()),tuple(labels[j] for j in chosen),w,c))
    if not candidates:
        i,j=np.unravel_index(np.argmax(np.sum((local[:,None]-local[None,:])**2,axis=2)),(len(labels),len(labels)))
        return [labels[i],labels[j]],np.array([.5,.5]),(local[i]+local[j])/2
    _,ids,w,c=min(candidates,key=lambda z:z[0])
    return list(ids),w,c

def contacts(z):
    ids=[int(np.argmax(np.sum((z-z.mean(axis=0))**2,axis=1)))]
    w=np.ones(1);c=z[ids[0]]
    for _ in range(32):
        dist=np.sum((z-c)**2,axis=1);j=int(np.argmax(dist))
        if j in ids or dist[j]<=max(dist[ids])+1.e-15:break
        ids,w,c=ball_of_at_most_five(z,ids+[j])
    mass=np.rint(w*(1<<25)).astype(int)
    keep=np.flatnonzero(mass)
    return tuple(ids[j] for j in keep),tuple(int(mass[j]) for j in keep),c

def linear_controls(x,y,dx,dy,parity,ids,mass,cell):
    """The 27 actual affine constraint gradients for one cell. dx,dy have shape (labels,3,controls)."""
    axis,depth,index=cell
    A=x[list(ids)].copy();B=y[list(ids)].copy();A[:,0]*=parity
    da=dx[list(ids)].copy();db=dy[list(ids)].copy();da[:,0]*=parity
    w=np.asarray(mass,dtype=float);w/=w.sum()
    A-=w@A;B-=w@B
    da-=np.einsum('i,idk->dk',w,da);db-=np.einsum('i,idk->dk',w,db)
    S=2*np.einsum('i,id,idk->k',w,A,da)+2*np.einsum('i,id,idk->k',w,B,db)
    C=np.einsum('i,idk,ih->dhk',w,da,B)+np.einsum('i,id,ihk->dhk',w,A,db)
    K=davenport(C);H=[[(S if j==i else 0)-2*K[i][j] for j in range(4)] for i in range(4)]
    den,_,_=cell_data(axis,depth,index)
    return np.array(controls(H,axis,depth,index))/(4*den**2)
