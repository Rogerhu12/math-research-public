"""Build a complete registered Gauss-height field by advancing fronts from both hard normal curves."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r938_select_the_meridian_area_weight_from_a_complete_positive_gauss_foliation_and_two_spatial_rim_moments as g


def sphere(th,z):
    b=np.sqrt(1-z*z)
    return np.stack(np.broadcast_arrays(b*np.cos(th),b*np.sin(th),z),axis=-1)
def trig(x,n):return np.cos(x[:,None]*2*np.arange(1,n+1))


def front(ends,opt):
    n=opt['angular_controls'];degree=opt['degree'];th=g.TAU*np.arange(n)/n
    a,b=ends;f0=a['f'](th);f1=b['f'](th)
    jl=a['j'](th);jr=b['j'](th);jl/=jl.mean();jr/=jr.mean()
    f0+=a['t']-f0.mean();f1+=b['t']-f1.mean();gap=f1-f0
    dl=min(.008/jl.max(),.12*min(gap/jl));dr=min(.008/jr.max(),.12*min(gap/jr))
    lo=f0+dl*jl;hi=f1-dr*jr
    if min(hi-lo)<=0:raise ValueError('The registered true endpoint slopes overlap')
    tf=g.TAU*np.arange(8*n)/(8*n);trees=[cKDTree(sphere(tf,g.card(q[:,None],tf)[:,0])) for q in (lo,hi)]
    v=np.linspace(0.,1.,opt['vertical_slices']);z=lo[:,None]+v*(hi-lo)[:,None]
    points=sphere(th[:,None],z);d=[2*np.arcsin(np.clip(tree.query(points.reshape(-1,3))[0]/2,0.,1.)).reshape(z.shape) for tree in trees]
    arrival=d[0]/(d[0]+d[1]);arrival[:,0]=0.;arrival[:,-1]=1.
    rawmin=float(np.min(np.diff(arrival,axis=1)))
    # Strictly order the inverse only if a medial branch produced a local rounding reversal.
    strict=.0005*v+.9995*np.maximum.accumulate(arrival,axis=1)
    if min(np.diff(strict,axis=1).ravel())<=0:raise ValueError('The spherical-front parameter is not increasing')
    inner=np.linspace(0,1,degree)
    mid=np.stack([np.interp(inner,r,s) for r,s in zip(strict,z,strict=True)])
    H=np.column_stack((f0,mid,f1))
    if np.min(np.diff(H,axis=1))<=0:raise ValueError('The two-sided frontal ring controls are not nested')
    fields=trig(th,opt['angular_modes']);extra=np.stack((f0,f1,jl,jr,np.hypot(1.,g.card(f0[:,None],th,1)[:,0])),axis=1)
    raw=np.column_stack((fields,extra));raw-=raw.mean(axis=0)
    raw=.25*(raw+raw[(-np.arange(n))%n]+np.roll(raw,n//2,axis=0)+np.roll(raw[(-np.arange(n))%n],n//2,axis=0))
    raw/=np.maximum(np.sqrt(np.mean(raw**2,axis=0)),1e-9)
    U,s,_=np.linalg.svd(raw,full_matrices=False);F=U[:,s>1e-5]
    F/=np.max(abs(F),axis=0);F-=F.mean(axis=0)
    return H,F,dict(minimum_input_step=rawmin,monotonicity_regularization=.0005,maximum_arrival_adjustment=float(np.max(abs(strict-arrival))),
                    minimum_bernstein_increment=float(np.min(np.diff(H,axis=1))),left_slope_time=dl,right_slope_time=dr,
                    angles=n,vertical_slices=len(v),free_angular_functions=F.shape[1])


class Field:
    def __init__(self,ends,H,F,S,opt):
        self.ends=ends;self.H=H.copy();self.F=F;self.S=S;self.B=opt['B'];self.q=H.shape[1]-1;self.n=len(H)
        self.ids=np.arange(2,self.q-1);self.ng=len(self.ids)*F.shape[1];self.stop=.965
        self.knots=np.r_[[0.]*3,np.linspace(0,self.stop,opt['clock_spans']+1),[self.stop]*3]
        self.spl=BSpline(self.knots,np.eye(len(self.knots)-4)[:,:-3],3,extrapolate=False)
        self.nw=self.spl.c.shape[1];self.nc=self.ng+self.nw;self.mean=self.H.mean(axis=0)
        self.dmean=self.q*np.diff(self.mean)
    def coefficients(self,c):
        H=self.H.copy();H[:,self.ids]+=self.F@c[:self.ng].reshape(len(self.ids),-1).T
        return H
    def radial(self,x):
        x=np.atleast_1d(x);z=x**3;q=self.q
        h=g.bern(q,z);I=np.eye(q+1);a=q*g.bern(q-1,z)@np.diff(I,axis=0)
        b=q*(q-1)*g.bern(q-2,z)@np.diff(I,n=2,axis=0);v=a@self.mean;vv=b@self.mean;t=h@self.mean;tx=3*x*x*v
        j=a/v[:,None];jx=(b*v[:,None]-a*vv[:,None])*(3*x*x/v**2)[:,None]
        return h,j,jx,t,tx
    def lapse(self,x):
        x=np.atleast_1d(x);_,_,_,t,tx=self.radial(x);s=np.clip((x-.925)/(self.stop-.925),0.,1.)
        w=s**3*(10+s*(-15+6*s))
        base=tx*((1-w)/(self.B**2*self.ends[1]['P'])+w*self.S/np.sqrt(1-t*t))
        B=np.nan_to_num(self.spl(np.minimum(x,self.stop)))*(x<self.stop)[:,None]
        return np.column_stack((base,B))
    def prefix(self,x):
        x=np.asarray(x);ga,gw=np.polynomial.legendre.leggauss(30)
        edges=np.unique(np.r_[x,self.knots,0,1,.925]);l,r=edges[:-1],edges[1:]
        q=(l+r)[:,None]/2+(r-l)[:,None]*ga/2
        t=self.radial(q.ravel())[3];A=self.lapse(q.ravel())
        val=(A*((r-l)[:,None]*gw/2).ravel()[:,None]*t[:,None]).reshape(len(l),len(ga),-1).sum(axis=1)
        return np.vstack((np.zeros(A.shape[1]),np.cumsum(val,axis=0)))[np.searchsorted(edges,x)]
    def initialize(self,grid,target):
        lp=linprog
        L=grid.lam;C=grid.Pint;phi=grid.frames(np.zeros(self.nc))['Tz']
        hit=self.ends[1]['center'][2]-self.ends[0]['center'][2];delta=self.ends[0]['P']-self.ends[1]['P']
        R=grid.wx@L;V=(grid.wx*phi)@L
        # Fix the end radius; use normalized absolute residuals for height, length, and neighboring coefficients.
        n=self.nw;rows=[];rhs=[]
        for a0,y0,ind in ((V,hit,0),(R,target,1)):
            for sg in (-1,1):
                block=np.zeros(n+3);block[:n]=sg*a0[1:];block[n+ind]=-1;rows.append(block);rhs.append(sg*(y0-a0[0]))
        for d in np.diff(np.eye(n),axis=0):
            for sg in (-1,1):rows.append(np.r_[sg*d,0.,0.,-1]);rhs.append(0.)
        res=lp(np.r_[np.zeros(n),8.,1.,.01],A_ub=rows,b_ub=rhs,A_eq=np.r_[C[-1,1:],np.zeros(3)][None,:],b_eq=[delta-C[-1,0]],
               bounds=[(.015,8.)]+[(0.,8.)]*(n-1)+[(0,None)]*3,method='highs')
        if not res.success:raise ValueError(res.message)
        return np.r_[np.zeros(self.ng),res.x[:n]],dict(success=True,initial_height_error=float(res.x[n]),initial_length_error=float(res.x[n+1]))


class Grid:
    def __init__(self,F,nr,nu,shift):
        self.G=F;self.u=g.TAU*(np.arange(nu)+shift)/nu
        self.x=np.unique(np.r_[0.,1.,F.knots,.925,(np.arange(nr)+shift)/nr,np.linspace(.91,.98,6)])
        x=self.x;self.wx=np.r_[np.diff(x)[0],np.diff(x)[:-1]+np.diff(x)[1:],np.diff(x)[-1]]/2
        self.hh,self.jj,self.jx,self.t,self.tx=F.radial(x);self.lam=F.lapse(x);self.Pint=F.prefix(x)
        self.az=g.card(F.F,self.u);self.daz=g.card(F.F,self.u,1);self.iaz=g.prim(F.F,self.u)
        self.dc,self.bump=g.phase_parameters(type('B',(),dict(ends=F.ends,radial=lambda obj,x:(F.radial(x)[3],F.radial(x)[4],None)))())
        ga,gw=np.polynomial.legendre.leggauss(40);qx=(1+ga)*x[:,None]/2
        speed=lambda q:self.dc*30*q*q*(1-q)**2+self.bump*192*q*q*(1-q)**2*(1-2*q)
        self.cs=speed(x);qv=F.radial(qx.ravel())[3].reshape(qx.shape)
        self.phi0=F.ends[0]['phase']+x/2*((qv*speed(qx))@gw)
        self.A=F.ends[0]['area'][2]-F.ends[1]['area'][2];self.height=F.ends[1]['center'][2]-F.ends[0]['center'][2]
    def frames(self,c):
        F=self.G;H=F.coefficients(c);h0=g.card(H,self.u);h1=g.card(H,self.u,1);ii=g.prim(H,self.u)
        z=self.hh@h0.T;j=self.jj@h0.T;zt=self.hh@h1.T;ux=self.cs[:,None]+self.jx@ii.T
        b=np.sqrt(1-z*z);phi=self.phi0[:,None]+self.t[:,None]*(self.jj@ii.T)-self.hh@ii.T
        tdir=b*np.cos(phi);Tz=np.mean(j*tdir,axis=1);n1=b/j;n2=zt/(b*j)
        x1=-ux*n1;x2=self.tx[:,None]*j/b-ux*n2
        ell=np.r_[1.,c[F.ng:]];lam=self.lam@ell;p=F.ends[0]['P']-self.Pint@ell
        V=np.empty((*j.shape,2,2));V[:,:,0,0]=n1/p[:,None];V[:,:,1,0]=n2/p[:,None]
        vv=np.maximum(lam,1e-12)[:,None];V[:,:,0,1]=x1/vv;V[:,:,1,1]=x2/vv
        L,sv,R=np.linalg.svd(V,full_matrices=False)
        return dict(H=H,z=z,j=j,zt=zt,b=b,phi=phi,Tz=Tz,ux=ux,n1=n1,n2=n2,x1=x1,x2=x2,p=p,lam=lam,L=L,R=R,op=sv[:,:,0],
                    period=np.mean(j*b*np.sin(phi),axis=1),mz=np.mean(j*z,axis=1))
    def metrics(self,c):
        d=self.frames(c);p,lam=d['p'],d['lam'];T=d['Tz'];q=d['op'];i,k=np.unravel_index(np.argmax(q),q.shape)
        a=self.wx@(lam*p*d['mz']);h=self.wx@(lam*T)
        return d,dict(actual_normal_speed=float(q[i,k]),normal_peak=[float(self.x[i]),float(self.u[k])],
             area_residual=float(a-self.A),height_residual=float(h-self.height),terminal_radius_error=float(p[-1]-self.G.ends[1]['P']),
             physical_length=float(self.wx@lam),minimum_positive_height_increment=float(np.min(np.diff(d['H'],axis=1))),
             minimum_density=float(d['j'].min()),minimum_speed=float(min(lam)),period_vertical=float(np.max(abs(d['period']))),
             max_intrinsic_K=float(np.max(self.tx/(p*lam))))
    def rowparts(self,d,ix,iu):
        F=self.G;ids=F.ids
        def basis(r,a):return (r[ix][:,ids,None]*a[iu,None,:]).reshape(len(ix),F.ng)
        return basis(self.hh,self.az),basis(self.jj,self.az),basis(self.hh,self.daz),basis(self.jx,self.iaz)
    def normals(self,d,ix,iu):
        F=self.G;at=(ix,iu);Z,J,H,W,b=[d[k][at][:,None] for k in ('z','j','zt','ux','b')]
        dz,dj,dh,du=self.rowparts(d,ix,iu)
        n1=d['n1'][at][:,None];n2=d['n2'][at][:,None];x1=d['x1'][at][:,None];x2=d['x2'][at][:,None]
        dn1=-Z*dz/(b*J)-n1*dj/J
        dn2=dh/(b*J)+H*Z*dz/(b**3*J)-n2*dj/J
        dx1=-du*n1-W*dn1
        dx2=self.tx[ix,None]*(dj/b+J*Z*dz/b**3)-du*n2-W*dn2
        l=d['L'][at][:,:,0];r=d['R'][at][:,0,:];p=d['p'][ix,None];v=d['lam'][ix,None]
        geo=(l[:,:1]*dn1+l[:,1:]*dn2)*r[:,:1]/p+(l[:,:1]*dx1+l[:,1:]*dx2)*r[:,1:]/v
        clock=(l[:,:1]*n1+l[:,1:]*n2)*r[:,:1]/p**2*self.Pint[ix,1:]-(l[:,:1]*x1+l[:,1:]*x2)*r[:,1:]/v**2*self.lam[ix,1:]
        return np.column_stack((geo,clock))
    def moments(self,d):
        F=self.G;ids=F.ids;z=d['z'];j=d['j'];b=d['b'];phi=d['phi'];t=self.t[:,None];p=d['p'];v=d['lam']
        az=self.az/len(self.u);iz=self.iaz/len(self.u)
        def outer(rad,ang):return rad[:,ids,None]*ang[:,None,:]
        dm=outer(self.hh,j@az)+outer(self.jj,z@az)
        co=np.cos(phi);si=np.sin(phi);A=(b*co)@az;B=(-j*z/b*co)@az;C=(-j*b*si)@iz
        dv=outer(self.jj,A+t*C)+outer(self.hh,B-C)
        ar=(self.wx*v*p)@dm.reshape(len(z),-1);he=(self.wx*v)@dv.reshape(len(z),-1)
        aw=(self.wx*p*d['mz'])@self.lam[:,1:]-(self.wx*v*d['mz'])@self.Pint[:,1:]
        hw=(self.wx*d['Tz'])@self.lam[:,1:]
        return np.r_[ar,aw],np.r_[he,hw]


def exchange(G,grids,c,opt,iteration):
    from scipy.sparse import csr_matrix,hstack,kron,vstack
    ng,nw,n=G.ng,G.nw,G.nc
    mats=[];ys=[];groups=4;reports=[];gradcheck=[]
    def add(A,b,col):
        A=np.atleast_2d(A);extra=np.zeros((len(A),groups));extra[:,col]=-1.
        mats.append(csr_matrix(np.column_stack((A,extra))));ys.extend(np.atleast_1d(b))
    for no,grid in enumerate(grids):
        d,row=grid.metrics(c);op=d['op'];ii=[];jj=[]
        for band in np.array_split(np.arange(len(grid.u)),opt['sectors']):
            q=np.argmax(op[:,band],axis=1);ii.extend(range(len(grid.x)));jj.extend(band[q])
        ix,iu=np.asarray(ii),np.asarray(jj);J=grid.normals(d,ix,iu)
        add(J/G.B,1.-op[ix,iu]/G.B,0)
        ar,he=grid.moments(d)
        for slope,val,unit,k in [(ar,row['area_residual'],opt['area_unit'],1),(he,row['height_residual'],opt['height_unit'],2)]:
            for sig in (-1,1):add(sig*slope/unit,-sig*val/unit,k)
        length=np.r_[np.zeros(ng),grid.wx@grid.lam[:,1:]]
        for sig in (-1,1):add(sig*length/opt['length_unit'],-sig*(row['physical_length']-opt['desired_length'])/opt['length_unit'],3)
        reports.append(row)
        if iteration==0:
            direction=np.sin(np.arange(n)+.71);direction[:ng]*=.01;direction[ng:]*=.03;eps=2e-7
            dp,mp=grid.metrics(c+eps*direction);dm,mm=grid.metrics(c-eps*direction)
            gradcheck.append(dict(grid=no,area=abs((mp['area_residual']-mm['area_residual'])/(2*eps)-ar@direction),
                height=abs((mp['height_residual']-mm['height_residual'])/(2*eps)-he@direction),
                normal=float(np.max(abs((dp['op'][ix,iu]-dm['op'][ix,iu])/(2*eps)-J@direction)))))
    inc=np.diff(G.coefficients(c),axis=1);D=np.diff(np.eye(G.q+1),axis=0)[:,G.ids]
    pos=-kron(csr_matrix(D),csr_matrix(G.F),format='csr');ties=G.n*G.q
    mats.append(hstack((pos,csr_matrix((ties,nw+groups))),format='csr'));ys.extend(.96*inc.T.ravel())
    P=grids[0].Pint[-1,1:];eq=np.r_[np.zeros(ng),P,np.zeros(groups)][None,:]
    lower=np.maximum(-opt['clock_trust'],-c[ng:]);lower[0]=max(lower[0],.012-c[ng])
    bounds=[(-opt['graph_trust'],opt['graph_trust'])]*ng+list(zip(lower,np.minimum(opt['clock_trust'],8.-c[ng:]),strict=True))+[(0,None)]*groups
    result=linprog(np.r_[np.zeros(n),opt['weights']],A_ub=vstack(mats,format='csr'),b_ub=ys,A_eq=eq,b_eq=[reports[0]['terminal_radius_error']],
        bounds=bounds,method='highs',options={'time_limit':opt['lp_seconds']})
    rep=dict(success=bool(result.success),message=result.message,rows=len(ys),variables=n,base_metrics=reports,finite_difference=gradcheck)
    if not result.success:return None,rep
    h=result.x[:n];rep['linear_epigraphs']=result.x[n:].tolist();rep['l1_step']=float(np.sum(abs(h)))
    return h,rep


def merit(rows,opt):
    a=[max(0.,max(v['actual_normal_speed'] for v in rows)/opt['B']-1),
        max(abs(v['area_residual']) for v in rows)/opt['area_unit'],
        max(abs(v['height_residual']) for v in rows)/opt['height_unit'],
        max(abs(v['physical_length']-opt['desired_length']) for v in rows)/opt['length_unit']]
    return float(np.dot(a,opt['weights']))
