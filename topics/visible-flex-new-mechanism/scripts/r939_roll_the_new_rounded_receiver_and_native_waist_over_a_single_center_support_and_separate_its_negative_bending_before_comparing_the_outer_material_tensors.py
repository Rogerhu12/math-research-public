"""Complete the new genuine receiver from inward centers. Price both pole collars, inverse-height monotonicity and the true center curvature lower cone."""
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r939_join_the_true_wide_waist_to_a_closed_positive_horizontal_axis_receiver_without_extending_the_material_disk_across_an_unneeded_low_latitude as join
import r939_transform_all_six_horizontal_support_traces_between_a_physical_surface_and_its_rolling_center_at_the_true_offset_height as parallel
import r939_locate_the_two_true_rolling_center_circles_of_the_wide_negative_shoulder_and_the_widening_polar_disk_and_bound_their_allowed_support_acceleration as ports

core=join.parent
finite=core.finite
op=finite.old

class Inner(join.Receiver):
    def __init__(self,b,r):
        super().__init__(b.S,b.h,b.H,b.q)
        self.r=r
    def profile(self,c,position=True):
        x,a,rm=super().profile(c,position)
        if position:x=x-self.r*np.sqrt(np.maximum(0.,1-c*c))
        return x,a-self.r*c,rm-self.r

class Basis:
    def __init__(self,lo,hi):
        self.lo,self.hi=lo+.006,hi-.008
        knots=np.r_[np.zeros(6),[.065,.15,.26,.40,.54,.68,.81,.92],np.ones(6)]
        self.B=BSpline(knots,np.eye(len(knots)-6),5)
        self.m=2*np.arange(9);self.size=(len(knots)-12)*len(self.m)
    def rows(self,z,t):
        x=(z-self.lo)/(self.hi-self.lo);mask=(x>0)&(x<1);s=np.clip(x,0.,1.)
        V=[self.B(s,nu=k)[:,3:-3]*mask[:,None]/(self.hi-self.lo)**k for k in range(3)]
        cs=np.cos(t[:,None]*self.m);sn=-np.sin(t[:,None]*self.m)*self.m
        def product(a,b):return (a[:,:,None]*b[:,None,:]).reshape(len(z),self.size)
        return np.array([product(V[0],cs),product(V[1],cs),product(V[2],cs),product(V[0],sn),
                                product(V[1],sn),product(V[0],(1-self.m**2)*cs)])

class Body(join.Rounded):
    def __init__(self,source,optn,time,settings,left,lo,r):
        super().__init__(source,optn,time,settings)
        self.outerlo,self.outerhi=self.lo,self.hi;self.r=r;self.left=left;self.right=Inner(source,r)
        self.zl=lo;self.zr=self.receiver.O+(source.S*source.h-r)*np.cos(source.q/source.h+.018)-.008
        self.P=Basis(self.zl,self.zr);self.C=np.zeros(self.P.size)
        self.left_width=settings['shoulder_depth'];self.right_width=min(settings['cap_depth'],1.5*(self.zr-self.receiver.O))
        if self.zr<=self.receiver.O+.01:raise ValueError('Center cap port is outside its northern branch')
    def base(self,z,t):
        Z=core.J(z,1.,0.);T=core.J(t,0.,1.)
        l=self.zl+join.stopped(Z-self.zl,self.left_width)
        u=self.zr-join.stopped(self.zr-Z,self.right_width)
        x=(Z-l)/(u-l);W=x+(join.cutoff(x)-x)*self.params['ease']
        H=(1-W)*core.physical.support(self.left.section,l,T)+W*core.physical.support(self.right.section,u,T)
        return core.physical.traces(H)
    def center(self,z,t):
        z,t=np.broadcast_arrays(z,t);z=z.ravel();t=t.ravel()
        h=self.base(z,t)
        if np.any(self.C):h+=np.einsum('kni,i->kn',self.P.rows(z,t),self.C)
        return h
    def section(self,Z,t):
        Z,t=np.broadcast_arrays(Z,t);Z=Z.ravel();t=t.ravel()
        # Reuse repeated angles for the two genuine contracted hard cuts.
        u,idx=np.unique(t,return_inverse=True)
        def cut(src,z):
            V=src.section(np.full_like(u,z),u);return (z-self.r*V[1]/np.hypot(1.,V[1]))[idx]
        lower=Z<=cut(self.left,self.zl);upper=Z>=cut(self.right,self.zr);middle=~(lower|upper)
        if np.any(lower&upper):raise ArithmeticError('Outer cuts overlap')
        Y=np.empty((6,len(Z)))
        if lower.any():Y[:,lower]=self.body.wide.section(Z[lower],t[lower])
        if upper.any():Y[:,upper]=self.receiver.section(Z[upper],t[upper])
        if middle.any():
            u=t[middle];target=Z[middle];left=np.full_like(u,self.zl);right=np.full_like(u,self.zr)
            z=np.clip(target,left,right);ids=np.arange(len(u));out=np.empty((6,len(u)))
            for j in range(65):
                if not len(ids):break
                H=self.center(z[ids],u[ids]);a,q,E=parallel.offset_data(H,self.r);f=z[ids]-self.r*q-target[ids]
                done=abs(f)<5.e-10;out[:,ids[done]]=a[:,done];ii=ids[~done];f=f[~done];d=E[~done]
                left[ii]=np.where(f<0,z[ii],left[ii]);right[ii]=np.where(f>=0,z[ii],right[ii])
                v=z[ii]-f/d;w=right[ii]-left[ii]
                z[ii]=np.where((j<16)&(v>left[ii]+.04*w)&(v<right[ii]-.04*w),v,.5*(left[ii]+right[ii]))
                ids=ii
            if len(ids):raise ArithmeticError('The physical offset height did not close')
            Y[:,middle]=out
        return Y

def grid(S,nz,nu,phase,full=False):
    x=np.unique(np.r_[0.,(np.arange(nz)+phase)/nz,1.,.002,.006,.012,.024,.05,.075,.90,.942,.968,.982,.995,.998])
    if full:u=2*np.pi*(np.arange(nu)+phase)/nu
    else:u=np.unique(np.r_[0.,np.pi/2*(np.arange(nu)+phase)/nu,np.pi/2])
    z,t=np.meshgrid(S.zl+(S.zr-S.zl)*x,u,indexing='ij')
    return z.ravel(),t.ravel()

def summary(H,z,t,r):
    p,k,b,rho=H[[1,2,4,5]];a=np.hypot(1.,p)
    ev,_=op.curvature(H);e=1-r*k/a**3
    lowest=int(np.argmin(ev[:,0]));nonfold=1+r*ev
    out=ev/np.where(np.abs(nonfold)>1e-11,nonfold,np.nan)
    return dict(minimum_center_curvature=float(ev[lowest,0]),location=[float(z[lowest]),float(t[lowest])],
                smallest_offset_factor=float(nonfold.min()),smallest_height_derivative=float(e.min()),
                center_radius_min=float(rho.min()),center_support_min=float(H[0].min()),
                outer_signed_range=[float(np.nanmin(out)),float(np.nanmax(out))])

def step(H,D,r,z,t,first,trust,angles):
    # For fixed rays normalize by the old center metric a*J'J. Use a bounded
    # linear majorant of delta-p squared in both signs for the finite matrix cone.
    n,nc=D.shape[1:];p,k,b,rho=H[[1,2,4,5]];a=np.hypot(1.,p);B=1/(2*r)
    rows=[];vals=[]
    def add(M,v,j=None):
        nrow=len(M);L=np.zeros((nrow,4))
        if j is not None:L[:,j]=-1.
        rows.append(sparse.hstack([sparse.csr_matrix(M),sparse.csr_matrix(L)],format='csr'))
        vals.append(np.broadcast_to(v,(nrow,)))
    for k0,lim in ((0,.105),(1,trust),(3,.12)):
        add(D[k0],lim);add(-D[k0],lim)
    add(-D[0],H[0]-.030,1);add(-D[5],H[5]-.009,1)
    add(D[2]-(.92/r*3*p*a)[:,None]*D[1],.92/r*a**3-k,1)
    # Hard size of the complete initial inward-center convex sections.
    if first:
        mask=np.abs(z)<1.198
        add(D[0][mask],np.sqrt(1.198**2-z[mask]**2)-H[0][mask],2)
        ii=np.abs(t-np.pi/2)<1e-12
        add(D[0][ii],.439-H[0][ii],2)
    # Cholesky conversion supplies every principal direction as well as a fixed projective grid.
    G=np.zeros((n,2,2));G[:,0,0]=rho*rho;G[:,0,1]=G[:,1,0]=rho*b;G[:,1,1]=a*a+b*b
    inv=np.linalg.inv(np.linalg.cholesky(a[:,None,None]*G)).transpose(0,2,1)
    _,R=finite.pencil(H,np.zeros_like(H),1.,B)
    rays=[R]
    for angle in np.arange(angles)*np.pi/angles:rays.append(inv@np.array([np.cos(angle),np.sin(angle)]))
    for v in rays:
        y,w=v.T;c=rho*y+b*w;Z=B+rho*y*y-k*w*w
        grad=(2*B*a*y*c+y*y)[:,None]*D[5]+(2*B*a*w*c)[:,None]*D[4]+(B*(2*a*p*w*w+p/a**2))[:,None]*D[1]-(w*w)[:,None]*D[2]
        for sg in (-1,1):add(-grad+sg*(B*a*trust/8)[:,None]*D[1],Z,0)
    for sg in (-1,1):add(sg*np.eye(nc),0.,3)
    sol=linprog(np.r_[np.zeros(nc),[1.,12.,6.,.025]],A_ub=sparse.vstack(rows),b_ub=np.concatenate(vals),
        bounds=[(-.13,.13)]*nc+[(0.,None)]*4,method='highs-ipm')
    if not sol.success:raise RuntimeError(sol.message)
    return sol.x[:nc],sol.x[nc:].tolist()
