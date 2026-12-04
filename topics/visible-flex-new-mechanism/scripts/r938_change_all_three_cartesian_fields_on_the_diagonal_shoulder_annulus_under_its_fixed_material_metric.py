"""Affine Cartesian updates on original material labels with a fixed extended negative shoulder."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack, eye
import r938_change_the_whole_larger_waist_height_graph_and_its_two_material_coordinates_under_true_principal_curvature_and_normal_support as forms

class Field:
    def __init__(self,base,model,knots,angular):
        self.base=base;self.reference=model;self.L=model.L;self.xh=model.xh
        self.knots=np.unique(np.r_[self.xh,knots,1.])
        assert self.knots[0]==self.xh and self.knots[-1]==1
        t=np.r_[np.repeat(self.xh,5),self.knots,np.repeat(1.,5)]
        self.B=BSpline(t,np.eye(len(t)-6)[:,3:-3],5,extrapolate=False)
        self.nr=self.B.c.shape[1]
        self.freq=[np.asarray(f,dtype=int) for f in angular]
        self.slices=np.cumsum([0]+[self.nr*len(f) for f in self.freq])
        self.size=self.ns=int(self.slices[-1])
        self.nx=self.nu=0
    def clock(self,x):return np.log(self.reference.p(x)[0])
    def control_bound(self,y):return 0.
    def values(self,x,u,coeff=None,columns=False,first_only=False):
        # Supported on [xh,1], with zero spatial 2-jet at each stored endpoint.
        mask=(x>=self.xh)&(x<=1)
        bx=[np.nan_to_num(self.B(x,nu=i))*mask[:,None] for i in range(3)]
        if first_only:orders=forms.orders[:3]
        else:orders=forms.orders
        if columns:out=np.zeros((len(orders),len(x),3,self.size))
        else:out=np.zeros((len(orders),len(x),3))
        for k,fr in enumerate(self.freq):
            trig=np.sin if k==1 else np.cos
            chart=u[:,None]*fr
            waves=[trig(chart+i*np.pi/2)*fr**i for i in range(3)]
            sl=slice(self.slices[k],self.slices[k+1])
            C=None if columns else coeff[sl].reshape(self.nr,len(fr))
            for a,(i,j) in enumerate(orders):
                if columns:
                    out[a,:,k,sl]=np.einsum('si,sj->sij',bx[i],waves[j]).reshape(len(x),-1)
                else:out[a,:,k]=np.sum((bx[i]@C)*waves[j],axis=1)
        return out
    def physical(self,x,u,c,columns=False):
        W=self.base.evaluate(x,u)+self.values(x,u,c)
        return (W,self.values(x,u,columns=True)) if columns else W
    def material(self,x,u,c,columns=False):
        W=self.physical(x,u,c);j=np.ones(len(x))
        return (W,j,self.values(x,u,columns=True,first_only=True)[1:]) if columns else (W,j)

class Grid(forms.Layout):
    def __init__(self,world,r,hard,physical,material):
        super().__init__(world,r,hard,physical,material)
        self.g0=world.base.evaluate(self.s,self.ph);self.g1=world.base.evaluate(self.x,self.u)
    def read(self,c):
        w=self.world
        # The base surface never changes. These two arrays are the actual spatial derivatives on the full layouts.
        original=w.physical
        def physical(x,u,y,columns=False):
            if x is self.s and u is self.ph and not columns:return self.g0+w.values(x,u,y)
            if x is self.x and u is self.u and not columns:return self.g1+w.values(x,u,y)
            return original(x,u,y,columns)
        try:
            w.physical=physical
            report,cache=super().read(c)
        finally:w.physical=original
        W,N=cache[:2]
        lhs=np.einsum('ni,ni->n',W[0,:,:2],N[:,:2])-self.r*np.sum(N[:,:2]**2,axis=1)
        T,U=W[1],W[2];X=W[0]
        # An oriented meridional material tangent need not be vertical. The height graph determinant uses both coordinates.
        aa=X[:,0]*U[:,1]-X[:,1]*U[:,0]
        bb=X[:,0]*T[:,1]-X[:,1]*T[:,0]
        det=T[:,2]*aa-U[:,2]*bb
        report.update(horizontal=float(lhs.min()),height_azimuth_determinant=float(det.min()))
        return report,cache
    def rows(self,c,cache):
        rows=super().rows(c,cache)
        ids=[j for j,row in enumerate(rows) if row[2]==3];assert len(ids)==2
        rows.pop(ids[0])
        W,N,area=cache[:3]
        X=W[0];r=self.r
        val=r*np.sum(N[:,:2]**2,axis=1)-np.einsum('ni,ni->n',X[:,:2],N[:,:2])
        i=forms.sites(val,self.s,self.ph)
        F,V=self.world.physical(self.s[i],self.ph[i],c,True);DN=forms.normal_columns(F,V,N[i],area[i])
        row=np.einsum('ni,nik->nk',2*r*N[i,:2]-X[i,:2],DN[:,:2])-np.einsum('ni,nik->nk',N[i,:2],V[0,:,:2])
        rows.append((val[i]/r,row/r,3))
        return rows

def bounded_step(world,rows,weights,amplitude,reg):
    t=np.unique(np.r_[world.knots,(world.knots[:-1]+world.knots[1:])/2])
    R=np.stack([abs(world.B(t,nu=i)).max(axis=0) for i in range(3)])
    # Per-column scales restrict each principal direction. Actual combined six-jet trust is checked below.
    scales=[]
    for f in world.freq:
        size=np.ones((world.nr,len(f)))*np.inf
        for (i,j),limit in zip(forms.orders,amplitude):
            size=np.minimum(size,limit/np.maximum(1e-8,R[i,:,None]*f[None,:]**j))
        scales.extend(size.ravel())
    scales=np.asarray(scales);n=len(scales);mat=[];rhs=[]
    for v,g,group in rows:
        ext=np.zeros((len(v),4));ext[:,group]=-1
        mat.append(hstack((csr_matrix(g*scales),csr_matrix(ext)),format='csr'));rhs.extend(-v)
    mat=vstack(mat,format='csr');I=eye(n,format='csr');Z=csr_matrix((n,4))
    A=vstack((hstack((mat,csr_matrix((mat.shape[0],n)))),hstack((I,Z,-I)),hstack((-I,Z,-I))),format='csr')
    sol=linprog(np.r_[np.zeros(n),weights,reg*np.ones(n)/n],A_ub=A,b_ub=np.r_[rhs,np.zeros(2*n)],
                bounds=[(-1,1)]*n+[(0,None)]*4+[(0,1)]*n,method='highs')
    if not sol.success:raise ValueError(sol.message)
    return scales*sol.x[:n],dict(rows=len(rhs),epigraph=sol.x[n:n+4].tolist(),dimension=n)

def merit(r,w,rad):
    penalty=[r['gram'],max(0,r['shape_excess']),max(0,*(q[1] for q in r['ordered_balls'])),
             max(0,-r['horizontal']/rad,r['max_norm']/rad-5)]
    return float(np.dot(w,penalty)+.08*r['gram_rms'])
