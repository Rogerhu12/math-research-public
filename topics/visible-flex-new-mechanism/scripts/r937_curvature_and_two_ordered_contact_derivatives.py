"""Whole-shell active curvature and signed two-point rows for direct R937 physical correction."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import cdist
from r932_common_closed_phase_flow_and_visible_stationary_caps import wings,rotate,REFLECT
from r937_terminal_strip_as_six_physical_boundary_values import LEFT,CUT
from r937_two_open_hard_collars_and_exact_material_coordinates import T
from r912_displaced_circular_meridian_and_folded_sheet import HARD,RIM


def dot(a,b):
    return np.sum(a*b,axis=-1)


class Shape:
    def __init__(self,cap,radial,order,q=None):
        self.cap=cap
        self.order=order
        edges=np.r_[LEFT,np.linspace(LEFT,T,radial+1)[1:],np.linspace(T,CUT,max(4,radial//2)+1)[1:]]
        knots=np.r_[[LEFT]*3,edges,[CUT]*3]
        count=len(knots)-4
        self.rad=BSpline(knots,np.eye(count)[:,3:-3],3,axis=0,extrapolate=False)
        self.modes=np.arange(-order,order+1)
        self.nscalar=(count-6)*len(self.modes)
        self.q=np.zeros((self.nscalar,3)) if q is None else np.asarray(q).reshape(self.nscalar,3)
    def with_q(self,q):
        from copy import copy
        f=copy(self);f.q=np.asarray(q).reshape(self.q.shape)
        return f
    def basis(self,t,p):
        t,p=np.broadcast_arrays(t,p);tt=np.clip(t,LEFT,CUT)
        radial=[self.rad(tt,j) for j in range(3)]
        k=abs(self.modes);a=p[...,None]*k
        harm=[k**i*np.where(self.modes<0,np.sin(a+i*np.pi/2),np.cos(a+i*np.pi/2)) for i in range(3)]
        cols=[(radial[i][...,None]*harm[j][...,None,:]).reshape(t.shape+(self.nscalar,))
              for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        return np.where(((t>LEFT)&(t<CUT))[...,None,None],np.stack(cols,axis=-2),0.)
    def field(self,t,p):
        return self.cap.field(t,p)+self.basis(t,p)@self.q


def peak_ids(value,k):
    k=min(k,len(value))
    return np.argsort(value)[-k:][::-1]


class Cloud:
    def __init__(self,g,F,beta):
        self.beta=float(beta);p=g.p
        G,W=wings(p,g.n,beta,np.zeros(3))
        tt,pp=np.meshgrid(g.t,p+beta,indexing='ij')
        C=rotate(F.field(tt,pp),beta)
        upper=np.concatenate([h.reshape(-1,6,3) for h in (G,C,W)])
        self.Y=np.concatenate([upper,g.caps[0][0],upper[len(p):]*REFLECT,g.caps[1][0]])
        def ringlabels(part,r):
            a,b=np.meshgrid(r,p,indexing='ij')
            return np.column_stack((np.full(a.size,part),a.ravel(),b.ravel(),np.ones(a.size)))
        wing_r=np.unique(np.r_[np.linspace(HARD,RIM,g.n+2)[1:-1],.31,.53])[::-1]
        labels=np.vstack([ringlabels(0,np.linspace(0.,.26,g.n+1)[:-1]),ringlabels(1,g.t),ringlabels(2,wing_r)])
        def caplabels(n):
            xy=g.caps[n][0][:,0,:2]
            return np.column_stack((np.full(len(xy),3.),xy,np.full(len(xy),1.-2*n)))
        low=labels[len(p):].copy();low[:,3]=-1.
        self.labels=np.vstack([labels,caplabels(0),low,caplabels(1)])
        self.active=np.arange(G.shape[0]*len(p),G.shape[0]*len(p)+tt.size)
        self.c,self.m,self.D=[np.repeat(v,len(p)) for v in (g.c,g.m,g.D)]
        self.P=self.Y[:,0];cross=np.cross(self.Y[:,1],self.Y[:,2]);self.area=np.linalg.norm(cross,axis=1)
        if np.min(self.area)<=0:raise ArithmeticError('singular closed shell')
        self.N=cross/self.area[:,None]
        hull=ConvexHull(self.P).vertices;diam=0.
        for i in range(0,len(hull),256):
            seg=hull[i:i+256];d=cdist(self.P[seg],self.P[hull]);j,k=np.unravel_index(np.argmax(d),d.shape)
            if d[j,k]>diam:diam=float(d[j,k]);pair=(seg[j],hull[k])
        self.diam=diam;self.tau=.03*diam;self.dp=np.array(pair)
        self.T=self.Y[:,1:3];self.L=np.linalg.cholesky(self.T@self.T.swapaxes(1,2))
        self.H=np.stack((self.Y[:,3],self.Y[:,4],self.Y[:,4],self.Y[:,5]),axis=1).reshape(-1,2,2,3)
        ii=np.einsum('nijk,nk->nij',self.H,self.N)
        Z=np.linalg.solve(self.L,ii);Z=np.linalg.solve(self.L,Z.swapaxes(1,2)).swapaxes(1,2)
        self.curves,V=np.linalg.eigh((Z+Z.swapaxes(1,2))/2)
        self.v=np.linalg.solve(self.L.swapaxes(1,2),V)
        tree=cKDTree(self.P);self.contacts=[]
        for sign in (-1,1):
            centers=self.P+sign*self.tau*self.N
            ds,js=tree.query(centers,k=2)
            idx=np.arange(len(centers));j=js[idx,(js[:,0]==idx).astype(int)]
            d=self.P[j]-self.P;d2=dot(d,d);v=d2-2*sign*self.tau*dot(self.N,d)
            self.contacts.append((sign,j,d,d2,v))
        self.F=F
    def label(self,i):
        k,r,p,s=self.labels[i]
        return [int(s),('waist_z_phi','core_t_phi','wing_rho_phi','cap_world_xy')[int(k)],float(r),float(p)]
    def witness(self):
        i,j=np.unravel_index(np.argmax(abs(self.curves)),self.curves.shape)
        return dict(phase=self.beta,diameter=self.diam,curvature_times_tau=float(self.tau*abs(self.curves[i,j])),
                    curvature=dict(label=self.label(i),principal=list(map(float,self.curves[i])),signed_angle_tangent=self.v[i,:,j].tolist(),
                                   position=self.P[i].tolist(),cross=float(self.area[i])),
                    ordered_balls=[dict(sign=sign,source=self.label(k),target=self.label(j[k]),source_index=k,
                      target_index=int(j[k]),clearance=float(v[k]),chord=float(np.sqrt(d2[k]))) for sign,j,d,d2,v in self.contacts
                      for k in [int(np.argmin(v))]])
    def columns(self,ids):
        ids=np.asarray(ids,dtype=int);F=self.F;n=F.q.size
        A=np.zeros((len(ids),6,3,n));part,t,p,side=self.labels[ids].T
        mask=part==1
        if mask.any():
            b=F.basis(t[mask],p[mask]+self.beta)
            c,s=np.cos(self.beta),np.sin(self.beta)
            rotor=np.array([[c,s,0.],[-s,c,0.],[0.,0.,1.]])
            changed=(b[:,:,None,:,None]*rotor[None,None,:,None,:]).reshape(len(b),6,3,n)
            changed[:,:,2,:]*=side[mask,None,None]
            A[mask]=changed
        return A
    def normal_columns(self,ids,Q):
        # dN is tangent. Its two scalar products with the old tangent are -N.dT.
        rhs=-np.einsum('ni,naij->naj',self.N[ids],Q[:,1:3])
        coef=np.linalg.solve(self.L[ids].swapaxes(1,2),np.linalg.solve(self.L[ids],rhs))
        return np.einsum('nai,naj->nij',self.T[ids],coef)
    def rows(self,k):
        i,j=self.dp;P=self.columns(self.dp)[:,0]
        dt=.03*(self.P[i]-self.P[j])@(P[0]-P[1])/self.diam
        families=[];self.probes=[]
        # Exact derivative of either signed principal curvature for a normalized physical direction.
        val=(abs(self.curves)*self.tau).ravel();which=peak_ids(val,k)
        ids,kind=np.unravel_index(which,self.curves.shape);e=self.v[ids,:,kind]
        sq=np.stack((e[:,0]**2,2*e[:,0]*e[:,1],e[:,1]**2),axis=1)
        A=self.columns(ids);dN=self.normal_columns(ids,A)
        HH=np.einsum('na,nai->ni',sq,self.Y[ids,3:]);dH=np.einsum('na,naij->nij',sq,A[:,3:])
        X=np.einsum('na,nai->ni',e,self.T[ids]);dX=np.einsum('na,naij->nij',e,A[:,1:3])
        cur=self.curves[ids,kind]
        direct=np.einsum('ni,nij->nj',HH,dN)+np.einsum('ni,nij->nj',self.N[ids],dH)
        direct-=2*cur[:,None]*np.einsum('ni,nij->nj',X,dX)
        families.append(('curvature',val[which]-1,np.sign(cur)[:,None]*(self.tau*direct+cur[:,None]*dt)))
        self.probes.append(('curvature',ids.copy(),e.copy(),np.sign(cur).copy()))
        for sign,js,ds,d2,v in self.contacts:
            # The margin is normalized only for separation that is resolved in world coordinates.
            # Every original raw ordered pair still goes through the complete replay gate.
            safe=d2>1.e-16
            ratio=np.where(safe,-v/np.maximum(d2,1.e-16),-np.inf)
            short=peak_ids(ratio,k);actual=peak_ids(-v,k)
            ids=np.array(sorted(set(short)|set(actual)));ids=ids[safe[ids]]
            if not len(ids):continue
            d=ds[ids];j=js[ids];A=self.columns(ids);change=self.columns(j)[:,0]-A[:,0]
            dN=self.normal_columns(ids,A);nd=dot(self.N[ids],d)
            dg=2*np.einsum('ni,nij->nj',d,change)
            dn=np.einsum('ni,nij->nj',self.N[ids],change)+np.einsum('ni,nij->nj',d,dN)
            grad=2*sign*((self.tau*dn+nd[:,None]*dt)/d2[ids,None]
                          -self.tau*nd[:,None]*dg/(d2[ids,None]**2))
            families.append(('signed_ball',ratio[ids],grad))
            self.probes.append(('signed_ball',ids.copy(),j.copy(),sign))
        i=self.active
        u=(self.T[i,0]-self.c[:,None]*self.T[i,1])/self.m[:,None]
        w=self.T[i,1]/self.D[:,None]
        B=np.stack((u,w),axis=1)
        E,U=np.linalg.eigh(B@B.swapaxes(1,2)-np.eye(2))
        flat=peak_ids(abs(E).ravel(),2*k);ids,kind=np.unravel_index(flat,E.shape)
        e=U[ids,:,kind];a=e[:,0]/self.m[ids];b=e[:,1]/self.D[ids]-a*self.c[ids]
        A=self.columns(i[ids]);dTang=a[:,None,None]*A[:,1]+b[:,None,None]*A[:,2]
        V=np.einsum('na,nai->ni',e,B[ids]);v=E[ids,kind]
        families.append(('gram',abs(v),2*np.sign(v)[:,None]*np.einsum('ni,nij->nj',V,dTang)))
        self.probes.append(('gram',ids.copy(),e.copy(),np.sign(v).copy()))
        return families



def frozen_values(ref,test):
    # Evaluate the same material labels, signed directions and diameter witnesses on a genuinely changed world.
    i,j=ref.dp;tau=.03*np.linalg.norm(test.P[i]-test.P[j]);rows=[]
    for kind,ids,e,sign in ref.probes:
        if kind=='curvature':
            sq=np.stack((e[:,0]**2,2*e[:,0]*e[:,1],e[:,1]**2),axis=-1)
            H=np.einsum('na,nai->ni',sq,test.Y[ids,3:])
            X=np.einsum('na,nai->ni',e,test.T[ids])
            rows.append(sign*tau*dot(H,test.N[ids])/dot(X,X)-1)
        elif kind=='signed_ball':
            d=test.P[e]-test.P[ids];rows.append(2*sign*tau*dot(test.N[ids],d)/dot(d,d)-1)
        elif kind=='gram':
            ix=test.active[ids];a=e[:,0]/test.m[ids];b=e[:,1]/test.D[ids]-a*test.c[ids]
            X=a[:,None]*test.T[ix,0]+b[:,None]*test.T[ix,1]
            rows.append(sign*(dot(X,X)-1))
    return np.concatenate(rows)
