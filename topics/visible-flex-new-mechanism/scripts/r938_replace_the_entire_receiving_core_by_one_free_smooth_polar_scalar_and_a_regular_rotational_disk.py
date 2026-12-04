"""A smooth rotational disk and one squared distance with a free regular pole and one actual ruled collar."""
from math import comb,factorial
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r938_fit_the_registered_squared_distance_and_the_physical_rotational_metric_on_the_whole_polar_annulus as old

TAU=2*np.pi
ORD=old.ORD
def poly(n,k):return 0 if n<k else factorial(int(n))//factorial(int(n-k))
def scalar_rim(*a):return old.scalar_rim(*a)
def smoothstep(z):return z**3*(10-15*z+6*z*z)
def power_der(x,m,i):
    m=np.atleast_1d(m)
    coeff=np.ones_like(m,dtype=float)
    for d in range(i):coeff*=m-d
    return coeff[None,:]*x[:,None]**np.maximum(0,m-i)[None,:]
def zeta(a,b,d):
    # Bernstein controls for (1-z)(1+c z), normalized by the first end slope moment.
    q=len(a)-1;return np.array([1+(b-1)*i/q-b*i*(i-1)/(q*(q-1)) for i in range(q+1)])*d
def radial_grid(x):
    return np.unique(np.r_[0.,1.,x,np.array([.0002,.002,.015,.045,.95,.98,.994,.999])])
class Disk:
    def __init__(self,ruling,opt,saved=None):
        self.ruling=ruling;self.opt=opt;self.O=np.asarray(opt['origin']);self.d=opt['flat_distance'];self.collar=opt['flat_collar']
        self.pj=ruling.p0+ruling.v*(self.d+self.collar);self.v=ruling.v;self.degree=q=opt['radius_degree']
        self.Bern=np.zeros((q+1,q+1))
        for i in range(q+1):
            for j in range(i,q+1):self.Bern[j,i]=comb(q,i)*comb(q-i,j-i)*(-1)**(j-i)
        k=zeta(np.zeros(q+1),opt['seed_curvature_bias'],1.);self.kbase=k*(2*(q+1)*(1+self.v)/k.sum())
        self.modes=np.arange(0,opt['max_free_mode']+1,2);m=opt['scalar_spans']
        self.knots=np.r_[[0.]*5,np.linspace(0,1,m+1),[1.]*5]
        self.spl=BSpline(self.knots,np.eye(len(self.knots)-6)[:,2:-3],5)
        self.nr=self.spl.c.shape[1];self.na=self.nr*len(self.modes);self.nc=self.na+(q-1)+2
        if saved is None:
            u=TAU*np.arange(opt['rim_fourier_points'])/opt['rim_fourier_points'];W=ruling.rectangle(self.d+self.collar,u)[0]
            self.spec=old.fourier(scalar_rim(W,self.O)[:,0])
            # Project only the inner reference onto its two exact continuum reflections. The shoulder tail is literal.
            self.spec[:,1::2]=0;self.spec=self.spec.real
        else:self.spec=saved['rim_spectrum']
        self.nharm=np.arange(self.spec.shape[-1]);self.expo=np.maximum(4,self.nharm+4)
    def coeff(self,c):
        d=c[self.na:-2];k=self.kbase.astype(c.dtype)
        k[1:-1]+=d;k[0]=2*(self.degree+1)*(1+self.v)-k[1:].sum()
        return k
    def clock(self,c,x):
        kap=self.coeff(c);a=self.Bern@kap;j=np.arange(len(a));r=2*j+1
        expected=(a/(r+1)).sum()
        R=self.pj/((a/(r+2)).sum()-self.v)
        x=np.atleast_1d(x);xp=x[:,None]
        P=R*(x-np.sum(xp**(r+2)*a/((r+1)*(r+2)),axis=1))
        Pr=1-np.sum(xp**(r+1)*a/(r+1),axis=1)
        kx=xp**(2*j)@a;Prr=-x*kx/R
        div=1-np.sum(xp**(r+1)*a/((r+1)*(r+2)),axis=1)
        K=kx/(R**2*div)
        return R,P,Pr,Prr,K
    def true(self,s,u):return self.ruling.rectangle(self.d+s,u)[0]
    def save(self,p,c):
        np.savez_compressed(p,parameters=c,k=self.coeff(c),R=self.clock(c,[0])[0],rim_spectrum=self.spec,
            origin=self.O,mode_list=self.modes,scalar_knots=self.knots,flat_distance=self.d,flat_collar=self.collar)
    def pole(self,c):
        R,P,p1,p2,K=self.clock(c,[0]);H=self.opt['initial_pole_height']+c[-1]
        h=H-self.O[2];A2=c[-2]
        A0=.5*h*h
        slope=.5*R**2*(1-np.sqrt((2*A2/R**2)**2+K[0]*h*h))
        return A0,slope,A2
class Samples:
    def __init__(self,F,x,u,rims=None):
        self.F=F;self.x=x=np.asarray(x);self.u=u=np.asarray(u);self.rim=F.true(F.collar,u) if rims is None else rims
        self.truth=scalar_rim(self.rim,F.O);E=np.exp(1j*np.outer(F.nharm,u))
        self.angle=[(E*(1j*F.nharm[:,None])**j).real for j in range(3)]
        self.rem=[self.truth[:,j] - F.spec@self.angle[j] for j in range(3)]
        self.freeang=[(np.exp(1j*np.outer(F.modes,u))*(1j*F.modes[:,None])**j).real for j in range(3)]
        self.basis={i:self.radial_basis(i) for i in range(4)}
        self.power={i:power_der(x,F.expo,i) for i in range(4)}
        self.pol={i:np.column_stack([np.polynomial.Polynomial(p).deriv(i)(x) for p in
                ([1.,0,-3,0,3,0,-1.],[0,0,1.,0,-3,0,3,0,-1.])]) for i in range(4)}
    def radial_basis(self,i):
        F=self.F;x=self.x;z=x*x;d=[F.spl(z,nu=k) for k in range(4)]
        sb=[d[0],2*x[:,None]*d[1],2*d[1]+4*x[:,None]**2*d[2],12*x[:,None]*d[2]+8*x[:,None]**3*d[3]]
        v=0.
        for j in range(i+1):v=v+comb(i,j)*sb[j][:,:,None]*power_der(x,F.modes,i-j)[:,None,:]
        return v
    def eval(self,c,orders=ORD):
        F=self.F;x=self.x;R,P,Pr,Prr,K=F.clock(c,x);A0,A1,A2=F.pole(c);m=F.expo
        # For every harmonic, x^m [a+b(x²-1)+d(x²-1)²] matches all three physical radial traces.
        a=F.spec[0];b=(-R*F.spec[1]-m*a)/2;d=(R*R*F.spec[2]-m*(m-1)*a-(4*m+2)*b)/8
        ab=(a-b+d,b-2*d,d);ret={}
        for i,j in orders:
            co=sum(power_der(x,m+2*l,i)*v for l,v in enumerate(ab))
            z=co@self.angle[j];sg=(-1)**i
            # Residual is the true complete angular trace minus this fixed finite reference.
            # Its extension is supported away from the pole. Distances in this expression are fractions of R.
            w=np.array([F.opt['hard_tail_fraction']])
            # f^(k)_x(1)=(-R)^k f^(k)_s. In the inward coordinate 1-x the data are +R^k f_s^(k).
            cc=np.column_stack([old.card(1-x,w,1,i,k)[:,0]*sg*R**k for k in range(3)])
            z+=cc@self.rem[j]
            if j==0:z+=self.pol[i][:,:1]*A0+self.pol[i][:,1:2]*(A1+3*A0)
            z+=self.pol[i][:,1:2]*A2*(2**j*np.cos(2*self.u+j*np.pi/2))[None,:]
            weight=c[:F.na].reshape(F.nr,-1)
            z+=(self.basis[i]*weight[None,:,:]).sum(axis=1)@self.freeang[j]
            ret[i,j]=z
        return ret,R,P,Pr,Prr,K
    def raw(self,c,full=False):
        ords=ORD+(((3,0),(2,1)) if full else ())
        f,R,p,v,acc,K=self.eval(c,ords);x=self.x
        A0,A1,A2=self.F.pole(c);p=p[:,None];v=v[:,None];K=K[:,None];ix=(x==0)[:,None];den=np.where(ix,1.,p)
        # s increases from the shoulder towards the pole. The polar coordinate above increases in the opposite direction.
        g={k:v0*(-1/R)**k[0] for k,v0 in f.items()};f0,fs,fu,fss,fsu,fuu=[g[k] for k in ORD]
        e=fu/den;ss=-v;ell=1-fuu/den**2-ss*fs/den;m=-fsu/den+ss*fu/den**2;n=1-fss
        z=np.cos(2*self.u)[None,:];si=np.sin(2*self.u)[None,:]
        ell=np.where(ix,1-(2*A1-2*A2*z)/R**2,ell);m=np.where(ix,-2*A2*si/R**2,m);n=np.where(ix,1-(2*A1+2*A2*z)/R**2,n)
        h2=2*f0-fs**2-e**2;E=ell*n-m*m-K*h2
        return dict(g=g,R=R,p=p,v=ss,acc=acc[:,None],K=K,h2=h2,L=ell,M=m,N=n,E=E,gradient_angular=e)
    def physical(self,c):
        D=self.raw(c);root=np.hypot((D['L']-D['N'])/2,D['M']);mean=(D['L']+D['N'])/2
        D.update(small=mean-root,large=mean+root);return D


def normreport(D,opt,x,u):
    h=np.sqrt(np.maximum(D['h2'],opt['support_floor']**2));E=D['E'];idx=np.unravel_index(np.argmax(abs(E)),E.shape)
    return dict(meridian_length_to_shoulder=float(D['R']+opt['flat_collar']),maximum_scalar_defect=float(abs(E[idx])),rms_scalar_defect=float(np.sqrt(np.mean(E**2))),
        minimum_squared_support=float(D['h2'].min()),negative_shape_defect=float(max(0.,-D['small'].min())),
        upper_shape_defect=float(max(0.,np.max(D['large']-opt['B']*h))),shape_radius_violation=float(max(0.,opt['support_floor']**2-D['h2'].min())),
        minimum_K=float(D['K'].min()),maximum_K=float(D['K'].max()),peak=[float(x[idx[0]]),float(u[idx[1]])],
        pole_scalar_defect=float(np.max(abs(E[0]))) if x[0]==0 else None)
def rows(G,c,D,U,ix,iu):
    F=G.F;at=(ix,iu);N=len(ix);r=D['R'];p=np.where(G.x[ix,None]==0,1.,D['p'][ix]);v=D['v'][ix]
    pole=(G.x[ix,None]==0);L,M,Q,H=[D[k][at][:,None] for k in ('L','M','N','h2')]
    fs=D['g'][1,0][at][:,None];fu=D['g'][0,1][at][:,None]
    def basis(i,j):
        return (G.basis[i][ix]*G.freeang[j][:,iu].T[:,None,:]).reshape(N,F.na)*(-1/r)**i
    h=2*basis(0,0)-2*fs*basis(1,0)-2*fu/p**2*basis(0,1)
    l=np.where(pole,0.,-basis(0,2)/p**2-v*basis(1,0)/p)
    m=np.where(pole,0.,-basis(1,1)/p+v*basis(0,1)/p**2);n=-basis(2,0)
    J=[]
    for a,k in zip((h,l,m,n),('h2','L','M','N')):J.append(np.column_stack((a,*[d[k][at] for d in U])))
    h,l,m,n=J;k=np.column_stack((np.zeros((N,F.na)),*[d['K'][ix,0] for d in U]))
    e=l*Q+L*n-2*M*m-D['K'][ix]*h-H*k
    dif=(L-Q)/2;hyp=np.maximum(np.hypot(dif,M),1e-14);de=(dif*(l-n)/2+M*m)/hyp
    return e,h,(l+n)/2-de,(l+n)/2+de,k
def evaluate(G,c):return normreport(G.physical(c),G.F.opt,G.x,G.u)
def direction(F,gs,c):
    from scipy.sparse import csr_matrix
    opt=F.opt;A=[];rhs=[];reps=[]
    for grid in gs:
        d=grid.physical(c);reps.append(normreport(d,opt,grid.x,grid.u));h0=opt['support_floor'];B=opt['B']
        eps=1e-19;extra=[]
        for n in range(F.na,F.nc):
            z=c.astype(complex);z[n]+=1j*eps;v=grid.raw(z)
            extra.append({k:v[k].imag/eps for k in ('h2','K','L','M','N')})
        h=np.sqrt(np.maximum(h0*h0,d['h2']))
        for i,q in enumerate((d['E'],-d['E'],h0*h0-d['h2'],-d['small'],d['large']-B*h)):
            ix,iu=old.targets(q,grid.x,grid.u,opt['radial_groups'],opt['angular_groups'])
            e,dh,ds,dl,dk=rows(grid,c,d,extra,ix,iu)
            jac=[e,-e,-dh,-ds,dl-B*dh/(2*h[ix,iu,None])*(d['h2'][ix,iu,None]>h0*h0)][i]
            ev=np.zeros((len(ix),5));ev[:,[0,0,1,2,3][i]]=-1
            A.extend(np.column_stack((jac,ev)));rhs.extend(-q[ix,iu])
        a=np.column_stack((np.zeros((len(grid.x),F.na)),*[v['K'][:,0] for v in extra]))
        b=np.zeros((len(grid.x),5));b[:,-1]=-1;A.extend(np.column_stack((a,b)));rhs.extend(B*B-d['K'][:,0])
    k=F.coeff(c);row=np.zeros(F.nc+5)
    row[F.na:F.nc-2]=1;A.append(row);rhs.append(k[0]-opt['minimum_k0'])
    for i,ki in enumerate(k[1:-1]):
        row=np.zeros(F.nc+5);row[F.na+i]=-1;A.append(row);rhs.append(ki)
    tr=np.r_[np.tile(opt['scalar_trust']/(1+(F.modes/4)**2),F.nr),np.full(F.degree-1,opt['curvature_shape_trust']),
             opt['pole_anisotropy_trust'],opt['pole_height_trust']]
    A=np.array(A);A[:,:F.nc]*=tr
    lo=np.full(F.nc,-1.);hi=np.ones(F.nc);h=opt['initial_pole_height']+c[-1]
    lo[-1]=max(-1.,(opt['height_interval'][0]-h)/tr[-1]);hi[-1]=min(1.,(opt['height_interval'][1]-h)/tr[-1])
    res=linprog(np.r_[np.zeros(F.nc),1.,15.,2.5,2.2,2.],A_ub=csr_matrix(A),b_ub=rhs,
        bounds=list(zip(lo,hi))+[(0,None)]*5,method='highs',options={'time_limit':opt['lp_seconds']})
    return (res.x[:F.nc]*tr if res.success else None),dict(success=bool(res.success),message=res.message,rows=len(A),columns=F.nc+5,
        base=reps,epigraph=res.x[-5:].tolist() if res.success else None)


def poisson(grid,c):
    F=grid.F;D=grid.raw(c);p=D['p'][:,0];r=D['R'];xx=grid.x
    wx=np.r_[np.diff(xx)[0],np.diff(xx)[:-1]+np.diff(xx)[1:],np.diff(xx)[-1]]/2
    w=p*r*D['K'][:,0]*wx;ang=len(grid.u)
    def basis(i,j):
        return (grid.basis[i][:,None,:,:]*grid.freeang[j].T[None,:,None,:]).reshape(len(xx),ang,F.na)*(-1/r)**i
    a=basis(1,0);b=basis(0,1)/np.where(p==0.,1.,p)[:,None,None];v=basis(0,0)
    weight=np.repeat(w,ang)/ang;aa=a.reshape(-1,F.na);bb=b.reshape(-1,F.na);vv=v.reshape(-1,F.na)
    normal=aa.T@(weight[:,None]*aa)+bb.T@(weight[:,None]*bb)
    rhs=(2/3)*vv.T@weight-aa.T@(weight*D['g'][1,0].ravel())-bb.T@(weight*D['gradient_angular'].ravel())
    h=np.sqrt(np.maximum(np.diag(normal),1e-12));result=np.zeros(F.nc)
    result[:F.na]=np.linalg.solve(normal/h[:,None]/h[None,:]+2e-6*np.eye(F.na),rhs/h)/h
    return result
