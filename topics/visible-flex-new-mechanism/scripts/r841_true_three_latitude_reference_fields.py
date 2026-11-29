"""Three complete physical fillet circles and compact, matched reference velocities."""
import math
import numpy as np
from numpy.polynomial.legendre import leggauss
import r750_rigid_annulus as hard
import r760_meridian_moments as original
import r811_literal_periodic_displacement as tensor

WINDOWS=((.628,.645,.661),(.673,.689,.705),(.726,.744,.762))
CENTRES=np.array([w[1] for w in WINDOWS])
FOOT,END=WINDOWS[0][0],WINDOWS[-1][-1]

def cols(d):
    if d not in (3,5):raise ValueError('Unknown whole angular resolution.')
    return 8*d+5

def count(d):return 3*cols(d)+1

def coordinate(d,j):
    n=2*d+1
    if not 0<=j<3*cols(d):raise IndexError('Unknown physical column.')
    ring,i=divmod(j,cols(d))
    if i<2*d:return ring,'angular',i+1
    if i==2*d:return ring,'mean',0
    if i==2*d+1:return ring,'bend',0
    c,k=divmod(i-2*d-2,n)
    return ring,'radial',c*n+k

def extend(x,d):
    q=np.asarray(x);k=next((j for j in (3,5) if len(q)==count(j)),None)
    if k is None or k>d:raise ValueError('Unknown R841 field controls.')
    z=np.zeros(count(d));z[-1]=q[-1];source={};target={}
    for degree,lookup in ((k,source),(d,target)):
        for i in range(count(degree)-1):
            ring,name,j=coordinate(degree,i)
            key=(ring,name,*divmod(j,2*degree+1)) if name=='radial' else (ring,name,j)
            lookup[key]=i
    for key,i in source.items():z[target[key]]=q[i]
    return z

def polypulse(x,a,b):
    q=(2*x-a-b)/(b-a);on=abs(q)<1;z=np.where(on,1-q*q,0.)
    return z**4,-16*q*z**3/(b-a)

def trig(s,P,j):
    if not j:return np.ones_like(s),np.zeros_like(s)
    k=(j+1)//2;t=2*np.pi*k/P
    return (np.cos(t*s),-t*np.sin(t*s)) if j%2 else (np.sin(t*s),t*np.cos(t*s))

def profile(build,ring,ref):
    a,c,b=WINDOWS[ring]
    left=c-a;right=b-c
    intervals=((a+.06*left,a+.26*left),(a+.41*left,a+.67*left),
               (c+.33*right,c+.59*right),(c+.74*right,c+.94*right))
    central=(c-.19*left,c+.19*left)
    stops=np.unique(np.r_[a,c,b,np.asarray(intervals).ravel(),central])
    e=np.unique(np.r_[stops,*[np.linspace(l,r,5+3*ref) for l,r in zip(stops[:-1],stops[1:])]])
    q,w=leggauss(24 if ref==1 else 40)
    arr=(e[:-1]+e[1:])[:,None]/2+np.diff(e)[:,None]*q/2;weights=np.diff(e)[:,None]*w/2
    def U(x):return build.profile.read(build.radius_at(x.ravel()))[1].reshape(x.shape)
    u=U(arr);uc=U(e)
    def basis(x):
        v=[];vd=[]
        for lo,hi in intervals:
            p,dp=polypulse(x,lo,hi);k=(128/315)*(hi-lo)
            v.append(p/k);vd.append(dp/k)
        g,dg=polypulse(x,*central);v.append((x-c)*g);vd.append(g+(x-c)*dg)
        return np.stack(v,-1),np.stack(vd,-1)
    bq,_=basis(arr);bv,bd=basis(e)
    m0=np.einsum('er,erk->ek',weights,bq);m1=np.einsum('er,er,erk->ek',weights,u,bq)
    sums=np.stack((m0,m1),-1);prefix=np.concatenate((np.zeros_like(sums[:1]),np.cumsum(sums,axis=0)))
    cc=np.flatnonzero(e==c)[0];pleft=prefix[cc].T;pright=(prefix[-1]-prefix[cc]).T
    L,R=pleft[:,:2],pright[:,2:4]
    dets=[float(np.linalg.det(M)) for M in (L,R)]
    if min(dets)<=0:raise ValueError('Physical meridian moment orientation or original U increase failed.')
    C=np.zeros((5,2))
    C[:2,0]=np.linalg.solve(L,[1.,0.]);C[2:4,0]=np.linalg.solve(R,[-1.,0.])
    C[4,1]=1.;C[:2,1]=np.linalg.solve(L,-pleft[:,4]);C[2:4,1]=np.linalg.solve(R,-pright[:,4])
    I=np.einsum('ekm,kj->ejm',prefix,C);A=bv@C;Ap=bd@C
    theta,kap=original.original(build,e-original.START)
    if np.any(kap<=0) or np.min(np.cos(theta))<=0:raise ValueError('True principal fillet failed its reference condition.')
    return dict(e=e,u=uc,theta=theta,L=-kap,A=A,Ap=Ap,integrals=I,
                dets=dets,left_moments=I[cc],return_moments=I[-1],matrix=C,window=(a,c,b))

def angular_shapes(build,s,mode,index):
    P=build.ring.length
    t,dt=trig(s,P,index)
    if mode=='angular':return t,dt
    # Near-end U lies on [4+LU,P]; the source k<0 on this real subarc.
    if mode=='mean':
        a=4+build.ring.LU+.20*build.ring.LU;b=4+build.ring.LU+.80*build.ring.LU
    else:
        # A real straight part of the upper main line around v=0.
        a=1.-.09;b=1.+.09
    return polypulse(s,a,b)

def grid(build,ref,prof,original_grid):
    a,c,b=prof['window'];s=original_grid['sigma'];P=build.ring.length;U=build.ring.LU
    cuts=np.r_[0.,P,1.-.09,1.+.09,4+U+.20*U,4+U+.80*U]
    s=tensor.merge_labels(cuts,s);e=prof['e']
    return dict(ell=e,sigma=s,half=P/2,hard_vertices=np.broadcast_to(((e==a)|(e==b))[:,None],(len(e),len(s))).copy())

def factors(build,ph,d,j,prof,g):
    ring,mode,index=coordinate(d,j);s=g['sigma'];e=g['ell'];a,c,b=prof['window'];P=build.ring.length
    Q=hard.turn(ph)
    def axis_angle(t,axis):
        return np.asarray(t)[:,None]*(Q[:,axis][None,:])
    if mode=='radial':
        axis,k=divmod(index,2*d+1);t,_=trig(s,P,k)
        width=min(c-a,b-c);v=(e-c)*polypulse(e,c-width,c+width)[0]
        return v[:,None],axis_angle(t,axis)[:,None,:]
    t,tp=angular_shapes(build,s,mode,index)
    if mode=='bend':
        width=min(c-a,b-c)/2
        return polypulse(e,c-width,c+width)[0][:,None],axis_angle(t,0)[:,None,:]
    ii=0 if mode=='angular' else 1
    _,T,N,k,ks=build.ring.jets(s/P)
    A=prof['A'][:,ii];Ap=prof['Ap'][:,ii]
    I0,I1=prof['integrals'][:,ii].T
    U=prof['u'];ct=np.cos(prof['theta']);st=np.sin(prof['theta']);L=prof['L']
    baseT=np.column_stack((np.zeros(len(s)),T))@Q.T
    baseN=np.column_stack((np.zeros(len(s)),N))@Q.T
    radial=[];angular=[]
    for j in range(4):
        p=math.comb(3,j)*U**j
        du=np.zeros_like(U) if j==0 else 3*math.comb(2,j-1)*U**(j-1)*st
        f=(Ap*p+A*du)/L;aa=A*p
        radial.extend((aa*ct+f*st,-aa*st+f*ct))
        angular.extend((axis_angle(t*k**j,0),(t*k**j)[:,None]*baseN))
    kk=k*tp+3*ks*t
    radial.extend((-I0,-U*I0,-I1,-U*I1))
    angular.extend([h[:,None]*baseT for h in (tp,k*tp,kk,k*kk)])
    return np.stack(radial,-1),np.stack(angular,1)
