"""Direct spatial and material variations on a fixed working chart.

At each working point the new physical derivatives are computed in the inverse
material chart. Its first derivative acts on the spatial and two label variations
together. Open hard neighborhoods are unchanged.
"""
import numpy as np
from scipy.sparse import csr_matrix, hstack, vstack, eye
from scipy.optimize import linprog

import r938_change_all_three_cartesian_fields_on_the_diagonal_shoulder_annulus_under_its_fixed_material_metric as affine
import r938_measure_and_vary_the_actual_two_sided_penetration_depth_on_the_full_material_annulus_after_a_circumference_change as contacts
forms=affine.forms


def waves(u,component,centers,width):
    t=2*u
    b=np.cos(t)[:,None]-np.cos(2*centers)
    bp=-2*np.sin(t)[:,None]
    bpp=-4*np.cos(t)[:,None]
    g=np.exp(-.5*(b/width)**2)
    gp=-b*bp*g/width**2
    gpp=g*((b*bp/width**2)**2-(bp**2+b*bpp)/width**2)
    if component==2:
        f=np.ones_like(u);d=np.zeros_like(u);dd=np.zeros_like(u)
    elif component==0:
        f=np.cos(u);d=-np.sin(u);dd=-f
    else:
        f=np.sin(u);d=np.cos(u);dd=-f
    f,d,dd=[a[:,None] for a in (f,d,dd)]
    # The first column is the broad symmetric carrier, the others resolve the individual contact latitudes.
    return (np.hstack((f,f*g)),np.hstack((d,d*g+f*gp)),np.hstack((dd,dd*g+2*d*gp+f*gpp)))


class Joint(affine.Field):
    def __init__(self,base,model,shape_knots,centers,width,material_knots,modes):
        self.centers=np.asarray(centers);self.width=width
        m=len(self.centers)+1
        super().__init__(base,model,shape_knots,[np.arange(m)]*3)
        self.Bx=forms.Basis(material_knots,modes[0],False)
        self.Bu=forms.Basis(material_knots,modes[1],True)
        self.nx=self.Bx.size;self.nu=self.Bu.size;self.size=self.ns+self.nx+self.nu
        self.lo,self.hi=material_knots[0],material_knots[-1]

    def values(self,x,u,coeff=None,columns=False,first_only=False):
        rr=[np.nan_to_num(self.B(x,nu=i)) for i in range(3)]
        orders=forms.orders[:3] if first_only else forms.orders
        shape=(len(orders),len(x),3)
        arr=np.zeros(shape+(self.ns,)) if columns else np.zeros(shape)
        for k in range(3):
            ang=waves(u,k,self.centers,self.width)
            sl=slice(self.slices[k],self.slices[k+1])
            if not columns:C=coeff[sl].reshape(self.nr,len(self.centers)+1)
            for row,(i,j) in enumerate(orders):
                if columns:arr[row,:,k,sl]=np.einsum('ni,nj->nij',rr[i],ang[j]).reshape(len(x),-1)
                else:arr[row,:,k]=np.sum((rr[i]@C)*ang[j],axis=1)
        return arr

    def physical(self,x,u,y,columns=False):
        Z=self.base.evaluate(x,u)+self.values(x,u,y)
        return (Z,self.values(x,u,columns=True)) if columns else Z

    def fields(self,B,x,u,coef=None,all_six=True):
        f=B.fields(np.clip(x,self.lo,self.hi),u,coef,all_six)
        f[:,(x<self.lo)|(x>self.hi)]=0
        return f

    def labels(self,x,u,y):
        q=self.fields(self.Bx,x,u,y[self.ns:self.ns+self.nx])
        a=self.fields(self.Bu,x,u,y[self.ns+self.nx:])
        q[0]+=x;q[1]+=1;a[0]+=u;a[2]+=1
        return q,a

    def control_bound(self,y):
        G=np.stack([self.Bx.bound(y[self.ns:self.ns+self.nx]),self.Bu.bound(y[self.ns+self.nx:])])
        return float(np.linalg.norm(G,2))

    def actual_material(self,x,u,y,columns=False):
        q,a=self.labels(x,u,y)
        F=self.physical(x,u,y,columns)
        W,V=F if columns else (F,None)
        J=np.stack((q[1:3].T,a[1:3].T),axis=2)
        jac=np.linalg.det(J)
        if np.min(jac)<=0 or np.min(q[0])< -2e-12 or np.max(q[0])>1+2e-12:
            raise ValueError('A material chart lost orientation or left a hard mouth')
        inv=np.linalg.inv(J)
        G=inv@W[1:3].transpose(1,0,2)
        # G[i] has the two true material derivatives in its rows.
        Z=W.copy();Z[1:3]=G.transpose(1,0,2)
        B=W[3:]-q[3:,:,None]*Z[1]-a[3:,:,None]*Z[2]
        Hess=np.stack((B[[0,1]],B[[1,2]]),axis=1).transpose(2,0,1,3)
        H=np.einsum('nai,nijc,nbj->nabc',inv,Hess,inv)
        Z[3],Z[4],Z[5]=H[:,0,0],H[:,0,1],H[:,1,1]
        if not columns:return Z,jac,q,a
        bx=self.fields(self.Bx,x,u,all_six=False)
        bu=self.fields(self.Bu,x,u,all_six=False)
        # Differentiate inv(J) D(X) on each ray at fixed working labels.
        sh=np.einsum('nai,incv->ancv',inv,V[1:3])
        Cx=-np.einsum('nai,inv,nc->ancv',inv,bx[1:3],Z[1])
        Cu=-np.einsum('nai,inv,nc->ancv',inv,bu[1:3],Z[2])
        C=np.concatenate((sh,Cx,Cu),axis=3)
        return Z,jac,q,a,C,bx[0]

    def material(self,x,u,y,columns=False):
        ret=self.actual_material(x,u,y,columns)
        Z,jac,q,a=ret[:4]
        P,v,_=self.reference.p(q[0]);P0=self.reference.p(x)[0]
        # Layout divides the angular row by P(x). Feed it the exact P(q) normalization.
        U=Z[2].copy()
        Z[2]*=(P0/P)[:,None]
        if not columns:return Z,jac
        C,bx=ret[4:]
        C[1,:,:,self.ns:self.ns+self.nx]-=(self.L*v/P)[:,None,None]*U[:,:,None]*bx[:,None,:]
        C[1]*=(P0/P)[:,None,None]
        return Z,jac,C


class Grid(contacts.Grid):
    def rows(self,y,cache):
        rows=super().rows(y,cache)
        return [(z,np.pad(g,((0,0),(0,self.world.size-g.shape[1]))),k) for z,g,k in rows]


def solve(w,rows,weight,limits,chart_limits,penalty):
    x=np.unique(np.r_[w.knots,(w.knots[:-1]+w.knots[1:])/2])
    R=[abs(w.B(x,nu=k)).max(axis=0) for k in range(3)]
    grid=np.linspace(0,np.pi/2,1801);scales=[]
    for j in range(3):
        A=[abs(z).max(axis=0) for z in waves(grid,j,w.centers,w.width)]
        widths=np.minimum.reduce([lim/np.maximum(1e-9,R[i][:,None]*A[k][None,:]) for lim,(i,k) in zip(limits,forms.orders)])
        scales.extend(widths.ravel())
    scales=np.r_[scales,np.full(w.nx,chart_limits[0]),np.full(w.nu,chart_limits[1])]
    count=len(scales)
    mat=[];rhs=[]
    for vals,grad,group in rows:
        tail=np.zeros((len(vals),4));tail[:,group]=-1.
        mat.append(hstack((csr_matrix(grad*scales),csr_matrix(tail)),format='csr'));rhs.extend(-vals)
    M=vstack(mat);I=eye(count);Z=csr_matrix((count,4))
    A=vstack((hstack((M,csr_matrix((M.shape[0],count)))),hstack((I,Z,-I)),hstack((-I,Z,-I))),format='csr')
    answer=linprog(np.r_[np.zeros(count),weight,np.full(count,penalty/count)],A_ub=A,
             b_ub=np.r_[rhs,np.zeros(2*count)],bounds=[(-1,1)]*count+[(0,None)]*4+[(0,1)]*count,method='highs')
    if not answer.success:raise ValueError(answer.message)
    return scales*answer.x[:count],dict(epigraph=answer.x[count:count+4].tolist(),rows=len(rhs),columns=count)
