"""C2 spatial biarc starting data with a permanent infinite-sign radial flat-end profile."""
import json
import numpy as np
import whole_disk_bounded as W

original_spaces=W.spaces
def collar_profile(u):
    d=np.clip((1-u)/.22,0.,1.)
    smooth=d**16*(1+16*(1-d)+136*(1-d)**2)
    # This function and its first three derivatives vanish at the flat end.
    # The fixed radial graph has an infinite sequence of curvature sign changes.
    tail=.057*d**7*(1-d)**4*np.sin(2*np.pi*np.divide(1.,d,out=np.zeros_like(d),where=d>0))
    return smooth,tail
def spaces(u,q,n,k):
    Z=original_spaces(u,q,n,k)
    cut,_=collar_profile(np.broadcast_arrays(u,q)[0])
    return Z*cut[...,None]
def scalar(v):return v[...,None]
def herm(a,b,c,ya,yb,yc,t,dt=.25):
    def N(v):
        return (1-10*v**3+15*v**4-6*v**5,v-6*v**3+8*v**4-3*v**5,
                .5*v**2*(1-v)**3)
    f,g,h=N(t); ff,gg,hh=N(1-t)
    return scalar(f)*a+scalar(dt*g)*b+scalar(dt**2*h)*c+scalar(ff)*ya-scalar(dt*gg)*yb+scalar(dt**2*hh)*yc
def arc(P,T,S,dt,v):
    dot=np.clip(np.sum(T*S,axis=-1),-1.,1.)
    cr=S-scalar(dot)*T
    sn=np.linalg.norm(cr,axis=-1);ang=np.arctan2(sn,dot)
    V=cr/scalar(np.maximum(sn,1e-12))
    ratio=2*np.cos(ang/2)/np.maximum(np.sinc(ang/(2*np.pi)),1e-15)
    length=dt*ratio
    xx=ang*v
    pos=P+scalar(length*v*np.sinc(xx/np.pi))*T+scalar(length*ang*v*v/2*np.sinc(xx/(2*np.pi))**2)*V
    tangent=scalar(np.cos(xx))*T+scalar(np.sin(xx))*V
    curvature=scalar(ang/np.maximum(length,1e-12))*(-scalar(np.sin(xx))*T+scalar(np.cos(xx))*V)
    return pos,tangent,curvature,length

def field(o,u,q,L):
    A,R,b,bl,de,psi,H,dx,tilt,sign=o
    u,q=np.broadcast_arrays(u,q)
    co,sn=np.cos(q),np.sin(q);z=0*q;O=W.RY(tilt)
    M=np.stack((co,sn,z),axis=-1);unitz=np.array([0.,0.,1.])
    ca,sa=np.cos(A*co),np.sin(A*co)
    P=np.stack((sa/A,sn,sign*(ca-1)/A),axis=-1)@O.T+[dx,0,H]
    T=np.stack((ca*co,sn,-sign*sa*co),axis=-1)@O.T
    K=np.stack((-A*sa*co**2,z,-sign*A*ca*co**2),axis=-1)@O.T
    zr=b*(1+.05*np.pi/2)
    B=R*M+zr*unitz;D=B-P
    tangents=T+M
    p=np.sum(D*tangents,axis=-1);k=np.sum((T-M)**2,axis=-1);dd=np.sum(D*D,axis=-1)
    discr=np.sqrt(p*p+k*dd)
    denom=p+discr
    if np.min(denom)<=1e-12:raise ArithmeticError('no short positive biarc on actual full rim')
    dt=dd/denom
    mid=(D/scalar(dt)-tangents)/2
    if np.max(abs(np.linalg.norm(mid,axis=-1)-1.))>2e-9:raise ArithmeticError('biarc middle tangent')
    Pm=P+scalar(dt)*(T+mid)
    x0,t0,k0,l0=arc(P,T,mid,dt,.5)
    x1,t1,k1,l1=arc(Pm,mid,M,dt,.5)
    _,_,km0,_=arc(P,T,mid,dt,1.)
    _,_,km1,_=arc(Pm,mid,M,dt,0.)
    tm=4*l0*l1/np.maximum(l0+l1,1e-15)
    zeros=np.zeros_like(P)
    n0=(P,L*T,L*L*K);n1=(x0,scalar(2*l0)*t0,scalar(4*l0*l0)*k0)
    nm=(Pm,scalar(tm)*mid,scalar(tm*tm/2)*(km0+km1))
    n3=(x1,scalar(2*l1)*t1,scalar(4*l1*l1)*k1);n4=(B,L*M,zeros)
    nodes=(n0,n1,nm,n3,n4)
    idx=np.clip(np.floor(4*u).astype(int),0,3);val=np.empty_like(P)
    for i in range(4):
        mask=idx==i
        if mask.any():val[mask]=herm(*[v[mask] for v in nodes[i]],*[v[mask] for v in nodes[i+1]],4*u[mask]-i)
    c,tail=collar_profile(u)
    flat=(R+L*(u-1))[...,None]*M+zr*unitz
    out=flat+scalar(c)*(val-flat)+scalar(tail)*unitz
    exterior=u>1
    if exterior.any():out[exterior]=flat[exterior]
    inner=u<0
    if inner.any():
        r=1+u[inner]*L;cq=co[inner];sq=sn[inner]
        X=np.stack((np.sin(A*r*cq)/A,r*sq,sign*(np.cos(A*r*cq)-1)/A),axis=-1)
        out[inner]=X@O.T+[dx,0,H]
    return out
WORDS=[[1.835653433613479,1.162496106605977,0.39323298740200696,0.569981016907841,0.014511022984981536,5.652662014965033,1.9449722837656735,0.015939540751278403,-0.049585960507392876,1],[1.7667279935255649,1.09759372824803,0.3780926768481731,0.4770974626671523,0.0029796573035418984,4.543078946456467,1.9543157584965227,-0.10208258822560312,-0.04146658636629581,1],[1.7062246105074883,1.0401773675344885,0.3744789080508053,0.49145991157740354,0.017125417616218327,6.210223397348894,1.9676050547510386,0.10843151915818453,-0.09669265173375606,1]]
def main():
    W.field=field;W.spaces=spaces
    result=[]
    for j,o in enumerate(WORDS):
        W.allocation,W.centerZ=[(3.82,.50),(3.72,.50),(3.68,.535)][j]
        for n,k,ns,nq,L,N in [(3,4,17,32,1.60,18),(5,6,21,44,1.85,26)]:
            co,steps=W.train(o,L,n,k,ns,nq,N)
            item=dict(j=j,L=L,n=n,k=k,iters=N,accepted=sum(x[2]>0 for x in steps),
                     initial=W.audit(o,L,n,k,co*0,51,96),final=W.audit(o,L,n,k,co,85,144))
            print('SPATIAL_BIARC '+json.dumps(item),flush=True)
            result.append(dict(**item,o=o,steps=steps,fullposition=co.tolist()))
    json.dump(result,open('actual_biarc_cylinders_all.json','w'))

if __name__=='__main__':main()
