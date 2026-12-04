"""Local spatial deflections with prescribed second derivatives at measured principal-curvature extrema."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, eye, hstack, vstack

import r938_pull_the_two_spatial_material_derivatives_and_whole_chord_intervals_back_to_one_frozen_nonconstant_polar_lapse as fixed


def product(a,b):
    return np.array([a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
        a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
        a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]])


def window(t,width):
    z=t/width;m=np.maximum(0.,1-z*z)
    return m**4,-8*z*m**3/width,8*(6*z*z*m**2-m**3)/width**2


def modes(x,u,description):
    sx,au,wx,wu,c0,c1,nx,ny,nz=description
    tx=x-sx;w,ws,wss=window(tx,wx)
    out=np.zeros((6,len(x),3))
    for direction,shift,normal in ((1,au,(nx,ny,nz)),(-1,-au,(nx,-ny,nz)),
                                  (1,au+np.pi,(-nx,-ny,nz)),(-1,np.pi-au,(-nx,ny,nz))):
        tu=(u-shift+np.pi)%(2*np.pi)-np.pi
        a,at,att=window(tu,wu)
        val=c0*tx+direction*c1*tu;cu=direction*c1
        ones=np.ones_like(x)
        sq=(.5*val**2,val*c0,val*cu,c0*c0*ones,c0*cu*ones,cu*cu*ones)
        jet=product(sq,(w*a,ws*a,w*at,wss*a,ws*at,w*att))
        out+=jet[:,:,None]*normal
    return out


class World(fixed.World):
    def __init__(self,*args,**kw):
        super().__init__(*args,**kw)
        self.base_count=self.ns
        self.patches=[]
        self.cache=[]

    def add(self,descriptions):
        self.cache=[]
        self.patches=np.asarray(descriptions,float)
        self.ns=self.base_count+len(self.patches);self.size=self.ns+self.nx+self.nu

    def values(self,x,u,coeff=None,columns=False,first_only=False):
        V=super().values(x,u,coeff,columns,first_only)
        key=next((entries for xs,us,entries in self.cache if x is xs and u is us),None)
        if key is None:
            key=[]
            for d in self.patches:
                sx,au,wx,wu=d[:4]
                fold=abs((u-au+np.pi/2)%np.pi-np.pi/2)
                rev=abs((u+au+np.pi/2)%np.pi-np.pi/2)
                idx=np.flatnonzero((abs(x-sx)<wx)&(np.minimum(fold,rev)<wu))
                key.append((idx,modes(x[idx],u[idx],d)))
            if len(x)>1500:
                self.cache.append((x,u,key))
                self.cache=self.cache[-6:]
        for i,(idx,A) in enumerate(key,self.base_count):
            if columns:V[...,i][:,idx,:]=A[:len(V)]
            elif coeff[i]!=0.:V[:,idx]+=coeff[i]*A[:len(V)]
        return V


def polar_sites(grid,cache,amount,windows):
    s,u=grid.s,grid.ph;W,N,A,k,ray=cache[:5];keep=(s>grid.world.xh+.035)&(s<.974)
    candidates=np.where(keep)[0];fold=np.arccos(np.clip(abs(np.cos(u)),0.,1.))
    old=[];chosen=[]
    for count in range(amount):
        # Cover both spatial principal curvatures and the signed Gauss residual at other free sites.
        order=count%3
        if order<2:values=abs(k[:,order])
        else:
            q=grid.world.labels(s,u,grid.initial_coefficients)[0][0]
            values=abs(np.prod(k,axis=1)-grid.metric.fields(q)[5])
        ids=candidates[np.argsort(-values[candidates])]
        at=next((i for i in ids if all(abs(s[i]-a)>.055 or abs(fold[i]-b)>.16 for a,b in old)),None)
        if at is None:break
        old.append((s[at],fold[at]))
        ax=min(windows[0],.75*(s[at]-grid.world.xh),.75*(1-s[at]));au=windows[1]
        gram=W[1:3,at]@W[1:3,at].T
        for j in range(2):
            v=ray[at,:,j];cov=gram@v
            chosen.append([s[at],u[at],ax,au,*cov,*N[at]])
    return np.array(chosen)


def solve(w,rows,weight,limits,chart_limits,penalty):
    x=np.unique(np.r_[w.knots,(w.knots[:-1]+w.knots[1:])/2])
    R=[abs(w.B(x,nu=k)).max(axis=0) for k in range(3)]
    grid=np.linspace(0,np.pi/2,1801);scales=[]
    for j in range(3):
        waves=fixed.direct.waves(grid,j,w.centers,w.width)
        A=[abs(z).max(axis=0) for z in waves]
        coef=np.minimum.reduce([lim/np.maximum(1e-9,R[i][:,None]*A[k][None,:]) for lim,(i,k) in zip(limits,fixed.direct.forms.orders)])
        scales.extend(coef.ravel())
    for d in w.patches:
        # The separate physical six-jet trust of the entire proposed update is measured after solving.
        # A representative column norm is sufficient for the initial scaling of this coordinate.
        sx,au,wx,wu=d[:4];g,h=np.meshgrid(sx+wx*np.linspace(-1,1,19),au+wu*np.linspace(-1,1,21),indexing='ij')
        jet=np.linalg.norm(modes(g.ravel(),h.ravel(),d),axis=-1).max(axis=1)
        scales.append(min(.82,np.min(limits/np.maximum(jet,1e-9))))
    scales=np.r_[scales,np.full(w.nx,chart_limits[0]),np.full(w.nu,chart_limits[1])]
    if len(scales)!=w.size:raise ValueError('Physical and material column dimensions disagree')
    mat=[];right=[]
    for vals,grad,group in rows:
        tail=np.zeros((len(vals),4));tail[:,group]=-1
        mat.append(hstack((csr_matrix(grad*scales),csr_matrix(tail)),format='csr'));right.extend(-vals)
    M=vstack(mat);n=len(scales);I=eye(n);Z=csr_matrix((n,4))
    A=vstack((hstack((M,csr_matrix((M.shape[0],n)))),hstack((I,Z,-I)),hstack((-I,Z,-I))),format='csr')
    ans=linprog(np.r_[np.zeros(n),weight,np.full(n,penalty/n)],A_ub=A,b_ub=np.r_[right,np.zeros(2*n)],
                bounds=[(-1,1)]*n+[(0,None)]*4+[(0,1)]*n,method='highs')
    if not ans.success:raise ValueError(ans.message)
    return scales*ans.x[:n],dict(epigraph=ans.x[n:n+4].tolist(),rows=len(right),columns=n)
