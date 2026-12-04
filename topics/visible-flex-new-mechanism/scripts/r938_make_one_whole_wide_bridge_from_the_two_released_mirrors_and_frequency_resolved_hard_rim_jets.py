"""One finite C2 Cartesian bridge with a mode-dependent extension of the two hard rims."""
import numpy as np
from scipy.interpolate import BPoly,BSpline,make_interp_spline
from scipy.spatial import cKDTree

QUARTER=np.pi/2
JETS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def transform(values):
    n=values.shape[-2]
    c=np.fft.rfft(values,axis=-2)/n
    c[...,1:,:]*=2
    if n%2==0:c[...,-1,:]*=.5
    return c


def mirrored(c):
    a=np.zeros_like(c);a[...,1::2,0]=c[...,1::2,0].real
    a[...,1::2,1]=1j*c[...,1::2,1].imag;a[...,::2,2]=c[...,::2,2].real
    return a


def evaluate(co,u):
    k=np.arange(co.shape[-2]);e=np.exp(1j*np.outer(k,np.asarray(u)))
    def part(i,j):return np.einsum('skc,ku->suc',co[i],((1j*k)**j)[:,None]*e,optimize=True).real
    return np.stack([part(i,j) for i,j in JETS])


def taper(t):
    v=np.clip(np.asarray(t),0.,1.);a=(t>=0)&(t<1)
    return np.stack((1-v**3*(10.+v*(-15+6*v)),(-30*v*v*(1-v)**2)*a,(-60*v*(1-v)*(1-2*v))*a))


def ramp(x,width):
    v=np.clip(np.minimum(x,1-x)/width,0,1)
    return v**3*(10+v*(-15+6*v))


class Annulus:
    def __init__(self,shape,rims,height,old_shift,options):
        self.L=float(shape['length']);self.opt=options
        self.station=np.asarray(shape.get('normalized_stations',np.linspace(0,1,len(shape['physical']))))
        self.ref=BPoly.from_derivatives(self.station,
               [[p,self.L*v,self.L**2*a] for p,v,a in shape['physical']])
        self.axes=[]
        for axis in shape['meridians']:
            jet=np.stack((axis['position'],axis['tangent']*self.L,
                          axis['normal']*axis['curvature'][:,None]*self.L**2),axis=1)
            self.axes.append(BPoly.from_derivatives(self.station,list(jet)))
        self.hard=np.asarray(rims).copy();self.hard[1,0,:,2]+=height-old_shift
        n=self.hard.shape[2];assert n>=24 and n%4==0
        self.k=np.arange(n//2+1);self.u0=np.arange(n)*2*np.pi/n
        want=transform(self.hard[:,[0,1,3]]);self.dyadic_source_deviation=float(np.max(abs(want-mirrored(want))))
        self.want=mirrored(want)
        self.edge=[]
        for side in (0,1):
            base=self.base(np.array([float(side)]))[:,0]
            self.edge.append(self.want[side]-base)
        self.decay=options['spectral_decay']*self.k/np.maximum(.2,np.mean(shape['physical'][:,0]))
        self.width=self.L*options['rim_extension_fraction']
        st=self.station;u=np.array([0.,QUARTER])
        self.fit_correction(shape,evaluate(self.initial(st),u))
        br=np.asarray(options['free_knots']);self.R=BSpline(np.r_[[0.]*3,br,[1.]*3],np.eye(len(br)+2),3)
        self.m=int(options['free_angular_modes']);self.nq=self.R.c.shape[1]-6
        self.size=3*self.nq*self.m
    def base(self,x):
        out=np.zeros((3,len(x),len(self.k),3),complex)
        for d in range(3):
            a,b=[sp(x,nu=d)/self.L**d for sp in self.axes]
            out[d,:,1,0]=a[:,0];out[d,:,1,1]=-1j*b[:,0]
            out[d,:,0,2]=(a[:,1]+b[:,1])/2;out[d,:,2,2]=(a[:,1]-b[:,1])/2
        return out
    def initial(self,frac):
        x=np.asarray(frac);ans=self.base(x);lam=self.decay[None,:,None]
        for side,d in enumerate(self.edge):
            sg=1. if side==0 else -1.;t=((x if side==0 else 1-x)*self.L)[:,None,None]
            # Derivatives in inward distance. The first two Taylor coefficients
            # cancel the exponential exactly at the hard end.
            a=d[0];b=sg*d[1]+lam*a;c=(d[2]+2*lam*sg*d[1]+lam**2*a)/2
            p=a+t*b+t*t*c;p1=b+2*t*c;p2=2*c
            e=np.exp(-lam*t);f=[e*p,e*(p1-lam*p),e*(p2-2*lam*p1+lam**2*p)]
            w=taper(t/self.width);w[1]/=self.width;w[2]/=self.width**2
            ans[0]+=w[0]*f[0];ans[1]+=sg*(w[0]*f[1]+w[1]*f[0])
            ans[2]+=w[0]*f[2]+2*w[1]*f[1]+w[2]*f[0]
        return ans
    def fit_correction(self,shape,D):
        n=len(self.station);target=np.zeros((n,2,3,3));p,v,acc=shape['physical'].T
        for i,a in enumerate(shape['meridians']):
            f=shape['meridians'][1-i]['curvature']
            cur=-p[:,None]*(v[:,None]*a['tangent']+(shape['z_on_nodes']*f)[:,None]*a['normal'])
            target[:,i,0,i]=a['position'][:,0];target[:,i,0,2]=a['position'][:,1]
            target[:,i,1,1-i]=p if i==0 else -p
            target[:,i,2,i]=cur[:,0];target[:,i,2,2]=cur[:,1]
        actual=np.moveaxis(D[[0,2,5]],0,2)
        diff=target-actual
        rv=ramp(self.station,self.opt['axis_value_open_fraction'])
        rc=ramp(self.station,self.opt['axis_curvature_open_fraction'])
        diff[:,:,:2,:]*=rv[:,None,None,None];diff[:,:,2,:]*=rc[:,None,None]
        rows=[];self.angular=[]
        for dim in (0,1,2):
            modes=np.array([1,3,5]) if dim<2 else np.array([0,2,4,6])
            harmonic=-1j if dim==1 else 1.
            sel=([(0,0),(1,1),(0,2)] if dim==0 else [(1,0),(0,1),(1,2)] if dim==1 else
                 [(0,0),(1,0),(0,2),(1,2)])
            mat=np.array([(harmonic*(1j*modes)**k*np.exp(1j*modes*j*QUARTER)).real for j,k in sel])
            coeff=np.linalg.solve(mat,np.stack([diff[:,j,k,dim] for j,k in sel])).T
            rows.append(coeff);self.angular.append((dim,modes,harmonic))
        tab=np.concatenate(rows,axis=1);z=np.zeros(tab.shape[1])
        tab[[0,-1]]=0.
        self.axis_spline=make_interp_spline(self.station,tab,k=5,axis=0,
            bc_type=([(1,z),(2,z)],[(1,z),(2,z)]))
    def low_jets(self,x):
        co=self.initial(x);j=0
        for dim,k,h in self.angular:
            for i in range(3):
                w=self.axis_spline(x,nu=i)[:,j:j+len(k)]/self.L**i
                co[i][:,k,dim]+=h*w
            j+=len(k)
        return co
    def free_basis(self,x,u):
        # The angular envelope vanishes through third order at both Cartesian mirrors.
        c=np.cos(2*u);s=np.sin(2*u);w=[s**4,8*s**3*c,48*s*s*c*c-16*s**4]
        basis=[]
        for j in range(3):
            if j==0:g=[np.cos(u),-np.sin(u),-np.cos(u)]
            elif j==1:g=[np.sin(u),np.cos(u),-np.sin(u)]
            else:g=[np.ones_like(u),u*0,u*0]
            o=[]
            for m in range(self.m):
                t=2*m;v=[np.cos(t*u),-t*np.sin(t*u),-t*t*np.cos(t*u)]
                h=[g[0]*v[0],g[0]*v[1]+g[1]*v[0],g[0]*v[2]+2*g[1]*v[1]+g[2]*v[0]]
                o.append([w[0]*h[0],w[0]*h[1]+w[1]*h[0],w[0]*h[2]+2*w[1]*h[1]+w[2]*h[0]])
            basis.append(np.asarray(o))
        radial=[self.R(x,nu=i)[:,3:-3]/self.L**i for i in range(3)]
        return radial,basis
    def jets(self,x,u,params,with_jac=False):
        out=evaluate(self.low_jets(x),u);rad,ang=self.free_basis(x,u)
        pp=params.reshape(3,self.nq,self.m);der=[]
        for k,(s,a) in enumerate(JETS):
            block=[]
            for j in range(3):
                field=rad[s]@pp[j]@ang[j][:,a]
                out[k,:,:,j]+=field
                if with_jac:
                    block.append(np.einsum('ri,mu->ruim',rad[s],ang[j][:,a]).reshape(len(x),len(u),-1))
            if with_jac:der.append(block)
        return out,der


def geometry(X,p,B,holder=0.23):
    _,t,u,a,b,c=X
    eg=np.stack((np.sum(t*t,-1),np.sum(t*u,-1)/p,np.sum(u*u,-1)/p**2))
    cross=np.cross(u,t);area=np.linalg.norm(cross,axis=-1);reg=np.maximum(area,1e-14)
    N=cross/reg[...,None];E,F,G=eg;det=np.maximum((reg/p)**2,1e-28)
    norm2=np.hypot(E-G,2*F);hi=(E+G+norm2)/2;lo=det/np.maximum(hi,1e-28)
    II=np.stack((np.sum(N*a,-1),np.sum(N*b,-1)/p,np.sum(N*c,-1)/p**2))
    l,m,n=II;tr=(G*l+E*n-2*F*m)/det
    dis=np.sqrt(np.maximum(tr*tr-4*(l*n-m*m)/det,0.))
    ks=np.stack(((tr-dis)/2,(tr+dis)/2))
    A=np.array([1.,1.,holder])
    support=np.sum(N*A*(X[0]-N/B),axis=-1)
    return eg,II,N,area,lo,hi,ks,support


def ordered(eg):
    worst=0.;where=None
    for i,(E,F,G) in enumerate(np.moveaxis(eg,0,1)):
        # Opposite angular arcs change the sign of the cross term under either mirror.
        E=np.tile(E,2);G=np.tile(G,2);F=np.r_[F,-F]
        d=np.maximum(E*G-F*F,1e-28)
        tr=(G[:,None]*E[None,:]+E[:,None]*G[None,:]-2*F[:,None]*F[None,:])/d[:,None]
        dr=d[None,:]/d[:,None];lam=(tr+np.sqrt(np.maximum(tr*tr-4*dr,0.)))/2
        j=np.unravel_index(np.argmax(lam),lam.shape);v=lam[j]-1
        if v>worst:worst=float(v);where=[i,int(j[0]),int(j[1])]
    return worst,where


def metrics(op,x,u,params,B,balls=False):
    X,_=op.jets(x,u,params);p=op.ref(x)[:,None]
    E,II,N,area,lo,hi,ks,S=geometry(X,p,B)
    if min(p.ravel())<=0:raise ValueError('The interpolated reference lost positivity')
    def peak(v):return [float(np.max(v)),list(map(int,np.unravel_index(np.argmax(v),v.shape)))]
    kap=np.max(abs(ks),axis=0);idx=np.unravel_index(np.argmax(kap),kap.shape)
    phase=ordered(E)
    rr=np.linalg.norm(X[0],axis=-1)
    ans=dict(reference_gram=peak(np.maximum(hi-1,1-lo)),kappa=peak(kap),
             peak_material=[float(x[idx[0]]),float(u[idx[1]])],ordered_phase=phase,
             min_area=float(area.min()),min_metric_eigenvalue=float(lo.min()),min_transverse_support=float(S.min()),
             max_origin=peak(rr),D_lower_antipodal=2*float(rr.max()),finite_endpoint_projection=op.dyadic_source_deviation)
    if balls:
        cloud=[];normals=[]
        us=np.asarray(u)
        for sx in (-1,1):
            for sy in (-1,1):
                for sz in (-1,1):
                    sg=np.array([sx,sy,sz])
                    take=np.ones(len(us),bool)
                    if sx<0:take&=abs(us-QUARTER)>1e-13
                    if sy<0:take&=abs(us)>1e-13
                    cloud.append((X[0][:,take]*sg).reshape(-1,3));normals.append((N[:,take]*sg).reshape(-1,3))
        P=np.concatenate(cloud);n=np.concatenate(normals);tree=cKDTree(P)
        out=[]
        for sign in (-1,1):
            dist,id=tree.query(P+sign*n/B,k=2,workers=1)
            col=(id[:,0]==np.arange(len(P))).astype(int)
            ds=dist[np.arange(len(P)),col];i=int(np.argmin(ds));j=int(id[i,col[i]])
            out.append(dict(sign=sign,penetration=float(1/B-ds[i]),chord=float(np.linalg.norm(P[j]-P[i])),pair=[i,j]))
        ans['reflected_bridge_sample_balls']=out
    return ans,X
