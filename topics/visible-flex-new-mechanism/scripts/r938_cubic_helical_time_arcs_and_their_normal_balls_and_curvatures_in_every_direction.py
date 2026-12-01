"""Four-node helical time arcs, independent interior controls and full time/direction Bernstein tests."""
from fractions import Fraction
from math import comb
import numpy as np
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import parameter,bracket
from r938_finite_curvature_and_ordered_ball_polynomials_for_registered_Cartesian_steps import rat

def controls(nodes,old):
    curves=[]
    for e in range(len(nodes)-1):
        left,right=old[e:e+2]
        base=np.stack((left,(2*left+right)/3,(left+2*right)/3,right))
        i=min(max(e-1,0),len(nodes)-4);idx=np.arange(i,i+4)
        knots=np.array([parameter(t) for t in nodes[idx]])
        x=(knots-parameter(nodes[e]))/(parameter(nodes[e+1])-parameter(nodes[e]))
        if np.any(np.diff(x)<=0):raise ValueError('singular four-node geometric knots')
        deriv=[]
        for z in (0.,1.):
            weights=[]
            for j in range(4):
                others=[k for k in range(4) if k!=j]
                top=sum(np.prod([z-x[m] for m in others if m!=k]) for k in others)
                weights.append(top/np.prod([x[j]-x[k] for k in others]))
            # Subtract one common full array exactly before taking differences.
            deriv.append(np.tensordot(np.array(weights),old[idx]-old[e],axes=(0,0)))
        cubic=np.stack((left,left+deriv[0]/3,right-deriv[1]/3,right))
        curves.append((base,cubic))
    flatten=lambda c:np.concatenate([*[x[:3] for x in c],c[-1][3:4]],axis=0)
    return flatten([x[0] for x in curves]),flatten([x[1] for x in curves])

def weights(h):
    return np.array([(1-h)**3,3*h*(1-h)**2,3*h*h*(1-h),h**3])

def lookup(nodes,q,t):
    if t==nodes[0]:return q[0]
    if t==nodes[-1]:return q[-1]
    i,h=bracket(nodes,t)
    return np.tensordot(weights(h),q[3*i:3*i+4],axes=(0,0))

def world(mesh,nodes,table,e):
    x,y=[parameter(t) for t in nodes[e:e+2]]
    times=[(1-v)*x+v*y for v in (0.,1/3,2/3,1.)]
    return np.stack([(1-s)*mesh.f+s*mesh.rotated+mesh.b@c for s,c in zip(times,table[3*e:3*e+4],strict=True)])

def half(a,axis=0):
    x=np.swapaxes(a,0,axis)
    left=[x[0]];right=[x[-1]]
    while len(x)>1:
        x=(x[:-1]+x[1:])/2
        left.append(x[0]);right.append(x[-1])
    return np.swapaxes(np.stack(left),0,axis),np.swapaxes(np.stack(right[::-1]),0,axis)

def gram_hull(mesh,Y,depth):
    T=mesh.W@Y[:,:,1:3]
    b=np.zeros((7,len(mesh.s),2,2))
    for i in range(4):
        for j in range(4):
            b[i+j]+=comb(3,i)*comb(3,j)/comb(6,i+j)*(T[i]@T[j].transpose(0,2,1))
    todo=[(b,0,0.,1.)]; amin=np.inf;amax=-np.inf;low=high=None
    while todo:
        c,d,l,r=todo.pop()
        if d<depth:
            ll,rr=half(c);m=(l+r)/2
            todo.extend(((ll,d+1,l,m),(rr,d+1,m,r)))
            continue
        eig=np.linalg.eigvalsh((c+c.swapaxes(-1,-2))/2)
        for sign in (0,1):
            z=eig[:,:,sign];_,j=np.unravel_index((np.argmin(z) if sign==0 else np.argmax(z)),z.shape)
            if sign==0 and z.min()<amin:amin=float(z.min());low=[mesh.label(j),l,r]
            if sign==1 and z.max()>amax:amax=float(z.max());high=[mesh.label(j),l,r]
    return dict(time_degree=6,complete_lower_gram=amin,complete_upper_gram=amax,lower_support=low,upper_support=high,
        arithmetic='floating Bernstein hulls on the complete time interval at every listed material point; spatial transfer is separate')

def exact(a):
    return np.asarray([rat(v) for v in np.asarray(a).ravel()],dtype=object).reshape(np.shape(a))

def mult(a,b):
    m,n=np.subtract(a.shape,1);k,l=np.subtract(b.shape,1)
    out=np.full((m+k+1,n+l+1),Fraction(0),dtype=object)
    for i,j in np.ndindex(a.shape):
        if not a[i,j]:continue
        for p,q in np.ndindex(b.shape):
            out[i+p,j+q]+=a[i,j]*b[p,q]*Fraction(comb(int(m),i)*comb(int(k),p)*comb(int(n),j)*comb(int(l),q),
                comb(int(m+k),i+p)*comb(int(n+l),j+q))
    return out

def elevate(a,target):
    out=a
    for axis,size in enumerate(target):
        v=np.swapaxes(out,0,axis)
        while len(v)<size:
            n=len(v)
            v=np.stack([v[0],*[Fraction(j,n)*v[j-1]+Fraction(n-j,n)*v[j] for j in range(1,n)],v[-1]])
        if len(v)!=size:raise ValueError('cannot lower a Bernstein degree')
        out=np.swapaxes(v,0,axis)
    return out

def difference(a,b):
    shape=tuple(np.maximum(a.shape,b.shape))
    return elevate(a,shape)-elevate(b,shape)

def dot(a,b):
    return sum((mult(a[:,:,j],b[:,:,j]) for j in range(3)))

def cross(a,b):
    return np.stack([mult(a[:,:,(j+1)%3],b[:,:,(j+2)%3])-mult(a[:,:,(j+2)%3],b[:,:,(j+1)%3]) for j in range(3)],axis=2)

def classification(poly,strict,depth):
    zero,one=Fraction(0),Fraction(1)
    queue=[(poly,(zero,one,zero,one),0)];rows=[]
    while queue:
        c,b,k=queue.pop();lo=min(c.flat);hi=max(c.flat)
        good=lo>0 if strict else lo>=0
        bad=hi<=0 if strict else hi<0
        status='verified' if good else 'violated' if bad else 'unresolved'
        if status=='unresolved' and k<depth:
            a,b0,u,v=b
            axis=0 if c.shape[1]==1 or k%2==0 else 1
            if axis==0:
                m=(a+b0)/2;bounds=((a,m,u,v),(m,b0,u,v))
            else:
                m=(u+v)/2;bounds=((a,b0,u,m),(a,b0,m,v))
            cut=half(c,axis)
            queue.extend((pp,bb,k+1) for pp,bb in zip(cut,bounds,strict=True))
        else:
            rows.append(dict(box=list(map(str,b)),lower=str(lo),upper=str(hi),status=status))
    return rows

def principal_directions(Y,radius,depth):
    x=exact(Y)
    T,C=x[:,1:2],x[:,2:3]
    N=cross(T,C);area=dot(N,N);result=[]
    for a,b,aa,ab,bb in ((T,C,x[:,3:4],x[:,4:5],x[:,5:6]),(C,T,x[:,5:6],x[:,4:5],x[:,3:4])):
        tangent=np.concatenate((a-b,a+b),axis=1)
        cov=np.concatenate((aa-2*ab+bb,aa-bb,aa+2*ab+bb),axis=1)
        g=dot(tangent,tangent);h=dot(N,cov)
        p=difference(mult(area,mult(g,g)),radius**2*mult(h,h))
        result.append(dict(degrees=list(np.subtract(p.shape,1).astype(int).tolist()),bounds=classification(p,False,depth)))
    return dict(area=classification(area,True,depth),direction_charts=result)

def ordered_ball(Y,chord,normal_projection,radius,depth):
    x=exact(Y);N=cross(x[:,1:2],x[:,2:3])
    a=exact(chord)[:,None,:];d=exact(normal_projection)[:,None,:]
    rr=dot(a,a);area=dot(N,N);h=dot(N,d)
    p=difference(mult(area,mult(rr,rr)),4*radius**2*mult(h,h))
    return dict(nonzero_source_area=classification(area,True,depth),nonzero_chord=classification(rr,True,depth),
                two_signed_spheres=classification(p,False,depth),degree=int(p.shape[0]-1))
