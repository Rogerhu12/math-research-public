"""A simultaneous full tangential metric contraction at separated material sites of the accepted torus."""
from fractions import Fraction as F
from math import isqrt
import numpy as np

def definite(m):
    a,b,c=m[0];_,d,e=m[1];_,_,f=m[2]
    return a>0 and a*d>b*b and a*(d*f-e*e)-b*(b*f-e*c)+c*(b*e-d*c)>0

def eigen_bounds(P,b):
    I=np.eye(3,dtype=int)
    low,hi=F(1),1+2*b
    for _ in range(42):
        mid=(hi+low)/2
        if definite(P-mid*I):low=mid
        else:hi=mid
    minimum=low;low,hi=F(1),1+2*b
    for _ in range(42):
        mid=(hi+low)/2
        if definite(mid*I-P):hi=mid
        else:low=mid
    return minimum,hi

def support_slack(center,width,field,shape,old):
    times=sorted({center-width,center+width,*[F(int(q)) for q in old.NODES if center-width<q<center+width]})
    measures=[shape(field,t) for t in times]
    m=min(b for _,b in measures);basic=1+m*m/(2*(1+m)**2)
    sq=min((2*l-1)/u for l,u in (eigen_bounds(P,b) for P,b in measures))
    unit=1<<60;lower=F(isqrt(sq.numerator*unit**2//sq.denominator),unit)
    # In each time interval, 2 lambda_min(P)-1 is concave and lambda_max(P) is convex.
    # Also lambda_min(P)^2 >= 2 lambda_min(P)-1.
    return max(basic,lower)

def at_sites(K,d,field,ref,rd,w,c,f,fd,rec,half,cap,alpha,shape,site,target,old,af):
    t=F(rec['t']);initial_half=F(float(half));half=initial_half
    P,b=shape(field,t)
    if b==0:return dict(active=False),None
    slack=support_slack(t,half,field,shape,old)
    while slack<=1:
        half/=2;slack=support_slack(t,half,field,shape,old)
    coords=[tuple(map(F,z)) for z in rec['points']]
    e=[[F(1),F(0)],[F(0),F(1)],[F(1),F(1)]]
    lam,U=np.linalg.eigh(np.asarray(P,float));root=(U*np.sqrt(lam))@U.T
    eig=[];bound=F(0);h=F(rec['h'])
    for p in coords:
        T=np.array([site(K,d,field,t,p,v)[1] for v in e[:2]],dtype=object)
        G=T@P@T.T
        lens=[target(ref,rd,w,c,f,fd,p,v)[0]/af(alpha**2) for v in e]
        g=[[lens[0],(lens[2]-lens[0]-lens[1])/2],[(lens[2]-lens[0]-lens[1])/2,lens[1]]]
        def pos(k,sign):
            a=af((k-sign)*G[0,0])+sign*g[0][0]
            b=af((k-sign)*G[0,1])+sign*g[0][1]
            d=af((k-sign)*G[1,1])+sign*g[1][1]
            return a>0 and d>0 and a*d-b*b>0
        low,hi=F(0),F(1)
        while not (pos(hi,1) and pos(hi,-1)):hi*=2
        for _ in range(38):
            mid=(low+hi)/2
            if pos(mid,1) and pos(mid,-1):hi=mid
            else:low=mid
        bound=max(bound,hi)
        J=np.asarray(T,float)@root;goal=np.asarray([[float(y) for y in v] for v in g])
        dual=np.linalg.solve(J@J.T,J)
        H=dual.T@(goal-J@J.T)@dual
        eig.append(np.linalg.eigh((H+H.T)/2))
    tau=min(F(1),(1-1/slack)/((3+72*(cap/10)/h)*bound))
    if not tau>0:raise ArithmeticError('the finite simultaneous correction has no positive width')
    return dict(active=True,halfwidth=str(half),original_halfwidth=str(initial_half),rolling_slack_lower=str(slack),
                relative_goal_norm_upper=str(bound),common_metric_fraction=str(tau)),(float(half),float(tau),eig)

def tangent_maps(world,centers,radius,effects,time_distance):
    half,tau,eig=effects
    if time_distance>=half:return None
    phase=tau*(1-(time_distance/half)**2)**3
    hits=[]
    for center,(values,vec) in zip(centers,eig):
        y=world-center;u=np.einsum('ni,ni->n',y,y)/radius**2;inside=np.where(u<1)[0]
        if not len(inside):continue
        yy=y[inside];v=1-u[inside]
        M=v[:,None,None]**4*np.eye(3)-8*v[:,None,None]**3*yy[:,:,None]*yy[:,None,:]/radius**2
        hits.append((inside,M,values,vec))
    return phase,hits

def apply(D,alpha,hits,gain):
    if hits is None:return alpha*D
    phase,maps=hits;out=D.copy()
    for idx,M,values,vec in maps:
        z=gain*phase*values
        # This form of sqrt(1+z)-1 retains small positive physical changes.
        B=(vec*(z/(np.sqrt(1+z)+1)))@vec.T
        out[idx]+=D[idx]@(M@B)
    return alpha*out
