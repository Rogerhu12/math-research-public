"""Affine world-position variations of one arclength-registered bridge at fixed material labels."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree

from r938_differentiate_the_actual_quarter_length_root_and_the_registered_physical_tangent_columns import PositionControls

Q=np.pi/2
ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def highest(a,n):
    a=np.asarray(a).ravel()
    if len(a)<=n:return np.arange(len(a))
    return np.argpartition(a,-n)[-n:]


class FixedMaterial:
    def __init__(self,s,u,p,base,controls,donors,H):
        self.s,self.u,self.p=s,u,p;self.n=controls.size;self.H=H
        self.base=base;self.donors=donors
        if np.any(p<=0) or base.shape!=(6,len(s),len(u),3):raise ValueError('Bad fixed material or physical shape')
        g=np.minimum(((u%(2*np.pi))/Q).astype(int),3)
        direction=np.where(g%2==0,1.,-1.)
        t=np.clip(np.where(g%2==0,u%(2*np.pi)-g*Q,(g+1)*Q-u%(2*np.pi))/Q,0.,1.)
        self.flip=np.stack((np.where((g==0)|(g==3),1.,-1.),np.where(g<2,1.,-1.),np.ones_like(g)),axis=-1)
        self.rad=np.stack([controls.radial(s,nu=i) for i in range(3)])
        _,ang=controls.factors(float(s[0]),t,2)
        self.ang=ang*(direction[None,:,None]/Q)**np.arange(3)[:,None,None]
        self.unknown_shape=controls.shape
        self.static_X,self.static_N=self.donor_cloud(donors,H)

    def surface(self,y):
        W=self.base.copy();coef=y.reshape(self.unknown_shape)
        for k,(i,j) in enumerate(ORD):
            du=np.einsum('nr,rmc,um->nuc',self.rad[i],coef,self.ang[j],optimize=True)
            W[k]+=du*self.flip[None]
        return W

    def rows(self,ids,weight):
        # weight[* , six, xyz] acts on true physical s,u derivatives at fixed labels.
        ix,iu=np.divmod(np.asarray(ids,dtype=int),len(self.u))
        out=np.zeros((len(ix),*self.unknown_shape))
        for k,(a,b) in enumerate(ORD):
            z=weight[:,k]*self.flip[iu]
            if np.any(z):
                out+=np.einsum('nr,nm,nc->nrmc',self.rad[a,ix],self.ang[b,iu],z,optimize=True)
        return out.reshape(len(ix),self.n)

    @staticmethod
    def donor_cloud(donors,H):
        pts=[];normals=[]
        for W,dh in donors:
            X=W[0].reshape(-1,3).copy();X[:,2]+=dh
            n=np.cross(W[2],W[1]).reshape(-1,3);a=np.linalg.norm(n,axis=1);good=a>1e-11
            if np.any((~good)&(np.linalg.norm(X[:,:2],axis=1)>1.e-8)):
                raise ValueError('Degenerate hard patch away from the pole')
            n[good]/=a[good,None];n[~good]=[0.,0.,1.]
            pts.extend((X,X*[1.,1.,-1.]));normals.extend((n,n*[1.,1.,-1.]))
        pts.append([[0.,0.,H],[0.,0.,-H]]);normals.append([[0.,0.,1.],[0.,0.,-1.]])
        return np.vstack(pts),np.vstack(normals)

    def inspect(self,y,design_radius,want_rows,opt):
        W=self.surface(y);Y,T,U,TT,TU,UU=W.reshape(6,-1,3)
        p=np.repeat(self.p,len(self.u));V=U/p[:,None]
        a=np.linalg.norm(np.cross(U,T),axis=1)
        if np.min(a/p)<1.e-8:return dict(regular=False,minimum_area_ratio=float(min(a/p))),None,W
        N=np.cross(U,T)/a[:,None]
        A=np.stack((T,V),axis=-1);G=A.swapaxes(-1,-2)@A
        ev,vr=np.linalg.eigh(G)
        if min(ev[:,0])<=1e-14:return dict(regular=False,minimum_metric=float(min(ev[:,0]))),None,W
        sn=lambda F:np.einsum('ni,ni->n',N,F)
        II=np.stack([sn(TT),sn(TU)/p,sn(TU)/p,sn(UU)/p**2],axis=-1).reshape(-1,2,2)
        inv=np.linalg.inv(np.linalg.cholesky(G))
        H,vc=np.linalg.eigh(inv@II@inv.swapaxes(-1,-2))
        vc=inv.swapaxes(-1,-2)@vc
        r=design_radius/5;rows=[];values=[];labels=[]
        def add(ids,weight,val,label):
            if not want_rows:return
            rows.append(self.rows(ids,weight));values.append(val);labels.extend([label]*len(ids))
        def loc(v):
            k=int(np.argmax(v));i,j=divmod(k,len(self.u))
            return dict(value=float(v[k]),s=float(self.s[i]),u=float(self.u[j]))
        metrics=[];curvs=[]
        for side,sg in ((0,-1),(1,1)):
            for geom in (False,True):
                e=H if geom else ev
                raw=sg*r*e[:,side]-1 if geom else sg*(e[:,side]-1)
                (curvs if geom else metrics).append(loc(raw))
                if not want_rows:continue
                ids=highest(raw,opt['spectral_rows'])
                ray=(vc if geom else vr)[ids,:,side];x=ray[:,0];v=ray[:,1]/p[ids]
                tangent=x[:,None]*T[ids]+v[:,None]*U[ids]
                weight=np.zeros((len(ids),6,3))
                if geom:
                    S=x[:,None]**2*TT[ids]+2*(x*v)[:,None]*TU[ids]+v[:,None]**2*UU[ids]
                    b=sg*r*(S-N[ids]*np.sum(N[ids]*S,axis=1)[:,None])/a[ids,None]
                    d=-2*sg*r*e[ids,side,None]*tangent
                    weight[:,1]=np.cross(b,U[ids])+x[:,None]*d
                    weight[:,2]=np.cross(T[ids],b)+v[:,None]*d
                    weight[:,3]=sg*r*x[:,None]**2*N[ids]
                    weight[:,4]=2*sg*r*(x*v)[:,None]*N[ids]
                    weight[:,5]=sg*r*v[:,None]**2*N[ids]
                else:
                    weight[:,1]=2*sg*x[:,None]*tangent;weight[:,2]=2*sg*v[:,None]*tangent
                add(ids,weight,raw[ids],'curvature' if geom else 'metric')
        rad=np.linalg.norm(Y,axis=1);dval=rad/design_radius-1.
        if want_rows:
            ids=highest(dval,opt['position_rows']);w=np.zeros((len(ids),6,3))
            w[:,0]=Y[ids]/(design_radius*np.maximum(rad[ids,None],1e-12));add(ids,w,dval[ids],'sphere')
        flip=np.array([1.,1.,-1.])
        X=np.vstack((Y,Y*flip,self.static_X));normals=np.vstack((N,N*flip,self.static_N))
        count=len(Y);tree=cKDTree(X);balls=[]
        for sg in (-1,1):
            mu=sg*r
            d,js=tree.query(X+mu*normals,k=opt['neighbors'])
            i=np.broadcast_to(np.arange(len(X))[:,None],js.shape).ravel();j=js.ravel()
            delta=X[j]-X[i];l2=np.sum(delta**2,axis=1)
            keep=(i!=j)&(l2>1.e-22);i=i[keep];j=j[keep];delta=delta[keep];l2=l2[keep]
            ni=normals[i];den=np.maximum(l2,opt['chord_scale']**2)
            num=2*mu*np.sum(ni*delta,axis=1)-l2;v=num/den
            best=int(np.argmax(v));gap=np.linalg.norm(delta[best]-mu*ni[best])-r
            balls.append(dict(sign=sg,maximum=float(v[best]),clearance=float(gap),
                source=int(i[best]),target=int(j[best]),squared_chord=float(l2[best])))
            if not want_rows:continue
            active=highest(v,opt['ball_rows'])
            ii=i[active];jj=j[active];D=delta[active];n0=ni[active];de=den[active,None]
            gD=2*(mu*n0-D)/de
            gD-=2*D*((l2[active]>opt['chord_scale']**2)*num[active]/den[active]**2)[:,None]
            joined=np.zeros((len(active),self.n))
            for idx,sign in ((ii,-1),(jj,1)):
                keep=idx<2*count;fid=idx[keep]%count
                f=np.ones((len(fid),3));f[idx[keep]>=count]=flip
                w=np.zeros((len(fid),6,3));w[:,0]=sign*gD[keep]*f
                if sign<0:
                    gd=2*mu*D[keep]*f/de[keep]
                    b=(gd-N[fid]*np.sum(gd*N[fid],axis=1)[:,None])/a[fid,None]
                    w[:,1]=np.cross(b,U[fid]);w[:,2]=np.cross(T[fid],b)
                if len(fid):joined[keep]+=self.rows(fid,w)
            rows.append(joined);values.append(v[active]);labels.extend(['balls']*len(active))
        Dlow=2*self.H
        for c in range(3):
            i=int(np.argmin(X[:,c]));j=int(np.argmax(X[:,c]))
            Dlow=max(Dlow,float(np.linalg.norm(X[j]-X[i])))
        k=float(np.max(np.abs(H)))
        rep=dict(regular=True,metric=metrics,curvature=curvs,physical_curvature=k,
            principal_times_actual_diameter_lower=k*Dlow,actual_diameter_lower=Dlow,
            covered_centered_radius=float(np.max(np.linalg.norm(X,axis=1))),signed_balls=balls,
            minimum_area_ratio=float(np.min(a/p)),maximum_radius=loc(dval),
            E=loc(np.abs(G[:,0,0]-1)),F=loc(np.abs(G[:,0,1])),G=loc(np.abs(G[:,1,1]-1)))
        return rep,((np.vstack(rows),np.concatenate(values),labels) if want_rows else None),W


def score(rep):
    if not rep['regular']:return np.inf
    metric=max(x['value'] for x in rep['metric']);curv=max(x['value'] for x in rep['curvature'])
    r=rep['maximum_radius']['value'];balls=max(x['maximum'] for x in rep['signed_balls'])
    return max(metric,curv,balls,r)+.08*(max(0.,metric)+max(0.,curv)+max(0.,balls)+max(0.,r))


def direction(work,y,op,R,trust):
    rep,rows,_=work.inspect(y,R,True,op)
    if not rep['regular']:return None,dict(regular=False)
    A,v,labels=rows;n=len(y)
    # Direct constraints use one position. Both finite curvature signs and the moving
    # source/target points in each ordered normal-ball row are differentiated.
    eq=np.eye(n);m=len(A);zero=np.zeros((m,n));ones=np.ones(m)
    mat=np.vstack((np.column_stack((A,zero,-ones)),
        np.column_stack((eq,-eq,np.zeros(n))),np.column_stack((-eq,-eq,np.zeros(n)))))
    ans=linprog(np.r_[np.zeros(n),np.full(n,op['regularization']/n),1.],A_ub=mat,
        b_ub=np.r_[-v,np.zeros(2*n)],bounds=[(-trust,trust)]*n+[(0.,trust)]*n+[(0.,None)],method='highs')
    return (ans.x[:n] if ans.success else None),dict(regular=True,rows=m,rows_by_family={k:labels.count(k) for k in sorted(set(labels))},
        predicted_excess=float(ans.x[-1]) if ans.success else None,reason=ans.message)
