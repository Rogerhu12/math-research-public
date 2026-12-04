"""The registered squared-distance problem on a rotational annulus with two actual spatial rims."""
from math import comb, factorial
import numpy as np
from scipy.interpolate import BPoly, BSpline
from scipy.spatial.transform import Rotation
import r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars as spatial

TAU=2*np.pi
def norm(a):return np.linalg.norm(a,axis=-1)
def dot(a,b):return np.sum(a*b,axis=-1)
def unit(a):return a/norm(a)[...,None]
def scalar_rim(W,O):
    X=W.copy();X[0,0]-=O
    f=np.zeros(X.shape[:-1])
    for i,j in np.ndindex(3,3):
        for a in range(i+1):
            for b in range(j+1):
                f[i,j]+=.5*comb(i,a)*comb(j,b)*dot(X[a,b],X[i-a,j-b])
    return f
def frame(W):
    e=unit(W[0,1]);N=unit(np.cross(e,W[1,0]));T=np.cross(N,e)
    return np.stack((e,T,N),axis=-1)
H=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5]])
def card(d,width,side,i,k):
    z=d[:,None]/np.asarray(width)[None,:]
    acc=np.zeros_like(z)
    for b in range(i,6):
        acc+=H[k,b]*factorial(b)/factorial(b-i)*np.minimum(z,1)**(b-i)
    return np.where(z<1,acc,0.)*side**(i+k)*np.asarray(width)[None,:]**(k-i)
def fourier(a):
    n=a.shape[-1];c=np.fft.rfft(a,axis=-1)/n;c[...,1:]*=2
    if n%2==0:c[...,-1]*=.5
    return c
def spectral(a,u,k0=0):
    k=np.arange(a.shape[-1]);return (a@(np.exp(1j*np.outer(k,u))*(1j*k[:,None])**k0)).real


class Trial:
    def __init__(self,ports,cap,oldleft,opt):
        self.ports=ports;self.L=ports.L;self.par=cap;self.opt=opt;self.O=np.array(opt['origin'],float)
        self.modes=np.arange(0,opt['largest_free_frequency']+1,2)
        n=opt['free_radial_spans'];self.knots=np.r_[[0.]*5,np.linspace(0,self.L,n+1),[self.L]*5]
        self.B=BSpline(self.knots,np.eye(len(self.knots)-6)[:,3:-3],5)
        self.nr=self.B.c.shape[1];self.nf=self.nr*len(self.modes);self.nc=self.nf+self.nr
        PL=ports.left.p0+ports.left.v*ports.distance;self.ends=np.array([[PL,ports.left.v,0.],[cap['P'],-cap['t'],-cap['P']/cap['S']**2]])
        self.pref=BPoly.from_derivatives([0.,self.L],self.ends)
        ua=oldleft['u'];ub=TAU*np.arange(opt['right_seed_angles'])/opt['right_seed_angles']
        order=np.argsort(ua%TAU);ua=(ua%TAU)[order]
        if max(abs(np.diff(np.r_[ua,ua[0]+TAU])-TAU/len(ua)))<2e-12:
            W=oldleft['left'][:,:,order];source_phase=ua[0]
        else:
            uq=TAU*np.arange(len(ua))/len(ua);W=ports.nine(0,uq);source_phase=0.
        Z=ports.nine(1,ub)
        self.co=[fourier(scalar_rim(q,self.O)[:,0]) for q in (W,Z)]
        self.co[0]*=np.exp(-1j*source_phase*np.arange(self.co[0].shape[-1]))
        self.k=[np.arange(c.shape[-1]) for c in self.co]
        self.width=[self.L*np.minimum(1.,(opt['boundary_wavenumber']/(1+k))**opt['boundary_decay']) for k in self.k]
    def primaries(self,u):
        return [self.ports.nine(i,u) for i in (0,1)]
    def views(self,u):
        pending=[]
        for side,W in enumerate(self.primaries(u)):
            f=scalar_rim(W,self.O);c=self.co[side];k=self.k[side];E=np.exp(1j*np.outer(k,u))
            rem=np.stack([f[:,j]-np.real((c*(1j*k)**j)@E) for j in range(3)],axis=1)
            pending.append((E,rem))
        return pending
    def radial_parts(self,s,i):
        out=[]
        for q,w in enumerate(self.width):
            d=s if q==0 else self.L-s;sg=1 if q==0 else -1
            mat=np.stack([card(d,w,sg,i,l) for l in range(3)],axis=1)
            out.append((np.einsum('rik,ik->rk',mat,self.co[q]),mat[:,:,-1]))
        return out
    def evaluate(self,s,u,views,c,orders):
        X=c[:self.nf].reshape(self.nr,-1);sr={i:self.B(s,nu=i) for i,j in orders}
        rad={i:self.radial_parts(s,i) for i in sr};out={}
        for i,j in orders:
            e=np.exp(1j*np.outer(self.modes,u))*(1j*self.modes[:,None])**j
            v=sr[i]@X@e.real
            for side,(E,rem) in enumerate(views):
                co,tail=rad[i][side]
                v+=np.real((co*(1j*self.k[side])**j)@E)+tail@rem[:,j]
            out[i,j]=v
        return out
    def radius(self,s,c,i):
        return self.pref(s,nu=i)+self.B(s,nu=i)@c[self.nf:]
    def save(self,path,c):
        np.savez_compressed(path,origin=self.O,parameters=c,length=self.L,ends=self.ends,free_modes=self.modes,
            knots=self.knots,left_scalar_fourier=self.co[0],right_scalar_fourier=self.co[1],
            left_frequency_width=self.width[0],right_frequency_width=self.width[1],source_distance=self.ports.distance)
ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

class Grid:
    def __init__(self,F,s,u):
        self.F=F;self.s=np.asarray(s);self.u=np.asarray(u);self.views=F.views(self.u)
        self.base=F.evaluate(self.s,self.u,self.views,np.zeros(F.nc),ORD)
        self.r=[F.B(self.s,nu=i) for i in range(3)]
        self.p0=[F.pref(self.s,nu=i)[:,None] for i in range(3)]
        ka=F.modes;E=np.exp(1j*np.outer(self.u,ka))
        self.ang=[(E*(1j*ka)**i).real for i in range(3)]
    def vals(self,c):
        F=self.F;cf=c[:F.nf].reshape(F.nr,-1);cp=c[F.nf:]
        f,fs,fu,fss,fsu,fuu=[self.base[i,j]+self.r[i]@cf@self.ang[j].T for i,j in ORD]
        p,v,a=[p0+(r@cp)[:,None] for p0,r in zip(self.p0,self.r)]
        if min(p[:,0])<.18:raise ValueError('Trial radial metric lost its positive peripheral radius')
        e=fu/p;h2=2*f-fs**2-e**2;K=-a/p
        L=1-fuu/p**2-v*fs/p;M=-fsu/p+v*fu/p**2;N=1-fss
        E=L*N-M*M-K*h2;mean=(L+N)/2;dif=(L-N)/2;d=np.hypot(dif,M)
        return dict(f=f,fs=fs,fu=fu,fss=fss,fsu=fsu,fuu=fuu,p=p,v=v,a=a,h2=h2,K=K,L=L,M=M,N=N,E=E,
            small=mean-d,large=mean+d,co=dif/np.maximum(d,1e-14),si=M/np.maximum(d,1e-14))
    def rows(self,D,ix,iu):
        F=self.F;at=(ix,iu);n=len(ix)
        def basis(i,j):
            return (self.r[i][ix,:,None]*self.ang[j][iu,None,:]).reshape(n,F.nf)
        def both(a,b):return np.column_stack((a,b))
        p,v,a=[D[k][ix,0,None] for k in ('p','v','a')]
        f,fs,fu,fss,fsu,fuu,h2,K0,L,M,N=[D[k][at][:,None] if k!='K' else D[k][ix] for k in ('f','fs','fu','fss','fsu','fuu','h2','K','L','M','N')]
        z=np.zeros((n,F.nr));zp=np.zeros((n,F.nf));dp,dv,da=[rr[ix] for rr in self.r]
        h=both(2*basis(0,0)-2*fs*basis(1,0)-2*fu/p**2*basis(0,1),2*fu**2/p**3*dp)
        l=both(-basis(0,2)/p**2-v*basis(1,0)/p,(2*fuu/p**3+v*fs/p**2)*dp-fs/p*dv)
        m=both(-basis(1,1)/p+v*basis(0,1)/p**2,(fsu/p**2-2*v*fu/p**3)*dp+fu/p**2*dv)
        q=both(-basis(2,0),z);k=both(zp,-da/p+a*dp/p**2)
        e=l*N+L*q-2*M*m-K0*h-h2*k
        dv=(l-q)*D['co'][at][:,None]/2+m*D['si'][at][:,None]
        return e,h,(l+q)/2-dv,(l+q)/2+dv,k


def diagnostics(D,opt):
    B=opt['B'];h0=opt['support_floor'];h=np.sqrt(np.maximum(D['h2'],h0*h0));negative=max(0.,-float(np.min(D['small'])))
    cap=float(np.max(D['large']-B*h))
    k=D['K'];e=D['E'];ix=np.unravel_index(np.argmax(abs(e)),e.shape)
    return dict(maximum_scalar_defect=float(np.max(abs(e))),rms_scalar_defect=float(np.sqrt(np.mean(e*e))),
        minimum_squared_support=float(np.min(D['h2'])),negative_shape_defect=negative,upper_shape_defect=max(0.,cap),
        shape_radius_violation=max(0.,h0**2-float(np.min(D['h2']))),minimum_K=float(k.min()),maximum_K=float(k.max()),
        maximum_defect_index=[int(z) for z in ix])
def score(reports):
    return sum(w*max(r[k] for r in reports) for w,k in [(1.,'maximum_scalar_defect'),(.4,'rms_scalar_defect'),
        (2.5,'negative_shape_defect'),(2.2,'upper_shape_defect'),(15.,'shape_radius_violation')])+2*max(0.,-min(r['minimum_K'] for r in reports))
def read_grid(gr,c,opt):
    d=gr.vals(c);r=diagnostics(d,opt);i,j=r['maximum_defect_index'];r['maximum_defect_material']=[float(gr.s[i]),float(gr.u[j])]
    return r
def poisson(gr,c):
    F=gr.F;D=gr.vals(c);K=np.maximum(D['K'][:,0],0.)
    p=D['p'][:,0];s=gr.s;wr=np.r_[np.diff(s)[0],np.diff(s)[:-1]+np.diff(s)[1:],np.diff(s)[-1]]/2
    ws=p*K*wr;wu=K/p*wr;M=F.nf
    mass=np.einsum('si,s,sj->ij',gr.r[1],ws,gr.r[1])
    angle=gr.ang[0].T@gr.ang[0]/len(gr.u)
    Kmat=np.kron(mass,angle)+np.kron(gr.r[0].T@(wu[:,None]*gr.r[0]),gr.ang[1].T@gr.ang[1]/len(gr.u))
    rhs=(2/3*np.outer(gr.r[0].T@ws,gr.ang[0].mean(axis=0))-
            gr.r[1].T@(ws[:,None]*D['fs'])@gr.ang[0]/len(gr.u)-
            gr.r[0].T@(wu[:,None]*D['fu'])@gr.ang[1]/len(gr.u))
    scale=np.sqrt(np.maximum(np.diagonal(Kmat),1e-12));normalized=Kmat/scale[:,None]/scale[None,:]
    step=np.zeros(F.nc);step[:M]=np.linalg.solve(normalized+1e-7*np.eye(M),rhs.ravel()/scale)/scale
    return step
def targets(q,s,u,segments,sectors):
    # Keep each sector/radial band's positive maximum so opposite ends and directions cannot hide one another.
    ids=[]
    for xx in np.array_split(np.arange(len(s)),segments):
        for uu in np.array_split(np.arange(len(u)),sectors):
            a,b=np.unravel_index(np.argmax(q[np.ix_(xx,uu)]),(len(xx),len(uu)));ids.append((xx[a],uu[b]))
    return np.array(ids).T
def direction(F,grids,c,opt):
    from scipy.optimize import linprog
    A=[];b=[];reports=[]
    for grid in grids:
        D=grid.vals(c);reports.append(diagnostics(D,opt));B=opt['B'];h0=opt['support_floor']
        h=np.sqrt(np.maximum(D['h2'],h0*h0));groups=[D['E'],-D['E'],h0*h0-D['h2'],-D['small'],D['large']-B*h]
        for i,q in enumerate(groups):
            ix,iu=targets(q,grid.s,grid.u,opt['radial_groups'],opt['angular_groups'])
            e,dh,ds,dl,dk=grid.rows(D,ix,iu)
            jac=[e,-e,-dh,-ds,dl-B*dh/(2*h[ix,iu,None])*(D['h2'][ix,iu,None]>h0*h0)][i]
            block=np.zeros((len(ix),5));block[:,[0,0,1,2,3][i]]=-1.
            A.extend(np.column_stack((jac,block)));b.extend(-q[ix,iu])
        ix=np.arange(len(grid.s));iu=np.zeros_like(ix);dk=grid.rows(D,ix,iu)[-1]
        extra=np.zeros((len(ix),5));extra[:,-1]=-1;A.extend(np.column_stack((-dk,extra)));b.extend(D['K'][:,0])
        A.extend(np.column_stack((dk,extra)));b.extend(B**2-D['K'][:,0])
    rp,rj=metric_bernstein(F,c)
    for vals,cols in zip(rp,rj):
        # All five-degree Bernstein coefficients on each local span are affine in the shared clock.
        block=np.zeros((len(vals),F.nc+5));block[:,F.nf:F.nc]=-cols
        A.extend(block);b.extend(vals+2e-12)
    trust=np.r_[np.tile(opt['scalar_trust']/(1+(F.modes/4)**2),F.nr),np.full(F.nr,opt['radius_trust'])]
    A=np.array(A);A[:,:F.nc]*=trust
    res=linprog(np.r_[np.zeros(F.nc),1.,15.,2.5,2.2,2.],A_ub=A,b_ub=b,
        bounds=[(-1,1)]*F.nc+[(0,None)]*5,method='highs',options={'time_limit':opt['lp_seconds']})
    return (res.x[:F.nc]*trust if res.success else None),dict(success=bool(res.success),message=res.message,
        rows=len(b),columns=F.nc+5,epigraphs=res.x[-5:].tolist() if res.success else None,base=reports)


def metric_bernstein(F,c):
    edges=np.unique(np.r_[F.knots,np.linspace(0,F.L,65)])
    center=np.column_stack([F.radius(edges,c,i) for i in range(3)])
    deriv=np.stack([F.B(edges,nu=i) for i in range(3)],axis=1)
    data=np.concatenate((center[:,:,None],deriv),axis=2);pieces=[]
    for i,h in enumerate(np.diff(edges)):
        a,b=data[i:i+2]
        co=np.stack((a[0],a[0]+h*a[1]/5,a[0]+2*h*a[1]/5+h*h*a[2]/20,
                     b[0]-2*h*b[1]/5+h*h*b[2]/20,b[0]-h*b[1]/5,b[0]))
        # Avoid subtracting nearby endpoint values twice on an almost repeated rounded knot.
        if h<F.L*1e-9:continue
        acc=20*np.diff(co,n=2,axis=0)/h**2
        for degree in (3,4):
            acc=np.concatenate((acc[:1],np.stack([(j*acc[j-1]+(degree+1-j)*acc[j])/(degree+1) for j in range(1,degree+1)]),acc[-1:]))
        pieces.append((co,-acc,F.opt['B']**2*co+acc))
    groups=[np.vstack([v[j] for v in pieces]) for j in range(3)]
    return [g[:,0] for g in groups],[g[:,1:] for g in groups]
