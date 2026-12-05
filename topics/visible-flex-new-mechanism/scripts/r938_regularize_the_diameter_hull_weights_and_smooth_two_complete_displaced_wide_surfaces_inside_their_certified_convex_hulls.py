"""Shape-preserving hull weights and convex spatial smoothing inside a fixed certified diameter hull."""
import numpy as np
from fractions import Fraction as F
from scipy.interpolate import BSpline
from scipy.spatial import cKDTree
import r938_control_finite_cartesian_shape_changes_with_the_actual_covariant_accelerations_and_two_moving_normal_ball_tests as cone
import r938_bound_every_pair_of_displaced_polar_caps_and_clip_the_free_spatial_surface_to_a_diameter_controlled_convex_hull as hull
import r938_vary_a_positive_tensor_partition_of_ball_valued_cartesian_targets_on_the_two_complete_bounded_wide_annuli as targets


def project(W,s,u,L,beta,cap,center,o,recipe):
    R,delta=o['free_radius'],o['padding']
    P=cap.collar(s,u,L,beta,o['anchor_sample'])
    V=W.copy()
    V[0]-=center
    v0=V/R
    dv=(W-P)/delta-v0
    C=lambda x:hull.carry.constant(V[...,0],x)
    dot=hull.carry.dot
    opt=-hull.product(dot(v0,dv),hull.inverse(dot(dv,dv)+C(recipe['regularization']**2)))
    w=hull.product(opt,hull.carry.unit_transition(opt/recipe['cut_width']))
    w=hull.product(w,hull.power(C(1.)+hull.power(w,4),-.25))
    w=hull.product(hull.narrow_gate(s,L,recipe['start']),w)
    upper=hull.narrow_gate(s,L,[1.-.0006/L,1.-.0002/L])
    active_upper=upper[0]>0
    if np.any(np.abs(W[:,active_upper]-P[:,active_upper])>4e-11):
        raise ValueError('The terminal weight must stay in the common exact open collar')
    w+=hull.product(upper,C(1.)-w)
    v=v0+hull.multiply(w,dv)
    radius=hull.inverse(C(1./R)+(1./delta-1./R)*w)
    floor=C(o['lower_identity'])+(recipe['interior_identity']-o['lower_identity'])*hull.narrow_gate(s,L,[.06,.49])
    t2=dot(v,v)
    act=t2[0]>floor[0]**2
    Y=W.copy()
    if np.any(act):
        t=hull.power(t2[:,act],.5)
        f=floor[:,act]
        one=hull.carry.constant(t,1.)
        a=t-f
        z=hull.product(a,hull.inverse(one-f))
        limited=f+hull.product(a,hull.power(one+hull.power(z,4),-.25))
        corr=hull.product(radius[:,act],hull.product(limited,hull.inverse(t))-one)
        Y[:,act]+=hull.multiply(corr,v[:,act])
    if np.max(t2[0]-dot(v0,v0)[0])>2e-11:
        raise ArithmeticError('The regularized segment choice enlarged the normalized radius')
    return Y,dict(active=int(act.sum()),total=int(act.size),
                  displacement=float(np.linalg.norm(Y[0]-W[0],axis=-1).max()),
                  maximum_relative_radius=float(np.sqrt(t2[0].max())))


class Smooth:
    def __init__(self,W,s,u,L,center,radius,dimensions):
        nr,na=dimensions
        self.L=L
        self.na=na
        self.center=center
        k=np.linspace(0.,L,nr-2)
        self.knots=np.r_[[0.]*3,k,[L]*3]
        self.radial=BSpline(self.knots,np.eye(nr),3)
        greville=np.array([self.knots[i+1:i+4].mean() for i in range(nr)])
        ri=abs(s[:,0,None]-greville).argmin(axis=0)
        ai=abs(np.angle(np.exp(1j*(u[0,:,None]-np.arange(na)*2*np.pi/na)))).argmin(axis=0)
        net=W[0,ri[:,None],ai[None,:]].copy()-center
        magn=np.linalg.norm(net,axis=2,keepdims=True)
        self.net=center+net*np.minimum(1.,(radius-1e-6)/np.maximum(magn,1e-12))
        rr=F(float(radius))**2
        if any(sum((F(float(x))-F(float(c)))**2 for x,c in zip(p,center))>rr
               for p in self.net.reshape(-1,3)):
            raise ValueError('A dyadic spatial spline control exceeds the free ball')

    def jets(self,s,u):
        shape=s.shape
        ss=s.ravel()
        uu=u.ravel()
        radial=[self.radial(np.clip(ss,0,self.L),nu=k) for k in (0,1,2)]
        angular=object.__new__(targets.Partition)
        angular.nang=self.na
        angular.shift=0.
        a=np.array([angular.angular_values(uu,j) for j in range(self.na)]).transpose(1,2,0)
        vals=[np.einsum('ni,ijc,nj->nc',radial[i],self.net,a[j],optimize=True)
              for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        return np.array(vals).reshape((6,)+shape+(3,))


def direction(W, q, b):
    return hull.multiply(b,q-W)


def apply(W,s,u,part,groups,models,coeff,center,radius):
    base=part.radial_values(s)
    nets=[m.jets(s,u) for m in models]
    out=W.copy()
    for group,axis,weights in zip(groups[0],groups[1],coeff):
        co=weights.sum()
        if co<=0:
            continue
        a,b,cp,cm,tp,tm=weights
        p=part.jets(base,u,group)
        mu=.065
        q=a*nets[0]+(b+(1-mu)*(cp+cm+tp+tm))*nets[1]
        q[0]+=mu*((cp+cm+tp+tm)*center+.91*radius*((cp-cm)*axis[0]+(tp-tm)*axis[1]))
        out+=hull.multiply(p,q-co*W)
    return out


class Sites:
    def __init__(self,parts,coords,metric,hard,r,pr,Lref,opt):
        sites=[];ss=[];uu=[];size=0
        def put(w,s,u):
            nonlocal size
            ix=np.arange(size,size+w.shape[1]);size+=len(ix)
            sites.append(w);ss.extend(s);uu.extend(u)
            return ix
        self.r=r
        self.Lref=Lref
        curves=[]
        for W,(s,u) in zip(parts,coords):
            flat=W.reshape(6,-1,3)
            K=cone.surface(flat)[2]
            ix=np.argsort(-abs(K).max(axis=1))[:opt['bend_sites']]
            curves.extend(put(flat[:,ix],s.ravel()[ix],u.ravel()[ix]))
        self.ki=np.array(curves)
        W=parts[0];flat=W.reshape(6,-1,3)
        s,u=[x.ravel() for x in coords[0]]
        Ji,U,scale=metric
        d,E=np.linalg.eigh(U@U.swapaxes(1,2))
        log=.5*np.log(d)
        im=np.argsort(-abs(log).max(axis=1))[:opt['metric_sites']]
        jm=np.argmax(abs(log[im]),axis=1)
        self.mi=put(flat[:,im],s[im],u[im])
        self.mc=(Ji[im],U[im],scale[im],E[im,:,jm],d[im,jm])
        self.m=log[im,jm]
        self.paths=targets.routes(W,pr,10)
        pidx=np.unique(np.concatenate([p[0] for p in self.paths]))
        self.pi=put(flat[:,pidx],s[pidx],u[pidx])
        self.gps=[(np.searchsorted(pidx,i),w) for i,w,_ in self.paths]
        # At a fixed candidate point, the minimum over the true rims is represented here by two finite nearest labels.
        whole=W[0].reshape(-1,3)
        d0,i0=cKDTree(W[0,0]).query(whole);d1,i1=cKDTree(W[0,-1]).query(whole)
        locs=np.argsort(-(d0+d1))[:opt['anchor_sites']]
        self.ai=put(flat[:,locs],s[locs],u[locs])
        self.anchor=d0[locs]+d1[locs]
        self.gradient=(whole[locs]-W[0,0,i0[locs]])/np.maximum(d0[locs,None],1e-12)
        self.gradient+=(whole[locs]-W[0,-1,i1[locs]])/np.maximum(d1[locs,None],1e-12)
        N=cone.surface(flat)[1]
        X=np.vstack((whole,hard[0]));normal=np.vstack((N,hard[1]))
        signs=np.vstack((np.ones(3),[1.,1.,-1.]))
        Z=np.vstack((X,X*signs[1]));NN=np.vstack((normal,normal*signs[1]))
        tree=cKDTree(Z);pairs=[]
        for sg in (-1,1):
            ds,j=tree.query(Z+sg*r*NN,k=8)
            ok=np.linalg.norm(Z[j]-Z[:,None,:],axis=-1)>.025
            ds=np.where(ok,ds,np.inf)
            jt=ds.argmin(axis=1);dd=ds[np.arange(len(Z)),jt]
            for i in np.argsort(dd)[:opt['ball_sites']]:
                if np.isfinite(dd[i]):
                    pairs.append((i,j[i,jt[i]]))
        pairs=np.unique(pairs,axis=0)
        if not len(pairs):
            raise ValueError('No eligible nonzero ordered chords')
        condition=(pairs[:,0]%len(X)<len(whole))|(pairs[:,1]%len(X)<len(whole))
        pairs=pairs[condition]
        refsign=signs[pairs//len(X)]
        inds=np.unique(pairs%len(X))
        h=np.zeros((6,len(inds),3));mov=inds<len(whole)
        h[:,mov]=flat[:,inds[mov]]
        hx=inds[~mov]-len(whole)
        n=hard[1][hx]
        axis=np.eye(3)[abs(n).argmin(axis=1)]
        tangent=np.cross(n,axis);tangent/=np.linalg.norm(tangent,axis=1)[:,None]
        h[0,~mov]=hard[0][hx];h[1,~mov]=tangent;h[2,~mov]=np.cross(tangent,n)
        xs=np.full(len(inds),-1.);us=np.zeros(len(inds))
        xs[mov]=s[inds[mov]];us[mov]=u[inds[mov]]
        self.bi=put(h,xs,us)
        self.chords=cone.Chords(h,np.searchsorted(inds,pairs%len(X)),refsign,r)
        self.W=np.concatenate(sites,axis=1)
        self.coord=np.array(ss),np.array(uu)
        self.bends=cone.Bends(self.W[:,self.ki],r,np.arange(opt['rays'])*np.pi/opt['rays'])

    def column(self,dW,L):
        dK=self.bends.column(dW[:,self.ki])
        dB=self.chords.column(dW[:,self.bi])
        Ji,U,scale,ray,eigen=self.mc
        delta=np.stack((L*dW[1,self.mi],dW[2,self.mi]),axis=1)
        change=(Ji.swapaxes(1,2)@delta)*scale[:,:,None]
        dm=cone.inner(np.einsum('ni,nij->nj',ray,U),np.einsum('ni,nij->nj',ray,change))/eigen
        dp=np.array([np.sum(w*np.diff(dW[0,self.pi[ix]],axis=0)) for ix,w in self.gps])
        da=cone.inner(self.gradient,dW[0,self.ai])
        return dK,dB,dm,((da[:,None]-dp)/self.Lref).ravel()


def propose(parts,coords,metric,hard,pr,Lref,L,center,radius,opt,step,r):
    part=targets.Partition(L,opt,step)
    W=parts[0];s,u=coords[0]
    models=[Smooth(W,s,u,L,center,radius,dim) for dim in opt['nets']]
    sites=Sites(parts,coords,metric,hard,r,pr,Lref,opt)
    sq,uq=sites.coord
    b0=part.radial_values(sq)
    net=[m.jets(sq,uq) for m in models]
    N=cone.surface(W.reshape(6,-1,3))[1]
    positions=np.concatenate((sites.ki,sites.mi,sites.pi,sites.ai,sites.bi))
    weight=np.zeros(len(sq))
    for ids in (sites.ki,sites.mi,sites.pi,sites.ai,sites.bi):
        weight[ids]+=(sq[ids]>=0)/len(ids)
    priorities=[weight@(b0[0][:,i]*part.angular_values(uq,j)[0]) for i,j in part.groups]
    ids=np.argsort(-np.asarray(priorities))[:opt['groups']]
    groups=[part.groups[j] for j in ids]
    axes=[];columns=[];mu=.065
    for group in groups:
        i,j=group;sc=part.k[i+1:i+4].mean();uc=part.shift+2*np.pi*j/part.nang
        closest=int(np.argmin(((s-sc)/L)**2+(.19*np.angle(np.exp(1j*(u-uc))))**2))
        n=targets.unit(N[closest]);t=targets.unit(W[1].reshape(-1,3)[closest])
        axes.append((n,t))
        B=part.jets(b0,uq,group)
        for mode in range(6):
            if mode<2:
                q=net[mode]
            else:
                q=(1-mu)*net[1]
                a=(n,-n,t,-t)[mode-2]
                q[0]+=mu*(center+.91*radius*a)
            columns.append(sites.column(direction(sites.W,q,B),L))
    blocks=[]
    for j,conic in enumerate((sites.bends,sites.chords)):
        blocks.append((conic.base,np.stack([v[j][0] for v in columns],axis=-1),np.stack([v[j][1] for v in columns],axis=1)))
    dm=np.stack([v[2] for v in columns],axis=1)
    gaps=((sites.anchor[:,None]-np.array([p[2] for p in sites.paths]))/Lref).ravel()
    linear=[(2,sites.m,dm),(2,-sites.m,-dm),(3,gaps,np.stack([v[3] for v in columns],axis=1))]
    c,record=cone.exchange(blocks,linear,np.repeat(np.arange(len(groups)),6),opt['weights'],opt['mass'],opt['passes'])
    c=c.reshape(-1,6)
    if np.max(c.sum(axis=1))>1.:
        raise ValueError('Invalid group mass')
    return part,(groups,axes),models,c,dict(exchange=record,counts=[len(sites.ki),len(sites.bi),len(sites.ai)],controls=c.size)
