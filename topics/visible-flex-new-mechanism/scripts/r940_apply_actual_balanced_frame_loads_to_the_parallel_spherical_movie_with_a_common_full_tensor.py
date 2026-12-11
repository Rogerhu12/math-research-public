"""Four-time common-tensor stresses and their physical and material differentials."""
import numpy as np
import r940_price_an_arbitrary_static_tensor_on_the_registered_direct_spherical_movie_with_exact_four_time_physical_jets as four

core=four.core


def physical_time_weights(t,count):
    middle=4*t*(1-t)
    if count==3:return np.array([1-t,t,middle])
    if count!=5:raise ValueError('Expected three or five physical anchors')
    return np.array([1-t,t,middle,middle*(2*t-1),middle*middle])


def matrix(x):
    return np.array([[x[0],x[1]],[x[1],x[2]]])


def extremal_split(P,A,B,upper):
    lam,U=np.linalg.eigh(P)
    root=(U*np.sqrt(np.maximum(0,lam)))@U.T
    val,axes=np.linalg.eigh(root@(A-B)@root)
    yes=val>0 if upper else val<0
    X=root@axes[:,yes]
    S=X@X.T
    return S,P-S


def select(grid,clocks,sections,count):
    blocks=[]
    for c,sc in zip(clocks,sections):
        log,_,_,pack=grid.evaluate(c,sc);V=pack[4]
        g=(V*np.exp(log)[:,None,:])@V.transpose(0,2,1)
        blocks.append(np.stack((g[:,0,0],g[:,0,1],g[:,1,1]),axis=1))
    H=np.stack(blocks,axis=1)
    angles=np.arange(24)*np.pi/24
    co=np.cos(angles);si=np.sin(angles)
    eig=H[:,:,0,None]*co**2+2*H[:,:,1,None]*co*si+H[:,:,2,None]*si**2
    lower=.5*np.max(np.log(eig.max(axis=1)/eig.min(axis=1)),axis=1)
    chosen=np.argsort(lower)[-count:];rows=[]
    for j,i in enumerate(chosen):
        hh=H[i];choices=[]
        for rr in (0.,.5,.9,1.):
            for phi in (np.arange(16)*np.pi/8 if rr else [0.]):
                cost,ids=four.price(hh,rr,phi);choices.append((cost,rr,phi,ids))
        cost,rr,phi,ids=max(choices,key=lambda row:row[0])
        P=matrix([(1+rr*np.cos(phi))/2,rr*np.sin(phi)/2,(1-rr*np.cos(phi))/2])
        a,b,c,d=[matrix(hh[k]) for k in ids]
        plus=extremal_split(P,a,b,True);minus=extremal_split(P,c,d,False)
        weights=np.array([*plus,*minus]);U=np.sum(plus[0]*a+plus[1]*b);V=np.sum(minus[0]*c+minus[1]*d)
        assert U>=V*(1-1e-10) and V>0
        rows.append((int(i),ids,weights,.5*np.log(U/V)))
    return rows


class DirectionalGrid(core.Grid):
    def evaluate(self,c,sc):
        _,det,r,pack=super().evaluate(c,sc);u,x,G,T,_,a,b,ua,ub=pack
        U=T@self.directions
        val=np.einsum('nji,njk,nki->ni',U,G,U)
        return np.log(val),det,r,(u,x,G,T,self.directions,a,b,ua,ub)


class BalancedFrameLoads:
    def __init__(self,grid,rows):
        self.rows=rows;self.station=np.array([r[0] for r in rows]);self.g=DirectionalGrid.__new__(DirectionalGrid)
        # Keep the seed material frames fixed during a step even if the explicit comparison tensor changes.
        for key in ('n','H','P','Q','xp','x','A','B'):
            setattr(self.g,key,getattr(grid,key)[self.station].copy())
        self.x=np.asarray([row[3] for row in rows])
        self.directions=(np.eye(2),np.array([[1.,-1.],[1.,1.]])/np.sqrt(2))
        self.by_time={}
        for i,(_,ids,ww,_) in enumerate(rows):
            for k,it in enumerate(ids):
                self.by_time.setdefault(it,[]).append((i,k,ww[k]))

    def evaluate(self,cl,ss,pm=None,nm=None,sl=None,ns=None,N=None,times=None):
        n=len(self.rows);U=np.zeros((n,2));G=np.zeros((n,2,N+1)) if pm is not None else None
        for it,point in self.by_time.items():
            c=cl[it];sc=ss[it];g=self.g;t=times[it] if times is not None else 0
            g.directions=np.broadcast_to(self.directions[0],(n,2,2))
            H=g.evaluate(c,sc)[0];x,y=np.exp(H).T
            if pm is not None:
                dd=g.design(c,sc,pm[it],[],with_map=t>0)[0]*np.exp(H)[:,:,None]
            g.directions=np.broadcast_to(self.directions[1],(n,2,2))
            m=np.exp(g.evaluate(c,sc)[0][:,0])
            if pm is not None:dc=g.design(c,sc,pm[it],[],with_map=t>0)[0][:,0]*m[:,None]-(dd[:,0]+dd[:,1])/2
            for i,k,P in point:
                w0,w1,w2=P[0,0],2*P[0,1],P[1,1]
                U[i,k//2]+=w0*x[i]+w1*(m[i]-(x[i]+y[i])/2)+w2*y[i]
                if pm is None:continue
                ds=w0*dd[i,0]+w1*dc[i]+w2*dd[i,1]
                blend=physical_time_weights(t,len(ns))
                for h,wt in enumerate(blend):G[i,k//2,sl[h]]+=wt*ds[:ns[h]]
                if t>0:
                    dm=ds[len(pm[it]):len(pm[it])+3*nm]
                    for h,wt in enumerate(blend[1:]):G[i,k//2,sl[len(ns)+h]]+=wt*dm
        price=.5*np.log(U[:,0]/U[:,1])
        if pm is None:return price
        derivative=.5*(G[:,0]/U[:,0,None]-G[:,1]/U[:,1,None])
        return price,derivative
