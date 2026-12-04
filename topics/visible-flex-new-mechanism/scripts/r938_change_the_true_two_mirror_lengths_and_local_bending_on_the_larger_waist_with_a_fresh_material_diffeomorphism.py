"""Compose a fresh material diffeomorphism and change the two measured mirror lengths of the same full annulus."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.special import roots_legendre
from r938_change_the_whole_larger_waist_height_graph_and_its_two_material_coordinates_under_true_principal_curvature_and_normal_support import World,Layout,pull,orders,score as old_score


class LocalBasis:
    def __init__(self,rknots,angle_knots):
        t=np.r_[[0.]*5,rknots,[1.]*5]
        self.B=BSpline(t,np.eye(len(t)-6)[:,3:-3],5)
        f=np.r_[[0.]*3,angle_knots,[1.]*3];self.F=BSpline(f,np.eye(len(f)-4),3)
        self.size=self.B.c.shape[1]*self.F.c.shape[1]
    def fields(self,s,p,coef=None,all_six=True):
        b=[self.B(s,nu=j) for j in range(3 if all_six else 2)]
        z=np.sin(p)**2;dz=np.sin(2*p)
        a=[self.F(z),self.F(z,nu=1)*dz[:,None]]
        if all_six:a.append(self.F(z,nu=2)*dz[:,None]**2+2*np.cos(2*p)[:,None]*self.F(z,nu=1))
        O=orders if all_six else orders[:3]
        if coef is None:return np.stack([np.einsum('ni,nj->nij',b[i],a[j]).reshape(len(s),self.size) for i,j in O])
        c=coef.reshape(b[0].shape[1],a[0].shape[1])
        return np.stack([np.einsum('ni,ni->n',b[i]@c,a[j]) for i,j in O])


class Combined:
    def __init__(self,first,second):
        self.first=first;self.second=second;self.size=first.size+second.size
    def fields(self,s,p,coef=None,all_six=True):
        if coef is None:return np.concatenate([self.first.fields(s,p,None,all_six),self.second.fields(s,p,None,all_six)],axis=2)
        k=self.first.size
        return self.first.fields(s,p,coef[:k],all_six)+self.second.fields(s,p,coef[k:],all_six)


class Composed(World):
    def __init__(self,parent,clock,knots,modes,old,local):
        super().__init__(parent,clock,knots,modes)
        shape,x,u=self.split(old);self.old_labels=np.r_[x,u];self.old_shape=shape
        self.old_bound=self.control_bound(old)
        extra=LocalBasis(*local);self.B=Combined(self.B,extra)
        self.ns=self.B.size;self.size=self.ns+self.nx+self.nu
        self.start=np.r_[shape,np.zeros(extra.size+self.nx+self.nu)]
    def material(self,x,u,y,columns=False):
        shape,ca,cb=self.split(y);a=self.Bx.fields(x,u,ca);b=self.Bu.fields(x,u,cb)
        a[0]+=x;a[1]+=1;b[0]+=u;b[2]+=1
        if np.min(a[0])<-1e-12 or np.max(a[0])>1+1e-12:raise ValueError('External material map left the closed annulus')
        stored=np.r_[shape,self.old_labels]
        base=super().material(a[0],b[0],stored,columns)
        F=pull(base[0],a,b)
        jac=base[1]*(a[1]*b[2]-a[2]*b[1])
        if not columns:return F,jac
        prev=base[2][:,:,:,:self.ns];q=base[0]
        A=self.Bx.fields(x,u,all_six=False);B=self.Bu.fields(x,u,all_six=False)
        C=[]
        for i in (1,2):
            dA=(q[3]*a[i,:,None]+q[4]*b[i,:,None])[:,:,None]*A[0,:,None,:]+q[1,:,:,None]*A[i,:,None,:]
            dB=(q[4]*a[i,:,None]+q[5]*b[i,:,None])[:,:,None]*B[0,:,None,:]+q[2,:,:,None]*B[i,:,None,:]
            sh=prev[0]*a[i,:,None,None]+prev[1]*b[i,:,None,None]
            C.append(np.concatenate([sh,dA,dB],axis=2))
        return F,jac,np.stack(C)


class Arcs:
    def __init__(self,w,edges,order):
        t,wt=roots_legendre(order)
        Ed=np.unique(np.clip(np.r_[0,1,edges,w.parent.shape_width[0],1-w.parent.shape_width[1]],0,1))
        nodes=(Ed[1:,None]+Ed[:-1,None]+np.diff(Ed)[:,None]*t)/2
        self.t=nodes.ravel();self.mass=(np.diff(Ed)[:,None]*wt/2).ravel()
    def read(self,w,y,cols=False):
        results=[];J=[]
        for phi in [0.,np.pi/2]:
            if cols:
                W,C=w.physical(self.t,np.full_like(self.t,phi),y,True)
            else:W=w.physical(self.t,np.full_like(self.t,phi),y)
            T=W[1];sp=np.linalg.norm(T,axis=1);results.append(self.mass@sp)
            if cols:J.append(np.einsum('n,ni,nik->k',self.mass,T/sp[:,None],C[1])/w.L)
        return np.asarray(results),np.stack(J) if cols else None


class MirrorLayout(Layout):
    def install(self,edges,degree):self.arcs=Arcs(self.world,edges,degree)
    def read(self,y):
        d,cache=super().read(y);lens,_=self.arcs.read(self.world,y)
        L=self.world.L
        d.update(mirror_lengths=lens.tolist(),mean_relative_mirror_speeds=(lens/L).tolist(),
            necessary_error_for_this_length=float(np.max(abs((lens/L)**2-1))),
            necessary_error_for_any_common_length=float((lens.max()**2-lens.min()**2)/(lens.max()**2+lens.min()**2)))
        return d,cache
    def rows(self,y,c):
        blocks=super().rows(y,c);length,J=self.arcs.read(self.world,y,True)
        v=length/self.world.L-1;G=np.pad(J,((0,0),(0,self.world.size-self.world.ns)))
        for sign in (-1,1):blocks.append((sign*v,sign*G,4))
        return blocks


def merit(d,weight,r):
    return old_score(d,weight[:4],r)+weight[4]*np.max(abs(np.asarray(d['mean_relative_mirror_speeds'])-1))


def proposal(w,y,rows,weights,limits):
    n=w.size;z=len(weights);A=[];rhs=[]
    for v,g,j in rows:
        ext=np.zeros((len(v),z+1));ext[:,j]=-1
        A.append(np.column_stack((g,ext)));rhs.append(-v)
    num=w.B.first.size
    bound=np.r_[np.full(num,limits[0]),np.full(w.ns-num,limits[1]),np.full(w.nx,limits[2]),np.full(w.nu,limits[3])]
    I=np.eye(n);W=np.zeros((n,z+1));W[:,-1]=-bound
    A.extend([np.column_stack([I,W]),np.column_stack([-I,W])]);rhs.extend([np.zeros(n),np.zeros(n)])
    sol=linprog(np.r_[np.zeros(n),weights,.016],A_ub=np.vstack(A),b_ub=np.concatenate(rhs),
        bounds=list(zip(-bound,bound))+[(0,None)]*z+[(0,1)],method='highs')
    if not sol.success:raise ValueError(sol.message)
    delta=sol.x[:n]
    if max(limits[2:])>0:
        # Reduce the label increment by its own factor, preserving the complete proposed world change.
        sh,dx,du=w.split(delta);oldsh,ax,au=w.split(y)
        ls=1.
        if w.control_bound(y+delta)>.80:
            lo,hi=0.,1.
            for _ in range(42):
                m=(lo+hi)/2
                if w.control_bound(np.r_[oldsh,ax+m*dx,au+m*du])<=.8:lo=m
                else:hi=m
            ls=lo
        delta=np.r_[sh,ls*dx,ls*du]
    else:ls=1.
    return delta,dict(objective=sol.fun,predicted=sol.x[n:n+z],coefficient_norm=sol.x[-1],label_scale=ls,physical_scale=1.)
