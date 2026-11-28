"""The material E_ss integrated on the same paired arclength panels as E and E_s."""
from math import factorial

import numpy as np
import r765_circular_radial_hessian as radial

pair=radial.pair;apply=radial.apply


def scalar_second(build,degree,u,s,y):
    d,kind,_=build.ring.label(s);per,lu=build.ring.length,build.ring.LU
    rr=np.clip((u-pair.ACTIVE[0])/(pair.ACTIVE[1]-pair.ACTIVE[0]),0.,1.)
    yr=np.zeros_like(rr)
    for amplitude,(_,side,i,j) in zip(y,pair.tags(degree),strict=True):
        if amplitude==0:continue
        z=((d-(2. if side==1 else 4.+lu))/lu-.10)/.80
        inside=(kind==side)&(z>0)&(z<1.)
        v=z[inside];H=v*(1-v);h1=1-2*v
        B,B1=pair.twist.bump(v)
        B2=384*H*(h1*h1-H)
        P,P1=pair.polynomial(v,j)
        P2=0. if j<2 else (12. if j==2 else 60.*(2*v-1))
        yr[inside]+=amplitude*pair.enveloped(rr[inside],i)[0]*(B2*P+2*B1*P1+B*P2)*(per/(.80*lu))**2
    return yr


def poly2(x,offset):
    coef=[(-1.)**n/factorial(2*n+offset) for n in range(9)]
    a=np.full_like(x,coef[-1]);d=np.zeros_like(x);e=np.zeros_like(x)
    for c in reversed(coef[:-1]):
        e=e*x+2*d;d=d*x+a;a=a*x+c
    return a,d,e


def rodrigues(v,vs,vss):
    """Same entire functions as the original R765 material evaluator, up to their stored Taylor remainder."""
    dot=lambda a,b:np.einsum('ij,ij->i',a,b)
    z=dot(v,v);z1=2*dot(v,vs);z2=2*(dot(vs,vs)+dot(v,vss))
    small=abs(z)<.01
    f,fd,fdd,g,gd,gdd=(np.empty_like(z) for _ in range(6))
    f[small],fd[small],fdd[small]=poly2(z[small],1)
    g[small],gd[small],gdd[small]=poly2(z[small],2)
    if np.any(~small):
        q=z[~small];w=np.sqrt(q);a=np.sin(w)/w;b=.5*(np.sin(w/2.)/(w/2.))**2
        aa=(np.cos(w)-a)/(2*q);bb=(.5*a-b)/q
        f[~small],fd[~small],fdd[~small]=a,aa,-(.25*a+1.5*aa)/q
        g[~small],gd[~small],gdd[~small]=b,bb,(.5*aa-2*bb)/q
    A,B,C=(pair.skew(x) for x in (v,vs,vss))
    mat=lambda x:x[:,None,None]
    def mult(a,ad,add,M,Ms,Mss):
        return (mat(a)*M,mat(ad*z1)*M+mat(a)*Ms,
                mat(add*z1**2+ad*z2)*M+2*mat(ad*z1)*Ms+mat(a)*Mss)
    left=mult(f,fd,fdd,A,B,C);right=mult(g,gd,gdd,A@A,B@A+A@B,C@A+2*B@B+A@C)
    return tuple(x+y for x,y in zip(left,right,strict=True))


def partial(build,phase,kernel,q,y,pss,position_s):
    nr,ns=len(kernel['radii']),len(kernel['angles']);active=kernel['active']
    change=np.zeros((nr,ns,3))
    if not len(active) or not np.any(y):
        return dict(position_ss=change,pair_hessian_defect=0.,lower_jet_observation=0.)
    f,h=kernel['first'],kernel['other']
    l=radial.radial_jets(build,phase,f,q,pss);m=radial.radial_jets(build,phase,h,q,pss)
    S,Ss,Sss=(a+b for a,b in zip(l,m,strict=True))
    a,_,az=( (b@y)[:,None] for b in kernel['basis'])
    u=np.repeat(kernel['points'],len(active))
    ass=scalar_second(build,f.degree,u,f.s,y)[:,None]
    matrices=rodrigues(a*S,az*S+a*Ss,ass*S+2*az*Ss+a*Sss)
    M,Ms,Mss=matrices
    def transform(X):
        return apply(M,X[0]),apply(Ms,X[0])+apply(M,X[1]),apply(Mss,X[0])+2*apply(Ms,X[1])+apply(M,X[2])
    E=transform(l);other=transform(m)
    loss=max(float(np.max(abs(x+y))) for x,y in zip(E,other,strict=True))
    factor=1.+max(np.max(abs(x)) for x in E)
    if not np.isfinite(loss) or loss>4.e-10*factor:
        raise ArithmeticError('paired true normalized second derivatives do not cancel at the endpoint')
    gr=np.stack(E,axis=1).reshape(len(u)//len(active),len(active),3,3)
    order=kernel['order'];weighted=kernel['weights'][:,None,None,None]*gr
    segments=weighted.reshape(-1,order,len(active),3,3).sum(axis=1)
    F=np.concatenate((np.zeros_like(segments[:1]),np.cumsum(segments,axis=0)))[kernel['mark']]
    lower=np.max(abs(F[:,:,:2]-position_s[:,active]))
    if not np.isfinite(lower) or lower>2.e-10*(1+np.max(abs(F[:,:,:2]))):
        raise ArithmeticError('the new Hessian and its actual lower-order radial integral use different fields or panels')
    change[:,active]=F[:,:,2]
    return dict(position_ss=change,pair_hessian_defect=loss,lower_jet_observation=float(lower),
                original_labels=kernel['angles'][active],cuts=kernel['cuts'],order=order,
                exact_second_complete_window=-segments.sum(axis=0)[:,2],
                small_angle_squared_below=.01,small_branch_terms=9)
