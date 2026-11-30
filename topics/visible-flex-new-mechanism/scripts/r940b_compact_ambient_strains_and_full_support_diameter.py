"""Smooth ambient strains determined by the two true tangent lengths at the physical peaks."""
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import CAP,R
from r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve import cloud
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import principal_source_points
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured

SUPPORT=np.array([12.,0.,-5.])/13


class Ambient:
    def __init__(self,co,centers,radii,linear,offset):
        self.co=np.asarray(co);self.centers=np.asarray(centers);self.radii=np.asarray(radii)
        self.linear=np.asarray(linear);self.offset=np.asarray(offset)
        if np.any(self.centers[:,2]+self.radii>=CAP+R-.005):
            raise ValueError('ambient support meets the protected plane slab')

    def evaluate(self,i,X,V=None,W=None):
        d=X-self.centers[i];r=self.radii[i];L=self.linear[i]
        b=np.maximum(0.,1.-np.sum(d*d,axis=1)/r**2)
        u=d@L.T+self.offset[i]
        if V is None:return b[:,None]**4*u
        x=-2*np.sum(d*V,axis=1)/r**2
        if W is None:return b[:,None]**4*(V@L.T)+(4*b**3*x)[:,None]*u
        y=-2*np.sum(d*W,axis=1)/r**2;z=-2*np.sum(V*W,axis=1)/r**2
        return ((12*b*b*x*y+4*b**3*z)[:,None]*u+
                (4*b**3*x)[:,None]*(W@L.T)+(4*b**3*y)[:,None]*(V@L.T))

    def sixcol(self,i,Y):
        X,T,P,TT,TP,PP=np.moveaxis(Y,1,0)
        return np.stack((self.evaluate(i,X),self.evaluate(i,X,T),self.evaluate(i,X,P),
            self.evaluate(i,X,TT)+self.evaluate(i,X,T,T),self.evaluate(i,X,TP)+self.evaluate(i,X,T,P),
            self.evaluate(i,X,PP)+self.evaluate(i,X,P,P)),axis=1)

    def apply(self,Y,c):
        ans=Y.copy()
        for i,g in enumerate(c):
            if g:ans+=g*self.sixcol(i,Y)
        return ans

    def Lipschitz(self,c):
        # ||DU_i|| <= 9||L_i||+8|offset_i|/r_i on its complete Euclidean support.
        return float(abs(c)@(9*np.linalg.norm(self.linear,ord=2,axis=(1,2))+
                             8*np.linalg.norm(self.offset,axis=1)/self.radii))


class Changed:
    def __init__(self,parent,ambient,co):self.parent,self.ambient,self.co=parent,ambient,co.copy()
    def six(self,k,t,p):return self.ambient.apply(self.parent.six(k,t,p),self.co)


@measured('complete_moving_body_polar_frame_anchors_and_macroscopic_reserve_fields')
def fit_anchors(groups,surface,limit=16):
    candidates=[]
    for k,t,p,g in groups:
        if k!='tube':continue
        y=surface.six(k,t,p);A=y[:,1:3]/np.sqrt(g)[:,:,None]
        eig,V=np.linalg.eigh(A@A.swapaxes(1,2));err=np.max(abs(eig-1.),axis=1)
        if not np.all(eig>0):raise ArithmeticError('singular actual tangent')
        for i in np.argsort(err)[-min(900,len(t)):]:
            W=A[i].T@V[i]/np.sqrt(eig[i])
            L=(W*(1/np.sqrt(eig[i])-1.))@W.T
            candidates.append((float(err[i]),float(t[i]),float(p[i]),y[i,0],L))
    candidates.sort(key=lambda a:-a[0])
    C=[];r=[];Ls=[];V=[];tags=[];chosen=[]
    for e,t,p,x,mat in candidates:
        if len(chosen)>=limit:break
        if CAP+R-.012-x[2]<.8 or any(np.linalg.norm(x-y)<.78 for y in chosen):continue
        chosen.append(x)
        for radius in (1.20,2.25):
            C.append(x);r.append(min(radius,CAP+R-.012-x[2]));Ls.append(mat);V.append(np.zeros(3))
            tags.append(dict(kind='physical-polar-frame',t=t,p=p,error=e,radius=r[-1]))
    if not C:raise ValueError('no supported physical anchor')
    # Independent physical displacements of the real distal moving body can create
    # macroscopic reserve, rather than declaring its parent value a fixed allowance.
    X,_,_,_,_=cloud(surface);distal=X[X[:,2]<np.quantile(X[:,2],.15)]
    picks=(distal[np.argmax(distal@SUPPORT)],np.mean(distal,axis=0))
    for x in picks:
        for direction in (np.array([1.,0.,0.]),np.array([0.,0.,1.]),np.array([0.,1.,0.])):
            C.append(x);r.append(min(3.5,CAP+R-.012-x[2]));Ls.append(np.zeros((3,3)))
            V.append(.35*direction);tags.append(dict(kind='distal-reserve',direction=direction))
    return Ambient(np.zeros(len(C)),C,r,Ls,V),tags


def diameter_indices(X):
    ix=ConvexHull(X).vertices
    if len(ix)<2:raise ArithmeticError('empty physical hull')
    d=pdist(X[ix]);k=int(np.argmax(d))
    # Recover an index pair in scipy condensed upper-triangle order in O(h).
    ends=np.cumsum(np.arange(len(ix)-1,0,-1));i=int(np.searchsorted(ends,k,side='right'))
    j=i+1+k-(int(ends[i-1]) if i else 0)
    return int(ix[i]),int(ix[j]),float(d[k])


class Macro:
    def __init__(self,surface,rows,ambient):
        X,N,cap,cn,_=cloud(surface);xx,nn,_=principal_source_points(surface,rows)
        n=len(X)+len(xx);self.normal=np.vstack((N,nn,cn));self.x=np.vstack((X,xx,cap));self.static=np.arange(len(self.x))>=n
        c=np.stack([ambient.evaluate(i,self.x) for i in range(len(ambient.co))],axis=-1)
        if np.any(c[self.static]!=0):raise ValueError('fixed grip lost')
        self.C=c;self.id=int(np.argmax(self.x@SUPPORT))
        self.output=np.tile(SUPPORT,(len(self.x),1));self.output[~self.static,:2]*=-1

    def inspect(self,q):
        X=self.x+self.C@q
        i,j,d=diameter_indices(X);k=int(np.argmax(np.sum(self.output*X,axis=1)))
        h=float(X[self.id]@SUPPORT-X[k]@self.output[k])
        v=(X[i]-X[j])/d
        Dbase=(self.x[i]-self.x[j])@v;Dcol=v@(self.C[i]-self.C[j])
        Hbase=self.x[self.id]@SUPPORT-self.x[k]@self.output[k]
        Hcol=SUPPORT@self.C[self.id]-self.output[k]@self.C[k]
        return dict(D=d,held=h,margin=h-.3*d,source=self.id,diameter=(i,j),antipodal_target=k,
                    Dbase=Dbase,Dcol=Dcol,Hbase=Hbase,Hcol=Hcol,diameter_support=v)

def ball_tangents(macro,ambient,D):
    from scipy.spatial import cKDTree
    X,N=macro.x,macro.normal
    m=np.flatnonzero(~macro.static);s=np.flatnonzero(macro.static);tau=.1*D
    dN=np.zeros_like(macro.C)
    for i in range(len(ambient.co)):
        d=X-ambient.centers[i];r=ambient.radii[i];b=np.maximum(0.,1.-np.sum(d*d,axis=1)/r**2)
        u=d@ambient.linear[i].T+ambient.offset[i]
        a=b[:,None]**4*(N@ambient.linear[i])-8*(b**3*np.sum(u*N,axis=1)/r**2)[:,None]*d
        dN[:,:,i]=-a+N*np.sum(a*N,axis=1)[:,None]
    rows=[]
    def rz(z):
        return np.column_stack((np.hypot(z[:,0],z[:,1]),z[:,2]))
    def proj(z,dz):
        rho=np.hypot(z[:,0],z[:,1])
        return np.stack((np.einsum('ni,nij->nj',z[:,:2],dz[:,:2])/np.maximum(rho,1e-14)[:,None],dz[:,2]),axis=1)
    for sign in (-1,1):
        C=X+sign*tau*N;delta=macro.C+sign*tau*dN
        for inside,other,cyclic in ((m,m,False),(s,s,False),(m,s,True),(s,m,True)):
            xx,cc=(rz(X),rz(C)) if cyclic else (X,C)
            ds,ids=cKDTree(xx[other]).query(cc[inside],k=3)
            i=np.repeat(inside,3);j=other[ids.ravel()]
            # Duplicate geometric seam points produce equality for every ambient
            # deformation. Material coincidence and continuous self-contact stay
            # outside the scope of this finite variational screen.
            ok=i!=j
            if not cyclic:ok&=np.linalg.norm(X[i]-X[j],axis=1)>1e-7
            if cyclic:ok&=(np.hypot(C[i,0],C[i,1])>1e-7)&(np.hypot(X[j,0],X[j,1])>1e-7)
            vv=ds.ravel()**2-tau**2
            pick=np.flatnonzero(ok)
            if not len(pick):continue
            pick=pick[np.argsort(vv[pick])[:22]];i=i[pick];j=j[pick]
            rel=cc[i]-xx[j]
            if cyclic:
                a=proj(C[i],delta[i]);z=proj(X[j],macro.C[j])
                dt=proj(C[i],(.1*sign*N[i])[:,:,None])[:,:,0]
            else:a=delta[i];z=macro.C[j];dt=.1*sign*N[i]
            J=2*np.einsum('ni,nij->nj',rel,a-z)
            JD=2*np.sum(rel*dt,axis=1)-.2*tau
            rows.extend(zip(vv[pick],J,JD,strict=True))
    return rows
