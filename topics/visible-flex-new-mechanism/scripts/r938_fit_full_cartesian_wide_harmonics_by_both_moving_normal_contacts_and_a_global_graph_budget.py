"""Change free Cartesian harmonics of the clamped wide position using both physical contacts and full metric errors."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solve
import r938_fit_the_actual_wide_sphere_to_its_repaired_metric_by_full_ball_diffeomorphisms_fixing_both_donors as parent
import r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants as rigid
fit=parent.fit;sphere=parent.sphere


class Basis:
    def __init__(self,X,interior,freq):
        self.X=X;self.freq=freq
        knots=X.x[np.unique(np.r_[0,interior,len(X.x)-1])]
        t=np.r_[[0.]*5,knots,[1.]*5]
        n=len(t)-6;self.R=BSpline(t,np.eye(n)[:,3:-3],5);self.nr=n-6
        self.terms=[(d,k,i) for d in range(3) for k in range(0 if d==2 else 1,freq+1,2) for i in range(self.nr)]
        self.radial=[self.R(X.x,nu=i)/float(X.L)**i for i in range(3)]
    def field(self,c):
        node=self.X.nodes.copy()
        for v,(d,k,i) in zip(c,self.terms,strict=True):
            if not v:continue
            a=v*(-1j if d==1 else 1)
            for j in range(3):node[:,j,k,d]+=self.radial[j][:,i]*a
        node[[0,-1]]=self.X.nodes[[0,-1]]
        return rigid.Position(self.X.x,self.X.L,node)
    def columns(self,x,u,ind):
        t=x[ind//len(u)];v=u[ind%len(u)]
        R=[self.R(t,nu=i)/float(self.X.L)**i for i in range(3)]
        out=[]
        for d,k,i in self.terms:
            V=np.zeros((6,len(ind),3))
            for l,(a,b) in enumerate(rigid.ORD):
                f=np.sin if d==1 else np.cos
                V[l,:,d]=R[a][:,i]*k**b*f(k*v+b*np.pi/2)
            out.append(V)
        return out


def active(g,x,u,hard,R,b,lam,space,opt):
    X=g['X'];P,T,U=X[:3];AZ=P[:,0]*U[:,1]-P[:,1]*U[:,0]
    cross=np.cross(U,T);AX=P*np.array([1,1,lam]);area=fit.dot(cross,AX)
    rad=sphere.norm(P);G=g['I'];h=g['H'];T0=h[:,0,0];Q=h[:,1,1];N=g['N']
    # Positive epigraph values are physical violations. The three Gram
    # components are signed rows, the two curvature branches are independent.
    errors=[G[:,0,0]/T0-1,G[:,0,1]/np.sqrt(T0*Q),G[:,1,1]/Q-1]
    order=g['phase'];items=[];loc=set()
    def take(a,n):return fit.diverse_top(np.asarray(a),P,n,opt['separation'])
    def append(key,j,val):items.append((key,j,val));loc.add(j)
    for k,e in enumerate(errors):
        for j in take(abs(e),opt['sites']):append(k,j,e[j])
    for k,sign in ((0,-1),(1,1)):
        f=sign*g['k'][:,k]*b-1
        for j in take(f,opt['sites']):
            if f[j]>-.15:append(3+k,j,max(0.,f[j]))
    for j in take(rad,opt['radius_sites']):
        if rad[j]>=R-opt['radius_pad']:append(5,j,max(0.,(rad[j]-R+opt['radius_margin'])/opt['radius_scale']))
    for idx,f in ((6,AZ),(7,area)):
        for j in take(-f,opt['graph_sites']):
            if f[j]<opt['graph_margin']*2:append(idx,j,max(0.,1-f[j]/opt['graph_margin']))
    pidx=[]
    for i,j,s,t,ratio in sorted(order,key=lambda z:-z[-1])[:opt['phase_rings']]:
        D=np.diag([1,s]);E=np.diag([1,t]);w,ray=fit.spectra((D@G[i]@D)[None],(E@G[j]@E)[None])
        v=ray[0,:,1];pidx.append((i,j,D@v,E@v,ratio));loc.update([i,j])
    # Keep several geometrically distinct active sources in either order,
    # including a source on the hard shoulder or cap and its moving target.
    from scipy.spatial import cKDTree
    n=len(P);hp,hn=hard;points=np.vstack((P,hp));nr=np.vstack((N,hn))
    cloud=np.vstack([P*f for f in sphere.flips]+[hp]);tree=cKDTree(cloud);pairs=[]
    for sg in (-1,1):
        center=points+sg*b*nr;dist,idt=tree.query(center,workers=1)
        near=np.flatnonzero(dist<b-opt['ball_active'])
        if not len(near):continue
        for jj in take_indices(b-dist[near],points[near],opt['ball_sites'],opt['separation']):
            i=int(near[jj]);k=int(idt[i]);j=k%n if k<8*n else -1;ii=i if i<n else -1
            if ii>=0:loc.add(ii)
            if j>=0:loc.add(j)
            refl=sphere.flips[k//n] if j>=0 else np.ones(3)
            e=(cloud[k]-center[i])/max(dist[i],1e-14)
            pairs.append((ii,j,sg,e,refl,(b-dist[i])/opt['ball_scale']))
    trust=np.linspace(0,n-1,opt['trust_rows'],dtype=int);loc.update(trust.tolist())
    idx=np.array(sorted(loc));of={int(v):j for j,v in enumerate(idx)}
    vbase=np.r_[[v for _,_,v in items],[p[-1]-1 for p in pidx],[v[-1] for v in pairs]]
    kind=np.r_[[k for k,_,v in items],[8]*len(pidx),[9+(sg>0) for _,_,sg,_,_,_ in pairs]].astype(int)
    H=[];S=[]
    for dX in space.columns(x,u,idx):
        dk,_,di,dN=fit.delta(g,idx,dX)
        row=[]
        for k,j,_ in items:
            v=of[j]
            if k<3:
                a,c=((0,0),(0,1),(1,1))[k];row.append(di[v,a,c]/np.sqrt(h[j,a,a]*h[j,c,c]))
            elif k<5:row.append(b*(-1 if k==3 else 1)*dk[v,k-3])
            elif k==5:row.append(P[j]@dX[0,v]/rad[j]/opt['radius_scale'])
            elif k==6:row.append(-(np.cross(dX[0,v],U[j])+np.cross(P[j],dX[2,v]))[2]/opt['graph_margin'])
            else:
                dc=np.cross(dX[2,v],T[j])+np.cross(U[j],dX[1,v])
                row.append(-(dc@AX[j]+cross[j]@(dX[0,v]*[1,1,lam]))/opt['graph_margin'])
        for i,j,vi,vj,ratio in pidx:row.append(vj@di[of[j]]@vj-ratio*(vi@di[of[i]]@vi))
        for i,j,sg,e,refl,_ in pairs:
            a=dX[0,of[i]]+sg*b*dN[of[i]] if i>=0 else np.zeros(3)
            c=dX[0,of[j]]*refl if j>=0 else np.zeros(3)
            row.append(e@(a-c)/opt['ball_scale'])
        H.append(row)
        # Shape trust is measured in the two normalized target directions.
        bases=np.array([np.ones(len(idx)),T0[idx]**.5,Q[idx]**.5,T0[idx],np.sqrt(T0[idx]*Q[idx]),Q[idx]])
        S.append((dX/(bases*np.asarray(opt['jet_trust'])[:,None])[:,:,None]).ravel())
    return np.asarray(H).T,vbase,kind,np.asarray(S).T


def take_indices(v,p,n,sep):
    ids=[]
    for j in np.argsort(-v):
        if all(sphere.norm(p[j]-p[k])>sep for k in ids):ids.append(int(j))
        if len(ids)==n:break
    return ids


def choose(systems,opt):
    n=systems[0][0].shape[1];M=np.eye(n)*opt['ridge'];rhs=np.zeros(n);trust=[];detail=[]
    for D,r,kind,T in systems:
        trust.append(T)
        for k,w in enumerate(opt['family_weights']):
            take=kind==k
            if not np.any(take):continue
            scale=max(opt['family_floors'][k],np.max(abs(r[take])))
            a=D[take]/scale;f=r[take]/scale;v=w/len(f)
            M+=v*a.T@a;rhs-=v*(a.T@f)
        M+=opt['trust_regularizer']*(T.T@T)/len(T)
        detail.append(dict(rows=len(r),active_counts=np.bincount(kind,minlength=11).tolist()))
    c=solve(M,rhs,assume_a='pos');mx=max(float(np.max(abs(T@c))) for T in trust)
    scale=min(1.,1/max(mx,1e-14));return c*scale,dict(controls=n,layouts=detail,unscaled_trust=mx,physical_trust_scale=scale)
