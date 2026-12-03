"""Physical angular trust and a clock-free separation for a complete material latitude."""
import math
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog

import r938_measure_the_untried_physical_steps_of_the_returned_curvature_cone_directions as paid

base,aff,donor=paid.base,paid.aff,paid.donor
A,T,NORM=paid.A,paid.T,paid.NORM


def physical_net(f,cfg):
    """Bound derivatives in t,u. The real angle is u, while splines use y=sin(u)^2."""
    kt=donor.knots(A,T,cfg['radial_breaks'])
    ky=donor.knots(0.,1.,cfg['angle_breaks'])
    R=aff.derivative_rows(kt)
    knots=np.unique(ky)
    b=BSpline(ky,np.eye(len(ky)-4),3,extrapolate=False)
    three=np.arange(4)/3
    c3=np.array([[math.comb(3,j)*x**j*(1-x)**(3-j) for j in range(4)] for x in three])
    c2=np.array([[math.comb(2,j)*x**j*(1-x)**(2-j) for j in range(3)] for x in (0.,.5,1.)])
    Uy=[];Uyy=[]
    for lo,hi in zip(knots[:-1],knots[1:],strict=True):
        x=lo+(hi-lo)*three
        H=4*x[:,None]*(1-x[:,None])*b(x,nu=2)+2*(1-2*x[:,None])*b(x,nu=1)
        Uyy.extend(np.linalg.solve(c3,H))
        mid=float(np.clip(.5,lo,hi))
        derivative=b(np.array([lo,(lo+hi)/2,hi]),nu=1)
        Uy.extend(2*math.sqrt(mid*(1-mid))*np.linalg.solve(c2,derivative))
    U=sparse.csr_matrix(Uy);U2=sparse.csr_matrix(Uyy)
    it=sparse.eye(f.nr,format='csr');ia=sparse.eye(f.na,format='csr')
    ids=np.empty((f.nr,f.na),int);ids[:3]=-1
    ids[3:-4]=np.arange((f.nr-7)*f.na).reshape(-1,f.na);ids[-4:]=(f.nr-7)*f.na
    use=np.flatnonzero(ids.ravel()>=0)
    F=sparse.csr_matrix((np.ones(len(use)),(use,ids.ravel()[use])),shape=(ids.size,f.patches-f.skip))
    mats=[];bounds=[]
    ops=[(R[1],ia),(R[2],ia),(it,U),(it,U2),(R[1],U)]
    for (r,u),lim in zip(ops,cfg['physical_derivative_limits'],strict=True):
        m=sparse.kron(sparse.kron(r,u,format='csr')@F,sparse.eye(3),format='csr')
        mats.append(sparse.hstack((m,sparse.csr_matrix((m.shape[0],2))),format='csr'))
        bounds.append(np.full(m.shape[0],lim))
    return sparse.vstack(mats,format='csr'),np.concatenate(bounds)


def boundary_pair(G,L,e,b):
    """All matrices already share the old positive diagonal whitening."""
    ii=np.arange(len(b))
    def ray(M,s,upper):
        d=M[...,0,0]-s*b[:,None]-M[...,1,1];z=M[...,0,1]
        gap=np.hypot(d,2*z);sign=1 if upper else -1
        val=.5*(M[...,0,0]+M[...,1,1]-s*b[:,None]+sign*gap)
        k=(np.argmax if upper else np.argmin)(val,axis=1)
        q=(1+sign*np.divide(d[ii,k],gap[ii,k],out=np.zeros(len(k)),where=gap[ii,k]>0))*.5
        q=np.clip(q,0.,1.)
        v=np.column_stack((np.sqrt(q),sign*np.where(z[ii,k]<0,-1.,1.)*np.sqrt(1-q)))
        return val[ii,k],k,v
    hi,ih,vh=ray(G,1+e,True);lo,il,vl=ray(L,1-e,False)
    return dict(value=((1-e)*hi-(1+e)*lo)/2,a=(hi+lo)/2,
        slope=(1-e*e)*(vl[:,0]**2-vh[:,0]**2)/2,hi=ih,lo=il,vh=vh,vl=vl)


def projected(G,L,e,iterations=31):
    size=16*(1+np.maximum(np.max(abs(G),axis=(1,2,3)),np.max(abs(L),axis=(1,2,3))))/(1-e)
    bl=-size;br=size
    left=boundary_pair(G,L,e,bl);right=boundary_pair(G,L,e,br)
    if np.any(left['slope']>0) or np.any(right['slope']<0):
        raise ArithmeticError('physical metric slope bracket failed')
    for _ in range(iterations):
        b=(bl+br)/2;p=boundary_pair(G,L,e,b);choose=p['slope']<=0
        bl=np.where(choose,b,bl);br=np.where(choose,br,b)
    left=boundary_pair(G,L,e,bl);right=boundary_pair(G,L,e,br)
    ml=left['slope'];mr=right['slope'];den=mr-ml
    if np.any((ml>1e-13)|(mr< -1e-13)):raise ArithmeticError('clock cut unbalanced')
    wl=np.divide(mr,den,out=np.ones(len(den)),where=den>0);wr=1-wl
    low=wl*(left['value']-ml*bl)+wr*(right['value']-mr*br)
    use=left['value']<=right['value'];a=np.where(use,left['a'],right['a']);b=np.where(use,bl,br)
    up=np.minimum(left['value'],right['value'])
    if (low-up).max()>1e-10 or (up-low-(1-e*e)*(br-bl)/2).max()>1e-10:
        raise ArithmeticError('invalid physical clock primal/dual enclosure')
    return up,low,np.stack((a+b,a),axis=-1),[(wl,left),(wr,right)]


def physical_metric(models,geometry,target,weight,dc,maximum):
    station={}
    for k,m in enumerate(models):
        for i,t in enumerate(m.f.t):station.setdefault(float(t),[]).append((k,i))
    groups={}
    for t,z in station.items():groups.setdefault(tuple(k for k,_ in z),[]).append((t,[i for _,i in z]))
    candidates=[];overall=-np.inf;dualgap=0.;H={}
    for owners,rows in groups.items():
        times=np.array([x[0] for x in rows]);indices=np.array([x[1] for x in rows])
        sizes=[len(models[k].f.u) for k in owners]
        for start in range(0,len(rows),64):
            ii=indices[start:start+64];n=len(ii)
            keys=times[start:start+n];h=models[owners[0]].H[ii[:,0]]
            w=1/np.sqrt(h);scale=w[:,None,:,None]*w[:,None,None,:]
            U=scale*np.concatenate([geometry[k]['G1'][ii[:,j]] for j,k in enumerate(owners)],axis=1)
            L=scale*np.concatenate([geometry[k]['L'][ii[:,j]] for j,k in enumerate(owners)],axis=1)
            top,bot,clock,pairs=projected(U,L,target)
            for key,h0,h1 in zip(keys,h,clock,strict=True):H[float(key)]=h0*h1
            overall=max(overall,float(top.max()/weight));dualgap=max(dualgap,float((top-bot).max()))
            for ix in np.argsort(bot)[-maximum:]:
                rays=[]
                for mix,z in pairs:
                    for upper,sg,tag,vt in ((True,(1-target)/2,'hi','vh'),(False,-(1+target)/2,'lo','vl')):
                        if mix[ix]==0:continue
                        loc=int(z[tag][ix]);k=int(np.searchsorted(np.cumsum(sizes),loc,side='right'))
                        loc-=sum(sizes[:k]);fidx=owners[k];rad=int(ii[ix,k]);vec=z[vt][ix]*w[ix]
                        rays.append((fidx,rad,loc,vec,float(sg*mix[ix]),upper))
                candidates.append((float(bot[ix]),float(keys[ix]),rays))
    out=[]
    for bot,tag,rays in sorted(candidates,key=lambda z:-z[0])[:maximum]:
        grad=np.zeros(len(dc))
        for k,i,u,v,coef,upper in rays:
            m=models[k];J=geometry[k]['J1'] if upper else m.J
            grad+=coef*m.f.row(i,u,base.cov_g(m.f.d['p'][i],v,v@J[i,u]))
        out.append((bot/weight,(bot-grad@dc,grad,[],[],weight,'common metric')))
    return out,H,overall,dualgap


def cap_sites(W,G,C,n,tau,K,L,nodes=(12,24,48,96,192),keep=9):
    """All tangent rays using the doubled-angle disk with fixed old whitening."""
    a,b,c=C[...,0,0,None],C[...,1,0,None],C[...,1,1,None]
    U=a*a*W[...,0,:];V=a*(b*W[...,0,:]+c*W[...,1,:])
    Z=b*b*W[...,0,:]+2*b*c*W[...,1,:]+c*c*W[...,2,:]
    center=((U+Z)/2).reshape(-1,3);M=np.stack(((U-Z)/2,V),axis=-1).reshape(-1,3,2)
    low=C@L@C.swapaxes(-1,-2)
    d0=(K*(low[...,0,0]+low[...,1,1])/2).ravel()
    d1=K*np.stack(((low[...,0,0]-low[...,1,1])/2,low[...,0,1]),axis=-1).reshape(-1,2)
    normal=n.reshape(-1,3);tau=tau.ravel();ct=np.sqrt(1-tau*tau)
    lip=np.sqrt(np.maximum(0.,np.linalg.eigvalsh(M.swapaxes(-1,-2)@M)[:,1]))+NORM(d1)
    val=np.full(len(d0),-np.inf);limit=np.full(len(d0),np.inf);angle=np.zeros(len(d0))
    active=np.arange(len(val))
    for count in nodes:
        if not len(active):break
        phi=2*np.pi*np.arange(count)/count;theta=np.stack((np.cos(phi),np.sin(phi)))
        for j in range(0,len(active),1000):
            ix=active[j:j+1000];w=center[ix,:,None]+M[ix]@theta
            h=np.einsum('nij,ni->nj',w,normal[ix]);rr=np.linalg.norm(w,axis=1)
            t=np.linalg.norm(w-h[:,None,:]*normal[ix,:,None],axis=1)
            cap=np.where(t<=tau[ix,None]*rr,rr,ct[ix,None]*abs(h)+tau[ix,None]*t)
            gap=cap-d0[ix,None]-d1[ix]@theta
            winner=gap.argmax(axis=1);v=gap[np.arange(len(ix)),winner]
            increased=v>=val[ix];angle[ix]=np.where(increased,phi[winner]/2,angle[ix])
            val[ix]=np.maximum(val[ix],v);limit[ix]=np.minimum(limit[ix],v+lip[ix]*(1-np.cos(np.pi/count)))
        threshold=np.partition(val,-keep)[-keep]
        active=np.flatnonzero(limit>=threshold-1e-10)
    candidates=sorted(np.argpartition(val,-keep)[-keep:],key=lambda k:-val[k])
    return [(np.unravel_index(k,G.shape[:-2]),angle[k],val[k]) for k in candidates],float(limit.max()),float(val.max())
