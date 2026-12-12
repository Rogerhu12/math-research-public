"""Directed terminal material jets for the two actual nonlinear layers on the certified torus."""
from fractions import Fraction as F
import numpy as np
from flint import arb

ONE=arb(1);ZERO=arb(0)


def real(v):
    v=F(int(v) if isinstance(v,np.integer) else v);return arb(int(v.numerator))/int(v.denominator)


def weights(p,t):
    a=[ONE]
    for n in range(1,p+1):
        a=[((n-j+t)*a[j-1] if j else ZERO)/n+((j+1-t)*a[j] if j<n else ZERO)/n for j in range(n+1)]
    return a


def cells(s):
    k=int(np.floor(float(s.mid())))
    if s>=k and s<=k+1:return [k]
    if not (s>=k-1 and s<=k+2):raise ArithmeticError('uncertain cardinal span')
    return [k-1,k,k+1]


def hull(x,y):
    # For either endpoint interval all choices are included by this midpoint-radius operation.
    return (x+y)/2+arb(0,1)*(x-y)/2


def spline(C,den,p,q,ds,dt):
    nx,ny,dim=C.shape;x=q[0]*nx;y=q[1]*ny;answer=None
    for i in cells(x):
        u=weights(p-ds,x-i)
        for j in cells(y):
            v=weights(p-dt,y-j);result=[ZERO for _ in range(dim)]
            for a,w in enumerate(u):
                k=(i-(p-1)//2+ds+a)%nx
                for b,z in enumerate(v):
                    l=(j-(p-1)//2+dt+b)%ny;coef=w*z/den
                    for c in range(dim):
                        entry=int(C[k,l,c])
                        if ds:entry=nx*(entry-int(C[(k-1)%nx,l,c]))
                        if dt:entry=ny*(entry-int(C[k,(l-1)%ny,c]))
                        result[c]+=coef*entry
            answer=result if answer is None else [hull(a,b) for a,b in zip(answer,result)]
    return np.array(answer,dtype=object)


def physical(K,den,q):
    return np.stack([spline(K,den,5,q,dx,dy) for dx,dy in ((0,0),(1,0),(0,1))])


def registration(q,chart,chart_den,patch_den):
    x=np.array([real(F(float(v))) for v in q],dtype=object);J=np.eye(2,dtype=int).astype(object)
    for p in chart.patches:
        c=np.array([real(F(float(v))) for v in p['q']],dtype=object)
        t,T,R=[real(F(float(p[k]))) for k in ('time','time_radius','radius')]
        w=1-((1-t)/T)**2
        if w<=0:continue
        w=((w+abs(w))/2)**4
        M=np.array([[real(F(int(v),patch_den)) for v in row] for row in p['matrix']],dtype=object)
        d=x-c;k=[round(float(v.mid())) for v in d]
        if not all(abs(d[i]-k[i])<1 for i in range(2)):raise ArithmeticError('discontinuous lift')
        grad=np.eye(2,dtype=int).astype(object);shift=np.array([ZERO,ZERO],dtype=object)
        for i in (k[0]-1,k[0],k[0]+1):
            for j in (k[1]-1,k[1],k[1]+1):
                v=d-[i,j];u=1-(v@v)/R**2
                if u<=0:continue
                u=(u+abs(u))/2;z=M@v;factor=w*u**4
                shift=shift+z*factor;grad=grad+M.T*factor-np.outer(v,z)*(8*w*u**3/R**2)
        x=x+shift;J=J@grad
    for layer in chart:
        for ax,C in enumerate(layer[-1]):
            C=np.asarray(C)[:,:,None];a,b,c=[spline(C,chart_den,3,x,dx,dy)[0] for dx,dy in ((0,0),(1,0),(0,1))]
            v=J@np.array([b,c],dtype=object)
            x[ax]+=a;J[:,ax]+=v
    return x,J


def rational(A,den):
    return np.array([[real(F(int(v),den)) for v in r] for r in A],dtype=object)


def change(z,T,Q,row,unit):
    c=[real(F(int(v),unit)) for v in row];e=np.asarray(c[:3],dtype=object);a=np.asarray(c[5:8],dtype=object)
    arg=c[3]*(z@e)-c[4];u=arg.sin()/c[3];v=arg.cos()
    return (z@Q+a*u)*c[8],(T@Q+np.outer(T@e,a)*v)*c[8]


def quotient(v,target,live):
    z=np.array([int(k) for k in v],dtype=object);a=z@target;b=z@live
    den=a@a
    if not den>0:raise ArithmeticError('vanishing directed metric')
    return (b@b)/den


def directions(T0,T):
    W=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)));Y=W@T
    E,V=np.linalg.eigh(Y@Y.swapaxes(1,2))
    D=V.swapaxes(1,2)@W
    D=np.rint((1<<23)*D/np.max(abs(D),axis=2)[:,:,None]).astype(np.int64)
    return E,D


def lower(v):
    # Decimal display is rounded down again after converting the directed endpoint.
    return float(np.nextafter(float(v.lower()),-np.inf))


def certify(parent,prior,K,den,q,E0,T,A,B,first,second,chart,post,unit):
    # E0,T are floating terminal prices used only to nominate material points and rational directions.
    EB=E0@(B.astype(float)/prior.prev.UNIT)
    eig,d= directions(EB,T);e0,d0=directions(E0,T)
    im=int(np.argmin(eig[:,0]));iM=int(np.argmax(eig[:,1]));ip=int(np.argmax(e0[:,1]/e0[:,0]));cache={}
    def frames(i):
        if i in cache:return cache[i]
        u=q[i];orig=np.array([real(F(float(v))) for v in u],dtype=object)
        x0=physical(K[0],den,orig)[1:3]
        mat,J=registration(u,chart,parent.chart.DEN,parent.clock.PATCH_DEN)
        P=physical(K[-1],den,mat);z,live=P[0],J@P[1:3]
        z,live=change(z,live,rational(A,parent.DEN),first,prior.UNIT)
        z,live=change(z,live,np.eye(3,dtype=int).astype(object),second,prior.UNIT)
        live=live@rational(post,unit);target=x0@rational(B,prior.prev.UNIT)
        for row,pred in zip(live,T[i]):
            if max(abs(float(x.mid())-y) for x,y in zip(row,pred))>5e-9:raise ArithmeticError('directed and numerical physical jets disagree')
        cache[i]=(x0,target,live);return cache[i]
    _,H,L=frames(im);m=quotient(d[im,0],H,L)
    _,H,L=frames(iM);M=quotient(d[iM,1],H,L)
    X,H,Y=frames(ip);l=quotient(d0[ip,0],X,Y);u=quotient(d0[ip,1],X,Y)
    if not(M>m>0 and u>l>0):raise ArithmeticError('two incompatible directional intervals did not separate')
    ratio=(u/l).sqrt()
    return dict(material_low=q[im].tolist(),direction_low=d[im,0].tolist(),low_ratio=str(m),
                material_high=q[iM].tolist(),direction_high=d[iM,1].tolist(),high_ratio=str(M),
                fixed_target_any_positive_time_scale_error_lower=lower((M-m)/(M+m)),
                single_material=q[ip].tolist(),single_directions=d0[ip].tolist(),single_ratios=[str(l),str(u)],
                free_tensor_and_independent_pointwise_conformal_changes_error_lower=lower((ratio-1)/(ratio+1)))
